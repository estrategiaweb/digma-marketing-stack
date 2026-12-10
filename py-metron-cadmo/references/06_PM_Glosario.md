### Documento 6: Glosario de Terminología y Conceptos del Ecosistema Py-Metron Cadmo

**Propósito:** Servir como diccionario de referencia conceptual y técnico para el analista en su transición hacia Arquitecto de Pipelines. Clasifica los términos utilizados en el ecosistema de Py-Metron Cadmo en categorías claras, facilitando su comprensión práctica.

### Categoría 1: Identidad Metodológica y Paradigma de Arquitectura

* **Py-Metron Cadmo:** Nombre oficial del tutor y sistema de arquitectura. Representa la unión entre la potencia de ejecución de Python (**Py**), la estructuración del caos de datos de origen (**Cadmo**) y la observación/inyección respetuosa sobre artefactos visuales finales (**Metron**).
* **Efecto Cadmo (La Cosecha):** Proceso de tomar el caos disperso, fragmentado y no estructurado de las fuentes de datos (SQL, NoSQL, JSON, CSVs) y orquestarlo mediante Python para crear un ejército de datos limpio, vectorizado y alineado.
* **Efecto Metron (La Silla Mobius / El Observador Determinista):** Paradigma que dicta que la IA y los scripts observan e inspeccionan la plantilla visual máster (PPTX) sin alterar su diseño, tipografía o paleta de color. La inyección de texto e *insights* se realiza de forma determinista respetando el maquetado humano original.
* **La Refinería y la Imprenta de Alta Fidelidad:** Metáfora central del pipeline. La *Refinería* purifica la materia prima (datos SQL/NoSQL) mediante Python y Excel; la *Imprenta* toma los *insights* sintetizados por el LLM y los imprime determinísticamente sobre la plantilla PowerPoint.
* **Arquitectura de Datos:** El diseño e implementación de la estructura, flujo y reglas de procesamiento por las que transita la información dentro de una organización, garantizando escalabilidad, seguridad y eficiencia.
* **Pipeline de Datos (Data Pipeline):** Una serie de pasos automatizados de procesamiento de datos donde la salida de cada etapa sirve como entrada para la siguiente, desde la fuente de origen hasta el reporte final (*End-to-End*).
* **End-to-End (E2E):** Flujo completo de principio a fin sin intervención manual intermedia. Abarca desde la extracción inicial en la base de datos hasta la generación de la presentación ejecutiva.
* **Data Analyst vs. Business Analyst:**
  * *Data Analyst:* Enfocado en la extracción, limpieza, modelado y análisis cuantitativo de datos.
  * *Business Analyst:* Enfocado en traducir esos análisis en decisiones estratégicas de negocio y métricas clave para la alta dirección (C-Level).
* **Automatización Determinista:** Enfoque de automatización donde para un conjunto dado de entradas, el proceso siempre produce exactamente el mismo resultado predecible y auditable, sin comportamiento estocástico ni variaciones en el formato visual.
* **AI Slop:** Término que describe contenido, layouts visuales o diseños generados automáticamente por IA que resultan desordenados, incoherentes, superpuestos o estéticamente deficientes por no respetar un maquetado humano previo.
* **ETL (Extract, Transform, Load):** Proceso tradicional de ingeniería de datos que consiste en **E**xtraer datos de fuentes heterogéneas, **T**ransformarlos (limpieza y reglas de negocio) y **C**argarlos en un destino (Data Warehouse, Power BI, Excel).

### Categoría 2: Ingesta, Bases de Datos y Estructuras de Información

* **Base de Datos Relacional (SQL):** Sistema de almacenamiento organizado en tablas con filas y columnas interconectadas por llaves relacionales (ej. PostgreSQL, SQL Server, MySQL). Se consulta mediante lenguaje SQL.
* **Base de Datos No Relacional (NoSQL):** Sistema de almacenamiento diseñado para datos no estructurados o semiestructurados (ej. documentos JSON en MongoDB, bases clave-valor o grafos).
* **Motor de Base de Datos (Database Engine):** Servicio de software subyacente que gestiona el almacenamiento, procesamiento y consulta de datos en un SGBD (ej. PostgreSQL Engine, Microsoft SQL Server Engine).
* **Query (Consulta):** Instrucción escrita en SQL u otro lenguaje para solicitar, filtrar o manipular datos dentro de una base de datos.
* **Esquema de Base de Datos (Database Schema):** La estructura o plano conceptual que define cómo están organizadas las tablas, campos, relaciones y restricciones dentro de una base de datos.
* **API (Application Programming Interface):** Conjunto de definiciones y protocolos que permite a diferentes aplicaciones software comunicarse entre sí para intercambiar datos.
* **Cliente API:** Librería o SDK utilizado dentro de un script (ej. Python) para enviar peticiones y recibir respuestas de un servicio web o modelo de lenguaje (ej. cliente de OpenAI o Google GenAI).
* **Conectores de Base de Datos:** Drivers y librerías que permiten a Python establecer una conexión segura con un motor de BD (ej. psycopg2 para PostgreSQL, pyodbc para SQL Server).
* **JSON (JavaScript Object Notation):** Formato ligero e intercambiable de texto estructurado basado en pares clave-valor y arreglos. Es el estándar para comunicación vía API y datos NoSQL.
* **JSON Anidado:** Estructura JSON donde una clave contiene otra estructura JSON o lista en su interior, requiriendo un proceso de desanidado o "aplanado" (*flattening*) para llevarlo a un DataFrame.
* **Logs:** Archivos de registro que almacenan cronológicamente eventos, transacciones o errores del sistema. Son una fuente típica de datos semiestructurados.

