# Demostración de Hacienda Común

`index.html` es una demostración autónoma de Hacienda Común: un solo archivo que se abre en cualquier navegador, funciona sin conexión y no envía datos a ningún servidor.

## Qué muestra

- **Tres auditorías completas** del municipio ficticio de San Rafael del Cauce, vigencia 2025: la Auditoría Financiera de Gestión y Resultados, la Auditoría de Cumplimiento sobre los recursos del SGP para educación (calidad matrícula) y la Auditoría de Desempeño del Programa de Alimentación Escolar.
- **El recorrido paso a paso**, con lo que hizo el equipo auditor, lo que pide el método, el papel de trabajo, la información que usa cada paso y la revisión del supervisor.
- **La información solicitada**, con la fuente de cada documento y los que se pueden consultar en sistemas públicos sin pedirlos a la entidad.
- **Los hallazgos** con sus cuatro atributos (criterio, condición, causa y efecto), la presunta incidencia, la respuesta de la entidad y el análisis del equipo.
- **La evaluación** de los criterios de cumplimiento y de las metas del programa, según el tipo de auditoría.
- **El informe**, con cada pronunciamiento y todas las opciones que permite el método.
- **El asistente de IA**, que en la demostración responde con ejemplos construidos con los datos del caso y señala la evidencia de cada respuesta.
- **Una vista para cada usuario**: veeduría ciudadana, periodista regional, concejo, asamblea o Congreso, personería, entidad territorial y consultorio universitario.

## Cómo se construye

La demostración no repite el método: lo lee del protocolo abierto. El script `construir.py` toma los archivos de [`../protocolo/`](../protocolo/), el caso de estudio de `casos/` y el logo, y genera `index.html`:

```bash
pip install pyyaml
python3 construir.py
```

| Archivo | Contenido |
|---|---|
| `plantilla.html` | Diseño e interfaz de la demostración. |
| `casos/san-rafael-del-cauce.json` | Caso de estudio ficticio con los tres tipos de auditoría. |
| `logo.svg` | Logo de Hacienda Común. |
| `construir.py` | Script que une protocolo, caso, logo y plantilla. |
| `index.html` | Resultado listo para abrir. |

## Datos ficticios

El municipio, las cifras, los contratos, las observaciones y las respuestas de la entidad son inventados con fines de formación. La demostración no contiene datos personales ni claves de acceso a servicios.

Licencias: código AGPL-3.0; caso de estudio y textos CC BY-SA 4.0.

---

**In English:** `index.html` is a self-contained, offline demo of Hacienda Común built directly from the open audit protocol (`construir.py` merges `../protocolo/*.yaml`, a fictional case study and the template). It walks through three complete audits (financial, compliance and performance) of a fictional municipality: step-by-step workflow, document requests with their public sources, findings with the entity's response, audit opinions and an evidence-citing AI assistant (simulated). Each intended user (citizen oversight committee, journalist, council or assembly, ombudsman office, local government, university clinic) gets a tailored view.
