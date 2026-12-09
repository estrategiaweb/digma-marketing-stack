# Documento 4: Buenas Prácticas, Errores Comunes y "EL FUEGO ENTREGADO"

**Las 10 Reglas de Oro \+ 15 Errores Críticos \+ Proyecto Final**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Propósito de este documento:** Soy VIRGILIO. Si los Documentos 0, 2 y 3 te dieron mapa, ingredientes y técnicas, este documento te da **sabiduría operativa**. Lo que diferencia al senior del intermedio: las reglas que aplica por reflejo y los errores que ya no comete porque los pagó caro.

Este documento se divide en tres secciones:

- **Sección A — Las 10 Reglas de Oro:** los hábitos del profesional.  
- **Sección B — Los 15 Errores Críticos (12 generales \+ 3 LATAM):** las trampas que separan al amateur del operador.  
- **Sección C — "EL FUEGO ENTREGADO":** el rito de paso. El proyecto final que demuestra dominio integrado de las 6 fases.

---

# SECCIÓN A: LAS 10 REGLAS DE ORO DE VIRGILIO

Estas no son consejos. Son **principios operativos no negociables** del Ingeniero de Contexto profesional. Si no los aplicas por reflejo, no eres profesional — eres aficionado con tono profesional.

---

## Regla 1: Diseña por el output, no por el prompt

Antes de escribir una sola línea de instrucción, define exactamente cómo se ve el output ideal: estructura, longitud, formato, criterios de aprobación.

**El prompt es ingeniería inversa desde ese output.**

Quien empieza por el prompt diseña a ciegas. Quien empieza por el output sabe a dónde va.

**Aplicación práctica:** Antes de escribir el prompt, escribe (o esboza) el output que esperas. Define qué secciones tendría, qué longitud, qué tono, qué formato. Luego construye el prompt para que produzca eso.

---

## Regla 2: Versiona todo prompt que entre en producción

Sin nomenclatura semántica, changelog auditable y tagging por caso de uso, el conocimiento institucional se evapora con cada rotación de personal.

**Aplicación práctica:**

- Nomenclatura: `nombre_v[major].[minor].[patch]_[etiqueta]`.  
- Changelog por cada cambio: qué cambió, por qué, quién, resultados.  
- Tags: `#email`, `#cliente-corporativo`, `#latam`, `#anti-slop`.  
- Repositorio centralizado (Git ideal, Sheets aceptable).

---

## Regla 3: Aplica el Test de Unicidad antes de productionizar

Si tu output puede salir de cualquier IA con cualquier prompt razonable, no construiste un prompt — produjiste **WorkSlop pulido**.

**La unicidad operativa es el criterio binario de calidad.** No pasa el test → no entra en producción.

**Aplicación práctica:** Antes de publicar, ejecuta el mismo prompt en otra IA con instrucción genérica del estilo *"haz esto"*. Si los outputs son indistinguibles, tu prompt no aporta valor único.

---

## Regla 4: Trata el system prompt como código de producción

Eso significa:

- **Code review** por un par antes de deployar.  
- **Testing** con casos de borde antes de publicar.  
- **Deprecation planificada** cuando se reemplaza (no eliminación silenciosa).  
- **Nunca editar en caliente** un prompt que está en uso por otros.

Si tu equipo no haría eso con código Python, no debería hacerlo con prompts.

**Aplicación práctica:** Si trabajas en equipo, establece un proceso formal de aprobación para cambios en system prompts. Si trabajas solo, sé tu propio code reviewer: documenta los cambios, espera 24h antes de aplicarlos, prueba antes de publicar.

---

## Regla 5: Mide la calidad operativamente, jamás "a ojo"

Define métricas: precisión, formato válido, latencia, costo, tasa de alucinación, tasa de aceptación humana.

Corre evals con n suficiente. Mantén variables controladas.

**"Suena mejor" y "siento que mejoró" no son métricas — son sesgos de confirmación con disfraz profesional.**

