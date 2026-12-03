# Fuentes de datos públicos

Hacienda Común trabaja solo con información pública. Esta nota reúne las fuentes oficiales que usan el protocolo y los conectores previstos, y los documentos de la solicitud de información que cada una alimenta.

| Fuente | Responsable | Qué aporta | Documentos del protocolo |
|---|---|---|---|
| [CHIP](https://www.chip.gov.co) – Consolidador de Hacienda e Información Pública | Contaduría General de la Nación | Estados financieros, evaluación del control interno contable, deuda pública y la información presupuestal de las entidades territoriales | AFGR: CR-01, CR-03, CO-02, CO-04 · AC: CR-01 · AD: RE-02 |
| CUIPO – Categoría Única de Información del Presupuesto Ordinario (se reporta en el CHIP) | Contaduría General de la Nación y entidades territoriales | Ejecución presupuestal de ingresos y gastos; recoge la información que antes se reportaba en el FUT | AFGR: CR-03 · AC: CR-01 · AD: RE-02 |
| [Operaciones Efectivas de Caja](https://colaboracion.dnp.gov.co/CDT/Desarrollo%20Territorial/CIFFIT_ArchivosConsolidados/OEC_2000_2024_Departamentos.xlsx) de departamentos y municipios, 2000-2024 | Departamento Nacional de Planeación | Ingresos, gastos y ahorro corrientes de las gobernaciones, usados en el ICSF de la carpeta `datos/icsf/` | — |
| [TerriData](https://terridata.dnp.gov.co) | Departamento Nacional de Planeación | Indicadores territoriales para el entendimiento del sujeto auditado | AFGR: paso B2 |
| [SECOP II](https://www.colombiacompra.gov.co) | Colombia Compra Eficiente | Procesos y contratos de las entidades públicas | AFGR: CR-05, MU-01 · AC: CR-02, MU-01 · AD: RE-04 |
| SIA Observa y SIA Contralorías | Auditoría General de la República | Contratación reportada y cuenta rendida a las contralorías | AFGR: CR-01, CR-03, CR-05 · AC: CR-01, CR-02 · AD: RE-02, RE-04 |
| [FURAG](https://www.funcionpublica.gov.co) – Formulario Único de Reporte de Avance a la Gestión | Departamento Administrativo de la Función Pública | Índice de desempeño institucional y control interno | AFGR: CI-01 |

La correspondencia exacta entre documentos, fuentes y pasos está en el campo `fuente` de la solicitud de información de cada archivo del protocolo (`protocolo/afgr.yaml`, `ac.yaml` y `ad.yaml`).

## Principios de uso

- **Reproducibilidad.** Cada cifra que use Hacienda Común debe poder rastrearse hasta su fuente, con la fecha de consulta.
- **Datos personales.** Los conectores no descargan datos personales que no sean necesarios para la finalidad de control social, y se rigen por la Ley 1581 de 2012.
- **Sin sustitución de la fuente.** Hacienda Común no corrige ni reemplaza los datos oficiales: cuando encuentra una inconsistencia, la documenta como observación o pregunta para la entidad.
