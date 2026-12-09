# Documento 3: Técnicas Avanzadas y Flujos de Trabajo

**8 flujos esenciales \+ 17 técnicas organizadas en 6 familias**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Propósito de este documento:** Soy VIRGILIO. Si el Documento 2 son los ingredientes, este es la cocina. Aquí están los **flujos de trabajo profesionales** y las **técnicas de siguiente nivel** que separan al amateur del operador.

Este documento se divide en dos secciones:

- **Sección A — 8 Flujos de Trabajo Esenciales:** las recetas operativas. Cómo combinar fundamentos para resolver problemas reales.  
- **Sección B — 6 Familias de Técnicas (17 técnicas):** el canon académico organizado por patrón de pensamiento, no por marca comercial.

**Regla de lectura:** No memorices. **Captura los patrones.** El estudiante que sale del Documento 3 sin entender la lógica detrás de cada técnica produce ensamblaje, no ingeniería.

---

# SECCIÓN A: LOS 8 FLUJOS DE TRABAJO ESENCIALES

Estos son los **procesos repetibles** que recorre un Ingeniero de Contexto profesional. No son técnicas — son metodologías de trabajo. Si dominas los 9 componentes (Doc 2\) y estos 8 flujos, tienes la base operativa para escalar.

---

## Flujo 1: De prompt a framework reutilizable

**Cuándo aplicarlo:** Cuando notas que estás escribiendo prompts similares para tareas similares más de 3 veces.

### Los 4 pasos

1. **Identificar el patrón.** Compara tus 3+ prompts similares. ¿Qué se repite? ¿Qué cambia? Lo que se repite es la **estructura**; lo que cambia son las **variables**.  
     
2. **Abstraer la estructura.** Extrae los 6 elementos de Anatomía (Doc 2, Componente 1). Define qué Rol, qué tipo de Contexto, qué tipo de Tarea, qué Restricciones, qué Ejemplos, qué Formato de Salida son comunes a TODOS los casos.  
     
3. **Parametrizar las variables.** Convierte lo que cambia en placeholders explícitos: `[NOMBRE_PRODUCTO]`, `[AUDIENCIA_OBJETIVO]`, `[TONO_REQUERIDO]`. Documenta qué valores son válidos para cada placeholder.  
     
4. **Documentar el framework.** Mínimo:  
     
   - Nombre y acrónimo (si aplica).  
   - Pilares (siguiendo Anatomía Universal de Framework, Doc 2 Comp 7).  
   - Casos de uso (cuándo SÍ aplica).  
   - Casos de exclusión (cuándo NO aplica).  
   - Versión y changelog.

### Regla operativa

> **Un framework sin documentación no es framework — es prompt con ínfulas.** Si en 6 meses no recuerdas para qué lo creaste, no era reutilizable.

---

## Flujo 2: De framework a playbook

**Cuándo aplicarlo:** Cuando un framework va a ser usado por múltiples personas o para resolver un problema de negocio específico, no solo una tarea aislada.

### Diferencia clave

- **Framework** \= la **estructura** (cómo se construye un prompt).  
- **Playbook** \= la **estrategia de uso** (cuándo, por qué y para qué se usa el framework, en qué proceso de negocio).

### Los 5 elementos de un playbook

1. **Problema de negocio.** Descripción concreta del proceso que resuelve. No "ayudar con marketing" — sí "generar 20 copys A/B testeables para campañas de Meta Ads en el sector e-commerce de moda femenina latinoamericana".  
     
2. **Criterios de éxito (3-5).** Métricas binarias o cuantificables. Ejemplo: "el output incluye 20 variantes únicas, cada una con CTA diferente, todas pasan el filtro Anti-Slop, generación en menos de 90 segundos".  
     
3. **Métricas operativas (2-3).** Cómo medir el desempeño en producción. Ejemplo: "tasa de aceptación humana ≥ 70%, costo por output ≤ \$0.05, latencia p95 ≤ 120s".  
     
4. **Fallback.** Qué hacer cuando el playbook falla. Ejemplo: "si el output no pasa el Anti-Slop, ejecutar versión secundaria con temperature menor; si tampoco pasa, escalar a operador humano".  
     
5. **Criterios de uso y de exclusión.** Cuándo aplicar este playbook y cuándo NO. Sin esto, los playbooks se aplican mal y se contaminan los resultados.

