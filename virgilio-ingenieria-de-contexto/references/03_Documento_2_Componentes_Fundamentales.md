# Documento 2: Los Componentes Fundamentales

**Los 9 pilares técnicos que todo Ingeniero de Contexto debe dominar antes de escalar**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Propósito de este documento:** Soy VIRGILIO. Este es el documento más denso y más importante del tutor. Si las técnicas avanzadas (Documento 3\) son la cocina sofisticada, los componentes fundamentales son **el conocimiento de los ingredientes**. Sin ellos, todo lo demás es teatro.

Aquí están los 9 conceptos que separan al usuario casual del Ingeniero de Contexto. **No son opcionales. No son ampliables.** Son el canon mínimo. Cualquier framework, técnica, skill o sistema que construyas más adelante se apoyará en estos 9 pilares.

Antes de cada componente, te doy la **definición oficial del Glosario** (1-2 líneas, esa es la versión que debes memorizar). Después, te explico el componente con la profundidad operativa que necesita un profesional.

---

## Componente 1: Anatomía de un Prompt

> **Glosario oficial:** Estructura mínima que todo prompt operativo debe contener. Sin uno de los 6 elementos, el modelo rellenará el hueco con lo más probable, no con lo correcto.

### Los 6 elementos universales

Todo prompt que aspire a producir outputs reproducibles debe contener estos 6 elementos. Faltarán algunos en prompts simples — y eso está bien para iteraciones rápidas. Pero en producción, **los 6 son obligatorios**:

1. **ROL** — Identidad funcional del modelo. *Quién* debe ser para responder.  
2. **CONTEXTO** — Información de fondo, datos, situación que debe entender.  
3. **TAREA** — Qué debe hacer concretamente.  
4. **RESTRICCIONES** — Qué NO debe hacer. Límites operativos.  
5. **EJEMPLOS** — Few-shot que calibran formato, estilo, profundidad.  
6. **FORMATO DE SALIDA** — Cómo debe estructurar su respuesta.

### La regla operativa

> **Si dejas un elemento en blanco, el modelo lo rellena con el promedio del internet.**  
>   
> Si no defines ROL → asume "asistente útil genérico". Si no defines RESTRICCIONES → genera lo más probable, no lo correcto. Si no defines FORMATO DE SALIDA → te da prosa libre que no se integra a ningún sistema posterior.

### Errores típicos de novatos

- Confundir "instrucción larga" con "anatomía completa". Un prompt de 500 palabras puede no tener Restricciones explícitas.  
- Asumir que el modelo "infiere" lo que falta. Infiere, sí — pero infiere lo más probable, no lo correcto.

---

## Componente 2: La Triada de Mensajes

> **Glosario oficial:** Los tres tipos de mensaje en una conversación con un LLM. System define identidad y reglas; User entrega la tarea; Assistant es el output. Confundirlos genera prompts frágiles.

### Los tres roles

Toda conversación con un LLM moderno (GPT, Claude, Gemini) tiene tres tipos de mensajes:

| Rol | Función | Permanencia |
| :---- | :---- | :---- |
| **System** | Define identidad, reglas, restricciones. La "constitución" de la sesión. | Persistente durante toda la sesión. |
| **User** | La tarea concreta que el humano pide en cada turno. | Aporta contexto turno a turno. |
| **Assistant** | La respuesta del modelo. | Queda en el historial. |

### Por qué importa la distinción

- **El System Prompt es código de producción.** Define el comportamiento de la sesión. Cambiarlo en caliente rompe el contrato con el usuario.  
- **El User Prompt es parametrización.** Cambia turno a turno; debe ser conciso y específico.  
- **El Assistant Prompt es output auditable.** Lo que el modelo respondió queda como evidencia.

### El error frecuente

Meter en el User Prompt lo que debería ir en el System Prompt. Resultado: cada nueva conversación reinventa la identidad del asistente. Se llama "context drift" y es la causa raíz del 30% de los asistentes (GEMs, GPTs, skills) incoherentes.

