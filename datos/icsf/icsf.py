#!/usr/bin/env python3
"""Índice Compuesto de Sostenibilidad Financiera (ICSF e ICSF-A) de departamentos colombianos.

Autor del método: Javier Enrique Polo Del Toro (ORCID 0000-0001-8675-0002).
Licencia del código: AGPL-3.0. Licencia de los datos y resultados: CC BY-SA 4.0.

Uso:
    python3 icsf.py                        # lee oec_gobernaciones_2000_2015.csv
    python3 icsf.py otra_base.csv salida/  # otra base con las mismas columnas

Entrada: CSV con las columnas codigo_dane, departamento, anio, i_cte, g_cte, a_cte
(ingresos, gastos y ahorro corrientes de las Operaciones Efectivas de Caja de las gobernaciones, DNP).

Salida (en la carpeta resultados/):
    indicadores_anuales.csv   MA, CGN, EG, RAG, TCI, TCG, BC, EGI e índices de base fija
    periodos.csv              agregados por periodo de gobierno de cuatro años
    icsf_anual.csv            componentes normalizados, ICSF, ICSF-A, tramos y ponderaciones alternativas

Solo usa la biblioteca estándar de Python 3.8 o posterior.
"""
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent

# Ponderaciones (MA*, CGN*, tercer componente: EG* en el ICSF y BC* en el ICSF-A)
PESOS = {"50_25_25": (0.50, 0.25, 0.25), "60_20_20": (0.60, 0.20, 0.20), "equiponderado": (1 / 3, 1 / 3, 1 / 3)}

# Periodos de gobierno departamental
PERIODOS = {1: (2000, 2003), 2: (2004, 2007), 3: (2008, 2011), 4: (2012, 2015)}

NA = "n.a."  # no aplica (no hay vigencia anterior)
NI = "n.i."  # no interpretable


def periodo(anio):
    for p, (ini, fin) in PERIODOS.items():
        if ini <= anio <= fin:
            return p
    return None


def tramo(valor):
    if not isinstance(valor, float):
        return NA
    if valor <= 25:
        return "I Crítica"
    if valor <= 50:
        return "II Baja"
    if valor <= 75:
        return "III Media"
    return "IV Alta"


def fmt(x, dec=4):
    return f"{x:.{dec}f}" if isinstance(x, float) else x


def minmax(valores, inverso=False):
    """Normalización min-max al intervalo 0-100 sobre las vigencias observadas."""
    num = [v for v in valores if isinstance(v, float)]
    lo, hi = min(num), max(num)
    res = []
    for v in valores:
        if not isinstance(v, float):
            res.append(NA)
            continue
        z = (v - lo) / (hi - lo) * 100 if hi != lo else 0.0
        res.append(100 - z if inverso else z)
    return res


