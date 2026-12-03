# Hacienda Común

**Auditoría abierta de las finanzas públicas territoriales con IA soberana.**

> **Estado:** en construcción. Versión 0.1 del protocolo, de la demostración y de los datos abiertos (diciembre de 2026).

## ¿Qué es?

Hacienda Común es un bien común digital para auditar con método las finanzas públicas de municipios y departamentos de Colombia. El piloto se hará con los municipios del departamento del Magdalena.

## ¿Para quién?

- **Ciudadanía:** veedurías ciudadanas, periodistas regionales y estudiantes.
- **Control político:** concejos municipales, asambleas departamentales y Congreso de la República.
- **Ministerio Público local:** personerías municipales y distritales.
- **Entidades territoriales:** para su autoevaluación y control interno.

## Componentes previstos

1. **Protocolo abierto de auditoría.** La Guía de Auditoría Territorial (GAT 4.0), alineada con las normas ISSAI, expresada en un formato legible por máquina y con versiones: etapas, procedimientos, criterios, evidencias y papeles de trabajo.
2. **Conectores de datos públicos.** Procesos reproducibles para leer información oficial (CHIP, CUIPO/FUT y SECOP II) y construir perfiles fiscales municipales e indicadores de alerta.
3. **Asistente de IA soberano.** Funciona con distintos modelos, incluidos modelos abiertos que una universidad o una veeduría pueda instalar en sus propios servidores. Cita la evidencia de cada afirmación y no emite juicios de responsabilidad.
4. **Consultorios universitarios y formación ciudadana.** Programas de Contaduría Pública, Gestión del Control Fiscal, Control Fiscal y Gestión Financiera, y otros afines, en los que estudiantes, con supervisión docente, forman y acompañan a la ciudadanía en el uso del protocolo. La formación se ofrecerá en un aula virtual abierta (Moodle) alojada en haciendacomun.org, con cursos, guías y casos resueltos con datos públicos.

## Contenido del repositorio

| Carpeta | Contenido | Estado |
|---|---|---|
| [`protocolo/`](protocolo/) | Protocolo abierto de auditoría en YAML: AFGR (21 pasos), Auditoría de Cumplimiento (14) y Auditoría de Desempeño (15), con referencias a la GAT 4.0, roles, registros, solicitud de información, pronunciamientos, esquema JSON y script de validación. | Versión 0.1 |
| [`datos/icsf/`](datos/icsf/) | Datos abiertos y código del Índice Compuesto de Sostenibilidad Financiera (ICSF e ICSF-A) de siete gobernaciones, 2000-2015, con las Operaciones Efectivas de Caja del DNP, reproducibles con un script en Python. | Versión 0.1 |
| [`demo/`](demo/) | Demostración autónoma, construida desde el protocolo, con tres auditorías completas de un municipio ficticio y una vista para cada tipo de usuario. Se abre en cualquier navegador, sin conexión. | Versión 0.1 |
| [`docs/`](docs/) | Fuentes de datos públicos y declaración del uso de IA. | — |

## Alcance y límites

- Hacienda Común produce observaciones y preguntas sustentadas en información pública. No ejerce control fiscal ni emite pronunciamientos, que son competencia de la Contraloría General de la República y de las contralorías territoriales.
- Apoya el control social previsto en la Ley 850 de 2003 y en la Ley 1757 de 2015, y el control político que ejercen las corporaciones públicas de elección popular.
- **Neutralidad:** ofrece el mismo acceso a todas las personas y organizaciones políticas, se basa solo en evidencia pública, no clasifica a políticos y no se presta para campañas electorales.
- Trabaja solo con información pública y respeta la protección de datos personales (Ley 1581 de 2012).

## Licencias

- **Código:** GNU Affero General Public License v3.0 (AGPL-3.0). Véase [LICENSE](LICENSE).
- **Metodología, protocolo, documentos y materiales de formación:** Creative Commons Atribución-CompartirIgual 4.0 Internacional ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es)).

## Autor

Javier Polo Del Toro, contador público e investigador en control fiscal y finanzas públicas territoriales (Santa Marta, Colombia). [ORCID 0000-0001-8675-0002](https://orcid.org/0000-0001-8675-0002)

---

## Summary in English

**Hacienda Común** is an open digital commons for auditing the public finances of Colombian municipalities and departments with a rigorous method. It serves citizens (oversight committees or *veedurías*, regional journalists and students), elected bodies in their oversight role (municipal councils, departmental assemblies and Congress), local ombudsman offices (*personerías*) and local governments for self-assessment. It combines:

1. an open, machine-readable audit protocol based on Colombia's Territorial Audit Guide (GAT 4.0), aligned with ISSAI standards;
2. reproducible connectors to official public data (CHIP, CUIPO/FUT, SECOP II);
3. a sovereign, model-agnostic AI assistant that can run on open models hosted by a university or a civic group, and that cites the evidence behind every statement;
4. university audit clinics and citizen training: supervised students from accounting, fiscal control, public financial management and related programs train and support citizens, with open courses, guides and solved cases on an open Moodle learning platform at haciendacomun.org.

**In this repository:** version 0.1 of the machine-readable audit protocol (`protocolo/`: 21, 14 and 15 steps for the three audit types, with a JSON schema and a validator), open data and code for a departmental financial sustainability index built from official cash-operations data (`datos/icsf/`), an offline demo built from the protocol, with complete audits of a fictional municipality and a view for each type of user (`demo/`) and notes on data sources and AI use (`docs/`).

It produces evidence-based observations, not official audit rulings, and it is politically neutral: equal access for everyone, no rankings of politicians and no electoral use. The pilot will cover the municipalities of Magdalena, Colombia. Status: under construction; version 0.1 of the protocol, the demo and the open data (December 2026).

Code: AGPL-3.0. Methodology, documents and training materials: CC BY-SA 4.0.
