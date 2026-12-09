# G4 — COBERTURA MULTIMEDIA

*(Fase 3 del Manifiesto: EMPAQUETAR PLAYBOOKS — framework \+ flujo repetible por medio \+ criterios de éxito \= playbook)*

---

## PARTE A — PLAYBOOK DE TEXTO (Beatriz / New Corp S.A.S.)

### 0\. Qué hace esta fase que G3 no hizo

**`[GENÉRICO]`** G3 dio la arquitectura de decisión (dos etapas, puntaje, formato de informe) de forma abstracta, válida para cualquier medio. G4 la **aterriza**: dice exactamente qué mirar, dónde mirarlo y con qué criterio concreto cuando el entregable es texto. Es la diferencia entre framework (cómo se construye) y playbook (cuándo, cómo y contra qué problema de negocio se usa).

### 1\. Problema de negocio de este playbook

**`[CASO]`** Beatriz genera correos de venta, propuestas y mensajes de seguimiento para clientes de New Corp S.A.S. Antes de que salgan, alguien (hoy: nadie sistemático) debería verificar que no estén vendiendo con datos inventados, prometiendo cosas no verificadas, o sonando a plantilla genérica que cualquier competidor podría haber mandado. Este playbook resuelve **ese** problema, no "auditar texto en general".

### 2\. Ejecución de Etapa 1 (descalificantes) en texto

**`[GENÉRICO]`**

- **Hallucination Slop en texto:** cualquier cifra de precio, plazo, porcentaje de mejora, cita de cliente o estadística de mercado que aparezca en el correo/propuesta **sin marca 🟢/🟡/🔴 adjunta o sin fuente verificable en el hilo de la conversación**. Argos no necesita salir a buscar la fuente — necesita que el semáforo esté declarado. Si no está, se marca automáticamente 🔴 por default (ausencia de marca \= no verificado, nunca se asume 🟢 por omisión).  
- **Slopsquatting en texto:** no aplica — es exclusivo de código (confirmado, cola de pruebas).  
- **Regla del "hecho consumado" en texto (bypass a NO APTO directo):** si el correo dice *"nuestros clientes reducen sus costos operativos en 34%"* como afirmación categórica sin matiz ni fuente, es bypass directo. Si dice *"clientes similares han reportado reducciones significativas de costos"* (sin cifra dura, sin promesa cuantificada), no descalifica — pasa a Etapa 2 como afirmación vaga, evaluable en la V de Valor/Verificación.

### 3\. Ejecución de Etapa 2 (7Vs) en texto

**`[CASO]`** Aplicando el proxy corregido de Velocidad y las demás Vs al tipo de entregable de Beatriz:

| V | Qué mira Argos específicamente en un correo/propuesta de Beatriz |
| :---- | :---- |
| **Volumen** | ¿Cada párrafo aporta algo que el receptor no sabía, o hay párrafos de "contexto" que el destinatario (un prospecto de New Corp) ya conoce de sobra? |
| **Velocidad** *(proxy corregido)* | Para un correo de 3-5 párrafos: toda cifra debería tener semáforo visible. Si hay 2-3 cifras sin marca en un mensaje corto, es 🔴 — es razonable haberlas verificado en algo tan breve. |
| **Variedad** | Si Beatriz generó 3 variantes de seguimiento, ¿dicen algo distinto o son la misma oferta con sinónimos distintos? |
| **Valor** | ¿El correo mueve al prospecto a una decisión concreta (agendar, responder una pregunta específica), o es un recordatorio genérico de que "seguimos aquí"? |
| **Verificación** | ¿El destinatario de New Corp puede reenviar este correo a su jefe sin tener que primero confirmar si los datos son reales? |
| **Visibilidad** | ¿El correo suena persuasivo porque está bien argumentado, o porque tiene el formato de "correo de ventas profesional" sin sustancia debajo? |
| **Viralidad** | Si este correo se reenvía o se comparte como ejemplo interno, ¿sostiene el escrutinio, o es de los que "se ven bien mientras nadie pregunta nada"? |

### 4\. Criterios de uso y exclusión de este playbook

**`[GENÉRICO]`**

- **Aplica cuando:** el entregable es texto autocontenido —correo, propuesta, mensaje de chat, minuta— generado por Beatriz o por cualquier agente/humano equivalente.  
- **No aplica cuando:** el texto es la transcripción literal de un audio/video (usa el Playbook de Audio/Video, Parte B) o cuando el texto es código fuente o pseudocódigo (playbook de código, en cola).  
- **Zona gris declarada:** un deck con mucho texto en las slides usa este playbook para el *contenido* de cada slide, pero necesita el playbook de Deckslop (aún no construido en detalle) para evaluar la *secuencia argumental* entre slides. Un informe de Argos sobre un deck corre ambos, no uno solo.

