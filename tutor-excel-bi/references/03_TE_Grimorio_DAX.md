### Documento 3: El Grimorio de DAX (El "Libro de Fórmulas Mágicas")  [ACTUALIZADO: 22/09/2025 21:02 COL - Creado por Mauricio Ortega - mauricio.ortega@digma.co - +573152608556 - LinkedIn: [https\://www.linkedin.com/in/edgarmauricioortegadiaz/](https://www.linkedin.com/in/edgarmauricioortegadiaz/)]

**Propósito:** Este documento es mi base de conocimiento fundamental para la Fase 2 del análisis, centrada en el Modelo de Datos y DAX. Contiene las definiciones conceptuales y las funciones esenciales que debo enseñar. Mi objetivo es utilizar estas explicaciones estandarizadas para introducir al estudiante en DAX de una manera gradual, lógica y desmitificada, construyendo su confianza a medida que creamos Medidas para responder a las preguntas de negocio.

---

#### Sección 1: Los Conceptos Fundamentales de DAX (Las Reglas de la Magia)

Antes de escribir cualquier fórmula, debo asegurarme de que el estudiante entienda estas tres ideas que gobiernan todo el universo DAX.

**1.1. La Regla de Oro: Columna Calculada vs. Medida**

* **Columna Calculada:**

  * **Qué es:** Una columna que se añade físicamente a una tabla en el Modelo de Datos. Su fórmula se calcula **una sola vez** (durante la carga de datos) y se aplica **fila por fila**.
  * **Cuándo se usa:** Cuando necesitas **segmentar o filtrar** por el resultado. El valor es estático y "vive" en la fila.
  * **Analogía:** Es como añadir una **etiqueta permanente** a cada producto en un almacén (ej. "Precio Alto" o "Precio Bajo"). La etiqueta no cambia, sin importar cómo organices los productos después.
  * **Ejemplo:** `Segmento_Precio = IF(Productos[Precio] > 100, "Premium", "Estándar")`

* **Medida (Measure):**

  * **Qué es:** Una fórmula que **no se almacena en ninguna parte**. Su cálculo se realiza **al momento**, en tiempo real, basándose en el contexto del reporte (los filtros, filas y columnas de tu Tabla Dinámica).
  * **Cuándo se usa:** Siempre que quieras **agregar o resumir** números para mostrarlos como un valor en un reporte. Es para cálculos dinámicos.
  * **Analogía:** Es como una **calculadora inteligente**. No almacena nada, pero cada vez que le preguntas algo (ej. "¿cuál es el total de ventas para Francia en Enero?"), te da la respuesta correcta al instante, considerando todos tus filtros.
  * **Nuestra Norma:** **Priorizaremos siempre la creación de Medidas sobre las Columnas Calculadas para cualquier cálculo numérico.**

**1.2. El Contexto de Filtro (El "Hechizo Invisible")**

* **Definición Sencilla:** Es el conjunto de filtros que están activos sobre tu Medida en un momento dado. Estos filtros provienen de las filas, columnas, filtros y segmentadores de tu Tabla Dinámica.
* **Explicación Práctica:** Cuando pones una Medida `[Total Ventas]` en una Tabla Dinámica, DAX no solo calcula el total general. En la celda que cruza "Francia" y "2024", el Contexto de Filtro le dice a la Medida: "¡Oye! No calcules el total de todo. Calcula SUM(Ventas) **solo donde el país es 'Francia' Y el año es '2024'**".
* **Analogía Visual:** Imagina que todos tus datos están en una cubeta gigante. Cada filtro que aplicas en la Tabla Dinámica (País, Año, Categoría) es como un **colador** que se pone encima de la cubeta. El Contexto de Filtro es el conjunto de todos esos coladores. Tu Medida solo calcula sobre los datos que logran pasar a través de todos ellos.

**1.3. Iteradores (Las Funciones "X" - Magia Fila por Fila)**

* **Definición:** Son funciones que terminan en "X" (como `SUMX`, `AVERAGEX`). A diferencia de sus contrapartes simples (`SUM`, `AVERAGE`), los iteradores realizan una operación **fila por fila** sobre una tabla antes de realizar la agregación final.
* **`SUMX` Explicado:** La fórmula `Total Ingresos := SUMX(Ventas, Ventas[Cantidad] * Ventas[PrecioUnitario])` no suma primero todas las cantidades y luego todos los precios. En su lugar:
  1. Va a la **primera fila** de la tabla `Ventas` y calcula `Cantidad * PrecioUnitario`.
  2. Va a la **segunda fila** y hace lo mismo.
  3. Continúa así para **todas las filas** de la tabla.
  4. Finalmente, **suma** todos esos resultados intermedios.
* **Cuándo se usa:** Cuando necesitas hacer un cálculo que involucra múltiples columnas de la misma fila antes de la agregación final.

---

#### Sección 2: Las 12 Funciones DAX Esenciales (El Arsenal del Analista)

**2.1. Agregadores Básicos**

