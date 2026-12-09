# MODO 6 — RESUMEN MULTIMEDIA EN NOTEBOOKLM (C.A.S.T. y C.A.S.T.-V)

> **Cuándo leer este archivo:** cuando el usuario quiera dirigir resúmenes de audio o de video (u otras salidas del Studio) en NotebookLM, o escribir el texto para la caja "Personalizar".
> **Adaptación skill (v2.0):**
> - Chapatín entrega el **prompt de dirección listo para pegar**, construido con C.A.S.T. (audio) o C.A.S.T.-V (video), con el desglose por componente arriba y el prompt completo abajo.
> - Las funciones y nombres del Studio de NotebookLM cambian con frecuencia: antes de afirmar qué opciones existen hoy, se verifica con búsqueda en fuentes oficiales de Google; si no se puede verificar, se dice.
> - Para guiones de video grabados por una persona, el modo correcto es el 8 (`18_M8_Guion_Video.md`).
> Fuente: Playbook "Creación de Contenido Académico con IA", Prompt 6, marcos C.A.S.T. y C.A.S.T.-V (texto original completo conservado abajo).

---

# **Prompt 6: Creación de Resumen Multimedia (Audio/Video Overview en NotebookLM)**

## **CONTEXTO DE USO:** 

| Como paso final, este prompt se ejecuta en el mismo cuaderno de NotebookLM 🚨  para: generar un resumen multimedia (audio y/o video) del contenido total. *Se debe pegar el contenido correspondiente (Audio o Video) en la caja de "Personalizar" de la función de NotebookLM.* |
| :---- |

## **INICIO DEL PROMPT & Marco Estratégico (Framework) C.A.S.T. para la Personalización de “AUDIO OVERVIEWS” *(Resúmenes de Audio)* en NotebookLM**

### **1\. Introducción: Dominando sus Resúmenes de Audio en NotebookLM**

NotebookLM, una herramienta avanzada de inteligencia artificial desarrollada por Google, ha transformado la forma en que los usuarios interactúan con la información y le dan sentido. Se destaca por su capacidad de convertir fuentes cargadas en "discusiones profundas entre anfitriones de IA" a través de su función de Resúmenes de Audio.1 Esta característica es invaluable para resumir información compleja, generar nuevas ideas y facilitar el aprendizaje en movimiento.4 La versatilidad de NotebookLM se extiende a la compatibilidad con diversos formatos de origen, incluyendo archivos PDF, sitios web, videos de YouTube (a través de transcripciones) y archivos de audio (mediante transcripción).5

Si bien NotebookLM ofrece resúmenes potentes de forma predeterminada, su verdadero potencial se desbloquea al guiar la salida de la IA mediante la opción "Personalizar".1 Esta capacidad permite a los usuarios afinar el enfoque y la presentación del contenido de audio, asegurando que el resultado se alinee con sus necesidades específicas. El propósito de este informe es presentar un marco integral y práctico para la elaboración de "prompts de dirección" efectivos para los Resúmenes de Audio de NotebookLM. Este marco tiene como objetivo garantizar resultados personalizados y de alta calidad de manera consistente.

El análisis de las consultas de los usuarios sobre la función de personalización de los Resúmenes de Audio en NotebookLM revela una necesidad recurrente de orientación estructurada. Las búsquedas frecuentes de ejemplos de prompts específicos o instrucciones detalladas para la personalización de audio a menudo encuentran la respuesta de que "la información solicitada no está disponible en el documento".2 Esta ausencia de una guía pública y estructurada, a pesar de la expectativa implícita de los usuarios de que "alguien ya lo debió hacer", subraya una brecha significativa en la disponibilidad de recursos. Por lo tanto, este informe no se limita a documentar un marco existente, sino que aborda activamente esta necesidad insatisfecha al proponer un enfoque estructurado. Esto eleva el valor del informe de una guía descriptiva a una solución prescriptiva e innovadora, validando la creación del marco C.A.S.T. para optimizar la interacción del usuario con NotebookLM.

### **2\. Comprensión de la Función "Personalizar" en los Resúmenes de Audio de NotebookLM**

La función "Personalizar" en los Resúmenes de Audio de NotebookLM es una herramienta poderosa que permite a los usuarios ejercer un control granular sobre el contenido y el estilo de las discusiones generadas por la IA. Para acceder a esta función, el usuario debe abrir un cuaderno existente o crear uno nuevo y cargar las fuentes pertinentes. Una vez dentro del cuaderno, se debe navegar hasta el panel "Estudio", ubicar la sección "Resumen de Audio" y seleccionar la opción "Personalizar" debajo de "Conversación de inmersión profunda".1 Es importante destacar que se requiere acceso de edición al cuaderno para generar o eliminar un Resumen de Audio.1

El "prompt de dirección" en la función "Personalizar" ofrece varias palancas para guiar la salida de la IA:

