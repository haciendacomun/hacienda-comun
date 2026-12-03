# Protocolo abierto de auditoría territorial (versión 0.1, borrador)

Este directorio contiene el protocolo de Hacienda Común en un formato que pueden leer tanto las personas como las máquinas. Describe, paso a paso, cómo se planea, ejecuta e informa una auditoría a una entidad territorial colombiana, siguiendo la **Guía de Auditoría Territorial en el marco de las normas internacionales ISSAI – GAT versión 4.0** (Contraloría General de la República, contralorías territoriales y Auditoría General de la República, en el marco del SINACOF), aprobada en el Acta 02 del Consejo Nacional del SINACOF del 7 de marzo de 2024. La guía, el listado de papeles de trabajo, modelos y anexos y sus formatos se consultan en la [página oficial de la Contraloría General de la República](https://www.contraloria.gov.co/es/control-fiscal/control-fiscal-micro-proceso-auditor/sinacof/guia-de-auditoria-territorial).

El protocolo cita la GAT por numerales y resume cada paso con palabras propias; no reproduce su texto. Si hay diferencias, prevalece la GAT vigente.

## Archivos

| Archivo | Contenido |
|---|---|
| `afgr.yaml` | Auditoría Financiera de Gestión y Resultados (capítulo 2 de la GAT 4.0): 21 pasos, 18 documentos de la solicitud de información y 5 pronunciamientos (opinión, conceptos y fenecimiento). |
| `ac.yaml` | Auditoría de Cumplimiento (capítulo 4): 14 pasos, 12 documentos, concepto, escenario de seguridad y estructura del informe. |
| `ad.yaml` | Auditoría de Desempeño (capítulo 3): 15 pasos, 12 documentos y estructura del informe. |
| `comun.yaml` | Elementos comunes: roles del equipo auditor, atributos de una observación (criterio, condición, causa, efecto y presunta incidencia), tipos de incidencia y estados de la solicitud de información. |
| `esquema.json` | Esquema JSON (draft 2020-12) que define la estructura de cada tipo de auditoría. |
| `validar.py` | Script que comprueba el esquema y la coherencia interna del protocolo. |

## Estructura de un paso

```yaml
- id: B9                      # identificador único dentro del tipo de auditoría
  etapa: 2                    # etapa a la que pertenece (ver la lista «etapas»)
  titulo: Materialidad
  referencia_gat: num. 2.2.1.9   # numerales de la GAT 4.0
  rol: F                      # responsable: L, F, P, C o E (ver comun.yaml)
  registro: PT 04-AFGR · Hojas 3 y 4   # papel de trabajo oficial donde queda la evidencia
  que_hace: Compara al menos dos bases, elige una y la justifica...
  criterio_calidad: ...       # cómo saber si el paso quedó bien hecho (AC y AD)
  documentos: [CR-01, CR-03]  # documentos de la solicitud de información que usa el paso
```

Los marcadores `{V}` y `{V-1}` representan la vigencia auditada y la anterior; una aplicación los reemplaza por los años del encargo.

Cada documento de la solicitud de información indica su grupo, la fuente donde se obtiene (por ejemplo, CHIP, CUIPO, SIA Observa o SECOP II) y los pasos que lo usan. Así, una herramienta puede generar la carta de solicitud de información, seguir su estado y saber qué paso queda bloqueado si falta un documento.

## Cómo validar

```bash
pip install pyyaml jsonschema
python3 validar.py
```

Resultado esperado:

```
afgr.yaml: Auditoría Financiera de Gestión y Resultados · 21 pasos · 18 documentos en la solicitud de información
ac.yaml: Auditoría de Cumplimiento · 14 pasos · 12 documentos en la solicitud de información
ad.yaml: Auditoría de Desempeño · 15 pasos · 12 documentos en la solicitud de información

Protocolo válido.
```

## Alcance

El protocolo sirve para aprender, enseñar y acompañar el control social a la gestión pública. No reemplaza el control fiscal de las contralorías ni produce hallazgos con efectos jurídicos. Los pronunciamientos que aparecen en los archivos (opinión, conceptos, fenecimiento) describen lo que decide una contraloría en su auditoría, para que la ciudadanía y los estudiantes entiendan el método.

## Estado y hoja de ruta

- **0.1 (diciembre de 2026):** estructura completa de los tres tipos de auditoría, extraída del prototipo con el que trabajé en 2026 con estudiantes de posgrado de la Universidad del Magdalena. Los registros remiten a los papeles de trabajo y modelos oficiales de la GAT 4.0 (por ejemplo, el PT 04-AFGR y sus diez hojas).
- **0.2:** criterios de calidad para los pasos de la AFGR.
- **1.0:** AFGR y Auditoría de Cumplimiento revisadas con docentes y estudiantes de los consultorios universitarios; Auditoría de Desempeño como borrador avanzado.

Las contribuciones se reciben como propuestas de cambio (*issues* o *pull requests*) que citen el numeral de la GAT que las sustenta.

## Licencia y cita

El protocolo se publica bajo la licencia [Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El código del script de validación se publica bajo la licencia AGPL-3.0 del repositorio.

Cita sugerida:

> Polo Del Toro, J. E. (2026). *Hacienda Común: protocolo abierto de auditoría territorial* (versión 0.1) [Conjunto de datos]. https://github.com/haciendacomun/hacienda-comun

---

## Summary in English

This folder holds the Hacienda Común **open, machine-readable audit protocol** for Colombian local governments. It follows the national Territorial Audit Guide (GAT 4.0, based on ISSAI standards, March 2024) and covers three audit types: financial, management and results audit (AFGR, 21 steps), compliance audit (AC, 14 steps) and performance audit (AD, 15 steps). For each step it records the stage, the GAT reference, the responsible role, the working paper, what the auditor does, quality criteria and the documents it needs. Each document request names its public source (CHIP, CUIPO, SIA Observa, SECOP II), so tools can generate request letters and track missing evidence. Field names are in Spanish, the language of the method. Run `python3 validar.py` to check the schema and internal consistency. License: CC BY-SA 4.0 (protocol) and AGPL-3.0 (validation script). This is version 0.1, a draft.