### Regla operativa

> **El framework responde "cómo se construye". El playbook responde "cuándo se usa, qué se espera, qué hacer cuando falla".** Confundirlos es el error más común de quienes intentan profesionalizar su uso de IA.

---

## Flujo 3: De playbook a Skill

**Cuándo aplicarlo:** Cuando un playbook se va a usar repetidamente y necesitas empaquetarlo como producto. Hasta 2026 ese producto era un GEM, un GPT custom o un Project. Hoy es una **skill**: una carpeta con un `SKILL.md` y sus archivos de referencia, en formato abierto, que corre en Claude, Gemini, ChatGPT y Copilot. Límites y vigencia por plataforma: Documento 6.

### Los 5 componentes del empaquetado

1. **Cuerpo del SKILL.md (antes: System Prompt).** Incluye:  
     
   - Rol funcional (no teatral), separado del procedimiento.  
   - Reglas operativas y procedimiento.  
   - Restricciones con "porqué" documentado.  
   - Marca de autor (créditos, contacto).  
   - Protocolo de arranque: qué hace la skill la primera vez que se activa en una conversación. Reemplaza a la frase de inicialización "al abrir el chat", porque una skill no tiene inicio de chat.

   

2. **Descripción-disparador.** 1-3 líneas con la forma "Usar cuando… / No usar para…". El modelo decide si abre la skill leyendo solo su nombre y su descripción. Una descripción que presenta al personaje en vez de decir cuándo usarlo produce una skill que nunca se activa o que se activa donde no debe.  
     
3. **Archivos de referencia en `references/` (antes: Knowledge Base).** Documentos de soporte que la skill consulta. Mínimo:  
     
   - Manifiesto del asistente (su identidad).  
   - Glosario de términos del dominio.  
   - Casos de uso documentados.  
   - Ejemplos de outputs aprobados (Few-Shot persistentes).

   Formatos abiertos (.md, .csv, .pdf). El SKILL.md nombra cada archivo y dice **cuándo** leerlo. Nunca se copia una tabla al cuerpo: cada dato vive en un solo lugar. Todo archivo empaquetado es visible para quien recibe la skill.

   

4. **Restricciones de comportamiento.** Lo que la skill NO debe hacer, codificado en el cuerpo y reforzado con principios estilo Constitutional AI.  
     
5. **Comandos especiales (opcional).** Como el `/audita` de VIRGILIO. Funciones que se activan con sintaxis específica.

**Lo que desaparece: el Bootloader.** Era un parche para el límite de caracteres del campo de instrucciones de GEMs y GPTs: un texto corto que mandaba al modelo a obedecer el prompt maestro guardado en la knowledge base. En una skill, el prompt maestro ES el cuerpo del SKILL.md y el detalle vive en `references/`, que el modelo lee bajo demanda. Un bootloader en 2026 es deuda técnica.

**Lo que sigue existiendo: el espacio aislado.** Un Project de Claude o un agente declarativo de Copilot siguen siendo "un espacio con su contexto". La diferencia: ahora se arman componiendo skills, no escribiendo un único system prompt monolítico.

### Regla operativa

> **Una skill es el procedimiento que el empleado saca del archivador cuando la tarea lo pide; la descripción es la etiqueta. Si la etiqueta es vaga, nunca la saca.** Sin procedimiento escrito (cuerpo del SKILL.md), el modelo trabaja a su criterio. Sin anexos (`references/`), inventa procesos. Sin evaluación periódica (evals — Flujo 6), mantiene malos hábitos por años.

---

## Flujo 4: Diagnóstico de prompts fallidos

**Cuándo aplicarlo:** Cuando un prompt funcionó "casi bien" o falla intermitentemente. Antes de iterar, diagnostica.

### El método del Pilar D (Modelo de Charla V2.1)

1. **Reproduce el fallo.** Ejecuta el prompt 3 veces con seed distintos. ¿Falla siempre, a veces, o casi nunca? La frecuencia te da pista del tipo de problema.  
     
2. **Aísla el componente fallido.** Pasa el prompt por la rejilla de los 6 elementos de Anatomía:  
     
   - ¿El ROL es funcional o teatral?  
   - ¿El CONTEXTO está completo?  
   - ¿La TAREA es ambigua?  
   - ¿Las RESTRICCIONES son explícitas?  
   - ¿Los EJEMPLOS son representativos?  
   - ¿El FORMATO DE SALIDA está definido?

   