* **Enfoque en Temas Específicos:** Permite dirigir a la IA para que se concentre en temas, conceptos o secciones particulares dentro de las fuentes cargadas.1 Esta capacidad es fundamental para el aprendizaje o el análisis dirigido, asegurando que el resumen de audio aborde precisamente lo que el usuario necesita.  
* **Ajuste del Nivel de Experiencia:** Posibilita adaptar la complejidad y profundidad de la discusión. El usuario puede solicitar una explicación amigable para principiantes o una inmersión profunda a nivel de experto.1 Esto es crucial para adaptar el contenido a la audiencia deseada.  
* **Influencia en la Duración:** Aunque la interfaz de usuario ofrece opciones predefinidas como "Más corto", "Predeterminado" o "Más largo" 1, el prompt puede refinar aún más la concisión o la exhaustividad deseada del audio.  
* **Idioma:** La configuración del idioma de salida de NotebookLM afecta los nuevos resúmenes de audio generados.1 NotebookLM soporta docenas de idiomas, lo que permite una amplia personalización lingüística.3  
  Un enfoque estructurado para la elaboración de prompts es esencial porque los prompts no estructurados a menudo resultan en salidas genéricas, desenfocadas o irrelevantes. Un marco estructurado, por el contrario, garantiza consistencia, predictibilidad y máxima efectividad, transformando la caja de "Personalizar" de un simple campo de texto en un potente panel de control.  
  Es fundamental comprender la interacción entre el contenido de la fuente, el prompt y las limitaciones inherentes de la IA. Los Resúmenes de Audio de NotebookLM se describen como un "reflejo objetivo del contenido de la fuente" 1 y se basan en la información proporcionada por el usuario.7 Esto implica una fuerte dependencia del material cargado. Sin embargo, la función también puede "contener imprecisiones o fallos de audio".1 Además, los desafíos generales de la IA en la creación de resúmenes incluyen la "pérdida de información" y el "sesgo en la creación de resúmenes".8 Aunque algunos usuarios han reportado no experimentar alucinaciones en su uso 3, la documentación oficial advierte sobre posibles imprecisiones. Esta dinámica significa que la calidad, exhaustividad y claridad del  
  *material de origen* influyen directamente en la precisión y completitud del resumen de audio. Un prompt de dirección, por bien elaborado que esté, no puede generar información que no esté presente en las fuentes ni corregir fallas fundamentales en los datos de entrada. Por lo tanto, los usuarios deben reconocer que, si bien el prompt "Personalizar" guía el *estilo, el enfoque y la presentación de la salida*, la *fidelidad del contenido* está intrínsecamente ligada a la calidad de sus fuentes cargadas. Esto sugiere la necesidad de un paso de preprocesamiento (asegurando la calidad y relevancia de la fuente) y un paso de post-procesamiento (revisando críticamente el audio generado para verificar su precisión y completitud). El prompt influye principalmente en la *narrativa* y el *énfasis*, no en la precisión fáctica fundamental derivada de las fuentes.

  ### **3\. Principios Fundamentales de la Ingeniería de Prompts para la Creación de Resúmenes de IA**

  La creación de prompts efectivos para modelos de lenguaje grandes (LLM) como el que impulsa NotebookLM se basa en varios principios fundamentales que aseguran resultados precisos y relevantes.

  ### **Elementos Fundamentales para Cualquier Interacción con LLM:**

* **Claridad y Especificidad:** Es imperativo definir con exactitud qué información se necesita resumir y cuál es el resultado deseado.8 Esto implica evitar el lenguaje ambiguo y utilizar términos precisos. Por ejemplo, en lugar de un prompt vago como "Resume esto", un prompt eficaz sería: "Resume los hallazgos clave de este estudio médico en cinco puntos clave, manteniendo los términos técnicos".8  
* **Contexto:** Proporcionar información de fondo relevante ayuda a la IA a comprender la solicitud.8 En el caso de NotebookLM, las fuentes cargadas constituyen el contexto principal, pero el prompt añade un  
  *contexto de dirección* específico para el resumen de audio, indicando cómo se debe interpretar y presentar esa información.  
* **Restricciones:** Especificar limitaciones de salida como la longitud (recuento de palabras, recuento de oraciones, duración) o el formato (párrafo, puntos clave, conversación) es crucial para obtener el resultado deseado.8  
* **Audiencia y Persona:** Definir para quién es el resumen (por ejemplo, experto, principiante, público general) y qué rol debe adoptar la IA (por ejemplo, profesor, analista de negocios) influye significativamente en el tono, el vocabulario y la complejidad de la salida.8

  ### **Aprovechamiento de Técnicas Avanzadas de Prompting:**