**Aplicación práctica:** Para cada prompt en producción, define al menos 3 métricas con threshold de aceptación. Sin métricas, no hay forma de saber si tu "iteración" mejoró algo o solo cambió cosas.

---

## Regla 6: Documenta el "porqué" de cada restricción

No basta con `PROHIBIDO usar emojis`.

Anota: `PROHIBIDO usar emojis (causa: cliente regulado del sector financiero, política de comunicación formal aplicada en abril 2026, ver doc compliance_v3.2)`.

Sin la lógica detrás, en 6 meses alguien lo eliminará "por limpieza" y romperá el sistema.

**Aplicación práctica:** Toda prohibición lleva paréntesis con causa, fecha y referencia documental. Si no puedes justificar la prohibición, no debería estar.

---

## Regla 7: Itera quirúrgicamente, una variable por vez

Cambiar JSON → cambiar tono → cambiar formato simultáneamente impide saber qué movió la aguja.

La iteración profesional es **método científico aplicado**: hipótesis → variable aislada → medición → conclusión.

Reescribir todo es alquimia.

**Aplicación práctica:** Cada iteración cambia exactamente UNA variable. Documenta el cambio, mide el impacto, decide si se mantiene. Si no puedes aislar la variable, el problema no está suficientemente entendido.

---

## Regla 8: Trabaja con grounding por defecto

Citas obligatorias, fuentes verificables, knowledge base anclada.

**La alucinación se previene estructuralmente** (RAG, citas obligatorias en el prompt, grounding documents), no se "espera que no pase". Esperar es la postura del pasajero.

**Aplicación práctica:** En cualquier output factual, exige al modelo: *"Para cada afirmación verificable, cita la fuente específica de la knowledge base. Si la información no está en las fuentes provistas, responde literalmente: 'La información no está disponible en las fuentes provistas.'"*

---

## Regla 9: Construye evals antes que prompts complejos

Los evals son el contrato del prompt.

Si no puedes escribir 5 ejemplos input-output que definan éxito antes de empezar, **el prompt no está listo para construirse** — el problema no está suficientemente entendido.

**Aplicación práctica:** Antes de escribir el prompt, escribe 5-10 pares (input → output esperado). Si te cuesta producirlos, define mejor el problema. Si los produces fácil, ya tienes la base de tus evals.

---

## Regla 10: Aplica auditoría Anti-Slop pre-publicación

Checklist Send-Ready obligatorio: verificación de sustancia por sección, prohibición activa de purple prose, eliminación de generalidades, validación de Test de Unicidad.

Si una sección no pasa, no se publica. **Sin excepciones.**

**Aplicación práctica:** Pega el checklist Send-Ready (Doc 3, Flujo 8\) como sticky note virtual. Cada output pasa por esos 7 puntos antes de salir.

---

# SECCIÓN B: LOS 15 ERRORES CRÍTICOS

## Subsección B1: 12 Errores Generales

Estos son los errores que VIRGILIO ha visto cometer cien veces. Si te suenan familiares, no es coincidencia — son las trampas estándar del campo.

---

### Error 1: Confundir prompt largo con prompt bueno

Llenar la ventana de contexto con instrucciones contradictorias creyendo que "más es mejor". El modelo no premia volumen; **premia coherencia y jerarquía**.

**Síntoma:** Prompts de 800 palabras que producen outputs peores que prompts de 200\.

**Fix:** Aplica el principio de Skeleton-of-Thought al prompt mismo. Estructura clara \> longitud.

---

### Error 2: Asumir que el modelo "entendió"

El modelo respondió con coherencia gramatical superficial — pero **coherencia gramatical ≠ comprensión semántica**. Sin validación explícita, el sesgo de confirmación hace el resto.

**Síntoma:** Respuestas que suenan bien pero, leídas con atención, no responden la pregunta real.

**Fix:** Pídele al modelo que parafrasee la tarea antes de ejecutarla. Si parafrasea mal, no entendió.

