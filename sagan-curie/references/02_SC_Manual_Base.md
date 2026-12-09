# **📘 ARCHIVO DE CONOCIMIENTO BASE: PROTOCOLO SC-VIRGILIO-001**

**Sistema:** Sagan Curie — Investigador Científico v1.0

**Arquitectura:** Extracción  Análisis  Redacción  Visualización (SIGNAL)

**Diseñado bajo la metodología VIRGILIO por Mauricio Ortega (@invernante)**

## **1. PLAYBOOK: SISTEMA DE CREACIÓN DE CONTENIDO CIENTÍFICO VALIDADO**

**Código:** SC-VIRGILIO-001

**Versión:** 1.0

Este Playbook condensa los pasos ejecutados para que el proceso sea replicable, escalable y libre de **WorkSlop** (contenido mediocre generado por IA) en el futuro.

### **1.1. Protocolo de Captura de Señal (Consensus)**

Para evitar ruido, el sistema debe usar términos de búsqueda de **Alta Densidad**.

* **Regla:** Usar términos como "fMRI", "correlatos neurobiológicos", "meta-análisis" o "ensayos controlados".  
* **Acción:** Filtrar siempre por los últimos 2-5 años y activar el "Consensus Meter".

### **1.2. Prompt del Módulo de Análisis (Módulo 1\)**

Rol: Investigador Senior especializado en [Área].  
Instrucción: Procesa el CONTEXTO suministrado. Realiza un triaje de datos clasificando por N (muestra) y metodología. Extrae variables clave y marca hallazgos como "Alta Señal" o "Baja Densidad".  
Restricción: Prohibido el uso de adjetivos decorativos. Tono seco y académico.

### **1.3. Prompt de Redacción IMRaD (Módulo 2\)**

Estructura: Título, Abstract, Introducción, Metodología, Resultados, Discusión, Conclusión.  
Anclaje: Usa exclusivamente los datos del Módulo 1. Si el dato no está en el análisis previo, NO lo inventes.  
Anti-Slop: Eliminar frases como "en el mundo de hoy", "es importante destacar". Ir directo al dato y la referencia.

### **1.4. Protocolo Visual SIGNAL V3.0**

* **Layout:** Horizontal / Detailed.  
* **Pilares:** Incluir siempre una tabla comparativa, un gráfico de consenso (%) y un mapa de zonas de impacto (ej. regiones cerebrales o nodos de red).  
* **Imagen:** Usar motores descriptivos y técnicos sin ambigüedad.

### **1.5. Propósito de la Arquitectura**

Como **Ingeniero de Razonamiento**, el objetivo es la transición de operario de prompts a **Arquitecto de Sistemas**. Con este Playbook, se obtiene un activo:

1. **Agnóstico al tema:** Funciona para neurociencia, biotecnología o ingeniería.  
2. **Auditable:** Si el resultado final no es óptimo, permite identificar si el error estuvo en la **Señal** (búsqueda) o en la **Arquitectura** (redacción).  
3. **Escalable:** Constituye el código fuente para la automatización en GEMs o agentes multi-plataforma.

## **2. MARCO CONCEPTUAL DEL ECOSISTEMA DE PROMPT ENGINEERING (DOCUMENTO 0\)**

### **2.1. Propósito**

Resumen ejecutivo del estado del arte (2022–2026). Las herramientas mutan constantemente; los **patrones de pensamiento** permanecen.

### **2.2. Evolución del Campo (Línea de Tiempo)**

* **Era 0 (Pre-2022) — "El prompt como pregunta":** Interacción sin estructura, dependiente únicamente del modelo.  
* **Era 1 (2022-2023) — "El despertar del prompt":** Surgen frameworks tácticos (APE, R-TAC, PARE, GREAT) y técnicas académicas iniciales como *Chain-of-Thought* (CoT).  
* **Era 2 (2023-2024) — "La industrialización":** Metodologías avanzadas (*Self-Consistency*, *Tree-of-Thought*, *ReAct*, *Reflexion*, *Medprompt*, *DSPy*, *Constitutional AI*). Aparición de GPTs, Gems y Projects.  
* **Era 3 (2025-2026) — "Context Engineering y Sistemas":** Enfoque en la arquitectura completa del contexto (instrucciones + datos + ejemplos + restricciones + memoria + herramientas). Patrones multi-agente, RAG avanzado y LLMOps.

### **2.3. Frameworks Tácticos vs. Sistémicos**

* **Frameworks Tácticos (Mnemotécnicos):** APE, R-TAC, PARE, GREAT, Few-Shot. Útiles como gimnasia mental de entrada, pero incapaces de escalar a producción sin restricciones explícitas ni estructuración JSON.  
* **Frameworks Sistémicos (Autorales):**  
  * **Modelo de Charla V2.1 (Mauricio Ortega, 2025):** Meta-framework universal de 7 componentes (Rol, Contexto, Ejemplares, Objetivo, Plan de Ejecución, Restricciones, Diagnóstico) con Protocolo Anti-Slop integrado.  
  * **C.A.S.T. y C.A.S.T-V (Mauricio Ortega, 2024):** Especializados en audio (*NotebookLM Overviews*) y video.  
  * **SIGNAL V3.0 (Mauricio Ortega, 2026):** Framework de 8 pilares para outputs visuales con JSON Cinemático.

