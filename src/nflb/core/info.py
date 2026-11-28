"""Consultas informativas ancladas a fuentes (RAG) con verificación de citas y guardarraíles."""

from __future__ import annotations

from dataclasses import dataclass, field

from pydantic import BaseModel, Field

from nflb.core import guardrails
from nflb.core.prompts import INFO_CORRECTION, INFO_OVERVIEW, INFO_SYSTEM
from nflb.core.safety import SAFE_GENERIC
from nflb.core.texts import NO_SE
from nflb.i18n import is_en, llm_language_rule, t
from nflb.llm.base import LLMError, LLMProvider
from nflb.rag.retriever import HybridRetriever, Retrieved


class InfoOut(BaseModel):
    respuesta: str = Field(description="Respuesta para la persona, con citas [id]")
    citas: list[str] = Field(default_factory=list, description="Identificadores citados")
    sin_informacion: bool = Field(
        default=False, description="true si el contexto no contiene la respuesta"
    )
    es_pregunta_aclaratoria: bool = False


@dataclass
class InfoResult:
    text: str
    status: str  # ok | aclaratoria | sin_info | bloqueada | error
    citations: list[str] = field(default_factory=list)
    retrieved: list[str] = field(default_factory=list)
    attempts: int = 0
    raw: str = ""  # respuesta del modelo antes de renderizar (para la evaluación)
    issues: list[str] = field(default_factory=list)


def build_context(items: list[Retrieved]) -> str:
    parts = []
    for it in items:
        m = it.meta
        parts.append(
            f'<fragmento id="{it.id}">\n[{it.id}] {m["documento"]} — {m["seccion"]}\n'
            f"{it.chunk.text}\n</fragmento>"
        )
    return "<contexto>\n" + "\n".join(parts) + "\n</contexto>"


def _source_label(meta: dict) -> str:
    seccion = meta["seccion"].split(" (parte")[0].rstrip(".")
    if seccion == meta["documento"]:  # páginas web sin apartados: no repetir el título
        return meta["documento"]
    return f"{meta['documento']}, {seccion}"


def render(out: InfoOut, items: list[Retrieved]) -> tuple[str, list[str]]:
    by_id = {it.id: it for it in items}
    ids = [i for i in dict.fromkeys(guardrails.cited_ids(out.respuesta) + out.citas) if i in by_id]
    body = guardrails.strip_citations(out.respuesta)
    # Una línea por documento, con sus apartados citados (si no, las respuestas largas
    # acababan con una lista de 8-10 fuentes que repetía el mismo título).
    by_doc: dict[str, list[str]] = {}
    for i in ids:
        meta = by_id[i].meta
        secs = by_doc.setdefault(meta["documento"], [])
        label = _source_label(meta)
        if label != meta["documento"]:
            sec = label[len(meta["documento"]) + 2 :]
            if sec not in secs:
                secs.append(sec)
    word = t("Fuente", "Source")
    sources = "\n".join(f"📄 {word}: {doc}" + (f" ({'; '.join(secs)})" if secs else "")
                        for doc, secs in by_doc.items())  # fmt: skip
    text = f"{body}\n\n{sources}" if sources else body
    keep = guardrails.public_numbers(it.chunk.text for it in items)
    return guardrails.ensure_closing(guardrails.mask_pii(text, keep)), ids


def _problems(out: InfoOut, allowed: set[str]) -> list[str]:
    probs = []
    bad = guardrails.find_forbidden(out.respuesta)
    if bad:
        probs.append(f"usa expresiones prohibidas: {', '.join(bad)}")
    invalid = guardrails.invalid_citations(out.respuesta, out.citas, allowed)
    if invalid:
        probs.append(f"cita identificadores que no están en el contexto: {', '.join(invalid)}")
    valid = [i for i in guardrails.cited_ids(out.respuesta) + out.citas if i in allowed]
    if not out.sin_informacion and not out.es_pregunta_aclaratoria and not valid:
        probs.append("no cita ninguna fuente del contexto")
    return probs


# Búsquedas extra cuando la persona pregunta qué ayudas hay: una por cada ayuda de la KB
# (requisitos y papeles) y una para la cita. Así la respuesta puede cubrir las tres ayudas y
# terminar con dónde ir, aunque la consulta de la persona solo encaje con una.
OVERVIEW_QUERIES = [
    ("prestaciones económicas municipales Ayuntamiento de Telde requisitos generales", 2),
    ("ingreso mínimo vital requisitos quién puede pedirlo", 2),
    ("renta canaria de ciudadanía requisitos personas destinatarias", 2),
    ("cita previa Servicios Sociales Telde oficina según el barrio Unidades de Trabajo Social", 2),
]
# Listas CONCRETAS de papeles de cada ayuda: se añaden siempre, para que la respuesta nombre
# cada documento en vez de remitir a "el anexo" o a "la documentación que acredite…".
OVERVIEW_DOCS = [
    "telde-web-documentacion-p1", "telde-web-documentacion-p2", "telde-web-documentacion-p3",
    "ley-imv-art21-p1", "ley-imv-art21-p2",
    "rcc-sede-reconocimiento-del-derecho-a-l",
]  # fmt: skip
MAX_OVERVIEW_ITEMS = 20