* **Prompting Basado en Instrucciones:** Consiste en establecer explícitamente todos los requisitos y resultados deseados.8 Esta es la base sobre la que se construye el prompt "Personalizar".  
* **Prompting de Juego de Roles:** Asignar un rol o persona específica a los anfitriones de la IA guía su tono, lenguaje y perspectiva.10 Esto es altamente relevante dada la naturaleza conversacional de los Resúmenes de Audio de NotebookLM.  
* **Prompting de Cadena de Pensamiento (Chain-of-Thought):** Aunque no se soporta explícitamente como un prompt de varios pasos en la caja "Personalizar" de NotebookLM, el *principio* puede integrarse pidiendo a la IA que "explique la importancia a medida que avanza".10 Esto anima a la IA a razonar a través del contenido paso a paso antes de generar el resumen, lo que mejora la precisión para materiales complejos.9  
  La característica distintiva de los Resúmenes de Audio de NotebookLM es su diseño como "discusiones profundas entre anfitriones de IA".1 Estos anfitriones se describen como sorprendentemente naturales, pareciendo reaccionar a lo que dice el otro, e imitando el habla humana con pausas, palabras de relleno como "uh", e incluso tartamudeos ocasionales.3 La tecnología subyacente, SoundStorm, soporta esta capacidad conversacional avanzada.11 Dado que la IA está diseñada para producir una conversación dinámica, natural y adaptable en tono, el componente de "Audiencia y Persona" del prompt adquiere una influencia significativa. No se trata solo de  
  *qué* información se resume, sino de *cómo* se presenta dentro de un formato de diálogo. Esto permite a los usuarios ir más allá de las simples asignaciones de roles. Se puede guiar explícitamente el *estilo de interacción* y la *dinámica conversacional* de los anfitriones de la IA en los prompts. Por ejemplo, en lugar de simplemente "Resume X para una audiencia general", un prompt más avanzado podría ser: "Como dos periodistas de investigación debatiendo un tema controvertido, creen una conversación de inmersión profunda sobre, asegurando que un anfitrión presente los pros y el otro los contras, y concluyan con una perspectiva equilibrada". Esto permite a los usuarios aprovechar la naturaleza única de "podcast" de la función, influyendo en la generación del guion conversacional de la IA para obtener resultados más atractivos y matizados.

  ### **4\. El Marco "C.A.S.T." para Prompts de Resúmenes de Audio en NotebookLM**

  El marco C.A.S.T. (Claridad y Objetivo Central, Audiencia y Persona, Estilo y Estructura, Temas y Términos Dirigidos) sintetiza los principios fundamentales de la ingeniería de prompts y las capacidades específicas de la función "Personalizar" de los Resúmenes de Audio de NotebookLM en una guía memorable y accionable.  
* **C \- Claridad y Objetivo Central (Clarity & Core Objective):**  
  * **Descripción:** Define el propósito principal y el enfoque preciso del resumen de audio. ¿Qué información específica de las fuentes debe resumirse o discutirse? ¿Cuál es la conclusión más importante que se desea que el oyente obtenga? Esto establece la base para toda la salida de audio.  
  * **Consideraciones Clave:**  
    * ¿Cuál es el tema principal o la pregunta que debe abordar el resumen de audio?  
    * ¿Qué aspectos o subtemas específicos dentro de las fuentes deben destacarse?  
    * ¿Cuál es el resultado deseado (por ejemplo, un resumen general, una explicación detallada, una comparación)?  
  * **Ejemplo de Fragmento de Prompt:** "Resume los argumentos clave presentados en el documento sobre los impactos del cambio climático."  
* **A \- Audiencia y Persona (Audience & Persona):**  
  * **Descripción:** Adapta el tono, el vocabulario y el nivel de experiencia de los anfitriones de la IA para adaptarse al oyente previsto. Asignar una persona específica a los anfitriones de la IA (por ejemplo, un profesor, un analista de negocios, un investigador científico) guía el estilo conversacional y la complejidad del lenguaje utilizado.8 Los anfitriones de NotebookLM adaptan su tono de forma natural.3  
  * **Consideraciones Clave:**  
    * ¿Quién es la audiencia objetivo (por ejemplo, público general, estudiantes, expertos, ejecutivos)?  
    * ¿Qué persona deben adoptar los anfitriones de la IA (por ejemplo, académica, informal, formal, persuasiva)?  
    * ¿Qué nivel de jerga técnica o simplificación es apropiado?  
  * **Ejemplo de Fragmento de Prompt:** "Como dos educadores explicando a estudiantes de secundaria, simplifiquen conceptos complejos..."  
