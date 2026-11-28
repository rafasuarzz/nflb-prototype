"""Tabla barrio → oficina de Servicios Sociales generada desde el callejero oficial."""

import importlib.util

from nflb.config import ROOT_DIR

_spec = importlib.util.spec_from_file_location("build_zonas", ROOT_DIR / "scripts" / "build_zonas.py")
bz = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bz)


def test_callejero_maps_neighbourhoods_to_offices():
    zonas = bz.parse()
    assert "San Gregorio" in zonas["CASCO"]
    assert "Melenara" in zonas["COSTA"]
    assert "Hornos Del Rey" in zonas["JINAMAR"]
    assert sum(len(b) for b in zonas.values()) > 80
    sin_oficina = [z for z in zonas if z not in bz.OFICINAS]
    assert sin_oficina == ["CENTRO NORTE"]  # una sola calle; el listado no da su oficina


def test_generated_page_lists_only_neighbourhoods_and_offices():
    html = bz.build_html(bz.parse())
    assert "Barrios que van a la oficina de C/ Junco, 7" in html
    assert "828 013 615" in html and "citaserviciossociales@telde.es" in html
    assert "El Palmital" in html and "Abeto" not in html  # barrio sí, calle (C/ Abeto) no