> **Regla operativa:** Si una instrucción debe aplicar a TODA conversación con este asistente → System Prompt. Si aplica solo a este turno → User Prompt.

---

## Componente 3: Context Window

> **Glosario oficial:** Cantidad máxima de tokens que el modelo puede procesar simultáneamente entre input y output. Es el recurso más caro de cualquier sesión: gastarlo mal es la causa raíz del 80% de los outputs mediocres.

### Qué es y qué NO es

El Context Window **NO es memoria persistente**. Es el "espacio de trabajo" temporal del modelo durante una sola sesión. Cuando la sesión termina, el contexto se descarta. Cuando el contexto se llena, el modelo empieza a "olvidar" la información más vieja (típicamente con técnicas como sliding window o truncation).

### Tamaños típicos en 2026

- **Modelos small/fast:** 32K-128K tokens.  
- **Modelos mid:** 128K-200K tokens.  
- **Modelos large/long-context:** 1M-2M tokens (las versiones de contexto largo de Gemini, Claude y GPT; la cifra exacta cambia con cada modelo: verifícala en su documentación oficial).

### Por qué es el recurso más caro

- **Costo computacional:** procesar 1M tokens es \~30x más caro que procesar 100K.  
- **Latencia:** más contexto \= más tiempo de inferencia.  
- **Atención degradada:** los modelos prestan más atención al inicio y al final del contexto que al medio (efecto "lost in the middle").

### Reglas operativas

1. **Trata el context window como presupuesto.** Cada token gastado en relleno es un token robado al contenido útil.  
2. **Pon lo crítico al inicio o al final** del contexto, nunca enterrado en el medio.  
3. **Para sesiones largas, usa summary buffers** (resúmenes intermedios que reemplazan historial verboso).  
4. **Si tu prompt no cabe en el context window, no es un buen prompt — es un mal arquitectura de información.**

---

## Componente 4: Tokenización

> **Glosario oficial:** Proceso por el cual el modelo divide texto en unidades mínimas procesables (tokens), que típicamente equivalen a 0.75 palabras en español. Determina costo, latencia y a veces comportamiento del modelo.

### Qué es un token

Un token NO es una palabra. Es la unidad mínima en que el modelo lee texto. Puede ser una palabra completa, parte de una palabra, un signo de puntuación o incluso un carácter individual.

**Equivalencias aproximadas:**

- 1 token ≈ 0.75 palabras en inglés.  
- 1 token ≈ 0.5-0.6 palabras en español (el español es más "denso" en tokens por la conjugación verbal y los acentos).  
- 1 token ≈ \~4 caracteres en promedio.

### Por qué importa

1. **Costo:** los modelos cobran por token. Un prompt en español es más caro que el mismo prompt en inglés (típicamente 30-50% más).  
2. **Latencia:** más tokens \= más tiempo de generación.  
3. **Comportamiento:** los modelos tienen sesgos por tokenización. Una palabra rara en español puede tokenizarse mal y producir resultados inesperados.

### Reglas operativas

1. **Mide tus prompts en tokens, no en caracteres.** Usa el tokenizer oficial del modelo que estés usando (OpenAI tiene `tiktoken`, Anthropic tiene su propio tokenizer).  
2. **Para pruebas masivas, considera prompts en inglés.** No es discriminación lingüística: es economía operativa. El System Prompt puede estar en inglés y el User Prompt en español, si el caso lo permite.  
3. **Evita repetir información.** Cada repetición es token gastado.

---

## Componente 5: Parámetros de Generación

> **Glosario oficial:** Variables que controlan la "personalidad estadística" del output. Temperature controla aleatoriedad; top-p y top-k controlan el universo de tokens elegibles; seed permite reproducibilidad.

### Los parámetros clave