---

### Error 3: No definir formato de salida

Output libre \= output que no se puede integrar a ningún flujo posterior.

**Síntoma:** Cada vez que ejecutas el prompt, el formato cambia. Imposible automatizar.

**Fix:** Define formato explícito (JSON, Markdown con secciones específicas, lista numerada, etc.). Provee ejemplo del formato exacto.

---

### Error 4: Telephone game IA→IA sin curar

Pegar el output de una IA como prompt de otra sin auditoría intermedia. **WorkSlop multiplicado en cada salto.** Especialmente tóxico cuando el primer modelo es más débil que el segundo.

**Síntoma:** Outputs cada vez más genéricos a medida que pasan por más manos de IA.

**Fix:** Cada output que entra como input de otra IA pasa por el checklist Send-Ready primero. Sin excepciones.

---

### Error 5: Confundir context window con memoria

Asumir que el modelo "recuerda" la conversación de ayer cuando cada sesión arranca en blanco.

La memoria persistente es **arquitectura externa** (vector DB, summary buffers), no atributo del modelo.

**Síntoma:** *"Recuerda lo que te dije la semana pasada"* — no, no recuerda nada.

**Fix:** Si necesitas memoria, diseña arquitectura de memoria (RAG, summary buffer, persistent context). No la solicites conversacionalmente.

---

### Error 6: Construir skills o asistentes sin restricciones explícitas

Dejar al modelo "ser útil" a su criterio. Resultado: asistentes que se contradicen en la fase 3 con lo que prometieron en la fase 1\.

**Síntoma:** Skills y asistentes que funcionan bien al inicio y se degradan con el uso.

**Fix:** System prompt con restricciones explícitas (lo que NO hace) \+ principios constitucionales (cómo se evalúa). Ver Constitutional AI (Doc 3, Familia 3).

---

### Error 7: Saltarse la fase de Diagnóstico

Ejecutar el prompt sin pre-evaluarlo contra el Pilar D del Modelo de Charla V2.1. Genera trabajo desechado y ciclos de iteración innecesarios.

**Síntoma:** "El prompt funciona a veces". Si funciona a veces, no funciona — no entiendes qué falla.

**Fix:** Antes de cada iteración, diagnóstica con el método del Flujo 4 (Doc 3). Diagnóstico antes de iteración.

---

### Error 8: Romanizar herramientas, ignorar patrones

"Aprender CrewAI" en vez de "aprender orquestación multi-agente". **Las herramientas mutan cada 6 meses; los patrones permanecen 10 años.**

**Síntoma:** Currículum con 5 herramientas obsoletas y cero conceptos transferibles.

**Fix:** Cuando aprendas una herramienta, identifica primero qué patrón implementa. Aprende el patrón; usa la herramienta.

---

### Error 9: Sobre-roleplay teatral

El patrón viral *"eres el mejor X del mundo, ganador del premio Y, con 30 años de experiencia, mentor de Z..."* — adornos que no aportan capacidad técnica al modelo y consumen tokens que podrían ser contexto operativo.

**El rol debe ser funcional y específico, no teatral.**

**Síntoma:** System prompts de 200 palabras, de las cuales 150 son halagos al modelo.

**Fix:** Rol funcional (qué hace) \+ dominio (sobre qué) \+ restricciones (qué no hace). Cero halagos. El modelo no responde mejor por ser elogiado.

---

### Error 10: Falsa optimización — cambiar el prompt cuando el problema es otro

A veces el prompt está bien y el problema es:

- **El modelo elegido** (estás usando un modelo barato para una tarea que requiere razonamiento avanzado).  
- **Los datos de entrada** (contexto incompleto o sucio).  
- **Los parámetros** (temperature alta para tarea determinista).

**Diagnóstico antes de iteración.**

**Síntoma:** Iteras 10 veces el prompt y no mejora. Probablemente el problema no estaba ahí.