def _with_overview(retriever, items: list[Retrieved], query: str = "") -> list[Retrieved]:
    seen = {it.id for it in items}
    out = list(items)
    get = getattr(retriever, "get", None)
    for it in get(OVERVIEW_DOCS) if get else []:
        if it.id not in seen:
            seen.add(it.id)
            out.append(it)
    # Papeles propios del tipo de ayuda que encaja con lo que cuenta (Anexo VI de la ordenanza).
    extra = [(f"documentación que hay que aportar para la prestación de {query}", 2)] if query else []
    for q, k in [*extra, *OVERVIEW_QUERIES]:
        for it in retriever.retrieve(q, top_k=k).items[:k]:
            if it.id not in seen and len(out) < MAX_OVERVIEW_ITEMS:
                seen.add(it.id)
                out.append(it)
    return out


def answer(
    llm: LLMProvider,
    retriever: HybridRetriever,
    question: str,
    search_query: str | None = None,
    history: list[dict] | None = None,
    overview: bool = False,
) -> InfoResult:
    """`overview`: la persona cuenta su situación o pregunta qué ayudas hay. Entonces se busca
    también en cada ayuda de la KB y en cómo pedir cita, y la respuesta sigue el formato
    ayudas → condiciones → papeles → dónde ir (INFO_OVERVIEW)."""
    if is_en() and search_query:
        query = search_query  # la KB está en español: se busca con la consulta del router
    elif search_query and search_query != question:
        query = f"{search_query}\n{question}"
    else:
        query = question
    res = retriever.retrieve(query)
    items = list(res.items)
    if overview and res.sufficient:
        items = _with_overview(retriever, items, search_query or question)
    system = INFO_SYSTEM + (INFO_OVERVIEW if overview else "") + llm_language_rule()
    retrieved = [it.id for it in items]
    if not res.sufficient:
        return InfoResult(NO_SE, "sin_info", retrieved=retrieved)

    allowed = set(retrieved)
    messages = [*(history or [])[-6:]]
    messages.append(
        {
            "role": "user",
            "content": f"{build_context(items)}\n\n<pregunta>\n{question}\n</pregunta>",
        }
    )

    issues: list[str] = []
    for attempt in (1, 2):  # un intento + una regeneración con instrucción correctiva
        try:
            out = llm.structured(system, messages, InfoOut, max_tokens=3000)
        except LLMError as e:
            return InfoResult(SAFE_GENERIC, "error", retrieved=retrieved, attempts=attempt,
                              issues=[str(e)])  # fmt: skip
        if out.sin_informacion:
            return InfoResult(NO_SE, "sin_info", retrieved=retrieved, attempts=attempt,
                              raw=out.respuesta, issues=issues)  # fmt: skip
        probs = _problems(out, allowed)
        if not probs:
            text, ids = render(out, items)
            # Pregunta aclaratoria "pura" (sin información citada): sin fuentes ni cierre.
            # Si además orienta con datos citados, cuenta como respuesta informativa normal.
            if out.es_pregunta_aclaratoria and not ids:
                text = guardrails.mask_pii(guardrails.strip_citations(out.respuesta))
                return InfoResult(text, "aclaratoria", [], retrieved, attempt, out.respuesta,
                                  issues)  # fmt: skip
            return InfoResult(text, "ok", ids, retrieved, attempt, out.respuesta, issues)
        issues += probs
        messages = [
            *messages,
            {"role": "assistant", "content": out.model_dump_json()},
            {"role": "user", "content": INFO_CORRECTION.format(problema="; ".join(probs))},
        ]

    # Tras dos intentos fallidos: si el fallo es de citas → "no tengo esa información";
    # si es de lenguaje de elegibilidad → respuesta segura genérica.
    blocked_lang = any("prohibidas" in p for p in issues[-len(probs) :])
    text = SAFE_GENERIC if blocked_lang else NO_SE
    return InfoResult(text, "bloqueada", retrieved=retrieved, attempts=2, raw=out.respuesta,
                      issues=issues)  # fmt: skip