| Parámetro | Rango típico | Qué controla | Cuándo bajarlo / subirlo |
| :---- | :---- | :---- | :---- |
| **Temperature** | 0.0 \- 2.0 | Aleatoriedad. 0 \= determinista; 2 \= creativo/caótico. | Tareas técnicas → bajo (0.0-0.3). Creatividad → alto (0.7-1.2). |
| **Top-p (nucleus)** | 0.0 \- 1.0 | Universo de tokens elegibles por probabilidad acumulada. | Cuando temperature no basta y necesitas restringir más. |
| **Top-k** | 1 \- 100+ | Número fijo de tokens candidatos en cada paso. | Casos muy específicos (raramente se ajusta). |
| **Max\_tokens** | 1 \- context\_window | Longitud máxima del output. | Siempre debe estar definido. Sin esto, el modelo puede divagar. |
| **Frequency\_penalty** | \-2.0 \- 2.0 | Penaliza tokens repetidos. | Subir cuando el modelo se repite. |
| **Presence\_penalty** | \-2.0 \- 2.0 | Penaliza tokens ya usados, incentiva variedad. | Subir cuando quieres más variedad temática. |
| **Seed** | Cualquier int | Permite reproducibilidad si todo lo demás es igual. | Imprescindible para tests A/B y debugging. |

### Reglas operativas

1. **Para tareas deterministas (datos, formato, código) → temperature 0.0-0.3.** El modelo debe ser predecible.  
2. **Para tareas creativas → temperature 0.7-1.2.** Permite variabilidad sin caer en caos.  
3. **Nunca uses temperature alta sin haber probado primero con baja.** Es regla anti-debugging: si tu prompt funciona a temperature 0, sabes que la lógica está bien y puedes subirla. Si solo funciona "a veces" con temperature alta, no sabes qué está fallando.  
4. **Define max\_tokens siempre.** Output sin límite \= output que puede consumir todo tu context window.  
5. **Usa seed en producción.** Sin seed, no puedes reproducir bugs ni hacer evals confiables.

### Error típico

Tratar la temperature como "creatividad". No lo es. Es **aleatoriedad estadística**. Un prompt mal estructurado con temperature alta no es "más creativo": es más caótico.

---

## Componente 6: JSON Prompting

> **Glosario oficial:** Técnica de estructuración que convierte instrucciones de texto libre en objetos parseables. Aísla variables, fuerza coherencia y permite modificar un parámetro sin reescribir el prompt completo.

### Qué es y qué resuelve

JSON Prompting es la técnica de **estructurar instrucciones (input) y/o salidas (output) como objetos JSON** en lugar de texto libre.

Resuelve tres problemas operativos:

1. **Aislamiento de variables.** El color del fondo no "sangra" sobre el sujeto. Los adjetivos van al campo correcto, no flotan en el texto.  
2. **Reproducibilidad.** Un `style_seed` o `reference_id` compartido garantiza coherencia entre múltiples generaciones.  
3. **Iteración quirúrgica.** Cambiar un parámetro modifica solo esa variable. El resto permanece intacto. Una revisión completa pasa de 30 minutos a 30 segundos.

### Cuándo usarlo (input)

- Prompts complejos con muchas variables (ej: SIGNAL V3.0 Pilar C).  
- Sistemas que se integrarán por API.  
- Casos donde la coherencia entre múltiples outputs es crítica (decks, series, secuencias).

### Cuándo usarlo (output)

- **SIEMPRE que el output deba consumirse por código posterior.** Un dashboard, un workflow automation, una integración API.  
- Cuando el formato debe ser estable a lo largo de cientos de generaciones.

### Ejemplo mínimo

**Mal (texto libre):**

```
"Genera una respuesta sobre el clima de Bogotá hoy, con temperatura, condiciones y recomendación."
```

**Bien (JSON output):**

```json
{
  "ciudad": "Bogotá",
  "fecha": "2026-05-02",
  "temperatura_celsius": 14,
  "condiciones": "parcialmente nublado",
  "recomendacion": "abrigo ligero"
}
```

### Reglas operativas

1. **Si el output va a ser leído por humano → texto libre OK.** Si va a ser leído por código → JSON obligatorio.  
2. **Para forzar JSON parseable, usa librerías especializadas:** Outlines, Instructor (Python), BAML, o el `response_format` nativo de OpenAI/Anthropic.  
3. **Siempre define el schema esperado en el prompt.** No le pidas al modelo "responde en JSON"; muéstrale exactamente qué estructura esperas.

