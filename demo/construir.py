#!/usr/bin/env python3
"""Construye la demostración de Hacienda Común a partir del protocolo abierto.

Uso:  python3 construir.py            (desde la carpeta demo/)
Requiere: pip install pyyaml

Lee los archivos del protocolo (../protocolo/*.yaml), el caso de estudio
(casos/san-rafael-del-cauce.json) y el logo (logo.svg), y escribe index.html:
un solo archivo que funciona sin conexión en cualquier navegador.
"""
import json
from pathlib import Path
from urllib.parse import quote

import yaml

AQUI = Path(__file__).resolve().parent
PROTOCOLO = AQUI.parent / "protocolo"

# Tipos de auditoría disponibles en esta versión de la demostración
HABILITADOS = ["AFGR", "AC", "AD"]


def cargar_yaml(nombre):
    with open(PROTOCOLO / nombre, encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    datos = {
        "protocolo": {
            "AFGR": cargar_yaml("afgr.yaml"),
            "AC": cargar_yaml("ac.yaml"),
            "AD": cargar_yaml("ad.yaml"),
        },
        "comun": cargar_yaml("comun.yaml"),
        "caso": json.loads((AQUI / "casos" / "san-rafael-del-cauce.json").read_text(encoding="utf-8")),
        "habilitados": HABILITADOS,
    }
    plantilla = (AQUI / "plantilla.html").read_text(encoding="utf-8")
    logo = (AQUI / "logo.svg").read_text(encoding="utf-8").strip()
    json_datos = json.dumps(datos, ensure_ascii=False, default=str).replace("</", "<\\/")
    favicon = "data:image/svg+xml," + quote(logo.replace("\n", " "), safe=" =:/'")
    html = plantilla.replace("<!--FAVICON-->", favicon).replace("<!--LOGO-->", logo).replace("/*__DATOS__*/null", json_datos)
    (AQUI / "index.html").write_text(html, encoding="utf-8")
    pasos = sum(len(datos["protocolo"][t]["pasos"]) for t in datos["protocolo"])
    print(f"index.html generado · {pasos} pasos del protocolo · tipos habilitados: {', '.join(HABILITADOS)}")


if __name__ == "__main__":
    main()