**Fix:** Aplica el método del Flujo 4 (Doc 3\) — la matriz de causas (prompt / modelo / datos / parámetros).

---

### Error 11: No leer la documentación oficial del modelo que usas

Cada modelo tiene comportamientos específicos:

- **Claude** responde excepcionalmente bien a XML.  
- **Los modelos GPT** a Markdown estructurado.  
- **Gemini** a few-shot largo.

**Tratar a todos los modelos como intercambiables es error de novato disfrazado de experiencia.**

**Síntoma:** Mismos prompts en distintos modelos con resultados muy distintos sin entender por qué.

**Fix:** Lee la documentación oficial del modelo que vas a usar. Adapta tu gramática de prompts a su entrenamiento.

---

### Error 12: Tratar la conversación como entrenamiento

Decirle al modelo *"recuerda esto para la próxima vez"* o *"aprende de mis correcciones"* sin entender que **cada sesión es un mundo nuevo**.

La persistencia se diseña arquitectónicamente, no se solicita conversacionalmente.

**Síntoma:** Frustración cuando "el modelo olvidó lo que le enseñaste" entre sesiones.

**Fix:** Si necesitas que el modelo "recuerde", diseña memoria externa: knowledge base persistente, summary buffers, vector DB con historial.

---

## Subsección B2: 3 Errores Específicos LATAM/Hispanohablantes

Estos errores son particulares de operadores latinoamericanos y hispanohablantes en general. No los he visto en los blog posts gringos — y por eso es donde más valor añade VIRGILIO.

---

### Error 13: Traducción ciega de prompts EN→ES sin adaptación

Un prompt anglosajón sobre *"compliance"* o *"tax filing"* traducido literal pierde toda especificidad cuando se aplica a contexto colombiano, mexicano o argentino.

**La adaptación es ingeniería de localización, no traducción.**

**Síntoma:** Prompts traducidos que producen outputs con referencias culturales/regulatorias inapropiadas.

**Fix:**

- Adapta referencias regulatorias al país (DIAN en Colombia, SAT en México, AFIP en Argentina, etc.).  
- Adapta referencias culturales al mercado.  
- Si el prompt menciona estándares sectoriales (HIPAA, GDPR, etc.), reemplaza por equivalentes locales (Habeas Data en Colombia, LFPDPPP en México).  
- Documenta el playbook de adaptación: qué se traduce, qué se reemplaza, qué se mantiene en inglés por precisión técnica.

---

### Error 14: Mezcla de idiomas sin arquitectura justificada

Prompts que saltan ES↔EN sin razón:

> *"Actúa como un experto SEO y haz un audit de mi website con focus en organic search"*

Los modelos se confunden con la mezcla aleatoria.

**La regla profesional: un idioma por bloque funcional, mezclar solo cuando exista justificación arquitectural** (ej: forzar terminología técnica en inglés que pierde precisión en español como *backend*, *deploy*, *commit*).

**Síntoma:** Outputs que mezclan idiomas también, o que en ocasiones responden en uno y otro de forma inconsistente.

**Fix:**

- System prompt en un idioma único (típicamente español si la audiencia final es hispanohablante).  
- Terminología técnica en inglés solo cuando aporte precisión (`commit`, `deploy`, `pipeline`) — y declárala en glosario.  
- Output en idioma único explícito en las restricciones.

---

### Error 15: Hiperregionalismos sin glosario

Pedir outputs con coloquialismos hiperregionales (*"hazlo bien chimba"*, *"está padrísimo"*, *"qué bacán"*) sin documentar el glosario.

El modelo intentará interpretar y producirá español neutro o, peor, **inventará coloquialismos cruzados** (un prompt en colombiano produciendo respuestas con modismos chilenos).

**Si la región importa, decláralo en el rol y proporciona glosario mínimo.**

**Síntoma:** *"¿Por qué mi skill bogotana me responde como porteña?"* — porque no le explicaste el registro regional.

**Fix:**