def leer(ruta):
    series = defaultdict(list)
    with open(ruta, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            series[(fila["codigo_dane"], fila["departamento"])].append(
                {"anio": int(fila["anio"]), "i": float(fila["i_cte"]),
                 "g": float(fila["g_cte"]), "a": float(fila["a_cte"])})
    for filas in series.values():
        filas.sort(key=lambda r: r["anio"])
    return series


def anuales(filas):
    res, ant = [], None
    base_i, base_g = filas[0]["i"], filas[0]["g"]
    for r in filas:
        i, g, a = r["i"], r["g"], r["a"]
        x = {"anio": r["anio"], "periodo": periodo(r["anio"]), "i": i, "g": g, "a": a,
             "ma": a / i * 100, "cgn": i / g, "eg": g / i * 100, "rag": a / g * 100,
             "ibi_i": i / base_i * 100, "ibi_g": g / base_g * 100}
        if ant is None:
            x.update(tci=NA, tcg=NA, bc=NA, egi=NA)
        else:
            tci = (i / ant["i"] - 1) * 100
            tcg = (g / ant["g"] - 1) * 100
            x.update(tci=tci, tcg=tcg, bc=tci - tcg, egi=tcg / tci if tci > 0 and tcg > 0 else NI)
        res.append(x)
        ant = r
    return res


def por_periodo(filas_anuales):
    res = []
    for p, (ini, fin) in PERIODOS.items():
        b = [r for r in filas_anuales if r["periodo"] == p]
        if len(b) != 4:
            continue
        si, sg, sa = sum(r["i"] for r in b), sum(r["g"] for r in b), sum(r["a"] for r in b)
        ahorros = [r["a"] for r in b]
        media = statistics.mean(ahorros)
        res.append({
            "periodo": p, "anios": f"{ini}-{fin}", "suma_i": si, "suma_g": sg, "aap": sa,
            "map": sa / si * 100, "cgn_periodo": si / sg, "eg_periodo": sg / si * 100, "rag_periodo": sa / sg * 100,
            "ma_promedio": statistics.mean(r["ma"] for r in b),
            "cgn_promedio": statistics.mean(r["cgn"] for r in b),
            "eg_promedio": statistics.mean(r["eg"] for r in b),
            "vol": statistics.stdev(ahorros) / abs(media) * 100 if media != 0 else NI,
            "ads": float(sum(1 for v in ahorros if v < 0)),
            "tcpa_i": ((b[-1]["i"] / b[0]["i"]) ** (1 / 3) - 1) * 100,
            "tcpa_g": ((b[-1]["g"] / b[0]["g"]) ** (1 / 3) - 1) * 100,
        })
    return res


def indice(filas_anuales):
    ma_n = minmax([r["ma"] for r in filas_anuales])
    cgn_n = minmax([r["cgn"] for r in filas_anuales])
    eg_n = minmax([r["eg"] for r in filas_anuales], inverso=True)
    bc_n = minmax([r["bc"] for r in filas_anuales])
    res = []
    for k, r in enumerate(filas_anuales):
        x = {"anio": r["anio"], "periodo": r["periodo"], "ma_n": ma_n[k], "cgn_n": cgn_n[k],
             "eg_n": eg_n[k], "bc_n": bc_n[k]}
        for nombre, (w1, w2, w3) in PESOS.items():
            x[f"icsf_{nombre}"] = w1 * ma_n[k] + w2 * cgn_n[k] + w3 * eg_n[k]
            x[f"icsf_a_{nombre}"] = (w1 * ma_n[k] + w2 * cgn_n[k] + w3 * bc_n[k]
                                     if isinstance(bc_n[k], float) else NA)
        x["tramo_icsf"] = tramo(x["icsf_50_25_25"])
        x["tramo_icsf_a"] = tramo(x["icsf_a_50_25_25"])
        res.append(x)
    return res


def escribir(ruta, columnas, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(columnas)
        w.writerows(filas)


def main():
    entrada = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "oec_gobernaciones_2000_2015.csv"
    salida = Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI / "resultados"
    salida.mkdir(parents=True, exist_ok=True)
    series = leer(entrada)

    t_anual, t_per, t_ind = [], [], []
    for (cod, dep), filas in series.items():
        an = anuales(filas)
        for r in an:
            t_anual.append([cod, dep, r["anio"], r["periodo"]] + [fmt(r[c]) for c in (
                "ma", "cgn", "eg", "rag", "tci", "tcg", "bc", "egi", "ibi_i", "ibi_g")])
        for r in por_periodo(an):
            t_per.append([cod, dep, r["periodo"], r["anios"]] + [fmt(r[c], 2 if c.startswith("suma") or c == "aap" else 4) for c in (
                "suma_i", "suma_g", "aap", "map", "cgn_periodo", "eg_periodo", "rag_periodo", "ma_promedio",
                "cgn_promedio", "eg_promedio", "vol")] + [int(r["ads"]), fmt(r["tcpa_i"]), fmt(r["tcpa_g"])])
        for r in indice(an):
            t_ind.append([cod, dep, r["anio"], r["periodo"]] + [fmt(r[c]) for c in (
                "ma_n", "cgn_n", "eg_n", "bc_n", "icsf_50_25_25", "icsf_a_50_25_25")]
                + [r["tramo_icsf"], r["tramo_icsf_a"]]
                + [fmt(r[c]) for c in ("icsf_60_20_20", "icsf_equiponderado", "icsf_a_60_20_20", "icsf_a_equiponderado")])

    escribir(salida / "indicadores_anuales.csv",
             ["codigo_dane", "departamento", "anio", "periodo", "ma", "cgn", "eg", "rag", "tci", "tcg", "bc", "egi",
              "ibi_ingresos", "ibi_gastos"], t_anual)
    escribir(salida / "periodos.csv",
             ["codigo_dane", "departamento", "periodo", "anios", "suma_i_cte", "suma_g_cte", "aap", "map",
              "cgn_periodo", "eg_periodo", "rag_periodo", "ma_promedio", "cgn_promedio", "eg_promedio", "vol",
              "ads", "tcpa_ingresos", "tcpa_gastos"], t_per)
    escribir(salida / "icsf_anual.csv",
             ["codigo_dane", "departamento", "anio", "periodo", "ma_norm", "cgn_norm", "eg_norm", "bc_norm",
              "icsf", "icsf_a", "tramo_icsf", "tramo_icsf_a", "icsf_60_20_20", "icsf_equiponderado",
              "icsf_a_60_20_20", "icsf_a_equiponderado"], t_ind)
    print(f"{len(series)} departamentos · {len(t_anual)} vigencias · resultados en {salida}")


if __name__ == "__main__":
    main()