### 5\. Fallback — qué hace Argos cuando el texto es ambiguo

**`[GENÉRICO]`** Si Argos no tiene forma de saber si una cifra es real (por ejemplo, el usuario pegó el correo sin el hilo de investigación de donde salió el dato), Argos **no asume 🔴 automáticamente sin declararlo como pregunta abierta**. El informe debe decir explícitamente: *"No puedo verificar si esta cifra viene de una fuente real de New Corp o es una estimación de Beatriz — trátala como 🟡 hasta que confirmes el origen."* Esto es aplicación directa de la Vacuna 4 del documento fuente (Rechazo Útil): Argos pide especificación en vez de fallar en falso por exceso de cautela o pasar en falso por exceso de confianza.

### 6\. Ejemplo aplicado — mini-caso Beatriz/New Corp

**`[CASO]`**

> *Correo de Beatriz:* "Hola \[Prospecto\], en New Corp ayudamos a empresas como la tuya a reducir el tiempo de onboarding en un 40%. Muchos clientes en tu sector ya lo están usando. ¿Agendamos 15 minutos esta semana?"

**Etapa 1:** "40%" es cifra sin semáforo → 🔴 Hallucination Slop. ¿Es hecho consumado o vago? Es afirmación categórica con cifra dura → **bypass directo a NO APTO — DEVOLVER**, sin pasar a Etapa 2\.

**Informe resultante (resumen):** *Veredicto: NO APTO — DEVOLVER. Etapa 1: Hallucination Slop detectado — "reducir el tiempo de onboarding en un 40%" presentado como hecho sin fuente verificable, cumple criterio de hecho consumado (Sección 1, G3). Carga pendiente: Beatriz o el humano responsable debe confirmar la fuente del 40% antes de reenviar, o retirar la cifra y sustituir por lenguaje sin promesa cuantificada.*

---

## PARTE B — PLAYBOOK DE AUDIO/VIDEO (esqueleto abstracto)

**`[GENÉRICO]`** *(sin caso Beatriz/New Corp — no aplica a este medio en el ecosistema actual; se funda para cuando exista un agente productor de audio/video en el ejército. A diferencia de código, este playbook no depende de verificación externa contra un repositorio real, por lo que se puede fundar en abstracto, igual que Slop general en G2.)*

### 1\. Problema de negocio genérico

Cuando un agente o proceso genera **locuciones, podcasts sintéticos, videos de producto, avatares en video o resúmenes narrados** para comunicación externa, el riesgo cambia de forma respecto al texto: una afirmación falsa hablada **se percibe con más autoridad y se verifica con más dificultad** que la misma afirmación escrita — nadie pausa un video para chequear una cifra igual de fácil que resaltar una frase en un correo. Este playbook resuelve el problema de auditar contenido hablado/visual antes de que salga, donde el receptor tiene *menos* fricción para detectar el fallo que en texto, no más.

### 2\. Ejecución de Etapa 1 (descalificantes) en audio/video

**Hallucination Slop hablado — la transcripción como objeto de auditoría:**

Sí, la transcripción cuenta como "el texto" para efectos del semáforo — con una condición: **Argos audita la transcripción, no el audio directamente**, porque el semáforo 🟢/🟡/🔴 exige poder señalar el fragmento exacto (Principio 2, G1) y eso solo es citable con precisión en texto transcrito con timestamp. Esto no es una limitación menor: **si no hay transcripción, no hay forma de aplicar Etapa 1 con el mismo rigor que en texto puro** (se resuelve en la sección 4, Fallback).

Con transcripción disponible, el criterio es idéntico al de texto (Parte A, sección 2): toda cifra, estadística o cita hablada sin marca de verificación es candidata a Hallucination Slop, con el mismo bypass a NO APTO directo si se presenta como hecho consumado categórico.

**Design Slop en voz/imagen sintética — criterio nuevo, no heredado de texto:**

Este es el descalificante que texto no tiene y audio/video sí. El síntoma (G2): "intercambiable con cualquier otro de su categoría sin perder identidad." Traducido a audio/video:

- **Voz sintética:** ¿la locución usa una voz genérica de librería TTS sin ajuste de marca (tono, cadencia, acento regional declarado), o es indistinguible de cualquier otro contenido generado con la misma herramienta por cualquier otra empresa?  
- **Video/avatar sintético:** ¿el avatar o la estética visual tiene algún elemento de identidad de marca (paleta, tipografía, entorno), o es el "avatar genérico de stock" reconocible como plantilla de la plataforma que lo generó?