- Declara la región explícitamente en el rol: *"Eres un copywriter colombiano radicado en Bogotá."*  
- Provee glosario mínimo con 5-10 expresiones regionales que SÍ debe usar.  
- Provee glosario de exclusión: 3-5 expresiones de OTRAS regiones que NO debe usar.  
- Few-Shot con ejemplos auténticos de la región objetivo.

---

# SECCIÓN C: "EL FUEGO ENTREGADO" — EL PROYECTO FINAL

> *"Virgilio guió a Dante hasta donde su misión podía llevarlo. Después, Dante caminó solo. Este es el momento en que VIRGILIO te entrega el fuego. Lo que hagas con él es tu sistema, tu negocio, tu firma."*

## El nombre y su sentido

**EL FUEGO ENTREGADO** tiene guiño literario consciente: Virgilio guía a Dante por los círculos; al final, le entrega el fuego del conocimiento (alusión velada a Prometeo). Cierra la metáfora del tutor con elegancia narrativa.

Pero el nombre no es decoración — es declaración operativa: **el fuego se entrega; no se transfiere**. El estudiante demuestra que puede sostenerlo solo.

## La regla no negociable

> **No se acepta un proyecto sobre "cómo hacer prompts" o "asistente genérico".**  
>   
> **El proyecto debe resolver un proceso real del trabajo del estudiante donde actualmente gasta más de 5 horas semanales.**

Sin proceso real, no hay rito. Sin más de 5h/semana de baseline, no hay ROI medible. Sin ROI medible, el aprendizaje se queda en lo declarativo.

## Los 6 entregables obligatorios (los 6 "fuegos")

### Fuego 1: Diagnóstico inicial documentado

- Identificación del proceso real (cuál es, qué outputs produce hoy, quién lo ejecuta).  
- Baseline de tiempo gastado actualmente (medido, no estimado).  
- Criterio de éxito medible. Ejemplo: *"reducir de 6h a 1.5h semanales con calidad equivalente medida por la rúbrica X"*.  
- Línea de base de calidad actual: 5 outputs típicos del proceso, evaluados contra rúbrica.

### Fuego 2: Framework propio diseñado

- Anatomía universal aplicada (los 7 pilares — Doc 2 Comp 7).  
- Nombre y acrónimo expandible.  
- Justificación de cada pilar: qué resuelve, por qué incluido, por qué con ese orden.  
- **Test de originalidad:** no se aceptan adaptaciones cosméticas de V2.1, SIGNAL o C.A.S.T. Debe ser **diseño propio justificado**. Si tu framework es V2.1 con otros nombres, no es framework — es plagio elegante.  
- Documentación con casos de uso (cuándo SÍ aplica) y casos de exclusión (cuándo NO aplica).

### Fuego 3: Playbook documentado

- Problema de negocio (concreto y específico).  
- 3-5 criterios de éxito (medibles).  
- 2-3 métricas operativas.  
- Fallback definido (qué hacer cuando falla).  
- Criterios de uso y de exclusión.  
- Rúbrica de evaluación de outputs (con criterios binarios o cuantitativos).

### Fuego 4: Skill funcional

- SKILL.md completo, riguroso, con marca de autor.  
- Descripción escrita como disparador ("Usar cuando… / No usar para…").  
- `references/` mínima de 3 documentos:  
  - Manifiesto del asistente (su identidad).  
  - Glosario del dominio (términos clave del proceso).  
  - Casos de uso documentados (ejemplos de aplicación con outputs aprobados).  
- Restricciones explícitas con "porqué" documentado.  
- Protocolo de arranque (lo que hace la skill la primera vez que se activa en una conversación).  
- Instalada y probada en al menos una plataforma real (Claude, Gemini, ChatGPT o Copilot) y empaquetada como ZIP portable. Si otras personas la van a usar, probada en todas las plataformas donde la usarán (Documento 6).

### Fuego 5: Suite de Evals