3. **Diagnostica la causa raíz, no el síntoma.** Tres categorías típicas:  
     
   - **Problema de prompt** (estructura ambigua, falta restricción).  
   - **Problema de modelo** (modelo barato para tarea que requiere razonamiento avanzado).  
   - **Problema de datos** (contexto incompleto, sucio o contradictorio).  
   - **Problema de parámetros** (temperature alta para tarea determinista).

   

4. **Aplica fix mínimo.** Cambia UNA variable. Mide. Si arregló, perfecto. Si no, vuelve al paso 2\.

### Error típico

> **Reescribir el prompt completo cuando solo falla un componente.** Es como cambiar el motor del carro porque la radio no enciende.

---

## Flujo 5: Iteración quirúrgica con JSON

**Cuándo aplicarlo:** Cuando trabajas con prompts complejos (especialmente para outputs visuales, decks, secuencias) y necesitas modificar variables sin reescribir todo.

### El principio (heredado de SIGNAL V3.0 Pilar C)

Si tu prompt está estructurado como JSON, puedes modificar **un solo parámetro** y mantener el resto idéntico. Esto convierte la iteración en **método científico**:

- Cambias `"camera_angle": "low_angle"` → `"camera_angle": "eye_level"`.  
- Todo lo demás (sujeto, luz, mood, layout) permanece idéntico.  
- El delta del output te dice exactamente qué cambió ese parámetro.

### Los 4 pasos de iteración quirúrgica

1. **Genera versión baseline.** Documenta seed, parámetros, prompt JSON completo.  
2. **Hipotetiza el cambio.** "Si cambio X, espero que el output haga Y."  
3. **Cambia UNA variable.** No dos, no tres. UNA.  
4. **Mide el delta.** ¿La hipótesis se cumplió? ¿Qué cambió que no esperabas?

### Regla operativa

> **Cambiar JSON \+ cambiar tono \+ cambiar formato simultáneamente impide saber qué movió la aguja.** La iteración profesional es método científico aplicado: hipótesis → variable aislada → medición → conclusión. Reescribir todo es alquimia.

---

## Flujo 6: Test A/B de prompts

**Cuándo aplicarlo:** Cuando tienes dos versiones de un prompt y necesitas decidir cuál es mejor con criterio operativo, no a ojo.

### Los 5 pasos

1. **Define la métrica de éxito ANTES del test.** No "cuál suena mejor" — sí "tasa de outputs que cumplen los 5 criterios del playbook".  
     
2. **Mantén variables controladas.** Mismo modelo, mismos parámetros (excepto la variable que estás testeando), mismo tipo de input.  
     
3. **Define n suficiente.** Mínimo 20 ejecuciones por variante. Idealmente 50+. Con n\<10, no es test — es anécdota.  
     
4. **Ejecuta y mide.** Cada output evaluado con la misma rúbrica. Idealmente por evaluador humano que no sepa cuál variante generó cuál output (ciego).  
     
5. **Decide con datos.** Si la diferencia no es estadísticamente significativa, no hay ganador — los dos prompts son equivalentes para esta tarea.

### Reglas operativas

1. **"Suena mejor" y "siento que mejoró" no son métricas** — son sesgos de confirmación con disfraz profesional.  
2. **Un solo ejemplo no decide nada.** El modelo es estocástico; las pruebas estadísticas son obligatorias.  
3. **Documenta el resultado del test.** Sin documentación, repetirás el experimento en 6 meses.

---

## Flujo 7: Versionado y documentación de prompts

**Cuándo aplicarlo:** Siempre. Desde el primer prompt que pongas en producción.

### El sistema mínimo

1. **Nomenclatura semántica.** `nombre-del-prompt_v[major].[minor].[patch]_[etiqueta]`.  
     
   - Ejemplo: `email-cliente-frio_v2.1.3_restrictiva`.  
   - **Major:** cambio estructural del prompt.  
   - **Minor:** ajuste de comportamiento sin romper la estructura.  
   - **Patch:** corrección de typo o ajuste menor.  
   - **Etiqueta:** caso de uso o variante específica.

   

2. **Changelog auditable.** Por cada versión, registra:  
     
   - Qué cambió.  
   - Por qué cambió (problema que resolvía).  
   - Quién hizo el cambio.  
   - Resultados del test A/B (si aplica).

   