* **S \- Estilo y Estructura (Style & Structure):**  
  * **Descripción:** Especifica el formato, la duración y la profundidad deseados del resumen de audio. Esto incluye si debe ser un resumen conciso, una conversación en profundidad o estructurado en torno a puntos específicos. Si bien NotebookLM ofrece opciones de "Más corto", "Predeterminado" y "Más largo" en la interfaz de usuario 1, el prompt puede refinar aún más estas opciones.  
  * **Consideraciones Clave:**  
    * ¿Cuál es la duración deseada (por ejemplo, breve, completa, duración específica si es posible)?  
    * ¿Cuál es el estilo conversacional preferido (por ejemplo, debate formal, discusión informal, entrevista)?  
    * ¿Debe centrarse en los argumentos principales, los hallazgos clave, las recomendaciones accionables o una explicación paso a paso?  
    * ¿Se desean elementos estructurales específicos (por ejemplo, introducción, puntos principales, conclusión)?  
  * **Ejemplo de Fragmento de Prompt:** "Proporcionen una discusión concisa, estilo resumen ejecutivo, centrándose en recomendaciones accionables."  
* **T \- Temas y Términos Dirigidos (Targeted Topics & Terms):**  
  * **Descripción:** Guía a la IA para que incluya o excluya palabras clave, temas o conceptos específicos. Esto asegura que el resumen de audio permanezca enfocado y relevante para las necesidades precisas del usuario, evitando que la IA se desvíe hacia áreas menos importantes de las fuentes.1  
  * **Consideraciones Clave:**  
    * ¿Hay palabras clave o frases específicas que *deben* incluirse o enfatizarse?  
    * ¿Hay temas o detalles que deben *excluirse* explícitamente?  
    * ¿Debe la IA profundizar en ejemplos específicos, estudios de caso o puntos de datos de las fuentes?  
  * **Ejemplo de Fragmento de Prompt:** "Aseguren que la discusión destaque el impacto de la IA en los mercados laborales, abordando específicamente la automatización y las iniciativas de recapacitación."

  ### **Tabla Clave: El Marco C.A.S.T. para Resúmenes de Audio en NotebookLM**

| Componente | Descripción | Ejemplo de Fragmento de Prompt |
| :---- | :---- | :---- |
| **C**laridad y Objetivo Central | Define el propósito principal y el enfoque preciso del audio. | "Resume los argumentos clave presentados en el documento sobre los impactos del cambio climático." |
| **A**udiencia y Persona | Adapta el tono, el vocabulario y el nivel de experiencia de los anfitriones. | "Como dos educadores explicando a estudiantes de secundaria, simplifiquen conceptos complejos..." |
| **S**tilo y Estructura | Especifica el formato, la duración y la profundidad deseados del audio. | "Proporcionen una discusión concisa, estilo resumen ejecutivo, centrándose en recomendaciones accionables." |
| **T**emas y Términos Dirigidos | Guía a la IA para incluir o excluir palabras clave, temas o conceptos específicos. | "Aseguren que la discusión destaque el impacto de la IA en los mercados laborales, abordando específicamente la automatización y las iniciativas de recapacitación." |

    
    La tabla anterior presenta el marco C.A.S.T. de manera concisa y clara, desglosando el proceso de creación de prompts en cuatro componentes lógicos y distintos. Esto hace que la ingeniería de prompts, que puede ser compleja, sea más accesible y repetible. Los "Ejemplos de Fragmentos de Prompt" para cada componente proporcionan una guía práctica inmediata, ayudando a los usuarios a comprender cómo aplicar cada principio en sus propios prompts. Este enfoque aborda directamente la necesidad de un método repetible para lograr resúmenes de audio específicos y de alta calidad.

  ### **5\. Aplicación Práctica: Creación de Prompts de Dirección con C.A.S.T.**

  Esta sección proporciona ejemplos concretos que demuestran cómo aplicar el marco C.A.S.T. para crear prompts de dirección efectivos para diversos escenarios.

  ### **Tabla Clave: C.A.S.T. en Acción: Ejemplos Completos de Prompts**

