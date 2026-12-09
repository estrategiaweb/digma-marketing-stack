# Documento 0: Marco Conceptual del Ecosistema de Prompt Engineering

**Resumen ejecutivo del estado del arte (2022-2026)**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Propósito de este documento:** Soy VIRGILIO. Antes de enseñarte a diseñar prompts, frameworks, skills o sistemas multi-agente, necesito que entiendas el **mapa del territorio**. Este documento es el resumen ejecutivo del ecosistema completo de prompt engineering: dónde nace, cómo evoluciona, qué metodologías existen, quién las creó y por qué importan.

No memorices nombres. **Captura los patrones de pensamiento.** Las herramientas mutan cada 6 meses; los patrones permanecen 10 años.

---

## Sección 1: La evolución del campo (línea de tiempo)

El prompt engineering como disciplina formal tiene apenas 4 años. Sin embargo, su evolución ha sido violenta. Conocer la línea de tiempo te ayuda a entender por qué ciertos frameworks "viejos" siguen siendo válidos y por qué otros nuevos son simple repackaging.

### Era 0 — Pre-2022: "El prompt como pregunta"

Los LLMs eran novedad técnica. Se les preguntaba cosas y respondían. La calidad dependía del modelo, no del prompt. Nadie hablaba de "engineering".

### Era 1 — 2022-2023: "El despertar del prompt"

GPT-3.5 democratiza el acceso. Aparecen los primeros frameworks táctico-mnemotécnicos: **APE, R-TAC, PARE, GREAT**. Son listas de chequeo simples para que un usuario casual estructure mejor sus pedidos. Útiles para iniciar; insuficientes para producción.

Aparecen también las primeras técnicas con respaldo académico: **Chain-of-Thought (CoT)** de Google Research, que demuestra que forzar al modelo a razonar paso a paso mejora drásticamente su precisión.

### Era 2 — 2023-2024: "La industrialización"

El campo se profesionaliza. Aparecen metodologías de research académico que pasan a producción: **Self-Consistency, Tree-of-Thought, ReAct, Reflexion, Self-Refine**. Microsoft publica **Medprompt**, que combina técnicas de forma sistemática para batir benchmarks médicos. Stanford NLP lanza **DSPy**, que propone dejar de escribir prompts y empezar a programarlos.

Anthropic introduce **Constitutional AI (CAI)**, un cambio paradigmático: en lugar de dar reglas individuales, se define una "constitución" de principios contra la cual el modelo se auto-evalúa.

Las plataformas de empaquetado maduran: aparecen los **GPTs custom de OpenAI**, los **Gems de Google**, los **Projects de Anthropic**. El prompt deja de ser texto suelto para convertirse en producto.

### Era 3 — 2025-2026: "Context Engineering y Sistemas"

Andrej Karpathy y Anthropic empujan el término **"Context Engineering"** como sucesor natural de "Prompt Engineering". El reconocimiento explícito: el problema ya no es la frase de instrucción — es la **arquitectura completa del contexto** que le entregas al modelo.

Aparecen los **patrones multi-agente** (CrewAI, AutoGen, LangGraph) y se consolidan los patrones de **RAG avanzado**. La automatización low-code (**Make, n8n, Zapier**) integra LLMs en pipelines productivos. Surge **LLMOps** como disciplina formal: evals sistemáticos, observabilidad, fine-tuning estratégico.

En esta era también cambia la forma del empaquetado. Anthropic dona **MCP (Model Context Protocol)** a la Agentic AI Foundation de la Linux Foundation (dic-2025) y se publica el formato abierto **SKILL.md (Agent Skills)**. En 2026 Google retira los Gems a favor de las Skills de Gemini y OpenAI retira los GPTs custom a favor de plugins con skills; Claude y Microsoft 365 Copilot usan el mismo formato. El asistente encapsulado (un chat aislado con su personaje) cede el paso a la **habilidad modular**: un procedimiento portable que el modelo invoca cuando la tarea lo pide y que se combina con otros. Fechas, límites y consecuencias: Documento 6.

Es la era en la que opera VIRGILIO. Y es la era en la que tú vas a operar.

---

## Sección 2: Los frameworks tácticos (mnemotécnicos)

Estos son los frameworks de **entrada al campo**. Son útiles para usuarios que recién dejan atrás "preguntar a la IA" y empiezan a "instruirla". Son listas de chequeo, no metodologías sistémicas. Conócelos por nombre, úsalos como ejercicio mental, pero no los confundas con ingeniería seria.