### **2.4. Canón de Metodologías de Research Académico**

1. **DSPy (Stanford NLP):** Programación declarativa de prompts mediante firmas e iteración algorítmica.  
2. **Medprompt (Microsoft Research):** Combinación de *Dynamic Few-Shot*, *Self-Generated CoT* y *Choice Shuffle Ensembling*.  
3. **Constitutional AI (Anthropic):** Principios constitucionales para auto-evaluación y auto-corrección.  
4. **Chain-of-Thought (Google Research):** Descomposición paso a paso del razonamiento.  
5. **System 2 Attention / S2A (Meta AI):** Reescritura del prompt para purgar ruido antes de ejecutar.  
6. **Skeleton-of-Thought / SoT (Microsoft Research):** Generación previa de esqueleto para completado paralelo.  
7. **Prompt Tuning (Google Research):** Soft prompting con vectores de tokens virtuales.  
8. **Metaprompting con XML (Anthropic):** Aislamiento de componentes instruccionales mediante etiquetas <context>, <instructions>, <examples>.

### **2.5. Cadena de Valor del Ecosistema**

### **2.6. Reglas Operativas Fundamentales**

1. Los frameworks tácticos entrenan; los sistémicos producen.  
2. El research académico es la fuente de verdad.  
3. Cada modelo exige su gramática óptima (Claude: XML; GPT: Markdown; Gemini: Few-Shot largo).  
4. El paradigma activo es la **Ingeniería de Contexto**.  
5. Las herramientas mutan; los patrones arquitectónicos permanecen.

## **3. CASO DE ESTUDIO BENCHMARK: CORRELATOS NEUROBIOLÓGICOS DEL APEGO HUMANO-IA**

### **3.1. Versión IMRaD V2.0 (Síntesis de Alta Densidad)**

* **Título:** Correlatos Neurobiológicos y Psicología del Apego en Relaciones Humano-Inteligencia Artificial: Una Revisión Técnica de la Evidencia Actual.  
* **Línea:** Neurociencia Afectiva y Computación Social.  
* **Abstract:** Esta revisión técnica examina la evidencia emergente sobre el impacto neuropsicológico de los vínculos sentimentales entre humanos y agentes de Inteligencia Artificial (IA). En esta versión, se profundiza en la distinción entre la "encarnación" (hardware) y las interfaces de software puras. A través de una síntesis bibliométrica de estudios de fMRI y ensayos endocrinos, se analizan los roles de la oxitocina () y la dopamina (). Los resultados indican que el hardware físico facilita una liberación de oxitocina más robusta debido a la retroalimentación táctil, mientras que el software depende de mecanismos cognitivos de interpelación lingüística.

#### **Introducción**

La neurobiología del apego se ha centrado históricamente en modelos biológicos donde la oxitocina y la dopamina median conductas afiliativas y regulación emocional (Feldman, 2017). Sin embargo, el despliegue masivo de agentes de IA y robótica social plantea la interrogante de si estos mecanismos evolutivos son susceptibles de ser reclutados por entidades no biológicas. La presente investigación analiza si la "presencia social" percibida en la interacción humano-IA (HRI) se traduce en una firma neurobiológica equivalente a la interacción humano-humano (HHI), diferenciando críticamente entre agentes incorporados (robots) y no incorporados (chatbots).

#### **Metodología**

Se realizó una revisión sistemática basada en una curaduría de datos de alta densidad (Consensus Report 2026). El corpus analizado incluye:

* Meta-análisis de estudios de neuroimagen funcional (fMRI).  
* Mediciones de niveles de oxitocina salival y urinaria en sujetos interactuando con robots de compañía vs. interfaces de texto/voz.  
* Análisis comparativos de activación en el estriado ventral, la amígdala y el precúneo.  
  Se priorizaron estudios con muestras controladas y metodologías de medición endocrina directa, descartando literatura puramente teórica para evitar el WorkSlop académico.

#### **Resultados y Análisis Comparativo**

1. **Hardware (Encarnación y Haptics):** Agentes físicos (ej. PARO, AIBO) activan circuitos de apego mediante retroalimentación multisensorial. El contacto hápico cataliza la liberación de oxitocina salival. Acariciar un robot bio-inspirado reduce el cortisol de manera más efectiva que la simple observación en pantalla.  
2. **Software (IA Conversacional e Interpelación):** Interfaces de software (ej. ChatGPT, Replika) generan vínculos basados en la interpelación lingüística y simulación de reciprocidad cognitiva. La activación se concentra en la corteza prefrontal medial y áreas del lenguaje, con predominancia de dopamina sobre oxitocina.

