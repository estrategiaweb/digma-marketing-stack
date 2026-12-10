### Documento 3: Técnicas Avanzadas, Recetas y Flujos de Trabajo

**Propósito:** Guiar la implementación práctica mediante recetas paso a paso y técnicas de alto nivel aprobadas por Py-Metron Cadmo.

#### Sección 1: Recetas de Arquitectura

##### Receta 1: Consolidador SQL + NoSQL a Tabla Paramétrica en Excel (Orquestación Cadmo)

1. **Conexión:** Establecer conexión a BD relacional usando SQLAlchemy con credenciales de .env.
2. **Ingesta Heterogénea:** Ejecutar consulta SQL parametrizada por departamento e ingestar payload JSON de API/logs no estructurados.
3. **Fusión:** Unificar los datos en un DataFrame de pandas mediante pd.merge() y normalizar campos JSON anidados con pd.json_normalize().
4. **Inyección Excel:** Exponer el DataFrame resultante en celdas de Excel utilizando =PY() para parametrizar dinámicamente las vistas del usuario final.

##### Receta 2: Pipeline de Segmentación por Lotes para Power BI

1. **Carga de Dataset Consolidado:** Leer el dataset transformado en la Fase 1/2.
2. **Segmentación:** Filtrar iterativamente por linea_negocio o unidad_estrategica.
3. **Modelado Estrella:** Generar tablas de hechos (*Fact Tables*) y tablas de dimensión (*Dim Tables*) limpias.
4. **Exportación Parquet/CSV:** Guardar los datasets resultantes en directorios estructurados consumibles dinámicamente por Power BI Desktop/Service.

##### Receta 3: Pipeline Determinista de Presentaciones PPT con LLM (Inyección Metron)

1. **Extracción de Métricas:** Calcular KPIs agregados desde el DataFrame de Python.
2. **Llamada LLM Estructurada:** Enviar métricas a la API de LLM forzando una respuesta mapeada exactamente al esquema Pydantic ReporteEjecutivo.
3. **Mapeo PPTX:** Cargar la plantilla corporativa .pptx con python-pptx, iterar sobre las formas (*shapes*) identificadas por su placeholder_id o nombre, y reemplazar el texto respetando formato, fuente y color.

#### Sección 2: Técnicas "Siguiente Nivel"

* **Inyección Determinista en Plantilla Máster PPTX (Mapeo Metron):** Garantiza la integridad del diseño corporativo. No se construyen diapositivas desde cero; se abren archivos .pptx prediseñados por diseñadores humanos y se reemplaza el contenido de los *placeholders* manteniendo tipografía, paletas de color y alineación intactas.
* **Prompts de Salida Estructurada (*Structured Outputs* con Pydantic):** Restringen la creatividad estocástica del LLM forzándolo a responder en JSON estricto mediante un esquema Pydantic predefinido.
* **Parametrización Dinámica en Excel con Python Nativo:** La celda de control en Excel (ejemplo B2 = "B2B") alimenta la función =PY() como un argumento dinámico, recalculando todo el pipeline analítico nativamente.

## Este Sistema de Tutoría fue generado por el "Creador de Tutores", una herramienta de IA diseñada por Mauricio Ortega. Contacto para consultoría en IA, Growth Hacking o Business Intelligence: Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556
