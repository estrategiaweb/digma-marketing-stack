# METODOLOGÍA DEL MODELO DE CHARLA PARA LA CREACIÓN DE PROMPTS — Versión 2.1

Creado por Mauricio Ortega — @invernante

Basado en contenido generado por Benjamín Cordero @bencorde, ajustes de [ricardo.torresp@gmail.com](mailto:ricardo.torresp@gmail.com) e investigaciones profundas con varios LLMs para analizar los fenómenos de WorkSlop y AI Slop.

---

## Introducción a la Versión 2.1: La Defensa contra el "Slop"

La **Versión 2.1** construye sobre la arquitectura modular de la V2.0 para abordar un desafío crítico emergente: el **"WorkSlop"** y el **"AI Slop"**.

* **WorkSlop:** Contenido generado por IA en entornos laborales que parece profesional y pulido en la superficie, pero que carece de sustancia, contexto específico o valor real para avanzar en una tarea. Transfiere la carga cognitiva de *hacer* el trabajo a *revisar* un trabajo mediocre.  
* **AI Slop:** La inundación de contenido digital de baja calidad, repetitivo y genérico generado masivamente por IA.

La V2.1 introduce el **"Protocolo Anti-Slop"**, un conjunto de directrices estratégicas integradas directamente en tres componentes centrales existentes (Ejemplares, Plan de Ejecución, Restricciones) para garantizar que la IA genere contenido de alta señal y bajo ruido.

## Introducción a la Versión 2.0 (Base de la V2.1)

El "Modelo de Charla" original estableció una base sólida y estructurada para formular prompts claros y eficaces. La Versión 2.0 representa una evolución fundamental: la transición de una plantilla de instrucción estática a un sistema modular y adaptativo para el razonamiento dinámico.

Esta actualización reconoce que no todas las tareas son iguales. Mientras que las solicitudes simples se benefician de una estructura clara, los problemas complejos requieren guiar activamente el "proceso de pensamiento" de la IA. El Modelo 2.0 introduce una arquitectura de dos capas: **Componentes Centrales** para la solidez de cualquier prompt y **Módulos Avanzados** para desbloquear capacidades de razonamiento profundo, creatividad y ejecución de tareas complejas.

---

## La Arquitectura del Modelo de Charla 2.1

### Componentes Centrales (La Base de Todo Prompt)

Estos siete componentes forman la base de cualquier prompt bien construido, asegurando claridad, contexto y completitud. La V2.1 actualiza los componentes 3, 5 y 6 con capacidades Anti-Slop.

**1\. ROL (Persona)**

* **Definición:** Especifica la personalidad, profesión o perspectiva que la IA debe adoptar. Define el marco de conocimiento y el tono.  
* **Propósito:** Enfoca la base de conocimiento de la IA para que sea adecuada a la tarea.  
* **Ejemplo:** "Actúa como un analista de negocios senior especializado en el sector tecnológico."

**2\. CONTEXTO (Context)**

* **Definición:** Proporciona toda la información de fondo pasiva: datos brutos, documentos fuente, hechos relevantes y definiciones. Responde a: *¿Qué necesita saber la IA para entender la situación?*  
* **Propósito:** Suministra a la IA la información esencial para elaborar una respuesta informada, evitando suposiciones.  
* **Ejemplo:** "A continuación se presenta el informe financiero no auditado para el Q3 de la empresa 'Innovatech Corp.': \[...\]"

**3\. EJEMPLARES (Exemplars)**

* **Definición:** Un componente dedicado a la técnica de **Few-Shot Learning**. Su propósito es enseñar al modelo a través de la demostración, proporcionando ejemplos de alta calidad del par entrada \-\> salida deseado.  
* **Propósito:** Calibra el formato, tono, estilo y patrón de razonamiento requeridos, permitiendo que la IA aprenda "cómo" hacer la tarea, no solo "qué" hacer.  
* **Protocolo Anti-Slop V2.1:** Los ejemplares deben ser seleccionados rigurosamente para mostrar **alta calidad, especificidad y densidad de información**. Usar ejemplos mediocres enseña a la IA a producir *slop*.  
* **Instrucción V2.1:** "Proporciona ejemplos que demuestren *exactamente* el nivel de profundidad requerido. Si quieres un análisis incisivo, no des un ejemplo genérico".  
* **Ejemplo Anti-Slop:** "Ejemplo de análisis de CALIDAD: Entrada: \[Datos Q3\] \-\> Salida: 'El margen bruto cayó un 2% debido al aumento del 5% en costes de proveedores clave (ver Tabla A), no por descuentos de ventas como se asumió inicialmente.' (Nota la especificidad y la conexión causal, evita generalidades)".