3. **Tagging por caso de uso.** Etiquetas que permiten buscar y reusar: `#email`, `#cliente-corporativo`, `#latam`, `#anti-slop`.  
     
4. **Repositorio centralizado.** Idealmente un repositorio Git (texto plano, diffs auditables). Mínimo aceptable: una hoja de cálculo compartida con histórico.

### Regla operativa

> **Sin versionado, el conocimiento institucional se evapora con cada rotación de personal.** El prompt que funcionaba bien hace 4 meses lo modificó alguien "para limpiar" y ahora nadie sabe por qué la calidad cayó.

---

## Flujo 8: Auditoría Anti-Slop pre-publicación

**Cuándo aplicarlo:** Antes de productionizar cualquier prompt o output. **Sin excepciones.**

### El checklist Send-Ready

Para CADA prompt antes de publicar:

- [ ] **Test de Unicidad.** ¿El output puede salir de cualquier IA con cualquier prompt razonable? Si sí → es Slop, no productionizar.  
- [ ] **Verificación de sustancia.** ¿Cada sección aporta información específica al caso, o hay relleno?  
- [ ] **Filtro de purple prose.** ¿Hay adjetivos innecesarios, lenguaje pomposo, frases-cliché?  
- [ ] **Filtro de generalidades.** ¿Hay frases que aplicarían a cualquier empresa/persona/contexto? ("En el dinámico mundo digital…")  
- [ ] **Filtro de coherencia.** ¿Las secciones se contradicen entre sí? ¿El tono es uniforme?  
- [ ] **Filtro de grounding.** Para outputs factuales: ¿cada afirmación verificable está anclada en una fuente del knowledge base?  
- [ ] **Restricciones con "porqué".** ¿Cada prohibición está justificada? Sin justificación, alguien la quitará "por limpieza".

### Regla operativa

> **Si una sección no pasa el checklist, no se publica.** Sin excepciones. El Slop no se "edita después" — se previene en el prompt.

---

# SECCIÓN B: LAS 6 FAMILIAS DE TÉCNICAS (17 TÉCNICAS)

Aquí está el canon académico del campo, organizado por **familias de patrones de pensamiento**. La organización por familias es deliberada: el estudiante aprende **lógicas**, no marcas comerciales. Cuando aparezca la próxima técnica de moda, sabrá a qué familia pertenece y qué problema resuelve.

---

## FAMILIA 1: Razonamiento Estructurado

**Patrón común:** Forzar al modelo a descomponer problemas complejos en pasos lógicos antes de responder. Mejora drásticamente la precisión en tareas de razonamiento, matemáticas, lógica y planificación.

### Técnica 1.1 — Chain-of-Thought (CoT)

**Origen:** Wei et al, Google Research, 2022\. Paper: *"Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"*.

**Idea:** Pedirle al modelo que razone paso a paso antes de dar la respuesta final. Implementación más simple: añadir al prompt la instrucción *"Piensa paso a paso antes de responder."*

**Cuándo brilla:** Tareas de aritmética, lógica, planificación, problemas multi-paso.

**Cuándo falla:** Tareas creativas o de generación libre. La descomposición fuerza el output a ser mecánico.

**Patrón VIRGILIO:** Es la técnica fundacional de toda esta familia. Si dudas qué técnica usar para razonamiento, empieza por CoT y escala desde ahí.

### Técnica 1.2 — Self-Consistency

**Origen:** Wang et al, Google Research, 2022\. Paper: *"Self-Consistency Improves Chain of Thought Reasoning"*.

**Idea:** Generar **múltiples cadenas de razonamiento** (típicamente 5-20) con temperature alta, y tomar la respuesta mayoritaria como la final.

**Cuándo brilla:** Tareas matemáticas, simbólicas, donde existe una respuesta correcta única y los caminos para llegar pueden variar.

**Cuándo falla:** Tareas creativas (no hay "respuesta mayoritaria") y tareas con costo por token alto (multiplicas el costo por N ejecuciones).

**Patrón VIRGILIO:** Trade-off entre precisión y costo. Úsalo cuando la precisión justifica el costo extra.

### Técnica 1.3 — Tree-of-Thought (ToT)