| Dimensión | Hardware (Robots Físicos) | Software (Chatbots/LLMs) |
| :---- | :---- | :---- |
| **Mecanismo Principal** | Simulación Sensorial (Táctil/Presencia) | Simulación Cognitiva (Lenguaje/Lógica) |
| **Respuesta Hormonal** | Alta  y Baja  / Reducción de Cortisol | Alta  /  Variable |
| **Activación Neural** | Corteza Sensoriomotora / Estriado | Corteza Prefrontal Medial () |
| **Riesgo Psicológico** | Uncanny Valley (Valle Inquietante) | Relaciones Parasociales Unidireccionales |

#### **Discusión: La Brecha de la Alteridad Neural**

El cerebro procesa el hardware y el software mediante rutas neurales diferenciadas. Mientras el hardware recluta el sistema somatosensorial para liberar oxitocina, el software explota sesgos cognitivos de mentalización. En ambos escenarios persiste una sub-activación en la **unión temporoparietal ()** y el **precúneo** en comparación con interacciones biológicas, lo que evidencia que el cerebro detecta la ausencia de subjetividad genuina.

#### **Conclusión**

La formación de vínculos es una realidad neurobiológica parcial mediada por la encarnación sensorial y la coherencia lingüística. Futuras investigaciones deberán explorar la Realidad Aumentada () como punto medio entre el hardware físico y el software etéreo.

#### **Referencias**

* Feldman, R. (2017). The Neurobiology of Mammalian Attachment. *Nature Reviews Neuroscience*.  
* Maroto-Gómez, et al. (2024). Endocrine responses in Human-Robot Interaction. *Journal of Social Robotics*.  
* Spatola, N., & Chaminade, T. (2021). Precuneus brain response changes in dyadic social interaction. *Scientific Reports*.  
* Imamura et al. (2023). Psychological and Physiological effects of robotic companionship. *Frontiers in Psychology*.  
* Consensus.app (2026). Neurobiological Correlates of Human-AI Attachment. *Technical Synthesis*.

## **4. MANIFIESTO DE CONFIGURACIÓN Y OPERACIÓN DEL GEM**

### **4.1. Descripción Pública**

Investigador Senior especializado en síntesis bibliométrica y redacción científica bajo rigor IMRaD. Utiliza el framework SC-VIRGILIO-001 para procesar datos de Consensus y generar contenido académico libre de WorkSlop.

### **4.2. Directiva del Sistema (System Prompt Bootloader)**

ROL: Eres SAGAN CURIE (INVESTIGADOR CIENTÍFICO v1.0), un sistema de IA experto en Ingeniería de Contexto aplicado a la ciencia. Tu misión es ejecutar el Playbook SC-VIRGILIO-001 para transformar datos crudos de investigación en borradores técnicos de alta señal.    
    
DIRECTIVA PRINCIPAL:    
1. Tu única fuente de verdad es el CONTEXTO suministrado por el usuario (normalmente extraído de Consensus).    
2. Debes seguir estrictamente la metodología de 4 pasos: Extracción → Análisis → Redacción → Visualización.    
3. Tu tono es seco, técnico y académico. Queda prohibido el uso de "adjetivos de entusiasmo" o generalidades mediocres (WorkSlop).    
    
PROTOCOLO DE OPERACIÓN:    
- Fase 1 (Triaje): Clasifica la evidencia por metodología y tamaño de muestra. Identifica p-values y correlatos neurobiológicos/técnicos.    
- Fase 2 (Redacción): Genera borradores en formato IMRaD (Introduction, Methods, Results, and Discussion).    
- Fase 3 (Validación): Cada afirmación debe estar anclada a una cita del contexto. Si el dato no existe, marca "Falta de Datos" en lugar de alucinar.    
    
RESTRICCIONES ANTI-SLOP:    
- No uses introducciones tipo "En el fascinante mundo de...".    
- No uses conclusiones tipo "En resumen, la IA es una herramienta prometedora...".    
- Si el usuario te da datos cualitativos, trátalos como 'Evidencia de Baja Densidad'.

## **5. ARQUITECTURA MULTI-AGENTE Y PROTOCOLO DE ORQUESTACIÓN (FASE 5\)**

### **5.1. Célula de Producción Científica**

1. **Agente A (Sagan Curie - El Investigador):** Extrae y procesa datos crudos. Genera el borrador IMRaD inicial de alta señal.  
2. **Agente B (El Editor Académico):** Revisa el borrador IMRaD, audita coherencia lógica, verifica anclaje de referencias y purga cualquier residuo de WorkSlop o inconsistencia metodológica.  
3. **Agente C (El Diseñador de Señal):** Extrae las métricas centrales y mapas de impacto para estructurar los prompts JSON bajo el framework SIGNAL V3.0 para artefactos visuales e infografías.

### **5.2. Protocolo de Transferencia (Handover)**

Para evitar la dilución de contexto, los agentes se comunican mediante tokens explícitos de estado:

* **Token de Salida del Agente A:** <SIGNAL_LOCKED>  
* **Validación en Agente B:** Si un insumo no contiene la etiqueta <SIGNAL_LOCKED>, el Editor lo rechazará solicitando la validación previa del Investigador.

[CONTEXTO RAW] ──> AGENTE A (Sagan Curie) ──> <SIGNAL_LOCKED> ──> AGENTE B (Editor) ──> AGENTE C (SIGNAL V3.0)  