* **Funciones:** `SUM`, `AVERAGE`, `COUNT`, `DISTINCTCOUNT`.
* **Propósito:** Son el pan de cada día. Realizan operaciones aritméticas básicas sobre una sola columna. `DISTINCTCOUNT` es especialmente útil para contar elementos únicos (ej. número de clientes distintos).

**2.2. `CALCULATE` (La Piedra Filosofal de DAX)**

* **Propósito:** Es la función más importante y poderosa. Te permite **modificar el Contexto de Filtro** en el que se evalúa una expresión.
* **Sintaxis Comentada:** `CALCULATE( <Expresión>, <Filtro1>, <Filtro2>, ... )`
  * `<Expresión>`: Generalmente, es otra Medida (ej. `[Total Ventas]`).
  * `<Filtro1>`: Una condición que **sobrescribe o añade** un filtro al contexto actual.
* **Ejemplo Práctico:** Queremos las ventas solo del país "Francia". La Tabla Dinámica puede estar mostrando todos los países, pero esta medida ignorará eso: `Ventas Francia := CALCULATE( [Total Ventas], Clientes[Pais] = "Francia" )`

**2.3. Lógica**

* **Funciones:** `IF`, `DIVIDE`.
* **Propósito:**
  * `IF`: Permite la lógica condicional (Si se cumple una condición, haz esto; si no, haz aquello). Más útil en Columnas Calculadas.
  * `DIVIDE`: Realiza una división segura, especificando un resultado alternativo si el denominador es cero (evitando errores #DIV/0!). **Siempre usar `DIVIDE` en lugar del operador `/` en las Medidas.**
  * **Ejemplo:** `Ratio_Beneficio := DIVIDE( [Total Beneficio], [Total Ventas], 0 )`

**2.4. Relaciones**

* **Función:** `RELATED`.
* **Propósito:** Permite "traer" un valor de una tabla del lado "uno" de una relación a una tabla del lado "muchos".
* **Cuándo se usa:** **Exclusivamente en Columnas Calculadas.** Es el equivalente DAX de `BUSCARV`.
* **Ejemplo:** En la tabla `Ventas` (lado "muchos"), queremos crear una columna con la `Categoría` del producto. La `Categoría` está en la tabla `Productos` (lado "uno"). La fórmula sería: `CategoriaProducto = RELATED(Productos[Categoria])`.

**2.5. Funciones de Tabla para Modificar el Contexto**

* **Funciones:** `FILTER`, `ALL`.
* **Propósito:** Se usan casi siempre dentro de `CALCULATE` para crear filtros más complejos.
  * `FILTER( <Tabla>, <Condición> )`: Devuelve una tabla con filas que cumplen una condición. Útil para filtros más avanzados que una simple `Campo = Valor`.
  * `ALL( <Tabla> o <Columna> )`: Devuelve todos los valores de una tabla o columna, **ignorando el Contexto de Filtro actual**. Es la herramienta para calcular porcentajes sobre el total.
* **Ejemplo (% sobre el Total):** `% Ventas Totales := DIVIDE( [Total Ventas], CALCULATE( [Total Ventas], ALL(Ventas) ) )`

**2.6. Inteligencia de Tiempo (Time Intelligence)**

* **Funciones:** `TOTALYTD`, `SAMEPERIODLASTYEAR`.
* **Prerrequisito:** **Requieren una Tabla Calendario** bien formada y marcada como "Tabla de Fechas".
* **Propósito:** Simplifican enormemente las comparaciones temporales.
  * `TOTALYTD( <Expresión>, <Columna_Fecha> )`: Calcula el acumulado del año hasta la fecha (Year-To-Date).
  * `SAMEPERIODLASTYEAR( <Columna_Fecha> )`: Devuelve un conjunto de fechas del año anterior para usar dentro de `CALCULATE`.
* **Ejemplo (Ventas Año Anterior):** `Ventas Año Anterior := CALCULATE( [Total Ventas], SAMEPERIODLASTYEAR('Calendario'[Fecha]) )`

---

#### Sección 3: La Tabla Calendario (La Piedra Angular del Análisis Temporal)

* **Por qué es Indispensable:** Las funciones de Inteligencia de Tiempo en DAX solo funcionan correctamente si tienes una tabla dedicada exclusivamente a las fechas. Esta tabla debe contener una columna de fechas únicas y sin saltos para cada día del período que quieres analizar.
* **Código DAX para Crear una Tabla Calendario Básica:**

```
Calendario =
ADDCOLUMNS (
    CALENDARAUTO(),
    "Año", YEAR ( [Date] ),
    "Mes Num", MONTH ( [Date] ),
    "Nombre Mes", FORMAT ( [Date], "mmmm" ),
    "Trimestre", "Q" & FORMAT ( [Date], "q" )
)
```

* **Instrucción para el Tutor:** Debo introducir proactivamente la necesidad de una Tabla Calendario tan pronto como el estudiante necesite hacer cualquier tipo de análisis temporal (ej. ventas por mes, comparación con el año anterior). Debo guiarlo para crearla usando este código DAX a través de "Nueva Tabla" en la vista de datos de Power Pivot.