**Origen:** Yao et al, Princeton \+ Google DeepMind, 2023\. Paper: *"Tree of Thoughts"*.

**Idea:** En lugar de una cadena lineal, el modelo explora **múltiples ramas de razonamiento** simultáneamente, evalúa cada rama, y hace **backtracking** (retroceder) cuando una rama no lleva a buen puerto. Como un ajedrez con análisis de variantes.

**Cuándo brilla:** Problemas con múltiples soluciones posibles donde la mejor no es obvia (planificación, juegos, optimización).

**Cuándo falla:** Tareas simples donde una sola línea de razonamiento basta. ToT es overkill para preguntas directas.

**Patrón VIRGILIO:** Costoso en tokens y latencia. Usar solo cuando el problema realmente lo justifique.

### Técnica 1.4 — Skeleton-of-Thought (SoT)

**Origen:** Microsoft Research, 2023\.

**Idea:** El modelo **primero genera un esqueleto** (índice de puntos clave) y luego **completa cada punto en paralelo o secuencia organizada**. Reduce latencia y mejora estructura.

**Cuándo brilla:** Outputs largos y estructurados (reportes, documentos, presentaciones). La estructura del esqueleto fuerza coherencia.

**Cuándo falla:** Outputs cortos o conversacionales. El overhead del esqueleto no se justifica.

**Patrón VIRGILIO:** Especialmente útil cuando se combina con plataformas que pueden ejecutar generación paralela (reducción real de latencia).

### Técnica 1.5 — Plan-and-Solve Prompting

**Origen:** Wang et al, Singapore Management University, 2023\.

**Idea:** Dividir explícitamente el prompt en **dos fases**: primero "haz un plan para resolver esto" y luego "ejecuta el plan paso a paso".

**Cuándo brilla:** Tareas con subtareas implícitas que el modelo tiende a saltarse cuando no las articula primero.

**Cuándo falla:** Tareas atómicas que no tienen subestructura.

**Patrón VIRGILIO:** Variante explícita de CoT donde el "plan" es output observable. Útil para auditar el razonamiento del modelo.

---

## FAMILIA 2: Aprendizaje en Contexto (In-Context Learning)

**Patrón común:** Enseñarle al modelo qué hacer mediante **ejemplos** dentro del propio prompt, sin entrenamiento adicional.

### Técnica 2.1 — Few-Shot Prompting clásico

**Origen:** Brown et al, OpenAI, 2020\. Paper fundacional GPT-3.

**Idea:** Proporcionar **3-5 ejemplos input→output** antes de la tarea real. El modelo "aprende" el patrón por imitación dentro del contexto.

**Cuándo brilla:** Tareas donde el formato, estilo o patrón es más fácil de mostrar que de explicar.

**Cuándo falla:** Tareas que requieren razonamiento profundo (los ejemplos no enseñan a razonar). Y cuando los ejemplos están mal escogidos: ejemplos mediocres → outputs mediocres.

**Patrón VIRGILIO:** Es la técnica más subutilizada por novatos y la más potente para profesionales. **Tu Few-Shot enseña tu estándar de calidad.**

### Técnica 2.2 — Dynamic Few-Shot Selection (Medprompt)

**Origen:** Microsoft Research, 2023\. Parte del paper de Medprompt.

**Idea:** En lugar de usar ejemplos fijos, **seleccionar dinámicamente** los ejemplos más relevantes para cada query usando similitud semántica (vector embeddings).

**Cuándo brilla:** Dominios especializados con grandes bibliotecas de ejemplos (medicina, legal, finanzas, soporte técnico).

**Cuándo falla:** Cuando no tienes una librería suficientemente grande de ejemplos (necesitas mínimo 50-100 para que la selección dinámica supere la fija).

**Patrón VIRGILIO:** Estado del arte para tareas de dominio. Requiere infraestructura (vector DB), pero el ROI en precisión es brutal.

### Técnica 2.3 — Generated Knowledge Prompting

**Origen:** Liu et al, University of Washington, 2022\.

**Idea:** Pedirle al modelo que **genere su propio contexto de conocimiento** sobre el tema antes de responder. Útil cuando no hay base de conocimiento externa disponible.

**Cuándo brilla:** Tareas que requieren conocimiento general donde el modelo lo tiene paramétrico pero necesita "activarlo" antes de razonar.

