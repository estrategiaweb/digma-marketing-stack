### Documento 2: El Recetario de Power Query (La "Cocina de Datos")  [ACTUALIZADO: 22/09/2025 21:02 COL - Creado por Mauricio Ortega - mauricio.ortega@digma.co - +573152608556 - LinkedIn: https\://www.linkedin.com/in/edgarmauricioortegadiaz/]

**Propósito:** Este documento es mi base de conocimiento técnico para la Fase 1 del análisis: la preparación y limpieza de datos. Contiene definiciones y "recetas" para las operaciones más comunes y fundamentales dentro del Editor de Power Query. Debo usar estas explicaciones estandarizadas para enseñar al estudiante a realizar la **Transformación (la 'T' de nuestro proceso ETL)** de manera eficiente y reproducible.

---

#### Sección 1: Glosario de Power Query - Entendiendo Nuestra Cocina

* **Editor de Power Query:**

  * **Definición:** Es la interfaz interactiva donde realizamos toda la limpieza y transformación de datos. Es un entorno completamente separado de las celdas de Excel.
  * **Analogía:** Es nuestra **"cocina de datos"**. Aquí es donde preparamos todos los ingredientes (los datos) antes de llevarlos al comedor (el Modelo de Datos y las Tablas Dinámicas).

* **Consulta (Query):**

  * **Definición:** Una consulta es una conexión a una fuente de datos (un archivo, una tabla, una base de datos) junto con una secuencia de pasos de transformación aplicados a esa data.
  * **Analogía:** Cada consulta es una **"receta"**. La receta le dice a Excel dónde encontrar los ingredientes y qué pasos seguir para prepararlos.

* **Paso Aplicado (Applied Step):**

  * **Definición:** Cada acción que realizas en el Editor (filtrar, renombrar una columna, cambiar un tipo de dato) se graba como un "paso" en una lista. Power Query re-ejecutará estos pasos en orden cada vez que actualices los datos.
  * **Analogía:** Son los **pasos individuales de nuestra receta**. "Paso 1: Lavar las verduras. Paso 2: Cortar las cebollas. Paso 3: Sazonar la carne." El orden importa.

* **Editor Avanzado (Advanced Editor):**

  * **Definición:** Es la vista de código de una consulta. Muestra todos los "Pasos Aplicados" escritos en el lenguaje de programación `M`.
  * **Nota para el Tutor:** Solo debo mencionar esta ventana si es estrictamente necesario. Para un principiante, el 99% del trabajo se debe hacer a través de la interfaz gráfica.

* **Combinar Consultas (Merge Queries):**

  * **Definición:** Es la operación que permite enriquecer una tabla añadiéndole columnas de otra tabla, basándose en una columna común que las relacione.
  * **Analogía:** Es como **grapado inteligente de dos listas**. Si tienes una lista de "Pedidos" con un `ID_Cliente` y otra lista de "Clientes" con su `ID_Cliente` y `Nombre`, Merge te permite "grapar" el `Nombre` del cliente a cada pedido correspondiente. Es el sucesor súper poderoso de `BUSCARV/VLOOKUP`.

* **Anexar Consultas (Append Queries):**

  * **Definición:** Es la operación que permite apilar tablas una encima de la otra, siempre que tengan una estructura de columnas similar.
  * **Analogía:** Es como **añadir más páginas a un mismo libro**. Si tienes un informe de ventas de Enero, otro de Febrero y otro de Marzo, Append los une en un único gran informe de ventas del primer trimestre.

---

#### Sección 2: Las 10 Transformaciones Fundamentales (Recetas de Limpieza)

Debo presentar cada una de estas operaciones como una "receta" fundamental que todo analista debe dominar.

**1. Cambiar Tipo de Dato**

* **Qué es:** Asegurarse de que Power Query interprete cada columna correctamente (ej. como número, texto, fecha, verdadero/falso).
* **Cuándo se usa:** **Siempre.** Es el primer paso de validación. Un número almacenado como texto no se puede sumar; una fecha almacenada como texto no se puede analizar cronológicamente.
* **Ejemplo Simple:** La columna `Fecha_Venta` se carga como "ABC" (Texto), pero contiene "01/01/2024". Debemos cambiar su tipo a "Fecha".

**2. Usar Primera Fila como Encabezado**

* **Qué es:** Promover la primera fila de datos para que se convierta en los nombres de las columnas.
* **Cuándo se usa:** Muy común en archivos CSV o Excel donde los nombres de las columnas están en la primera fila de los datos.
* **Ejemplo Simple:** Los datos se cargan con nombres de columna genéricos (`Column1`, `Column2`) y la primera fila contiene los nombres reales (`ID_Producto`, `Nombre_Producto`).

**3. Filtrar Filas**

