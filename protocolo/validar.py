#!/usr/bin/env python3
"""Valida los archivos del protocolo Hacienda Común.

Uso:  python3 validar.py            (desde la carpeta protocolo/)
Requiere: pip install pyyaml jsonschema

Comprueba el esquema de cada tipo de auditoría y la coherencia interna:
identificadores únicos, roles y etapas existentes, documentos solicitados
que remiten a pasos reales y pasos que remiten a documentos reales.
"""
import json
import sys
from pathlib import Path

import yaml

try:
    from jsonschema import Draft202012Validator as Validador
except ImportError:  # versiones antiguas de jsonschema (anteriores a la 4.0)
    from jsonschema import Draft7Validator as Validador

AQUI = Path(__file__).resolve().parent
TIPOS = ["afgr.yaml", "ac.yaml", "ad.yaml"]


def cargar(nombre):
    with open(AQUI / nombre, encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    esquema = json.loads((AQUI / "esquema.json").read_text(encoding="utf-8"))
    validador = Validador(esquema)
    comun = cargar("comun.yaml")
    roles = {r["codigo"] for r in comun["roles"]}
    errores = []

    for nombre in TIPOS:
        data = cargar(nombre)
        for e in validador.iter_errors(data):
            errores.append(f"{nombre}: {'/'.join(map(str, e.path))}: {e.message}")

        ids = [p["id"] for p in data["pasos"]]
        if len(ids) != len(set(ids)):
            errores.append(f"{nombre}: hay identificadores de paso repetidos")
        etapas = {e["numero"] for e in data["etapas"]}
        codigos = [d["codigo"] for d in data["solicitud_informacion"]]
        if len(codigos) != len(set(codigos)):
            errores.append(f"{nombre}: hay códigos de documento repetidos")

        for p in data["pasos"]:
            if p["rol"] not in roles:
                errores.append(f"{nombre}: el paso {p['id']} usa un rol inexistente: {p['rol']}")
            if p["etapa"] not in etapas:
                errores.append(f"{nombre}: el paso {p['id']} usa una etapa inexistente: {p['etapa']}")
            for c in p.get("documentos", []):
                if c not in codigos:
                    errores.append(f"{nombre}: el paso {p['id']} remite a un documento inexistente: {c}")
        for d in data["solicitud_informacion"]:
            for p in d["pasos"]:
                if p not in ids:
                    errores.append(f"{nombre}: el documento {d['codigo']} remite a un paso inexistente: {p}")
        for pr in data.get("pronunciamientos", []):
            if pr["paso"] not in ids:
                errores.append(f"{nombre}: el pronunciamiento {pr['clave']} remite a un paso inexistente: {pr['paso']}")

        print(f"{nombre}: {data['tipo']['nombre']} · {len(ids)} pasos · "
              f"{len(codigos)} documentos en la solicitud de información")

    if errores:
        print("\nErrores encontrados:")
        for e in errores:
            print(" -", e)
        sys.exit(1)
    print("\nProtocolo válido.")


if __name__ == "__main__":
    main()
