# Sostenibilidad financiera departamental: ICSF e ICSF-A (datos abiertos, versión 0.1)

Esta carpeta publica las Operaciones Efectivas de Caja de siete gobernaciones colombianas (2000-2015), los indicadores calculados y el **Índice Compuesto de Sostenibilidad Financiera** en sus dos versiones, junto con el script que reproduce todos los resultados desde los datos de origen.

El método es de mi autoría y lo apliqué con los grupos del curso Seminario de Investigación I del programa de Contaduría Pública de la Universidad del Magdalena (2026). Su propósito, dentro de Hacienda Común, es mostrar cómo una veeduría, un concejo, una asamblea o un estudiante puede leer la salud financiera de un territorio con datos públicos y un cálculo que cualquiera puede revisar.

## Archivos

| Archivo | Contenido |
|---|---|
| `oec_gobernaciones_2000_2015.csv` | Datos de origen: código DANE, departamento, año, ingresos corrientes (I_CTE), gastos corrientes (G_CTE) y ahorro corriente (A_CTE) de cada gobernación. 7 departamentos × 16 años, en millones de pesos corrientes. |
| `diccionario.csv` | Definición, fórmula, unidad, sentido y umbrales de lectura de cada indicador. |
| `icsf.py` | Script en Python (solo biblioteca estándar) que calcula todos los resultados. |
| `resultados/indicadores_anuales.csv` | MA, CGN, EG, RAG, TCI, TCG, BC, EGI e índices de base fija por año. |
| `resultados/periodos.csv` | Agregados por periodo de gobierno: P1 2000-2003, P2 2004-2007, P3 2008-2011 y P4 2012-2015. |
| `resultados/icsf_anual.csv` | Componentes normalizados, ICSF, ICSF-A, tramo de lectura y ponderaciones alternativas (60/20/20 y equiponderada). |

Departamentos incluidos: Atlántico (08), Bolívar (13), Caldas (17), Caquetá (18), Cauca (19), Córdoba (23) y Archipiélago de San Andrés, Providencia y Santa Catalina (88).

## El índice

El ICSF original combina tres componentes normalizados de 0 a 100:

> ICSF = 0,50 MA* + 0,25 CGN* + 0,25 EG*

donde MA es el margen de ahorro corriente, CGN la cobertura del gasto corriente y EG el peso del gasto corriente (invertido, porque a mayor peso, peor situación).

Al revisar el índice encontré una dependencia algebraica: como EG = 100 − MA, el componente EG* repite la información de MA*, y el ICSF termina midiendo una sola dimensión (equivale a 0,75 MA* + 0,25 CGN*). Por eso propuse el **ICSF-A (ampliado)**, que sustituye EG por la brecha de crecimiento entre ingresos y gastos (BC = TCI − TCG), una dimensión distinta: la disciplina en la dinámica del gasto.

> ICSF-A = 0,50 MA* + 0,25 CGN* + 0,25 BC*

Ambos índices se leen en cuatro tramos: I crítica (0 a 25), II baja (25,1 a 50), III media (50,1 a 75) y IV alta (75,1 a 100). El ICSF original se conserva como referencia.

### Advertencias de lectura

- **La normalización es interna a cada departamento.** El mínimo y el máximo de cada componente se toman de la propia serie de la gobernación, de modo que el índice compara los años de un mismo territorio entre sí. No sirve para ordenar departamentos: un año puede quedar en tramo crítico porque es el peor de su propia serie, aunque su margen de ahorro sea positivo.
- **Pesos corrientes.** Las cifras no están deflactadas; las tasas de crecimiento son nominales.
- **Valores no interpretables.** La elasticidad gasto-ingreso (EGI) solo tiene lectura cuando ambas tasas son positivas; en los demás casos se reporta `n.i.`. El primer año no tiene tasas (`n.a.`).
- **Sensibilidad.** Las columnas con ponderación 60/20/20 y equiponderada permiten comprobar si la lectura cambia con los pesos.

## Cómo reproducir

```bash
python3 icsf.py
```

El script lee `oec_gobernaciones_2000_2015.csv` y reescribe la carpeta `resultados/`. Para analizar otro departamento u otro periodo basta un CSV con las mismas seis columnas:

```bash
python3 icsf.py mi_departamento.csv mis_resultados/
```

**Validación del cálculo.** Las fórmulas del script se contrastaron con los libros de Excel de fórmulas vivas con los que se hizo el análisis original: 2.456 valores comparados (indicadores anuales, agregados por periodo, componentes normalizados, índices y tramos), sin diferencias mayores a una milésima.

## Fuente de los datos

- **Fuente:** Departamento Nacional de Planeación, Dirección de Descentralización y Fortalecimiento Fiscal, [Operaciones Efectivas de Caja de los departamentos 2000-2024](https://colaboracion.dnp.gov.co/CDT/Desarrollo%20Territorial/CIFFIT_ArchivosConsolidados/OEC_2000_2024_Departamentos.xlsx), cuentas Ingresos corrientes, Gastos corrientes y Desahorro/Ahorro corriente.
- **Unidad:** millones de pesos corrientes.
- **Control:** en las 112 filas se cumple A_CTE = I_CTE − G_CTE.

**Nota sobre una versión anterior.** El análisis de los cursos usó la serie departamental de TerriData. Al verificarla encontré que, en esa fuente, la fila de cada departamento es el promedio simple de sus municipios, no las finanzas de la gobernación. Esta versión usa las Operaciones Efectivas de Caja de las gobernaciones, que corresponden al objeto del índice.

## Hoja de ruta

En 2026 apliqué el método con grupos de estudiantes en 17 departamentos. Esta versión publica 7 con los datos de las gobernaciones; los demás se agregarán con la misma fuente, que llega hasta 2024, y en 2027 el propósito es cubrir los 32 departamentos.

## Licencia y cita

Datos, diccionario y resultados: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Script: AGPL-3.0, la licencia del repositorio.

> Polo Del Toro, J. E. (2026). *Índice Compuesto de Sostenibilidad Financiera departamental (ICSF e ICSF-A), Colombia 2000-2015* (versión 0.1) [Conjunto de datos y código]. Hacienda Común. https://github.com/haciendacomun/hacienda-comun

---

## Summary in English

Open data and code for the **Composite Financial Sustainability Index** of Colombian departmental governments, built from the National Planning Department's cash-operations series (current revenue, current expenditure and current savings, millions of current pesos) for seven departments, 2000-2015. The original index (ICSF) double-counts one dimension, because the expense-weight component is the exact complement of the savings margin; the extended index (ICSF-A) replaces it with the gap between revenue and expense growth. `icsf.py` (Python standard library only) recomputes every indicator, period aggregate and index from the source CSV; its formulas were checked against the original Excel workbooks (2,456 values, no differences). Normalization is within each department, so the index compares years of one territory, not territories with each other. An earlier course version used TerriData's departmental rows, which turned out to be averages of each department's municipalities; this version uses the governors' office data. Data under CC BY-SA 4.0, code under AGPL-3.0.
