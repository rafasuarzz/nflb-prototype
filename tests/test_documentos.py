"""Dónde y cómo conseguir papeles: teléfonos públicos, etiquetas de fuente, búsqueda en español."""

from nflb.core import guardrails, info, requirement
from tests.fakes import FakeLLM, FakeRetriever, chunk

OAC = "Teléfono: 828 013 269 | Dirección: Oficina de Atención a la Ciudadanía | email: info@telde.es"


def test_public_numbers_from_sources_are_kept_but_personal_ones_masked():
    keep = guardrails.public_numbers([OAC])
    text = "Llama al 828 013 269 o escribe a info@telde.es. Mi móvil es 612 345 678, ana@correo.es"
    out = guardrails.mask_pii(text, keep)
    assert "828 013 269" in out and "info@telde.es" in out
    assert "612 345 678" not in out and "ana@correo.es" not in out
    assert "828 013 269" not in guardrails.mask_pii(text)  # sin fuentes, se oculta todo


def test_info_answer_keeps_office_phone_from_retrieved_source():
    retr = FakeRetriever([chunk("telde-oac-contacto", OAC, doc="Estadística (padrón)",
                                sec="Estadística (padrón)")])  # fmt: skip
    llm = FakeLLM({"InfoOut": [{"respuesta": "Llama al 828 013 269 [telde-oac-contacto].",
                                "citas": ["telde-oac-contacto"]}]})  # fmt: skip
    res = info.answer(llm, retr, "¿Dónde pido el empadronamiento?")
    assert res.status == "ok" and "828 013 269" in res.text


def test_source_label_not_repeated_for_pages_without_sections():
    assert info._source_label({"documento": "Web X", "seccion": "Web X"}) == "Web X"
    assert info._source_label({"documento": "Ley", "seccion": "Artículo 9 (parte 2)"}) == "Ley, Artículo 9"


def test_letter_search_uses_spanish_names(monkeypatch):
    x = requirement.Extraccion.model_validate({
        "documentos_requeridos": [{"documento": "Family book", "detalle": "Libro de familia",
                                   "confianza": "alta"}],
        "texto_no_legible": False,
    })  # fmt: skip
    assert requirement.search_queries(x) == ["Family book"]  # español: el nombre tal cual
    monkeypatch.setattr(requirement, "is_en", lambda: True)
    assert requirement.search_queries(x) == ["Libro de familia"]


def test_letter_instructions_translated_in_english_mode(monkeypatch):
    monkeypatch.setattr(requirement, "is_en", lambda: True)
    retr = FakeRetriever([chunk("sepe-cert", "Sede electrónica del SEPE", sec="Certificados")])
    llm = FakeLLM({
        "_HelpOut": [{"documentos": [{"numero": 1, "instrucciones": "Pídelo en la sede del SEPE.",
                                      "cita": "sepe-cert"}]}],
        "_Translated": [{"textos": ["Ask for it on the Sede electrónica del SEPE."]}],
    })  # fmt: skip
    out = requirement.instructions_for(llm, retr, ["SEPE certificate"], ["Certificado del SEPE"])
    assert out[0]["instrucciones"] == "Ask for it on the Sede electrónica del SEPE."
    assert retr.queries == ["cómo conseguir Certificado del SEPE"]