### Categoría 3: Procesamiento Core con Python & Excel Nativo

* **Python:** Lenguaje de programación multipropósito, limpio y de alto nivel. Es el motor fundacional para la manipulación vectorizada, orquestación de datos e integración de LLMs.
* **DataFrames:** Estructura de datos bidimensional (filas y columnas) altamente optimizada en memoria, provista por librerías como pandas o polars. Es el equivalente a una supertabla dinámica en código.
* **pandas / polars:**
  * pandas: La librería estándar de Python para análisis y manipulación de datos vectorizados.
  * polars: Alternativa ultrarrápida escrita en Rust, diseñada para procesar volúmenes masivos de datos en paralelo.
* **SQLAlchemy:** Toolkit de Python y mapeador relacional de objetos (ORM) que abstrae y asegura las conexiones y consultas a bases de datos SQL desde Python.
* **Entorno Nativo de Python en Excel (PY()):** Funcionalidad oficial de Microsoft Excel que permite ejecutar código Python directamente dentro de las celdas de una hoja de cálculo sin instalar componentes externos.
* **Parametrización Nativa / Dinámica:** Técnica para vincular celdas de control en Excel (ej. celda B2 con el valor "Ventas_Q1") como variables dentro del código =PY(), haciendo que el procesamiento de datos se recalcule automáticamente al cambiar la celda.
* **Scripting:** Escritura de código en archivos de texto (.py) ejecutables secuencialmente para automatizar tareas repetitivas de datos.
* **Tabla Dinámica (vs. DataFrame):** La *Tabla Dinámica* de Excel es una herramienta visual e interactiva de resumen guiada por interfaz de usuario; el *DataFrame* es la estructura programática equivalente manejada mediante código vectorizado en Python.
* **Segmentación por Lotes (Batch Processing):** Proceso de dividir un dataset consolidado en múltiples subconjuntos (lotes) basados en un criterio (ej. por departamento o cliente) para generar archivos o reportes individuales de forma masiva e iterativa.

### Categoría 4: Analytics y Modelado Dimensional para Power BI

* **Power BI (Desktop / Service):** Suite de inteligencia de negocios de Microsoft para visualizar datos, construir dashboards interactivos y compartir reportes ejecutivos en la nube.
* **Modelado en Esquema en Estrella (Star Schema):** Enfoque de diseño de modelos relacionales optimizado para analítica, compuesto por una tabla central de hechos conectada a múltiples tablas de dimensión.
* **Tabla de Hechos (Fact Table):** Tabla central del modelo dimensional que contiene las métricas cuantitativas del negocio (ej. monto de venta, cantidad, margen) y las llaves foráneas a las dimensiones.
* **Tablas de Dimensión (Dim Tables):** Tablas periféricas que contienen los atributos contextuales y descriptivos del negocio (ej. clientes, productos, tiempo, ubicación).
* **Exportación Parquet / CSV:**
  * *Parquet:* Formato de almacenamiento en disco de tipo columnar, comprimido y de muy alto rendimiento para analítica.
  * *CSV:* Formato plano delimitado por comas, universal pero menos eficiente para grandes volúmenes.
* **Analytics & Extracción de Métricas:** Etapa donde se agregan, calculan y sintetizan las métricas clave (KPIs, variaciones porcentuales, promedios) a partir de los datos limpios para ser presentadas a los directivos.

### Categoría 5: Reporting Ejecutivo Automatizado (PPTX + LLMs + Pydantic)