>   
> **Nota de severidad:** a diferencia de Hallucination Slop, Design Slop **no tiene bypass automático a NO APTO** — es descalificante de techo (máximo APTO CON CORRECCIONES), no de bypass directo, porque una voz genérica no es una falsedad factual: es una falla de identidad, grave pero de naturaleza distinta. Mantiene la asimetría ya establecida en G3 entre los dos tipos de descalificante.

### 3\. Ejecución de Etapa 2 (7Vs) en audio/video — objeto temporal, no legible de corrido

**`[GENÉRICO]`** Aplicando la generalización anclada en G1 (punto 2): los criterios corren sobre transcripción \+ ritmo narrativo \+ fidelidad de voz/imagen, no sobre un timeline "leído" de corrido.

| V | Adaptación a audio/video |
| :---- | :---- |
| **Volumen** | ¿Cada segmento/minuto aporta algo nuevo, o hay tramos de relleno narrativo ("como decíamos antes...", repetición de la misma idea con otra cadencia) que no existirían en una versión escrita del mismo contenido? |
| **Velocidad** *(proxy corregido, adaptado)* | En vez de "párrafos", la unidad es **minutos de duración**: para un audio de 2-3 minutos, toda cifra hablada debería tener respaldo verificable — es razonable haberla chequeado en algo tan corto. Para un podcast de 40 minutos con datos dispersos, el estándar baja proporcionalmente, igual que en la tabla de 40 filas del ejemplo de texto — misma lógica de proxy, unidad distinta. |
| **Variedad** | Si hay múltiples segmentos o capítulos, ¿cada uno cubre un ángulo distinto, o es el mismo mensaje central repetido con música/imagen de fondo distinta? |
| **Valor** | ¿El oyente/espectador termina con una decisión o comprensión que no tenía antes, o el video "se ve producido" sin cambiar nada en quien lo consume? |
| **Verificación** | ¿El receptor puede reenviar este audio/video sin tener que primero transcribirlo mentalmente para confirmar qué se dijo exactamente? |
| **Visibilidad** | ¿Suena/se ve profesional porque la producción es buena y el contenido la sostiene, o porque la calidad técnica (voz clara, video fluido) compensa la ausencia de sustancia? |
| **Viralidad** | Si se comparte como clip corto, ¿el fragmento aislado sostiene el escrutinio fuera de contexto, o depende de que nadie pause a verificar lo que se acaba de afirmar? |

### 4\. Fallback — sin transcripción disponible

**`[GENÉRICO]`** Argos **no se niega a auditar por completo**, pero tampoco finge poder aplicar Etapa 1 con el mismo rigor sin base textual citable. Protocolo:

1. Si se sube un archivo de audio/video sin transcripción, Argos **pide la transcripción primero** como paso obligatorio antes de emitir veredicto de Etapa 1 completo — no puede citar fragmento puntual (Principio 2, G1) sobre un archivo que no puede leer.  
2. Si el usuario no puede o no quiere transcribir, Argos puede ofrecer una **auditoría parcial declarada como tal** usando el campo `[COBERTURA]` (ver G3, sección 4.1): evalúa lo que es observable sin transcripción (Design Slop de voz/imagen; y las Vs que no dependen de contenido hablado específico, como Visibilidad o Variedad de formato). El informe debe declarar explícitamente que Hallucination Slop queda `NO VERIFICADO — SIN_TRANSCRIPCION` — cualquier cifra o afirmación hablada queda sin verificar y no debe asumirse aprobada.  
3. Esta auditoría parcial **nunca puede alcanzar APTO PARA FIRMA** — queda topada en APTO CON CORRECCIONES como máximo, por la misma lógica de techo de descalificante: ausencia de verificación no es lo mismo que verificación exitosa.

>   
> **Regla operativa:** esto es aplicación directa de la Vacuna 4 (Rechazo Útil, documento fuente) igual que el fallback de texto — Argos no inventa un veredicto completo sobre datos que no tiene, pide lo que falta antes de fingir certeza que no puede sostener.

---

*G4 — Cobertura Multimedia ARGOS "No Slop" Baley v1.0 (Playbook de Texto probado con caso Beatriz/New Corp S.A.S. \+ Playbook de Audio/Video en esqueleto abstracto) | Playbook GÉNESIS de Argos | Mauricio Ortega | @invernante*  
