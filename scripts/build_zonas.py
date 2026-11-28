"""Genera kb/sources/telde-ss-zonas.html: qué oficina de Servicios Sociales toca a cada barrio.

Une dos fuentes oficiales del Ayuntamiento de Telde, sin añadir nada:
- El callejero de Servicios Sociales (kb/sources/telde-ss-callejero.pdf): calle → barrio → zona.
- El listado de teléfonos de Servicios Sociales (kb/sources/telde-ss-oficinas.html): zona →
  dirección de la oficina (copiada a mano abajo en OFICINAS; revisar si cambia la web).

Solo se publican BARRIOS, no calles: así nadie tiene que dar su dirección exacta.
Uso:  uv run python scripts/build_zonas.py   (y después scripts/ingest.py)
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from html import escape

from pypdf import PdfReader

from nflb.config import ROOT_DIR

SRC = ROOT_DIR / "kb" / "sources" / "telde-ss-callejero.pdf"
OUT = ROOT_DIR / "kb" / "sources" / "telde-ss-zonas.html"

# Zonas tal como salen en el callejero (al final de cada línea), de más larga a más corta.
ZONAS = ["CENTRO NORTE", "CENTRO SUR", "CASCO-2", "CASCO 1", "CASCO 2", "COSTA 1", "COSTA 2",
         "JINAMAR 1", "JINAMAR 2", "JINAMAR 3", "CASERONES", "LONGUERAS", "MEDIANIAS",
         "MEDIANÍAS", "CANOVAS", "CUMBRE", "REMUDAS", "COSTA"]  # fmt: skip

# Listado de teléfonos de Servicios Sociales (telde.es, descargado el 2026-11-28).
_SAN_JUAN = "Plaza de San Juan, 11"
OFICINAS = {
    "CASCO": _SAN_JUAN, "CUMBRE": _SAN_JUAN, "MEDIANIAS": _SAN_JUAN, "LONGUERAS": _SAN_JUAN,
    "CASERONES": _SAN_JUAN, "CENTRO SUR": _SAN_JUAN, "CANOVAS": _SAN_JUAN,
    "JINAMAR": "Centro Cívico Jinámar, Lomo las Brujas, s/n",
    "COSTA": "C/ Junco, 7",
    "REMUDAS": "Parque Central Las Remudas, s/n",
}  # fmt: skip


def zona_base(z: str) -> str:
    z = z.replace("Í", "I").replace("-", " ")
    return re.sub(r"\s+\d$", "", z).strip()


def parse(pdf=SRC) -> dict[str, set[str]]:
    """Devuelve {zona_base: {barrios}}."""
    zrx = re.compile(r"\s*(" + "|".join(re.escape(z) for z in ZONAS) + r")\s*$")
    out: dict[str, set[str]] = defaultdict(set)
    for page in PdfReader(pdf).pages:
        for line in page.extract_text(extraction_mode="layout").splitlines():
            line = line.strip()
            if not line or line.startswith(("CALLE ", "Calles-barrios", "Page ")):
                continue
            m = zrx.search(line)
            if not m:
                continue
            rest = line[: m.start()].strip()
            parts = [p.strip() for p in re.split(r"\s{2,}", rest) if p.strip()]
            if len(parts) < 2:  # calle y barrio pegados en el PDF: no se puede separar bien
                continue
            out[zona_base(m.group(1))].add(parts[-1].title())
    return out


# Del mismo listado: datos comunes de las Unidades de Trabajo Social y centros.
CITA = ("Cita previa en la sede electrónica del Ayuntamiento de Telde "
        "(https://telde.sedelectronica.es/citaprevia.2), en el teléfono 828 013 615 o en el "
        "correo citaserviciossociales@telde.es")  # fmt: skip
CENTROS = [
    ("Concejalía de Servicios Sociales", "Plaza de San Juan, 11", "828 013 615",
     "concejaliaserviciossociales@telde.es"),
    ("Equipo Municipal de Familia e Infancia", "C/ Alonso Quesada, 4", "828 013 615",
     "concejaliaserviciossociales@telde.es"),
    ("Centro de Día de Atención Social para Mayores de Telde", "C/ Alonso Quesada, 6",
     "928 704 691", "centrodemayores@telde.es"),
    ("Centro Psicosocial", "C/ Maestra Chanita Ruiz, s/n", "928 119 868",
     "concejaliaserviciossociales@telde.es"),
    ("Centro Integral de Infancia Jinámar", "C/ Manuel Alemán Álamo, 26", "928 716 445",
     "educere@telde.es"),
]  # fmt: skip


def build_html(zonas: dict[str, set[str]]) -> str:
    h = ["<html><head><meta charset='utf-8'><title>Servicios Sociales de Telde: a qué oficina "
         "ir según el barrio</title></head><body>",
         "<h1>Servicios Sociales de Telde: a qué oficina ir según el barrio</h1>"]  # fmt: skip
    por_oficina: dict[str, list[str]] = defaultdict(list)
    sin_oficina = []
    for zona in sorted(zonas):
        (por_oficina[OFICINAS[zona]] if zona in OFICINAS else sin_oficina).append(zona)
    for oficina, zs in por_oficina.items():
        nombres = ", ".join(z.title() for z in zs)
        barrios = ", ".join(sorted(set().union(*(zonas[z] for z in zs))))
        h += [f"<h2>Oficina de Servicios Sociales en {escape(oficina)}</h2>",
              f"<p>Unidades de Trabajo Social de Servicios Sociales de Telde en {escape(oficina)}."
              f" Atiende las zonas {escape(nombres)}. {escape(CITA)}.</p>",
              f"<p>Barrios que van a la oficina de {escape(oficina)}: {escape(barrios)}.</p>"]  # fmt: skip
    for zona in sin_oficina:
        h += [f"<h2>Zona {escape(zona.title())}</h2>",
              f"<p>Barrios de la zona {escape(zona.title())}: "
              f"{escape(', '.join(sorted(zonas[zona])))}. El listado de oficinas no indica la "
              f"dirección de esta zona. {escape(CITA)}.</p>"]  # fmt: skip
    h.append("<h2>Concejalía y centros de Servicios Sociales de Telde</h2>")
    for nombre, dir_, tel, mail in CENTROS:
        h.append(f"<p>{escape(nombre)}: {escape(dir_)}. Teléfono {tel}. Correo {mail}.</p>")
    h.append("</body></html>")
    return "\n".join(h)


def main() -> int:
    zonas = parse()
    OUT.write_text(build_html(zonas), encoding="utf-8")
    n = sum(len(b) for b in zonas.values())
    print(f"{OUT.name}: {len(zonas)} zonas, {n} barrios")
    for z in sorted(zonas):
        print(f"  {z}: {len(zonas[z])} barrios → {OFICINAS.get(z, '¿sin oficina en el listado?')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