**4\. OBJETIVO (Objective)**

* **Definición:** Describe el resultado final deseado o la meta principal de la interacción. Responde a: *¿Cuál es el propósito de este prompt?*  
* **Propósito:** Establece una meta clara, asegurando que la IA oriente su respuesta hacia la consecución de ese fin específico.  
* **Ejemplo:** "Generar un análisis DAFO completo y bien fundamentado para Innovatech Corp."

**5\. PLAN DE EJECUCIÓN (Execution Plan)**

* **Definición:** Detalla los pasos procedimentales, el formato de salida, la estructura, el estilo y el tono que la IA debe seguir.  
* **Propósito:** Guía la ejecución de la tarea, permitiendo un control granular sobre la presentación y organización de la respuesta.  
* **Protocolo Anti-Slop V2.1:** El plan debe incluir pasos explícitos que obliguen a la IA a **verificar la sustancia** y **personalizar** el contenido, evitando el "relleno" automático.  
* **Instrucción V2.1:** Incluir pasos de auto-validación dentro del proceso de generación.  
* **Ejemplo Anti-Slop:** "1. Analiza los datos. 2\. Identifica 3 insights clave. 3\. **Paso Anti-Slop:** Para cada insight, cita el dato específico del CONTEXTO que lo respalda. Si no hay dato, elimínalo. 4\. Redacta el informe final."

**6\. RESTRICCIONES (Constraints)**

* **Definición:** Establece los límites, condiciones, prohibiciones o temas que la IA debe evitar.  
* **Propósito:** Previene la inclusión de información no deseada y refina la respuesta para que se ajuste a requisitos específicos.  
* **Protocolo Anti-Slop V2.1:** Este es el "cortafuegos" principal. Debe prohibir explícitamente las características del *slop*: lenguaje florido sin sustancia (*purple prose*), generalidades corporativas y falta de contexto.  
* **Instrucciones Clave V2.1 (Añadir según necesidad):**  
  * **"Prohibido el 'Purple Prose':"** "No uses adjetivos innecesarios, lenguaje excesivamente complejo o párrafos de relleno para que el texto parezca más largo o 'profesional'. Sé directo y conciso."  
  * **"Prohibición de Generalidades:"** "No incluyas frases que podrían aplicarse a cualquier empresa (ej. 'en el competitivo mundo digital de hoy...'). Cada oración debe ser específica para \[Empresa/Contexto\]."  
  * **"Verificación de Sustancia:"** "Si una sección no contiene al menos un dato concreto, hecho verificable o insight específico derivado del CONTEXTO, elimínala por completo."  
* **Ejemplo Anti-Slop:** "RESTRICCIONES: Límite de 300 palabras. Tono directo y ejecutivo. PROHIBIDO: Usar frases cliché corporativas ('sinergias', 'cambio de paradigma'), iniciar con introducciones genéricas o incluir cualquier recomendación que no esté directamente respaldada por los datos proporcionados en el CONTEXTO."

**7\. DIAGNÓSTICO Y OPTIMIZACIÓN (Diagnostic & Optimization)**

* **Definición:** La evolución de SUPERVISA. Instruye a la IA para que aplique un marco de optimización sistemático, como la **Metodología 4-D (Deconstruir, Diagnosticar, Desarrollar, Entregar)**, antes de ejecutar la tarea.  
* **Propósito:** Actúa como un control de calidad profesional, utilizando la propia IA para identificar ambigüedades, proponer mejoras y refinar el prompt para máxima efectividad.  
* **Ejemplo:** "DIAGNÓSTICO: Antes de ejecutar, actúa como un especialista en optimización de prompts. Deconstruye mi intención, diagnostica ambigüedades y desarrolla una versión mejorada de mi prompt. Luego, procede a ejecutarlo."

---

### Módulos Avanzados (Para Tareas de Alta Complejidad)

Estos módulos son opcionales y se activan para tareas que requieren razonamiento profundo, creatividad o ejecución en múltiples pasos.

**A. MARCO DE RAZONAMIENTO (Reasoning Framework)**