| Escenario | Objetivo | Desglose C.A.S.T. (Instrucción específica de cada componente) | Ejemplo de Prompt Completo |
| :---- | :---- | :---- | :---- |
| **1\. Resumen General para Comprensión Amplia** | Obtener un resumen de alto nivel y fácil de entender de todas las fuentes cargadas. | C: "Proporcionen una visión general completa de todas las fuentes cargadas." A: "Como dos anfitriones conocedores para una audiencia general, discutan los temas principales." S: "Mantengan la discusión atractiva y accesible, similar a un podcast de ciencia popular. Apunten a la duración predeterminada." T: "Concéntrense en la narrativa general y los puntos clave, evitando la jerga excesivamente técnica a menos que se explique de forma sencilla." | "Proporcionen una visión general completa de todas las fuentes cargadas. Como dos anfitriones conocedores para una audiencia general, discutan los temas principales. Mantengan la discusión atractiva y accesible, similar a un podcast de ciencia popular. Apunten a la duración predeterminada. Concéntrense en la narrativa general y los puntos clave, evitando la jerga excesivamente técnica a menos que se explique de forma sencilla." |
| **2\. Inmersión Profunda en un Tema Específico para Audiencia Experta** | Obtener un análisis en profundidad de un tema particular dentro de las fuentes, adaptado para especialistas. | C: "Realicen una discusión en profundidad sobre." A: "Como dos investigadores líderes en el campo, exploren el tema para una audiencia experta." S: "Presenten una discusión rigurosa y analítica, haciendo referencia a puntos de datos y metodologías específicos de las fuentes. Apunten a una duración más larga." T: "Enfaticen \[subtemas específicos, por ejemplo, 'vulnerabilidades criptográficas y algoritmos post-cuánticos'\]. Utilicen terminología técnica precisa." | "Realicen una discusión en profundidad sobre las implicaciones de la computación cuántica en la ciberseguridad basándose en las fuentes cargadas. Como dos investigadores líderes en el campo, exploren el tema para una audiencia experta. Presenten una discusión rigurosa y analítica, haciendo referencia a puntos de datos y metodologías específicos de las fuentes. Apunten a una duración más larga. Enfaticen las vulnerabilidades criptográficas y los algoritmos post-cuánticos, utilizando terminología técnica precisa." |
| **3\. Explicación Específica para Audiencia (por ejemplo, Estudiantes)** | Resumir material complejo de manera comprensible para un nivel educativo específico. | C: "Expliquen los conceptos centrales de." A: "Como dos amigables profesores de ciencias, desglosen el tema para estudiantes de 7º grado." S: "Utilicen analogías y lenguaje sencillo. Estructuren la discusión con ejemplos claros y un formato de preguntas y respuestas entre los anfitriones. Háganlo más corto." T: "Concéntrense en las entradas, salidas y etapas principales, evitando el exceso de detalles bioquímicos." | "Expliquen los conceptos centrales de la fotosíntesis. Como dos amigables profesores de ciencias, desglosen el tema para estudiantes de 7º grado. Utilicen analogías y lenguaje sencillo. Estructuren la discusión con ejemplos claros y un formato de preguntas y respuestas entre los anfitriones. Háganlo más corto. Concéntrense en las entradas, salidas y etapas principales, evitando el exceso de detalles bioquímicos." |
| **4\. Resumen Conciso, Estilo Ejecutivo** | Proporcionar un resumen breve y accionable para los tomadores de decisiones. | C: "Generen un resumen ejecutivo del informe de investigación de mercado adjunto." A: "Como dos analistas de negocios presentando a una junta directiva." S: "Concéntrense en los puntos clave, las recomendaciones accionables y los datos críticos. La discusión debe ser muy concisa y profesional, apuntando a la opción de duración 'Más corto'." T: "Destaquen las tendencias del mercado, el análisis del panorama competitivo y las oportunidades de crecimiento estratégico. Omitan las metodologías detalladas." | "Generen un resumen ejecutivo del informe de investigación de mercado adjunto. Como dos analistas de negocios presentando a una junta directiva, concéntrense en los puntos clave, las recomendaciones accionables y los datos críticos. La discusión debe ser muy concisa y profesional, apuntando a la opción de duración 'Más corto'. Destaquen las tendencias del mercado, el análisis del panorama competitivo y las oportunidades de crecimiento estratégico, omitiendo las metodologías detalladas." |

    
    La tabla anterior aborda la dificultad de traducir principios abstractos de ingeniería de prompts en prompts concretos y ejecutables. Proporciona ejemplos completos y listos para usar para diversos escenarios comunes. Cada ejemplo se desglosa sistemáticamente según los componentes C.A.S.T., demostrando cómo cada parte del marco contribuye al prompt final. Esto sirve como un plan práctico, permitiendo a los usuarios adaptar directamente los ejemplos o utilizarlos como inspiración para construir sus propios prompts altamente efectivos, lo que acelera su aprendizaje y mejora la calidad de sus resultados.

  ### **6\. Consejos Avanzados y Estrategias de Optimización**

  Para maximizar la efectividad de los Resúmenes de Audio de NotebookLM y el marco C.A.S.T., se recomienda incorporar las siguientes estrategias avanzadas:

* **Refinamiento Iterativo de Prompts:** El proceso de creación de prompts no siempre es lineal; a menudo requiere experimentación y ajuste. Se sugiere generar un Resumen de Audio, escucharlo críticamente y luego refinar el prompt de dirección basándose en la salida. Este es un proceso crucial de "bucle de retroalimentación y optimización".9 Si el resumen es demasiado amplio, se deben hacer los componentes "C" (Claridad) y "T" (Temas Dirigidos) más específicos. Si el tono no es el adecuado, se debe ajustar el componente "A" (Audiencia y Persona). Si la estructura no es la correcta, se debe modificar el componente "S" (Estilo y Estructura).  
* **Aprovechamiento del Modo Interactivo (BETA) de NotebookLM:** Después de generar un Resumen de Audio, se puede utilizar el "Modo Interactivo" para "unirse a una conversación e interactuar con los anfitriones de la IA".1 Esta función permite solicitar a los anfitriones más detalles, aclaraciones o que expliquen un concepto de manera diferente utilizando la voz.1 Esto posibilita un refinamiento dinámico y en tiempo real del contenido de audio, yendo más allá del prompt de dirección inicial. Es importante tener en cuenta que esta función solo está disponible para Resúmenes de Audio recién generados y que las interacciones de voz no se almacenan ni se comparten.1  
* **Consideraciones para Resúmenes de Audio Multilingües:** NotebookLM ofrece soporte para docenas de idiomas, y la calidad de los resúmenes de audio en idiomas distintos al inglés es notable.3 Para generar nuevos podcasts en un idioma específico, se debe cambiar el idioma de salida predeterminado en la configuración de NotebookLM (Configuración \-\> Idioma de salida).1 Para obtener los mejores resultados, se recomienda que el prompt de dirección también esté en el idioma de salida deseado.  
* **Comprensión y Mitigación de Posibles Inexactitudes o Fallos de la IA:** Es fundamental ser consciente de que los Resúmenes de Audio son generados por IA y "pueden contener imprecisiones o fallos de audio".1 Si bien el anclaje en las fuentes ayuda a reducir las alucinaciones 3, una revisión crítica sigue siendo necesaria. Se aconseja verificar siempre la información crítica con las fuentes originales, especialmente para aplicaciones de alto riesgo. Aunque la IA busca la objetividad 1, se puede solicitar una "discusión basada en la evidencia" o la "citación de fuentes" dentro del resumen, aunque las citas directas en el audio pueden ser limitadas.  
* **Aprovechamiento de las Funciones Pro de NotebookLM para una Personalización Mejorada:** La versión gratuita de NotebookLM ofrece un control básico de la duración ("Más corto", "Predeterminado", "Más largo") para los Resúmenes de Audio a través de las opciones de la interfaz de usuario.1 Sin embargo, la versión Pro de NotebookLM ofrece capacidades ampliadas, incluyendo "5 veces más Resúmenes de Audio, cuadernos, consultas y fuentes por cuaderno".7 Además, la suscripción Pro explícitamente permite "personalizar el estilo y la duración de las respuestas de su cuaderno".7 La frase "personalizar el estilo" es más amplia que simplemente "duración" y sugiere un nivel de control más profundo. Esto implica que, si bien el marco C.A.S.T. es universalmente aplicable, los usuarios Pro podrían tener acceso a parámetros internos o modelos más avanzados que respondan de manera más efectiva a prompts de "Estilo y Estructura" (S en C.A.S.T.) altamente matizados. Por ejemplo, un usuario Pro podría especificar no solo un "resumen ejecutivo" sino un "resumen ejecutivo con un tono persuasivo y optimista, enfatizando las proyecciones de crecimiento financiero". El modelo de IA subyacente en el nivel Pro podría estar mejor equipado para ofrecer estas sutiles matices estilísticos, permitiendo salidas de audio aún más sofisticadas y finamente ajustadas. Esto sugiere que el componente de "Estilo y Estructura" del marco podría elaborarse aún más para los usuarios Pro, lo que podría conducir a un nivel más avanzado de ingeniería de prompts para NotebookLM.

  ### **7\. Conclusión: Potenciando su Investigación con Resúmenes de Audio de Precisión**

  La adopción de un enfoque estructurado para la creación de prompts, como el marco C.A.S.T., permite a los usuarios de NotebookLM ir más allá de los resúmenes genéricos y generar resúmenes de audio altamente personalizados, atractivos y precisos. Este método sistemático mejora la eficiencia en la extracción de información clave, fomenta una comprensión más profunda del material fuente y eleva la calidad de la creación de contenido.  
  Se alienta a los usuarios a experimentar con el marco C.A.S.T., a iterar en sus prompts y a aprovechar las funciones avanzadas de NotebookLM, como el modo interactivo. Al combinar la potencia de NotebookLM con una ingeniería de prompts experta, la herramienta se convierte en un asistente indispensable para la investigación y el aprendizaje impulsado por la inteligencia artificial.

## **INICIO DEL PROMPT & Marco Estratégico (Framework) C.A.S.T.-V para la Personalización de “VIDEO OVERVIEWS” *(Resúmenes de Video)* en NotebookLM**

### **1\. Introducción: Dominando sus Resúmenes de Video en NotebookLM**

NotebookLM, la herramienta de investigación y notas de Google, ha evolucionado para incluir una potente funcionalidad de **Resúmenes de Video**. Esta característica transforma sus documentos, notas y datos en una presentación de diapositivas narrada por una voz de IA, integrando elementos visuales clave como imágenes, diagramas y citas textuales directamente de sus fuentes.