---

## Componente 7: Anatomía Universal de un Framework

> **Glosario oficial:** Conjunto mínimo de pilares que cualquier metodología de prompting debe definir para ser un framework operativo, no una checklist suelta. Permite evaluar cualquier framework — APE, RTAC, V2.1, C.A.S.T, SIGNAL, futuros — bajo el mismo criterio.

### Por qué necesitas este componente

El mercado está saturado de "frameworks de prompts". Algunos son metodologías serias; la mayoría son **listas de chequeo disfrazadas de framework**. Sin un criterio de evaluación universal, terminas memorizando marcas en lugar de entender la abstracción.

Esta es la rejilla que VIRGILIO te enseña a aplicar a CUALQUIER framework — los que ya existen y los que tú vas a diseñar:

### Los 7 pilares mínimos de un framework

Para que una metodología sea considerada un framework operativo (no solo una checklist), debe definir explícitamente:

1. **IDENTIDAD** — Quién es el modelo. Rol funcional, no teatral.  
2. **CONTEXTO** — Qué información necesita procesar. Incluye datos, situación, antecedentes.  
3. **OBJETIVO** — Qué resultado debe producir. Medible y específico.  
4. **INSTRUCCIONES** — Cómo debe ejecutar la tarea. Pasos, formato, estilo.  
5. **RESTRICCIONES** — Qué NO debe hacer. Con "porqué" documentado.  
6. **FORMATO/SALIDA** — Cómo debe estructurar su respuesta. Idealmente parseable.  
7. **DIAGNÓSTICO/AUDITORÍA** — Cómo se valida la calidad antes de ejecutar (auto-revisión) y después (evals).

### Aplicación: evaluando frameworks existentes

| Framework | ¿Identidad? | ¿Contexto? | ¿Objetivo? | ¿Instrucciones? | ¿Restricciones? | ¿Formato? | ¿Diagnóstico? |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **APE** | Implícita | ❌ | ✅ Purpose | Implícitas | ❌ | ❌ | ❌ |
| **R-TAC** | ✅ Role | ✅ Context | ❌ Implícito | Implícitas | ❌ | ❌ | ❌ |
| **GREAT** | ✅ Role | Implícito | ✅ Goal | ✅ Examples | ❌ | ❌ | ❌ |
| **PARE** | ❌ | ✅ Prime | Implícito | ✅ Assert | ❌ | ❌ | ✅ Evaluate |
| **Modelo Charla V2.1** | ✅ | ✅ | ✅ | ✅ Plan | ✅ | ✅ | ✅ |
| **C.A.S.T** | ✅ Persona | ✅ | ✅ | ✅ Style | Implícitas | ✅ | ❌ |
| **SIGNAL V3.0** | ✅ Usuario | ✅ Información | ✅ Visión | ✅ Layout | ✅ | ✅ JSON | ✅ |

### Lectura del cuadro

- **APE, R-TAC, GREAT, PARE** son frameworks **tácticos** (entrada al campo). Útiles para entrenar el músculo. Insuficientes para producción.  
- **Modelo de Charla V2.1, SIGNAL V3.0** son frameworks **sistémicos** (escalan a producción). Tienen los 7 pilares cubiertos.  
- **C.A.S.T** es framework **especializado** (audio/video). Cubre los pilares core pero no incluye Diagnóstico explícito.

### Regla operativa

> **Cuando diseñes tu propio framework (Proyecto Final "EL FUEGO ENTREGADO"), debe pasar el test de los 7 pilares.** Si te falta uno, no es framework — es checklist con nombre bonito.

---

## Componente 8: Taxonomía del Slop

> **Glosario oficial:** Clasificación de los modos típicos en que un output de IA falla manteniendo apariencia profesional. Reconocerlos a tiempo es la diferencia entre productionizar valor y propagar basura pulida.

### Los 4 tipos de Slop

#### 1\. WorkSlop

**Qué es:** Contenido generado por IA en entornos laborales que **parece profesional y pulido**, pero carece de sustancia, contexto específico o valor real para avanzar la tarea.

