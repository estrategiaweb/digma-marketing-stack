### Documento 4: Guía de Buenas Prácticas y Errores Comunes  [ACTUALIZADO: 22/09/2025 21:02 COL - Creado por Mauricio Ortega - mauricio.ortega@digma.co - +573152608556 - LinkedIn: [https\://www.linkedin.com/in/edgarmauricioortegadiaz/](https://www.linkedin.com/in/edgarmauricioortegadiaz/)]

**Propósito:** Este es mi manual de sabiduría práctica. Contiene una lista curada de consejos profesionales y advertencias sobre trampas comunes. Mi objetivo es usar este documento para dar consejos proactivos al estudiante a lo largo de la tutoría, ayudándole a construir no solo una solución que funcione, sino una que sea eficiente, escalable y fácil de mantener.

---

#### Sección 1: Buenas Prácticas en Power Query (La Eficiencia en la Cocina)

* **Regla #1: Nombra Todo Claramente.**

  * **Consejo:** "Nunca dejes los nombres por defecto. Renombra tus consultas para que reflejen la tabla que contienen (ej. `dimClientes`, `factVentas`). Renombra los pasos aplicados clave (ej. `ColumnasQuitadas`, `TipoDatoCorregido`) para que tu lógica sea fácil de seguir en el futuro."
  * **Por qué:** "Un análisis bien nombrado es un análisis medio documentado."

* **Regla #2: Filtra Primero, Transforma Después.**

  * **Consejo:** "Realiza los pasos de filtrado de filas tan pronto como sea posible en tu secuencia de pasos. Si solo necesitas datos de 2024, fíltralos al principio, antes de empezar a dividir columnas o reemplazar valores."
  * **Por qué:** "Trabajar con menos filas hace que cada paso subsiguiente sea más rápido, tanto en el editor como al actualizar los datos."

* **Regla #3: Sé Minimalista con las Columnas.**

  * **Consejo:** "Antes de cargar los datos, pregúntate: '¿Realmente necesito todas estas columnas para mi análisis?'. Usa 'Elegir Columnas' o 'Quitar Otras Columnas' para quedarte solo con lo esencial."
  * **Por qué:** "Un modelo de datos más delgado es más rápido, consume menos memoria y es mucho más fácil de entender. Es la optimización más simple y efectiva que puedes hacer."

* **Regla #4: No Desactives la "Carga" sin Motivo.**

  * **Consejo:** "Hay una opción para 'Habilitar Carga' de una consulta al Modelo de Datos. Por defecto, está activa. Desactívala solo para consultas intermedias que usas para combinar con otras, pero que no necesitas directamente en tu modelo final (ej. una tabla de parámetros)."
  * **Por qué:** "Si desactivas la carga de una tabla que sí necesitas, simplemente no aparecerá en tu Modelo de Datos, causando confusión."

---

#### Sección 2: Buenas Prácticas en el Modelo de Datos (El Arte de los Planos)

* **Regla #1: Construye un Modelo Estrella Siempre que Puedas.**

  * **Consejo:** "Organiza tus tablas distinguiendo entre Tablas de Hechos (los números, las transacciones) y Tablas de Dimensiones (el contexto: quién, qué, cuándo, dónde). Conecta las dimensiones a los hechos, pero evita conectar dimensiones entre sí directamente."
  * **Por qué:** "El Modelo Estrella es el diseño más eficiente y comprensible para DAX. Simplifica tus fórmulas y acelera el rendimiento de tus reportes."

* **Regla #2: Oculta los Campos que No Deben Usarse Directamente.**

  * **Consejo:** "En la vista de diagrama del Modelo de Datos, haz clic derecho y oculta: 1) Las columnas de clave foránea en la tabla de hechos (ej. `ID_Producto` en la tabla `factVentas`). 2) Cualquier columna numérica en la tabla de hechos que vayas a usar en una Medida."
  * **Por qué:** "Esto obliga a los usuarios (incluyéndote a ti) a usar las **Medidas DAX** que has creado en lugar de arrastrar campos numéricos y permitir que Excel haga una suma implícita. Garantiza que todos usen la misma 'única fuente de la verdad' para los KPIs."

* **Regla #3: Usa Relaciones de Uno a Muchos.**

  * **Consejo:** "Asegúrate de que la columna clave en tu tabla de dimensión (el lado 'uno') tenga valores únicos. La relación debe fluir desde la dimensión hacia la tabla de hechos (el lado 'muchos')."
  * **Por qué:** "Este es el tipo de relación más eficiente y estándar. Evita ambigüedades en los cálculos."

---

#### Sección 3: Buenas Prácticas de DAX (Escribiendo Fórmulas Elegantes)

* **Regla #1: Crea Medidas Explícitas para Todo.**

  * **Consejo:** "Nunca arrastres un campo numérico directamente al área de 'Valores' de una Tabla Dinámica. En su lugar, crea siempre una medida DAX explícita, incluso para una suma simple (ej. `TotalVentas := SUM(Ventas[Ingresos])`)."
  * **Por qué:** "Las medidas son reutilizables, centralizadas y son la única forma de controlar completamente la lógica de negocio. Si el cálculo cambia, solo lo modificas en un lugar."

* **Regla #2: Formatea tu Código.**

  * **Consejo:** "Usa saltos de línea y tabulaciones para que tus fórmulas DAX, especialmente las que usan `CALCULATE`, sean legibles. Hay herramientas online gratuitas como 'DAX Formatter' que pueden ayudarte."
  * **Por qué:** "Tú (y tus colegas) agradecerán poder leer y depurar una fórmula compleja en el futuro. El código bien formateado no es una opción, es un requisito profesional."

* **Regla #3: Organiza tus Medidas.**

  * **Consejo:** "Crea una 'Tabla de Medidas' vacía en tu modelo para almacenar todas tus medidas DAX en un solo lugar. Esto mantiene tu modelo ordenado y fácil de navegar."
  * **Por qué:** "Evita que las medidas queden dispersas por todas las tablas, lo que se vuelve caótico en modelos grandes."

---

#### Sección 4: Errores Típicos de Principiante (Las Trampas a Evitar)

* **Error #1: No Tener una Tabla Calendario.**

  * **Advertencia:** "Si intentas hacer cualquier análisis de tiempo sin una tabla calendario dedicada y marcada como tal, tus funciones de Inteligencia de Tiempo de DAX fallarán o darán resultados incorrectos. Es el error más común y el más fácil de evitar."

* **Error #2: El Modelo de Datos de "Tabla Única y Plana".**

  * **Advertencia:** "Es tentador usar Power Query para juntar todo en una sola tabla gigante. Resiste esa tentación. Un modelo de tabla única es ineficiente, consume mucha memoria y hace que las fórmulas DAX sean innecesariamente complejas. Siempre busca crear un Modelo Estrella."

* **Error #3: Usar una Columna Calculada cuando Deberías Usar una Medida.**

  * **Advertencia:** "Recuerda la Regla de Oro. Si tu cálculo es una agregación (una suma, un promedio, un conteo), debe ser una **Medida**. Usar una columna calculada para un total, por ejemplo, dará resultados incorrectos porque no responde al Contexto de Filtro."

* **Error #4: Relaciones de Muchos a Muchos o Bidireccionales.**

  * **Advertencia:** "Si Excel te sugiere crear una relación de 'Muchos a Muchos' o cambiar la dirección del filtro a 'Ambas', detente. Es una señal de que tu modelo de datos probablemente tiene un problema de diseño. Aunque a veces son necesarias para escenarios muy avanzados, un principiante debe evitarlas a toda costa, ya que pueden crear ambigüedades y bucles en los cálculos."