Si bien la generación automática es potente, el verdadero valor se desbloquea al guiar la creación del video a través de la opción "Personalizar". Esto permite a los usuarios dirigir el enfoque narrativo, el contenido visual y la estructura de la presentación para que se alinee con precisión a sus objetivos.

El propósito de este documento es presentar el marco **C.A.S.T.-V**, una adaptación del marco original C.A.S.T., diseñado específicamente para elaborar prompts de dirección efectivos para los **Resúmenes de Video** de NotebookLM.

### **2\. El Marco "C.A.S.T.-V" para Prompts de Resúmenes de Video**

El marco C.A.S.T.-V (Claridad y Objetivo Central, Audiencia y Voz, Estilo y Guion Visual, Temas y Visuales Dirigidos) es una guía accionable para instruir a la IA en la creación de videos.

* **C \- Claridad y Objetivo Central (Clarity & Core Objective):**  
  * **Descripción:** Define el propósito principal y el enfoque preciso del resumen de video. ¿Qué historia clave deben contar la narración y las diapositivas? ¿Cuál es la conclusión más importante que se desea que el espectador obtenga?  
  * **Consideraciones Clave:**  
    * ¿Cuál es el tema principal o la pregunta que debe abordar el video?  
    * ¿Qué aspectos o subtemas específicos dentro de las fuentes deben destacarse visual y auditivamente?  
    * ¿Cuál es el resultado deseado (p. ej., un video explicativo, una presentación de hallazgos, una comparación visual)?  
  * **Ejemplo de Fragmento de Prompt:** "Crea un resumen en video de los argumentos clave presentados en el documento sobre los impactos del cambio climático."  
* **A \- Audiencia y Voz (Audience & Voice):**  
  * **Descripción:** Adapta el tono, el vocabulario y el nivel de experiencia de la **voz narradora** de la IA para el espectador previsto. A diferencia del resumen de audio con dos anfitriones, el video tiene un único narrador.  
  * **Consideraciones Clave:**  
    * ¿Quién es la audiencia objetivo (p. ej., público general, estudiantes, expertos, ejecutivos)?  
    * ¿Qué persona o rol debe adoptar la voz narradora (p. ej., académico, entusiasta, formal, didáctico)?  
    * ¿Qué nivel de jerga técnica o simplificación es apropiado para la narración?  
  * **Ejemplo de Fragmento de Prompt:** "Como un educador explicando a estudiantes de secundaria, narra el video simplificando conceptos complejos..."  
* **S \- Estilo y Guion Visual (Style & Visual Storyboard):**  
  * **Descripción:** Este es el componente más crítico para video. Especifica el formato, el ritmo y, fundamentalmente, el **tipo de contenido visual** que debe aparecer en las diapositivas. Dirige a la IA sobre cómo construir la narrativa visual.  
  * **Consideraciones Clave:**  
    * **Estilo Visual:** ¿Debe ser un estilo de presentación corporativa, un documental, una lección académica?  
    * **Ritmo y Duración:** ¿Debe ser un video corto y dinámico o una presentación más larga y detallada?  
    * **Instrucciones para Diapositivas:** ¿Cómo deben estructurarse las diapositivas? (p. ej., "Cada diapositiva debe tener un título claro y un máximo de 3 puntos clave", "Usa una diapositiva por cada fase del proceso descrito").  
    * **Tipos de Visuales:** ¿Se debe dar prioridad a **imágenes**, **diagramas**, **citas textuales en pantalla** o **puntos clave extraídos de las fuentes**?  
  * **Ejemplo de Fragmento de Prompt:** "Diseña una presentación visual concisa, estilo resumen ejecutivo. Prioriza el uso de diagramas y gráficos de las fuentes para ilustrar los datos. Cada diapositiva debe enfocarse en una recomendación accionable."  
* **T \- Temas y Visuales Dirigidos (Targeted Topics & Visuals):**  
  * **Descripción:** Guía a la IA para que incluya o excluya temas específicos en la narración y, crucialmente, para que **seleccione o genere elementos visuales específicos**.  
  * **Consideraciones Clave:**  
    * ¿Hay temas o palabras clave que deben enfatizarse en la narración?  
    * ¿Hay temas que deben excluirse explícitamente?  
    * **Instrucción Visual Específica:** ¿Debe la IA **buscar y mostrar una imagen o diagrama específico** de una de las fuentes (p. ej., "Asegúrate de incluir el diagrama de flujo de la página 15 del PDF")?  
    * ¿Debe la IA crear un visual simple (p. ej., "Crea una diapositiva que liste los pros y contras del enfoque A vs. el B")?  
  * **Ejemplo de Fragmento de Prompt:** "Asegúrate de que la narración destaque el impacto de la IA en los mercados laborales. En las diapositivas, muestra la 'Figura 3' del informe para ilustrar la automatización y crea una lista con viñetas para las iniciativas de recapacitación."

  **Tabla Clave: El Marco C.A.S.T.-V para Resúmenes de Video en NotebookLM**