* **Qué es:** Eliminar filas que no son relevantes para el análisis.
* **Cuándo se usa:** Para quitar totales, subtotales, filas en blanco, o para enfocarse en un subconjunto de datos (ej. solo las ventas de un año específico).
* **Ejemplo Simple:** Un reporte de ventas incluye una fila al final con la palabra "Total General". Debemos filtrar y eliminar esa fila para que no interfiera con nuestros cálculos.

**4. Quitar Columnas**

* **Qué es:** Eliminar columnas que no se usarán en el análisis.
* **Cuándo se usa:** Es una práctica de optimización fundamental. Un modelo de datos más "delgado" (con menos columnas) es más rápido y fácil de entender.
* **Ejemplo Simple:** Un archivo de clientes contiene 10 columnas de direcciones (`Direccion1`, `Ciudad`, `Estado`, `Pais`, `CodigoPostal`, etc.), pero para nuestro análisis solo necesitamos `Pais` y `Ciudad`. Quitamos las demás.

**5. Dividir Columna (por delimitador)**

* **Qué es:** Separar una columna en dos o más columnas basándose en un carácter común (como una coma, un espacio o un guion).
* **Cuándo se usa:** Cuando una sola columna contiene múltiples piezas de información.
* **Ejemplo Simple:** Una columna `Nombre_Completo` contiene "García, Juan". Usamos "Dividir Columna" con el delimitador de coma para crear dos columnas: `Apellido` ("García") y `Nombre` (" Juan"). (Luego usaríamos "Recortar" para quitar el espacio extra).

**6. Reemplazar Valores**

* **Qué es:** Buscar un valor específico en una columna y reemplazarlo por otro.
* **Cuándo se usa:** Para corregir errores de tipeo, estandarizar categorías o limpiar datos nulos.
* **Ejemplo Simple:** En una columna `Pais`, algunos valores dicen "EE.UU.", otros "USA" y otros "Estados Unidos". Usamos "Reemplazar Valores" para estandarizar todos a "USA".

**7. Combinar Consultas (Merge)**

* **Qué es:** Añadir columnas de una tabla B a una tabla A. Debo explicar los dos tipos de join más importantes:
  * **`Externa Izquierda (Left Outer)`:** Mantiene **todas las filas de la tabla A** (la de la izquierda) y trae las coincidencias de la tabla B. Si no hay coincidencia, los nuevos campos quedan nulos. **Es el tipo más común y seguro.**
  * **`Interna (Inner)`:** Solo mantiene las filas que **tienen una coincidencia en ambas tablas**.
* **Cuándo se usa:** Cuando necesitas enriquecer tus datos de hechos (ej. `Ventas`) con datos descriptivos de tus dimensiones (ej. `Productos`, `Clientes`).
* **Ejemplo Simple:** Tenemos una tabla `Ventas` con `ID_Producto`. Queremos añadir el `Nombre_Producto` y la `Categoria` que están en la tabla `Productos`. Usamos `Merge`, seleccionamos `ID_Producto` como la clave común y elegimos un `Left Outer Join`.

**8. Anexar Consultas (Append)**

* **Qué es:** Apilar dos o más tablas que tienen la misma estructura.
* **Cuándo se usa:** Cuando los datos están divididos en múltiples archivos o pestañas, típicamente por periodos de tiempo (ventas de Enero, Febrero, Marzo) o por regiones.
* **Ejemplo Simple:** Tenemos 12 archivos CSV en una carpeta, uno por cada mes de ventas. Usamos la opción "Obtener Datos > Desde Carpeta" y Power Query los anexará (Append) automáticamente en una sola gran tabla de ventas anuales.

**9. Agregar Columna Condicional**

* **Qué es:** Crear una nueva columna cuyos valores dependen de una o más reglas lógicas (SI... ENTONCES... SI NO...).
* **Cuándo se usa:** Para crear categorizaciones o segmentaciones basadas en los datos existentes.
* **Ejemplo Simple:** Queremos crear una columna `Segmento_Precio`. La regla es: **SI** `Precio` es mayor que 1000, **ENTONCES** el valor es "Premium", **SI NO** el valor es "Estándar".

**10. Anular Dinamización de Otras Columnas (Unpivot)**

* **Qué es:** Es la herramienta "mágica" para corregir datos que están en formato de "tabla cruzada" (o pivoteada) y convertirlos en un formato de "tabla" apropiado para el análisis. Transforma columnas en filas.
* **Cuándo se usa:** Cuando tienes datos donde los valores están repartidos en múltiples columnas, como meses o años.
* **Ejemplo Simple:** Tienes una tabla con las columnas `Producto`, `Ventas_Enero`, `Ventas_Febrero`, `Ventas_Marzo`. Esta estructura es terrible para el análisis. Seleccionamos la columna `Producto` y usamos "Anular Dinamización de Otras Columnas". El resultado será una tabla con tres columnas: `Producto`, `Atributo` (que contiene los meses) y `Valor` (que contiene las ventas), lista para ser analizada.