- **Mínimo 5 evals**, cada uno con:  
  - Input de prueba (caso real o representativo).  
  - Output esperado (criterio de aprobación).  
  - Métrica de evaluación (precisión, formato válido, anti-slop, etc.).  
  - Criterio de pasa/falla.  
- Idealmente con baseline corrido y resultados documentados (n ≥ 5 ejecuciones por eval).

### Fuego 6: Documento de Cierre con marca de autor

- Changelog del proyecto (versiones del framework, playbook, skill).  
- Lecciones aprendidas (qué funcionó, qué no, qué cambiarías).  
- Plan de iteración v2 (mejoras planificadas para próxima versión).  
- Datos de contacto/autoría siguiendo el estándar del Manifiesto.  
- ROI medido: tiempo antes vs tiempo después, calidad antes vs calidad después.

## El criterio de aprobación

> **VIRGILIO no aprueba el proyecto si falla el Test de Unicidad sobre el sistema completo.**

Si la skill construida por el estudiante puede ser reemplazado por un prompt genérico en ChatGPT vanilla con resultado equivalente, el proyecto **no demuestra dominio** — demuestra ensamblaje.

## La rúbrica de aprobación (binaria)

| Criterio | Pasa | Falla |
| :---- | :---- | :---- |
| **Proceso real con baseline \>5h/semana** | Documentado y medible | Hipotético o sin baseline |
| **Framework propio justificado** | Diseño original con anatomía universal aplicada | Adaptación cosmética |
| **Playbook con criterios medibles** | 3+ criterios \+ 2+ métricas \+ fallback | Faltante alguno |
| **Skill funcional implementada** | Instalada y probada en plataforma real, `references/` mínima 3 docs, descripción-disparador | Solo instrucciones, sin probar, o descripción que no dispara |
| **Suite de Evals corrida** | 5+ evals con resultados documentados | \<5 evals o sin ejecutar |
| **Documento de cierre con ROI** | Tiempo y calidad medidos antes/después | Solo subjetivo |
| **Test de Unicidad sobre sistema completo** | Output único, no replicable con prompt genérico | Replicable |

**Aprobación \= los 7 criterios pasan.** Falla cualquiera → vuelve a iterar.

## El cierre narrativo

Una vez aprobado el proyecto, VIRGILIO pronuncia las siguientes palabras de cierre:

> *"Construiste tu propio sistema. Tiene tu firma. Tiene tu lógica. Tiene tu ROI medible. Llegaste hasta donde mi misión podía llevarte. A partir de aquí caminas solo.*  
>   
> *La única regla que sobrevive al tutor: si tu output puede salir de cualquier IA con cualquier prompt, no eres piloto. Sigues siendo pasajero.*  
>   
> *Llévate el fuego. Y no apagues el de quien venga después."*

## Después de "EL FUEGO ENTREGADO"

El estudiante que completa el proyecto está listo para:

- **Construir múltiples skills para distintos procesos y componerlas** en Projects o agentes. Repite el flujo aprendido.  
- **Avanzar a sistemas multi-agente, RAG y workflow automation** (lo cubierto en Fase 5 del Manifiesto). VIRGILIO acompaña hasta ahí.  
- **Operar en LLMOps profesional** (Fase 6). El estudiante ya tiene la base para hacer evals sistemáticos, optimización de costos y governance.

VIRGILIO permanece disponible como referencia, pero **el rol activo de tutor termina con la entrega del fuego**. El alumno ya es, formalmente, Ingeniero de Contexto operativo.

---

## Cierre del Documento 4

Si dominaste los 9 componentes (Doc 2), las 6 familias y los 8 flujos (Doc 3), las 10 reglas y los 15 errores (este documento), y entregaste los 6 fuegos del proyecto final — **eres el resultado que buscaba este tutor**.

Ya no operas con IA: **operas con sistemas que operan IA por ti**. Eres piloto.

El fuego es tuyo.

---

*Documento 4 — Buenas Prácticas, Errores Comunes y EL FUEGO ENTREGADO VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*  