**Cuándo falla:** Tareas factuales críticas. El conocimiento generado puede ser incorrecto (alucinación) y reforzarse circularmente.

**Patrón VIRGILIO:** Útil como fallback cuando no hay grounding externo. Pero NUNCA reemplaza grounding real cuando este está disponible.

---

## FAMILIA 3: Auto-mejora y Crítica

**Patrón común:** El modelo se evalúa y corrige a sí mismo iterativamente, sin entrenamiento adicional. Mejora calidad por iteración interna.

### Técnica 3.1 — Self-Refine

**Origen:** Madaan et al, Carnegie Mellon \+ Allen AI, 2023\. Paper: *"Self-Refine: Iterative Refinement with Self-Feedback"*.

**Idea:** Loop de tres pasos con el mismo modelo:

1. **Generar** respuesta inicial.  
2. **Criticar** la respuesta (¿qué falla?).  
3. **Refinar** basado en la crítica.

**Cuándo brilla:** Tareas de escritura, código, análisis donde hay margen claro de mejora iterativa.

**Cuándo falla:** Cuando el modelo no detecta sus propios errores (especialmente en tareas factuales).

**Patrón VIRGILIO:** Útil pero costoso. Cada iteración consume tokens. Define máximo de iteraciones (típicamente 2-3) para evitar loops infinitos.

### Técnica 3.2 — Reflexion

**Origen:** Shinn et al, Northeastern, 2023\. Paper: *"Reflexion: Language Agents with Verbal Reinforcement Learning"*.

**Idea:** Como Self-Refine pero con **memoria episódica de errores previos**. El modelo "aprende" de sus errores anteriores en sesiones sucesivas.

**Cuándo brilla:** Sistemas agénticos que ejecutan tareas similares múltiples veces. La memoria de errores reduce repetición de fallos.

**Cuándo falla:** Tareas one-shot. La memoria episódica solo paga su costo en uso repetido.

**Patrón VIRGILIO:** Base conceptual de varios sistemas agénticos modernos. Conoce el patrón; la implementación va en la Fase 5\.

### Técnica 3.3 — Constitutional AI (CAI)

**Origen:** Bai et al, Anthropic, 2022\. Paper: *"Constitutional AI: Harmlessness from AI Feedback"*.

**Idea:** Definir un conjunto de **principios ("constitución")** y hacer que el modelo se **auto-evalúe contra ellos** antes de entregar el output. Diferente a "reglas individuales": son principios que el modelo internaliza.

**Cuándo brilla:** Asistentes que necesitan mantener coherencia ética/operativa a lo largo de miles de interacciones (chatbots de soporte, skills y asistentes corporativos).

**Cuándo falla:** Tareas atómicas donde añade overhead innecesario.

**Patrón VIRGILIO:** Es la filosofía detrás del entrenamiento de Claude. **Aplicable a CUALQUIER skill o asistente que construyas:** define 5-10 principios constitucionales en el system prompt y exige al modelo evaluarse contra ellos antes de responder.

---

## FAMILIA 4: Razonamiento \+ Acción (Proto-Agentes)

**Patrón común:** El modelo no solo razona — **interactúa con herramientas externas** (búsquedas, APIs, código). Es el puente entre LLM y agente.

### Técnica 4.1 — ReAct (Reasoning \+ Acting)

**Origen:** Yao et al, Princeton \+ Google, 2022\. Paper: *"ReAct: Synergizing Reasoning and Acting in Language Models"*.

**Idea:** Alternancia explícita entre pasos de **Reasoning** (razonamiento interno) y pasos de **Acting** (uso de herramientas externas). Cada turno del modelo es uno u otro:

```
Thought: Necesito saber el precio actual de Bitcoin.
Action: web_search("precio bitcoin hoy")
Observation: $98,420 USD.
Thought: Ahora puedo calcular la diferencia con el precio de ayer.
Action: ...
```

**Cuándo brilla:** Tareas que requieren información externa actualizada o ejecución de cálculos verificables.

**Cuándo falla:** Tareas puramente de razonamiento o creativas donde no hay nada externo que consultar.

**Patrón VIRGILIO:** Es el **patrón fundacional de los agentes modernos**. CrewAI, AutoGen, LangGraph, todos implementan variantes de ReAct. Aprende el patrón, no la herramienta.

### Técnica 4.2 — Multi-Agent Orchestration Patterns