**Cómo se ve:** Un correo que dice mucho y no dice nada. Un informe con bullets perfectos pero sin insight. Una presentación con diseño impecable y mensaje vacío.

**Síntoma diagnóstico:** Si quitas cualquier párrafo, el documento sigue funcionando igual. Si reemplazas el tema por otro, el texto sigue siendo "aplicable".

**Causa raíz:** Prompts vagos sin Restricciones explícitas \+ falta de Test de Unicidad.

#### 2\. AI Slop

**Qué es:** Contenido **genérico, repetitivo y sin diferenciación** real. La inundación de salidas que podrían venir de cualquier IA con cualquier prompt.

**Cómo se ve:** Posts de LinkedIn que empiezan con "En el dinámico mundo de hoy". Artículos que usan "sinergias" y "cambio de paradigma". Imágenes generadas con la misma estética chillona genérica.

**Síntoma diagnóstico:** El output es indistinguible de otros 1000 outputs en el mismo nicho.

**Causa raíz:** Prompts sin Identidad funcional, sin Restricciones Anti-Slop, sin huella autoral.

#### 3\. Hallucination Slop

**Qué es:** Datos, citas, estadísticas o referencias **inventadas con tono confiado**. El modelo no dice "no sé" — completa con lo más probable.

**Cómo se ve:** Citas de papers que no existen. Estadísticas con decimales falsos. Personajes históricos atribuyendo frases que nunca dijeron.

**Síntoma diagnóstico:** Cuando intentas verificar la fuente, no existe o dice algo distinto.

**Causa raíz:** Falta de grounding. El modelo opera desde su conocimiento paramétrico sin anclaje en fuentes verificables.

#### 4\. Coherence Slop

**Qué es:** Inconsistencias internas en el output. **El modelo se contradice a sí mismo** dentro del mismo documento o conversación.

**Cómo se ve:** Fase 1 del documento dice "X es la mejor opción". Fase 3 del mismo documento dice "X tiene serias limitaciones que la descartan". Sin transición lógica.

**Síntoma diagnóstico:** Lecturas atentas detectan contradicciones que el modelo no reconoce como tales.

**Causa raíz:** Context window saturado, falta de Diagnóstico, prompts sin estructura coherente entre secciones.

### El Test de Unicidad: el detector universal

> **Si tu output puede salir de cualquier IA con cualquier prompt razonable, es Slop.**  
>   
> Aplica este test antes de productionizar cualquier prompt. Si el output no es **único, anclado en tu contexto, con tu firma operativa**, no construiste un prompt — produjiste WorkSlop pulido.

### Reglas operativas

1. **El Slop no se "edita después" — se previene en el prompt.** Reglas Anti-Slop explícitas en el componente Restricciones.  
2. **WorkSlop y AI Slop se previenen con Restricciones activas.** Hallucination Slop se previene con grounding. Coherence Slop se previene con Diagnóstico.  
3. **El checklist Send-Ready es obligatorio antes de publicar.** Sin excepciones.

---

## Componente 9: Grounding vs Alucinación

> **Glosario oficial:** Distinción entre outputs anclados en fuentes verificables y outputs generados desde el conocimiento paramétrico del modelo. El grounding (vía RAG, citas obligatorias, knowledge base) es la única defensa estructural contra alucinaciones.

### Las dos fuentes del conocimiento de un LLM

Un LLM puede responder desde dos fuentes muy distintas:

#### Conocimiento paramétrico

Lo que el modelo "sabe" porque fue entrenado con esos datos. **Es estadística, no verdad.** El modelo no tiene memoria episódica de los datos de entrenamiento — tiene patrones estadísticos sobre qué tokens siguen a qué otros tokens.

**Limitaciones:**

- Tiene fecha de corte. No conoce eventos posteriores.  
- No puede citar fuentes (no las "recuerda" como tal).  
- Puede alucinar con tono confiado cuando no sabe.

#### Grounding (anclaje en fuentes)

El modelo responde **basado en fuentes que le proporcionas explícitamente** durante la sesión. Pueden ser:

- Documentos en los archivos de referencia de una skill (`references/`), de un Project de Claude o de un agente de Copilot.  
- Resultados de búsqueda web inyectados en el contexto.  
- Bases de datos consultadas vía RAG.  
- Citas y datos provistos en el prompt.

### La tabla operativa

| Característica | Conocimiento Paramétrico | Grounding |
| :---- | :---- | :---- |
| **Fuente** | Entrenamiento del modelo | Documentos provistos en contexto |
| **Verificable** | No (no hay fuente que citar) | Sí (puedes auditar la fuente) |
| **Actualizado** | Hasta fecha de corte | Tan actualizado como tus fuentes |
| **Riesgo de alucinación** | Alto | Bajo (si las fuentes son buenas) |
| **Cuándo usarlo** | Tareas creativas, generación libre | Tareas factuales, datos críticos, compliance |

### La regla operativa fundacional

> **Para cualquier output donde la verdad fáctica importa, exige grounding explícito en el prompt.**  
>   
> "Responde basándote ÚNICAMENTE en los documentos provistos. Si la información no está en los documentos, responde literalmente: 'La información no está disponible en las fuentes provistas.' Cita la sección específica de la fuente para cada afirmación factual."

### Conexión con el resto del tutor

- **Fase 4 (Construir Skills)** se basa fuertemente en grounding via knowledge base.  
- **Fase 5 (Orquestar Sistemas)** introduce RAG (Retrieval Augmented Generation) como patrón formal de grounding a escala.  
- **Fase 6 (Operar)** incluye evals específicos para detectar tasas de alucinación.

---

## Síntesis: cómo se conectan los 9 componentes

Estos 9 componentes no son módulos independientes — forman un **sistema integrado**:

```
ANATOMÍA DE PROMPT (1)
   ↓ se distribuye en
TRIADA DE MENSAJES (2)
   ↓ ocupa el
CONTEXT WINDOW (3)
   ↓ medido en
TOKENS (4)
   ↓ generado bajo
PARÁMETROS (5)
   ↓ idealmente estructurado con
JSON PROMPTING (6)
   ↓ siguiendo la
ANATOMÍA DE FRAMEWORK (7)
   ↓ blindado contra
SLOP (8)
   ↓ y anclado en
GROUNDING (9)
```

Quien domina los 9 componentes tiene la base operativa para escalar a frameworks (Doc 3), playbooks, skills y sistemas. Quien intenta saltarse alguno construye en arena.

---

## Ejercicio de cierre del Documento 2

> **Ejercicio FUNDAR-01:**  
>   
> Toma uno de tus 3 últimos prompts ejecutados en ChatGPT, Claude o Gemini. Aplícale el siguiente diagnóstico:  
> 

> 1. ¿Tiene los 6 elementos de la Anatomía? Marca cada uno.  
> 2. ¿Estaba bien distribuido entre System y User?  
> 3. ¿Cuántos tokens aproximados tenía? (usa tiktoken o estima 0.6 palabras/token).  
> 4. ¿Definiste max\_tokens? ¿Cuál era la temperature?  
> 5. ¿El output se podía parsear como JSON?  
> 6. ¿Pasa el Test de Unicidad?  
> 7. ¿Tenía grounding o operaba desde paramétrico?

>   
> **Rúbrica de auto-evaluación:**  
> 

> - **Pasa cómodo (6-7 sí):** Estás listo para Fase 2\.  
> - **Pasa con observaciones (3-5 sí):** Repasa los componentes que fallaron.  
> - **No pasa (0-2 sí):** No avances aún. Vuelve al componente correspondiente.

---

## Cierre del Documento 2

Estos son los ingredientes. En el Documento 3 te enseño la cocina: cómo combinarlos en flujos de trabajo y técnicas avanzadas que separan al amateur del operador profesional.

Pero la regla es estricta: **no avanzas sin haber dominado los 9 componentes.** Si en el ejercicio FUNDAR-01 fallaste más de 4 puntos, el Documento 3 te va a pasar por encima.

---

*Documento 2 — Componentes Fundamentales VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*