| Framework | Componentes | Origen | Mejor uso |
| :---- | :---- | :---- | :---- |
| **APE** | **A**ction (Acción), **P**urpose (Propósito), **E**xpectation (Expectativa) | Comunidad | Prompts simples de tarea única |
| **R-TAC** | **R**ole (Rol), **T**ask (Tarea), **A**udience (Audiencia), **C**ontext (Contexto) | Comunidad | Generación de contenido orientado a audiencia |
| **PARE** | **P**rime (Contexto inicial), **A**ssert (Instrucción), **R**efine (Ajustes), **E**valuate (Evaluación) | Comunidad | Iteración conversacional |
| **GREAT** | **G**oal, **R**ole, **E**xamples, **A**udience, **T**erminology | Comunidad | Tareas que requieren vocabulario técnico específico |
| **Few-Shot** | 3-5 ejemplos (Entrada→Salida) \+ instrucción final | Stanford/OpenAI | Calibrar formato y estilo del output |

**Regla de oro:** Estos frameworks son útiles para entrenar el músculo de pensar antes de prompear. **Pero ninguno escala a producción.** Sin Diagnóstico, sin Restricciones explícitas con "porqué", sin Anti-Slop, sin estructura JSON, son chiringuitos pedagógicos.

---

## Sección 3: Los frameworks sistémicos (autorales)

Aquí entra mi obra y la de otros operadores serios del campo. Estos frameworks **sí escalan a producción** porque incluyen los pilares fundamentales (ver Documento 2): Diagnóstico, Restricciones documentadas, Anti-Slop, JSON, modularidad.

### 3.1 — Modelo de Charla V2.1 (Mauricio Ortega, 2025\)

Framework de 7 componentes con Protocolo Anti-Slop integrado. Es el **meta-framework universal** que enseñaré como base operativa en Fase 2\. Cubre:

1. **ROL** — Persona/identidad funcional.  
2. **CONTEXTO** — Información de fondo y datos.  
3. **EJEMPLARES** — Few-Shot con calidad anti-slop.  
4. **OBJETIVO** — Resultado deseado.  
5. **PLAN DE EJECUCIÓN** — Pasos, formato, estilo.  
6. **RESTRICCIONES** — Límites con prohibiciones explícitas Anti-Slop (purple prose, generalidades, etc.).  
7. **DIAGNÓSTICO Y OPTIMIZACIÓN** — Auto-revisión antes de ejecutar.

Su valor diferencial: el **Protocolo Anti-Slop** integrado en los componentes 3, 5 y 6, que bloquea activamente la generación de WorkSlop.

### 3.2 — C.A.S.T. y C.A.S.T-V (Mauricio Ortega, 2024\)

Framework especializado para outputs de **audio (NotebookLM Audio Overviews)** y **video (Video Overviews)**. Cuatro componentes:

- **C** — Clarity & Core Objective (Claridad y Objetivo Central)  
- **A** — Audience & Persona / Voice (Audiencia y Voz)  
- **S** — Style & Structure / Visual Storyboard (Estilo y Estructura)  
- **T** — Targeted Topics & Terms / Visuals (Temas y Visuales Dirigidos)

Su valor: demuestra que los frameworks pueden y deben **especializarse por modalidad de output**. Un framework de texto no aplica idéntico a audio o video.

### 3.3 — SIGNAL V3.0 (Mauricio Ortega, 2026\)

Framework de 8 pilares para **outputs visuales (Slide Decks e Infographics)** con **JSON Cinemático**. Cubre:

- **V**isión, **I**nformación, **E**stilo, **U**suario, **A**notación, **L**ayout (los 6 V-I-S-U-A-L)  
- **D**iagnóstico  
- **C**onfiguración Cinemática & JSON (el pilar diferenciador)

Su valor diferencial: introduce **JSON Prompting cinemático**, que parametriza variables de cámara, luz, encuadre, mood y textura para eliminar la "creatividad" discrecional de la IA en outputs visuales. Convierte al estudiante de pasajero (acepta lo que llegue) a piloto (instruye con precisión de director de arte).

---

## Sección 4: Las metodologías de research académico