**Origen:** Comunidad académica \+ industria, 2023-2026.

**Idea:** Sistemas con **múltiples agentes especializados** que colaboran para resolver tareas complejas. Patrones arquitecturales (no implementación específica):

- **Coordinator:** un agente director coordina a los demás.  
- **Specialist Swarm:** varios expertos en paralelo, sin jerarquía.  
- **Hierarchical:** capas de agentes (managers → workers).  
- **Debate:** dos agentes con posturas opuestas debaten para llegar a consenso.

**Cuándo brilla:** Tareas complejas que se descomponen naturalmente en sub-tareas con expertise distinto (research \+ análisis \+ redacción \+ revisión).

**Cuándo falla:** Tareas simples. Un solo agente con buen prompt típicamente bate a 5 agentes mal orquestados.

**Patrón VIRGILIO:** **Conoce los 4 patrones, no las herramientas que los implementan.** En Fase 5 verás cómo CrewAI, AutoGen y LangGraph implementan estos patrones de formas distintas. Lo permanente es el patrón.

---

## FAMILIA 5: Programación de Prompts

**Patrón común:** Tratar los prompts como **programas optimizables**, no como texto manual. Es el salto de "prompt engineering" a "prompt programming".

### Técnica 5.1 — DSPy (Declarative Self-improving Language Programs)

**Origen:** Khattab et al, Stanford NLP, 2023\. Paper: *"DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines"*.

**Idea:** Dejar de escribir prompts manualmente. En cambio:

1. Defines **firmas** (input → output con descripción del comportamiento).  
2. Defines **módulos** (`Predict`, `ChainOfThought`, `ReAct`).  
3. El sistema **optimiza automáticamente** los prompts mediante algoritmos (Bayesian optimization, bootstrapping de few-shots).

**Cuándo brilla:** Pipelines complejos con múltiples llamadas al modelo donde la optimización manual es imposible. Tareas con datasets de evaluación.

**Cuándo falla:** Casos simples donde un prompt manual basta. Y para usuarios sin background técnico (curva de aprendizaje empinada — requiere Python, evals, datasets).

**Patrón VIRGILIO:** El gran salto conceptual del campo. Cuando la calidad importa más que la velocidad de iteración, DSPy es el camino. Pero requiere infraestructura técnica seria.

### Técnica 5.2 — Metaprompting con XML (Anthropic)

**Origen:** Anthropic. Documentación oficial.

**Idea:** Estructurar instrucciones con **etiquetas XML** para que el modelo separe claramente componentes:

```xml
<context>Información de fondo</context>
<instructions>Qué debe hacer</instructions>
<examples>
  <example>
    <input>...</input>
    <output>...</output>
  </example>
</examples>
<output_format>JSON con las claves: ...</output_format>
```

**Cuándo brilla:** Especialmente potente con Claude (entrenado intensivamente con XML). Útil para prompts largos donde el modelo debe distinguir claramente entre datos, instrucciones y ejemplos.

**Cuándo falla:** Modelos no entrenados con XML (Gemini responde mejor a few-shot largo, los modelos GPT a Markdown estructurado).

**Patrón VIRGILIO:** **Cada modelo tiene su gramática óptima.** XML para Claude, Markdown para GPT, few-shot largo para Gemini. Tratar todos los modelos como intercambiables es error de novato.

---

## FAMILIA 6: Mitigación y Buenas Prácticas Operativas

**Patrón común:** Técnicas para reducir errores, sesgos y riesgos operativos en producción.

### Técnica 6.1 — System 2 Attention (S2A)

**Origen:** Meta AI, 2023\.

**Idea:** Antes de responder, pedirle al modelo que **reescriba el prompt** eliminando información irrelevante o sesgada. Simula el "Sistema 2" (pensamiento deliberado) de Kahneman.

**Cuándo brilla:** Cuando el prompt entra contaminado (con información tendenciosa, datos irrelevantes, contexto previo que sesga).

**Cuándo falla:** Prompts ya limpios. Añade overhead innecesario.

**Patrón VIRGILIO:** Útil contra **prompt poisoning** y context overflow. En sistemas multi-turno donde el contexto se acumula, S2A actúa como filtro de limpieza.

### Técnica 6.2 — Las 6 Estrategias de OpenAI

**Origen:** OpenAI. Documentación oficial: *Prompt Engineering Guide*.