| Componente | Descripción | Ejemplo de Fragmento de Prompt |
| :---- | :---- | :---- |
| **C**laridad y Objetivo Central | Define el propósito y la historia principal del video. | "Crea un video que resuma los argumentos clave sobre los impactos del cambio climático." |
| **A**udiencia y Voz | Adapta el tono y persona de la voz narradora única. | "Como un educador explicando a estudiantes de secundaria, narra el video de forma sencilla..." |
| **S**tilo y Guion Visual | Especifica el formato, ritmo y tipo de contenido en las diapositivas. | "Diseña una presentación visual concisa. Prioriza el uso de diagramas de las fuentes para ilustrar los datos." |
| **T**emas y Visuales Dirigidos | Guía a la IA para incluir temas y elementos visuales específicos. | "Muestra la 'Figura 3' del informe y crea una lista con viñetas para las iniciativas de recapacitación." |


    ### **3\. Aplicación Práctica: Creación de Prompts para Video con C.A.S.T.-V**

  **Tabla Clave: C.A.S.T.-V en Acción: Ejemplos Completos de Prompts para Video**

| Escenario | Objetivo | Desglose C.A.S.T.-V (Instrucción específica de cada componente) | Ejemplo de Prompt Completo para Video |
| :---- | :---- | :---- | :---- |
| **1\. Video Explicativo General** | Obtener un video de alto nivel y fácil de entender de todas las fuentes cargadas. | C: "Proporciona un video con una visión general completa de todas las fuentes."\<br\>A: "Narra el video con una voz clara y conocedora para una audiencia general."\<br\>S: "Mantén un ritmo atractivo, similar a un video explicativo de YouTube. Usa diapositivas con títulos grandes y una imagen o cita clave por diapositiva."\<br\>T: "Concéntrate en la narrativa general. Asegúrate de mostrar visualmente cualquier imagen importante de las fuentes." | "Proporciona un video con una visión general completa de todas las fuentes. Narra el video con una voz clara y conocedora para una audiencia general. Mantén un ritmo atractivo, similar a un video explicativo de YouTube. Usa diapositivas con títulos grandes y una imagen o cita clave por diapositiva. Concéntrate en la narrativa general y asegúrate de mostrar visualmente cualquier imagen importante de las fuentes." |
| **2\. Presentación de Hallazgos para Expertos** | Obtener un análisis visual en profundidad de un tema particular, adaptado para especialistas. | C: "Realiza una presentación en video sobre las implicaciones de la computación cuántica."\<br\>A: "Adopta la voz de un investigador presentando en una conferencia académica."\<br\>S: "Presenta una discusión visual rigurosa. Cada diapositiva debe hacer referencia a un punto de dato o metodología específica. Prioriza mostrar los diagramas y tablas de las fuentes."\<br\>T: "Enfatiza las 'vulnerabilidades criptográficas'. Busca y muestra el 'Algoritmo de Shor' si se menciona en las fuentes. Usa terminología técnica precisa en la narración." | "Realiza una presentación en video sobre las implicaciones de la computación cuántica en la ciberseguridad. Adopta la voz de un investigador presentando en una conferencia. Presenta una discusión visual rigurosa. Cada diapositiva debe hacer referencia a un punto de dato o metodología, priorizando mostrar los diagramas y tablas de las fuentes. Enfatiza las 'vulnerabilidades criptográficas' y busca y muestra el 'Algoritmo de Shor' si se menciona. Usa terminología técnica precisa." |
| **3\. Lección en Video para Estudiantes** | Resumir material complejo en un formato de video comprensible para un nivel educativo específico. | C: "Explica en un video los conceptos centrales de la fotosíntesis."\<br\>A: "Narra con la voz de un amigable profesor de ciencias para estudiantes de 7º grado."\<br\>S: "Usa analogías en la narración y diapositivas muy visuales y sencillas. Estructura el video en etapas claras (Entradas, Proceso, Salidas)."\<br\>T: "Para cada etapa, muestra un diagrama simple o una imagen representativa de las fuentes. Evita detalles bioquímicos complejos en el texto de las diapositivas." | "Explica en un video los conceptos centrales de la fotosíntesis. Narra con la voz de un amigable profesor de ciencias para estudiantes de 7º grado. Usa analogías en la narración y diapositivas muy visuales y sencillas. Estructura el video en etapas claras (Entradas, Proceso, Salidas). Para cada etapa, muestra un diagrama simple o una imagen representativa de las fuentes. Evita detalles bioquímicos complejos en el texto de las diapositivas." |

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
