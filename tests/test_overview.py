"""«¿Qué ayudas me recomiendas?»: búsqueda ampliada, fuentes agrupadas y mensajes largos."""

from nflb.channels.telegram import split_message
from nflb.core import info
from nflb.core.assistant import Assistant
from tests.fakes import FakeLLM, FakeRetriever, chunk


class _Retr(FakeRetriever):
    """Devuelve un fragmento distinto por consulta, para ver qué se añade."""

    def retrieve(self, query, top_k=None):
        res = super().retrieve(query, top_k)
        n = len(self.queries)
        res.items[0].chunk = chunk(f"c{n}", f"texto {n}", doc=f"Doc {n % 3}", sec=f"Art {n}")
        return res


def test_overview_searches_each_benefit_and_appointments():
    llm = FakeLLM({
        "_RouterOut": [{"intencion": "informativa", "consulta_busqueda": "ayudas madre sola",
                        "busca_ayudas": True}],
        "InfoOut": [{"respuesta": "Podrías consultar [c1] y [c2].", "citas": ["c1", "c2"]}],
    })  # fmt: skip
    retr = _Retr([chunk("x")])
    r = Assistant(llm, retr).respond("Soy madre sola, ¿qué ayudas me recomiendas?")
    assert r.status == "ok"
    assert len(retr.queries) == 2 + len(info.OVERVIEW_QUERIES)  # + papeles del tipo de ayuda
    assert any("cita previa" in q for q in retr.queries)
    system = [c for c in llm.calls if c[0] == "InfoOut"]
    assert system  # se llamó con el formato ampliado


def test_specific_question_does_not_widen_search():
    llm = FakeLLM({
        "_RouterOut": [{"intencion": "informativa", "consulta_busqueda": "plazo ayuda municipal"}],
        "InfoOut": [{"respuesta": "Todo el año [c1].", "citas": ["c1"]}],
    })  # fmt: skip
    retr = _Retr([chunk("x")])
    Assistant(llm, retr).respond("¿En qué época se pide la ayuda municipal?")
    assert len(retr.queries) == 1


def test_sources_grouped_by_document():
    items = FakeRetriever([
        chunk("ord-art9", doc="Ordenanza", sec="Artículo 9"),
        chunk("ord-anexo6", doc="Ordenanza", sec="Anexo VI"),
        chunk("web-telde", doc="Web Telde", sec="Web Telde"),
    ]).retrieve("q").items  # fmt: skip
    out = info.InfoOut(respuesta="x [ord-art9] [ord-anexo6] [web-telde]", citas=[])
    text, ids = info.render(out, items)
    assert ids == ["ord-art9", "ord-anexo6", "web-telde"]
    assert "📄 Fuente: Ordenanza (Artículo 9; Anexo VI)" in text
    assert "📄 Fuente: Web Telde\n" in text


def test_long_messages_split_for_telegram_without_losing_text():
    text = "\n\n".join(["a" * 1500] * 6)
    parts = split_message(text)
    assert all(len(p) <= 4000 for p in parts) and len(parts) == 3
    assert "".join(parts).replace("\n", "") == text.replace("\n", "")
    assert "".join(split_message("x" * 9000)) == "x" * 9000
    assert split_message("hola") == ["hola"]