Aquí están las técnicas con respaldo académico que el campo ha consolidado. Cada una nació de un paper, no de un blog post. Conocerlas a nivel conceptual es obligatorio para cualquier Ingeniero de Contexto serio. Las técnicas detalladas están en el Documento 3\.

### 4.1 — DSPy (Stanford NLP, 2023\)

**Creadores:** Omar Khattab y equipo Stanford NLP.

**Idea central:** Dejar de escribir prompts manualmente para empezar a **declararlos como programas**. Defines firmas (input → output) y módulos (`Predict`, `ChainOfThought`, `ReAct`), y el sistema optimiza automáticamente los prompts mediante algoritmos.

**Valor diferencial:** Es el salto de "prompt engineering" a "prompt programming". Cuando la calidad importa más que la velocidad de iteración, DSPy es el camino.

**Limitación:** Curva de aprendizaje empinada y requiere infraestructura técnica (Python, evals, datasets).

### 4.2 — Medprompt (Microsoft Research, 2023\)

**Creadores:** Microsoft Research.

**Idea central:** Composición sistemática de tres técnicas:

1. **Dynamic Few-Shot Selection** — selección de ejemplos por similitud semántica.  
2. **Self-Generated Chain-of-Thought** — razonamiento generado por la propia IA.  
3. **Choice Shuffle Ensembling** — promediar respuestas para eliminar sesgos posicionales.

**Valor diferencial:** Demuestra que **combinar técnicas sistemáticamente bate especialización**. Medprompt batió modelos médicos especializados sin entrenamiento específico.

### 4.3 — Constitutional AI / CAI (Anthropic, 2022\)

**Creadores:** Yuntao Bai y equipo Anthropic.

**Idea central:** En lugar de dar reglas individuales, defines una **constitución** (conjunto de principios) y el modelo se **auto-evalúa y auto-corrige** contra ellos.

**Valor diferencial:** Es la filosofía detrás del entrenamiento de Claude. Aplicable a cualquier skill o asistente que necesite mantener coherencia ética/operativa a lo largo de miles de interacciones.

### 4.4 — Chain-of-Thought y familia (Google Research, 2022+)

**Creadores:** Jason Wei y equipo Google Research.

**Idea central:** Forzar al modelo a **descomponer problemas complejos en pasos lógicos intermedios** antes de dar la respuesta final.

**Valor diferencial:** Mejora drásticamente el rendimiento en razonamiento simbólico, matemático y lógico. Es la técnica fundacional sobre la cual se construyen Self-Consistency, Tree-of-Thought, Skeleton-of-Thought y Plan-and-Solve.

### 4.5 — System 2 Attention / S2A (Meta AI, 2023\)

**Creadores:** Meta AI.

**Idea central:** Pedirle al modelo que **primero reescriba el prompt** eliminando información irrelevante o sesgada antes de intentar responder, simulando el "Sistema 2" (pensamiento deliberado) de los humanos.

**Valor diferencial:** Mitiga prompt poisoning, sesgos posicionales y context overflow. Útil cuando el prompt entra contaminado por contexto previo.

### 4.6 — Skeleton-of-Thought / SoT (Microsoft Research, 2023\)

**Creadores:** Microsoft Research.

**Idea central:** El prompt se diseña para que la IA **primero genere un esqueleto (índice)** y luego **complete los puntos en paralelo o secuencia organizada**.

**Valor diferencial:** Reduce latencia y mejora la estructura en outputs largos. Útil para reportes, documentos extensos, presentaciones.

### 4.7 — Prompt Tuning (Google Research, 2021\)

**Creadores:** Google Research.

**Idea central:** "Soft prompting": en lugar de texto, se entrenan **vectores específicos (tokens virtuales)** que se añaden al inicio del prompt para condicionar el comportamiento del modelo sin reentrenarlo por completo.

**Nota de VIRGILIO:** Es técnica de ML/MLOps, no de Context Engineering puro. La menciono como vecino conceptual; no la enseño operativamente. El estudiante que necesite Prompt Tuning ya está en otra liga.

### 4.8 — Metaprompting con XML (Anthropic)

**Creadores:** Anthropic.

**Idea central:** Estructurar instrucciones con **etiquetas XML** (`<context>`, `<instructions>`, `<examples>`) para maximizar la capacidad del modelo de separar componentes y maximizar la ventana de contexto.

**Valor diferencial:** Especialmente potente con Claude (que fue entrenado con XML). Para casos donde necesitas que el modelo distinga claramente entre datos, instrucciones y ejemplos.

