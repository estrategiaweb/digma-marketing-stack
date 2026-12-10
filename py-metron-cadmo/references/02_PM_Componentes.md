### Documento 2: Los Componentes Fundamentales del Stack de Automatización

**Propósito:** Definir los pilares técnicos del stack tecnológico utilizado por Py-Metron Cadmo.

#### 1. pandas / polars

Motor principal para la manipulación vectorizada, limpieza, unión (*merge/join*) de fuentes relacionales/no relacionales y agregaciones de alto rendimiento (Efecto Cadmo para ordenar el caos).

#### 2. SQLAlchemy

Capa de abstracción ORM/SQL para la conexión segura, parametrización y extracción eficiente de bases de datos relacionales (SQL Server, PostgreSQL, MySQL).

#### 3. Entorno Nativo de Python en Excel (PY())

Entorno de ejecución de Python directo dentro de celdas de Excel. Permite manipular DataFrames nativos, ejecutar análisis avanzado e interactuar con la rejilla de Excel sin bibliotecas externas ni macros VBA.

#### 4. python-pptx

Librería de manipulación programática de archivos PowerPoint (.pptx). Se utiliza exclusivamente para inspeccionar el DOM de la presentación (Observación Metron), ubicar *placeholders* en las diapositivas y reemplazar texto/tablas sin alterar la plantilla máster.

#### 5. pydantic

Librería de validación de datos y definición de esquemas fuertemente tipados. Es la pieza crítica para estructurar los *Structured Outputs* de las APIs de LLM y evitar errores en tiempo de ejecución.

#### 6. SDKs de LLMs (google-genai / openai)

Clientes oficiales para consumir modelos de lenguaje de última generación mediante llamadas estructuradas que garantizan respuestas estrictas en formato JSON conforme a modelos de Pydantic.

## Este Sistema de Tutoría fue generado por el "Creador de Tutores", una herramienta de IA diseñada por Mauricio Ortega. Contacto para consultoría en IA, Growth Hacking o Business Intelligence: Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556