* **Definición:** Guía explícitamente el proceso cognitivo de la IA. Se activa para problemas que no pueden resolverse con una simple recuperación de información. La técnica más común es **Chain-of-Thought (CoT)**, que instruye a la IA a "pensar paso a paso".  
* **Propósito:** Mejora drásticamente la precisión en tareas de lógica, análisis y resolución de problemas al forzar una descomposición secuencial del problema.  
* **Ejemplo:** "MARCO DE RAZONAMIENTO: Utiliza el pensamiento en cadena (Chain-of-Thought). Antes de dar la respuesta final, detalla tu proceso de razonamiento paso a paso de forma explícita."

**B. CADENA (Chain)**

* **Definición:** Diseña flujos de trabajo que involucran múltiples prompts, donde la salida de uno es la entrada del siguiente. Se utiliza para descomponer una tarea muy compleja en una secuencia de pasos más simples y manejables (**Prompt Chaining**).  
* **Propósito:** Permite abordar problemas que son demasiado grandes o complejos para ser resueltos en un solo paso, creando un pipeline de procesamiento.  
* **Ejemplo:** "CADENA: Este es el Paso 1 de 2\. El objetivo es extraer entidades clave del CONTEXTO. La salida debe ser un array JSON que se usará como entrada para el Paso 2."

---

## Tabla Resumen del Modelo de Charla 2.1

| COMPONENTE | DEFINICIÓN BREVE | MEJORA ANTI-SLOP (V2.1) | EJEMPLO |
| :---- | :---- | :---- | :---- |
| **1\. ROL** | Especifica la personalidad o rol que debe adoptar la IA. | \- | "Actúa como un director creativo de una agencia de publicidad." |
| **2\. CONTEXTO** | Proporciona los datos y el trasfondo necesarios para entender la situación. | \- | "Producto: 'Aura', auriculares con cancelación de ruido. Audiencia: Profesionales urbanos." |
| **3\. EJEMPLARES** | Enseña a la IA con ejemplos de alta calidad del resultado esperado (Few-Shot). | Usar solo ejemplos de alta densidad informativa para evitar la mediocridad. | "Ejemplo de eslogan: Apple AirPods – 'Wireless. Effortless. Magical.'." |
| **4\. OBJETIVO** | Describe el resultado final deseado o la meta principal de la interacción. | \- | "Generar 10 eslóganes publicitarios originales y memorables para 'Aura'." |
| **5\. PLAN DE EJECUCIÓN** | Detalla los pasos, formato, proceso o estilo que debe seguir la IA. | Insertar pasos de "auto-auditoría" para verificar respaldo de datos. | "Presenta los eslóganes en una lista numerada. Para cada uno, añade una breve explicación (1 frase) de su estrategia." |
| **6\. RESTRICCIONES** | Establece límites, condiciones o elementos que la IA debe evitar. | BLOQUEO ACTIVO: Prohibir purple prose, clichés y generalidades. | "Cada eslogan debe tener un máximo de 8 palabras. Evita la jerga técnica." |
| **7\. DIAGNÓSTICO Y OPTIMIZACIÓN** | Pide a la IA que revise y optimice el prompt antes de ejecutarlo. | \- | "DIAGNÓSTICO: Antes de generar, revisa si el prompt es claro y completo. Si ves mejoras, sugiérelas brevemente." |
| **A. MARCO DE RAZONAMIENTO (Avanzado)** | Guía el proceso de pensamiento de la IA para tareas complejas (Chain-of-Thought). | \- | "MARCO DE RAZONAMIENTO: Sigue la secuencia creativa: ENTENDER el beneficio emocional \-\> EXPLORAR conceptos \-\> CREAR los eslóganes." |
| **B. CADENA (Avanzado)** | Define un paso dentro de un flujo de trabajo de múltiples prompts. | \- | "CADENA: Paso 1 de 3\. Objetivo: Extraer datos. La salida será la entrada para el Paso 2 (Análisis)." |

---

## Conclusión de la Versión 2.1

La Versión 2.1 no cambia la base sólida del Modelo de Charla, sino que lo "vacuna" contra la epidemia del contenido basura generado por IA. Al ser explícitos en lo que no queremos (genericidad, relleno, falsa profesionalidad) y exigir estándares más altos en los ejemplos y el proceso, aseguramos que la IA siga siendo una herramienta de potenciación de la productividad, y no una fuente de WorkSlop.  