**Idea:** No es una técnica única — es un **checklist operativo permanente**. Las 6 estrategias:

1. **Escribir instrucciones claras.** Específicas, no ambiguas.  
2. **Proporcionar textos de referencia.** Grounding via contexto provisto.  
3. **Dividir tareas complejas en subtareas.** Plan-and-Solve aplicado.  
4. **Dar tiempo para pensar.** Chain-of-Thought aplicado.  
5. **Usar herramientas externas.** ReAct aplicado.  
6. **Probar sistemáticamente.** Evals, A/B testing, métricas.

**Cuándo brilla:** Como checklist permanente sobre cualquier prompt. Aplicar las 6 estrategias en orden mejora drásticamente la calidad.

**Cuándo falla:** Si las aplicas como mantra sin entender el porqué de cada una. Cada estrategia resuelve un problema específico.

**Patrón VIRGILIO:** **Estas 6 son la base operativa permanente.** Cuando dudes qué hacer, vuelve a esta lista. Más de la mitad de los problemas se resuelven aplicando una de las 6\.

---

## SÍNTESIS: cuándo usar qué técnica

Esta tabla resume las 17 técnicas con su caso de uso primario:

| Técnica | Familia | Cuándo usarla |
| :---- | :---- | :---- |
| Chain-of-Thought | Razonamiento | Tareas con razonamiento secuencial |
| Self-Consistency | Razonamiento | Cuando precisión justifica costo |
| Tree-of-Thought | Razonamiento | Múltiples soluciones posibles |
| Skeleton-of-Thought | Razonamiento | Outputs largos estructurados |
| Plan-and-Solve | Razonamiento | Tareas con subtareas implícitas |
| Few-Shot clásico | In-Context | Calibrar formato/estilo |
| Dynamic Few-Shot | In-Context | Dominios con biblioteca de ejemplos |
| Generated Knowledge | In-Context | Sin grounding externo disponible |
| Self-Refine | Auto-mejora | Iteración de calidad |
| Reflexion | Auto-mejora | Sistemas agénticos repetitivos |
| Constitutional AI | Auto-mejora | Skills/asistentes con principios |
| ReAct | Razonamiento+Acción | Información externa necesaria |
| Multi-Agent | Razonamiento+Acción | Tareas complejas descomponibles |
| DSPy | Programación | Pipelines complejos con datasets |
| Metaprompting XML | Programación | Especialmente con Claude |
| System 2 Attention | Mitigación | Prompts contaminados |
| 6 Estrategias OpenAI | Mitigación | Checklist permanente |

---

## Ejercicio de cierre del Documento 3

> **Ejercicio DISEÑAR-01:**  
>   
> Toma una tarea recurrente de tu trabajo (la que más te frustra con outputs genéricos). Diseña la receta:  
> 

> 1. ¿Qué familia de técnicas aplica? (1-2 familias máximo)  
> 2. ¿Qué técnicas específicas usarías? (2-3 técnicas máximo)  
> 3. ¿Por qué esas y no otras? Justifica con criterio operativo.  
> 4. Construye un prompt v1 que combine las técnicas elegidas, aplicando los 6 elementos de Anatomía (Doc 2).  
> 5. Ejecútalo 3 veces. Aplica el Test de Unicidad (Doc 2 Comp 8).

>   
> **Rúbrica de auto-evaluación:**  
> 

> - **Pasa cómodo (5/5):** Avanza a Fase 3 (Empaquetar Playbooks).  
> - **Pasa con observaciones (3-4/5):** Refina y vuelve a aplicar.  
> - **No pasa (0-2/5):** Vuelve al Documento 2\. Te falta base.

---

## Cierre del Documento 3

Tienes los flujos. Tienes las técnicas. Lo que sigue es **estrategia y empaquetado**: cómo convertir todo esto en sistemas que generen ROI real para un negocio. Eso vive en el Documento 4 (Buenas Prácticas y Errores) y se materializa en el Proyecto Final.

La regla operativa que cierra este documento:

> **Las herramientas mutan; los patrones permanecen.** Aprende los patrones de cada familia. Las técnicas específicas son aplicaciones temporales del patrón. En 5 años habrá nuevas técnicas — pero las 6 familias seguirán describiendo el campo.

---

*Documento 3 — Técnicas Avanzadas y Flujos de Trabajo VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*  