---

## Sección 5: Los marcos corporativos de aplicación

Estos no son técnicas de prompting — son **taxonomías de casos de uso** publicadas por consultoras y útiles para mapear oportunidades en una organización.

### 5.1 — The GenAI Framework / 4Cs (McKinsey & Company)

Clasifica casos de uso corporativos en cuatro categorías:

- **Concision** — Resumen, síntesis, compresión de información.  
- **Creative content** — Generación de contenido (marketing, copy, ideación).  
- **Coding** — Asistencia en programación, debugging, documentación.  
- **Customer Engagement** — Chatbots, soporte, ventas asistidas.

Útil para hacer **assessment de oportunidades** en una empresa antes de elegir qué automatizar primero.

### 5.2 — Marcos análogos de BCG, Bain, Deloitte

Cada gran consultora tiene su versión. Todos comparten la misma lógica: clasificar → priorizar por ROI → pilotear → escalar. Conócelos como referencia, no como dogma.

---

## Sección 6: La cadena de valor del ecosistema

Para que el estudiante entienda dónde encaja cada concepto en el flujo de trabajo profesional, esta es la cadena de valor completa que recorrerá VIRGILIO:

```
PROMPT (instrucción puntual)
   ↓
FRAMEWORK (estructura reutilizable)
   ↓
PLAYBOOK (estrategia de uso para problema específico)
   ↓
SKILL (habilidad empaquetada y portable; antes GEM/GPT/PROJECT)
   ↓
SISTEMA MULTI-AGENTE / RAG (capacidades extendidas)
   ↓
WORKFLOW AUTOMATION (integración con herramientas)
   ↓
LLMOps (evaluación, optimización, governance)
   ↓
NEGOCIO (ROI medible y escalable)
```

Cada eslabón **contiene** al anterior. No hay sistema sin skill. No hay skill sin playbook. No hay playbook sin framework. No hay framework sin prompt fundacional.

**Quien intenta saltarse eslabones produce castillos de naipes.** Las 6 fases de VIRGILIO recorren esta cadena en orden, sin atajos.

---

## Sección 7: Reglas operativas que extraigo de este Marco

Antes de que entres a la Fase 1 (Fundar), internaliza estas 5 reglas operativas que se desprenden del Marco Conceptual:

1. **Los frameworks tácticos (APE, RTAC) son entrenamiento, no producción.** Sirven para empezar a pensar; no para escalar.  
     
2. **El research académico es tu fuente de verdad, no los blog posts.** Cuando una técnica viene de un paper (CoT, ReAct, DSPy), tiene rigor; cuando viene de "10 prompts que cambiaron mi vida", probablemente es repackaging.  
     
3. **Cada modelo tiene su gramática óptima.** Claude responde mejor a XML. Los modelos GPT de OpenAI, a Markdown. Gemini a few-shot largo. Tratar todos los modelos como intercambiables es error de novato disfrazado de experiencia.  
     
4. **El cambio de era ya pasó: estamos en Context Engineering.** El prompt es solo el componente más visible del contexto. La maestría está en arquitectar el contexto completo: instrucciones \+ datos \+ ejemplos \+ restricciones \+ memoria \+ herramientas.  
     
5. **Las herramientas mutan; los patrones permanecen.** Aprende el patrón "orquestación multi-agente", no "CrewAI". Aprende "RAG con re-ranking", no "Pinecone v3.4". Tu inversión cognitiva debe ser en la capa permanente.

---

## Cierre del Documento 0

Este es el mapa del territorio. No es exhaustivo — es ejecutivo. Si te sientes perdido en la lista de nombres, tranquilo: en las siguientes fases vamos a desarrollar cada uno con la profundidad operativa que merece. Por ahora, lo único que necesitas retener es:

- **Hubo 3 eras del campo.** Estás operando en la tercera (Context Engineering).  
- **Hay frameworks tácticos y frameworks sistémicos.** Los segundos escalan; los primeros entrenan.  
- **Las metodologías de research académico son tu canon.** No las leerás todas, pero conocerlas separa al profesional del aficionado.  
- **La cadena de valor tiene 7 eslabones.** Las 6 fases del tutor las recorren en orden.

Cuando estés listo, abrimos la Fase 1: **FUNDAR**.

---

*Documento 0 — Marco Conceptual VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*  