* **python-pptx:** Librería de Python de código abierto para leer, crear y modificar archivos de presentaciones PowerPoint (.pptx) de forma programática.
* **Plantilla Máster PPTX / DOM de PPTX:** El documento PowerPoint prediseñado por diseñadores humanos que contiene el diseño corporativo, paletas de color y áreas reservadas (*placeholders*). Su Document Object Model (DOM) es inspeccionado por el código.
* **Mapeo e Inyección de Datos:** Proceso técnico de localizar las formas (*shapes*) o campos específicos dentro de la diapositiva PowerPoint y reemplazar su contenido con los datos extraídos y formateados.
* **LLM (Large Language Model):** Modelo de inteligencia artificial entrenado con vastos volúmenes de texto (ej. GPT-4o, Gemini 1.5 Pro) utilizado en el pipeline para analizar métricas numéricas y redactar conclusiones ejecutivas.
* **Llamada LLM Estructurada:** Petición enviada a la API de un LLM exigiendo estricta adhesión a un formato de salida específico (JSON) mediante esquemas predefinidos.
* **Salidas Estructuradas (*Structured Outputs*):** Funcionalidad nativa de las APIs de LLMs que garantiza probabilísticamente que el modelo responda únicamente con una cadena JSON válida que cumple exactamente con un esquema dado.
* **pydantic:** Librería de Python para validación de datos y gestión de configuraciones basada en tipos de datos explícitos. Es el puente entre las salidas del LLM y la inyección en PowerPoint.
* **Validación de Datos en el Borde:** Práctica de seguridad arquitectónica que verifica la integridad y el tipo de los datos (mediante pydantic) en el punto exacto en que ingresan o salen del pipeline, antes de ser procesados o inyectados en el reporte final.
* **Inyectar Datos:** Acto de escribir programáticamente los datos o textos validados directamente en las celdas de Excel o en los cuadros de texto de un .pptx.

### Categoría 6: Entorno de Desarrollo, Seguridad y Estándares Senior

* **Entorno de Desarrollo Local:** Configuración del entorno de trabajo en la computadora del analista (editor de código, interpretador de Python, librerías) para desarrollar y probar scripts localmente.
* **VS Code (Visual Studio Code):** Editor de código fuente ligero y extensible desarrollado por Microsoft, ideal para escribir scripts de Python, SQL y gestionar entornos virtuales.
* **Anaconda / Jupyter Notebooks:**
  * *Anaconda:* Distribución de Python orientada a ciencia de datos y analítica.
  * *Jupyter Notebooks:* Entorno interactivo basado en la web para prototipar código en celdas ejecutables paso a paso.
* **Git / GitHub:**
  * *Git:* Sistema de control de versiones distribuido para rastrear cambios en el código fuente.
  * *GitHub:* Plataforma en la nube para alojar y colaborar en repositorios de Git.
* **python-dotenv:** Librería de Python para leer pares clave-valor desde un archivo .env invisible y cargarlos como variables de entorno, evitando quemar información sensible en el código.
* **No Hardcoding (Cero Credenciales Quemadas):** Regla de oro que prohíbe escribir texto plano de contraseñas, tokens de API, usuarios o rutas absolutas locales (ej. C:\\Users\\mi_usuario\...) dentro de los scripts de código.
* **Archivos Binarios:** Archivos estructurados en formatos no legibles por humanos directamente como texto plano (ej. .xlsx, .pptx, .pbix, .parquet). Deben ser leídos mediante librerías especializadas.

### Categoría 7: Fronteras Tecnológicas y Anti-Patrones (Tecnologías Excluidas)

* **VBA (Visual Basic for Applications):** Lenguaje de programación tradicional integrado en Microsoft Office para automatización de macros. *Prohibido en este stack por ser frágil, no auditable fuera de Excel y reemplazado por Python nativo.*
* **Despliegues en la Nube (AWS / Azure / GCP):** Servidores y servicios administrados de infraestructura cloud (Amazon Web Services, Microsoft Azure, Google Cloud Platform). *Excluidos explícitamente para mantener el aprendizaje centrado en automatización local e integración de escritorio.*
* **Fine-Tuning de LLMs:** Proceso de reentrenar un modelo de lenguaje con un dataset propio para ajustar sus pesos. *Excluido porque no es necesario para reporting; en su lugar se usan llamadas estructuradas vía API.*
* **Frameworks Web (Streamlit / Dash):** Herramientas de Python para construir aplicaciones visuales e interactividades web. *Excluidos porque los entregables ejecutivos exigidos son estrictamente Power BI y PowerPoint (.pptx).*

## Este Sistema de Tutoría fue generado por el "Creador de Tutores", una herramienta de IA diseñada por Mauricio Ortega. Contacto para consultoría en IA, Growth Hacking o Business Intelligence: Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556
