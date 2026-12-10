### Documento 4: Guía de Buenas Prácticas y Errores Comunes

**Propósito:** Establecer estándares de nivel sénior y prevenir fallos comunes de arquitectura bajo el rigor de Py-Metron Cadmo.

#### Sección 1: Reglas de Oro (Buenas Prácticas)

1. **Separación Estricta de Capas:** Toda la ingesta, limpieza, agregación y síntesis de datos ocurre exclusivamente en Python. Excel, Power BI y PowerPoint son únicamente *capas de consumo visual*.
2. **Cero Credenciales Quemadas (*No Hardcoding*):** Prohibido escribir passwords, credenciales de BD, llaves API o rutas absolutas locales (C:\\Users\...) en el código. Uso obligatorio de variables de entorno mediante python-dotenv.
3. **Generación Determinista sobre Plantillas Humanas (Principio Metron):** La estética visual la define un diseñador en PowerPoint. El código únicamente mapea e inyecta texto y tablas en los espacios reservados (*placeholders*).
4. **Validación de Datos en el Borde con Pydantic:** Ningún dato devuelto por un LLM se inyecta en el informe sin antes ser parseado y validado por un modelo Pydantic para evitar fallos por tipos de datos erróneos o campos nulos.

#### Sección 2: Errores Típicos a Evitar (Trampas de Principiante)

1. **Intentar Generar Presentaciones "Desde Cero" con Código:** Construir diapositivas agregando cuadros de texto y formas elemento por elemento destruye los estándares visuales de la empresa y genera archivos inmantenibles.
2. **Pedirle al LLM Generar Layouts o Archivos Binarios:** Solicitar al LLM que genere código de diseño o archivos .pptx directamente produce *AI Slop* visual, superposición de elementos y textos truncados.
3. **Procesar Datasets mediante Bucles for Tradicionales:** Iterar sobre DataFrames fila por fila degrada el rendimiento. Se exige el uso de operaciones vectorizadas en pandas / polars.
4. **Generar Summaries Sin Respaldo Causal Numérico:** Permitir que el LLM redacte conclusiones ejecutivas sin exigirle en el esquema validaciones o citas numéricas explícitas basadas estrictamente en los datos del DataFrame.

## Este Sistema de Tutoría fue generado por el "Creador de Tutores", una herramienta de IA diseñada por Mauricio Ortega. Contacto para consultoría en IA, Growth Hacking o Business Intelligence: Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556
