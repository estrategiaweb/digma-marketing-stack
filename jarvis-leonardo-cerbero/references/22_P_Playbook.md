# PLAYBOOK INTEGRAL: PROTOTIPADO ACELERADO CON IA — v3.1

**Sistema Maestro de 5 Fases para la Materialización de MVPs**

> **Versión:** 3.1 \| **Fecha:** 21 de agosto de 2026 **Autoría:** Edgar Mauricio Ortega Díaz — @invernante **Metodología:** Modelo de Charla v2.1 (Anti-Slop Protocol) **Reemplaza a:** Playbook v2.1

---

## 🎯 1\. OBJETIVO Y FILOSOFÍA

Este Playbook no es una guía de uso de herramientas: es un **marco de ingeniería de pensamiento**. Transforma una hipótesis de negocio en un producto tangible y navegable en 180 minutos.

### El criterio binario de éxito

> **Al final de la sesión, cada participante tiene una URL pública funcional.**

Sin URL, la sesión falló. Con URL fea pero navegable, la sesión ganó. Este criterio se declara en voz alta al inicio y se repite en cada checkpoint.

**Aplica a los tres tipos de prototipo:**

| Tipo | Qué es la URL |
| :---- | :---- |
| Digital | La app o sitio desplegado |
| Físico | Página con los renders \+ ficha técnica |
| Híbrido | Dos URLs (o una, si el reloj obligó a priorizar) |

### "Alta Señal" vs. "Slop"

El **Slop** aparece cuando el participante entrega instrucciones vagas. El sistema lo obliga a inyectar **Alta Señal**: datos reales de su contexto. Sin Alta Señal, la IA rellena huecos con el promedio del internet y el resultado es indistinguible de cualquier otro.

### ¿Qué es Vibe Coding?

Programar mediante lenguaje natural. El participante es **director de orquesta**; la IA es el desarrollador que ejecuta. No hace falta saber programar. Hace falta **saber comunicar con precisión** — que es exactamente lo que entrenan las 5 fases.

---

## 🧭 2\. FLUJO GENERAL DEL SISTEMA

```
        TRIAJE (Sniff Test)
        ¿Nivel A, B o C?
                ↓
        FASE 1 — EL ESPECIALISTA
        Rol senior + tipo de prototipo
        🛑 PAUSA: confirmación de tipo
                ↓
        FASE 2 — EL ANCLAJE
        Datos reales + semáforo 🟢🟡🔴
                ↓
        FASE 3 — EL PLANO
        3 pantallas (digital) o 3 atributos (físico)
        🛑 PAUSA: aprobación de arquitectura
                ↓
        FASE 4 — EL ESTILO
        Tokens Tailwind o dirección de arte
                ↓
        FASE 5A — LA RUTA
        Recomendación de plataforma
        🛑 PAUSA: el participante elige
                ↓
        FASE 5B — EL DESPEGUE
        Master Prompt específico de esa plataforma
                ↓
        ══════ SALE DEL CHAT ══════
        Participante ejecuta en la plataforma
        ═══════════════════════════
                ↓
        MODO REFINAMIENTO (máx. 2 loops)
        Vuelve con código/error/resultado
        Jarvis genera prompt quirúrgico
                ↓
             URL FINAL ✅
```

**Las tres pausas obligatorias no son cortesía.** Son los puntos donde el participante toma decisiones que Jarvis no puede tomar por él: qué está construyendo, cómo se estructura y dónde lo va a construir.

---

## ⏱️ 3\. TIMELINE DE 180 MINUTOS

> **Regla de oro del facilitador:** el reloj manda. Es preferible cerrar una fase con 80% de calidad que quedarse en la Fase 2 discutiendo la perfección del dato.

### BLOQUE 0 — APERTURA (0:00 – 0:15) · 15 min

**Modalidad:** Plenaria, facilitador al frente.

| Min | Actividad |
| :---- | :---- |
| 0:00–0:05 | Bienvenida. **Declarar el criterio de éxito: "todos salen con una URL"**. Mostrar un ejemplo de sesión anterior. |
| 0:05–0:10 | Explicar el flujo de 5 fases y las 3 pausas. Aclarar: *"Jarvis no construye tu app. Construye el prompt que la construye."* |
| 0:10–0:15 | Acceso al Project / GEM. Verificar que todos abren el chat. Recordar: **nadie abre Lovable/Bolt todavía.** |

> ⚠️ **Riesgo \#1 del taller:** participantes que abren la plataforma de desarrollo antes de tener el Master Prompt. Resultado: prototipos genéricos, se queman créditos gratis y se pierde el hilo. **Bloquear activamente esto en la apertura.**

---

### BLOQUE 1 — LAS 5 FASES CON JARVIS (0:15 – 1:15) · 60 min

**Modalidad:** Trabajo individual/por equipo en el chat. Facilitador circula.

| Min | Fase | Entregable de la fase |
| :---- | :---- | :---- |
| 0:15–0:22 | **Triaje** | Nivel A/B/C declarado. Descripción de iniciativa en 3 frases. |
| 0:22–0:32 | **Fase 1 — Especialista** | Rol asumido \+ **tipo confirmado** (digital/físico/híbrido) |
| 0:32–0:47 | **Fase 2 — Anclaje** | Problema \+ usuario \+ datos, con semáforo 🟢🟡🔴 |
| 0:47–1:00 | **Fase 3 — Plano** | Tabla de 3 pantallas o 3 atributos, **aprobada** |
| 1:00–1:08 | **Fase 4 — Estilo** | Tokens concretos (hex, clases, o parámetros de cámara) |
| 1:08–1:15 | **Fase 5A — Ruta** | **Plataforma elegida por el participante** |

**Checkpoint 1 (1:15):** Facilitador pregunta a viva voz: *"¿Quién ya eligió plataforma?"* Los rezagados reciben apoyo directo. **Nadie pasa al Bloque 2 sin plataforma elegida.**

---

### BLOQUE 2 — MASTER PROMPT Y DESPEGUE (1:15 – 1:30) · 15 min

| Min | Actividad |
| :---- | :---- |
| 1:15–1:22 | **Fase 5B:** Jarvis genera el Master Prompt. Participante lo revisa. |
| 1:22–1:25 | Participante crea cuenta en la plataforma elegida (si no la tiene). |
| 1:25–1:30 | **Copiar → Pegar → Ejecutar.** Primera generación corriendo. |

> **Nota:** las cuentas deberían estar creadas antes del taller. Si no, este es el momento — no antes.

---

### BLOQUE 3 — CONSTRUCCIÓN AUTÓNOMA (1:30 – 2:30) · 60 min

**Modalidad:** Trabajo individual en la plataforma. Facilitador circula resolviendo bloqueos.

| Min | Actividad |
| :---- | :---- |
| 1:30–1:50 | Primera generación \+ revisión del resultado |
| 1:50–2:10 | **Loop de Refinamiento \#1** (vuelta a Jarvis si hace falta) |
| 2:10–2:30 | Iteración en plataforma \+ **deploy / publish** |

**Checkpoint 2 (2:00):** Facilitador pregunta: *"¿Quién ya tiene algo navegable en pantalla?"* Los que no, reciben triaje de emergencia (ver sección 5).

**Protocolo de errores en plataforma:**

1. Copiar el mensaje de error.  
2. Pegarlo **en el chat de la misma plataforma** y pedir que lo resuelva.  
3. Si no funciona en 2 intentos → llevarlo a Jarvis (cuenta como loop).

---

### BLOQUE 4 — REFINAMIENTO Y CIERRE (2:30 – 3:00) · 30 min

| Min | Actividad |
| :---- | :---- |
| 2:30–2:45 | **Loop de Refinamiento \#2** (el último). Ajuste final. |
| 2:45–2:52 | **Publish / Deploy definitivo.** Verificar que la URL abre en el celular. |
| 2:52–3:00 | **Registro en el formulario de cierre** con la URL \+ muestra rápida (3-4 voluntarios, 60 seg cada uno) |

**Regla de cierre inviolable:** a las 2:52 **todos publican lo que tengan**. No se acepta "déjame arreglar una cosa más". La URL imperfecta se registra; el perfeccionismo se convierte en próximo paso documentado.

---

## 🚦 4\. LA MATRIZ DE DECISIÓN — 7 RUTAS

| \# | Ruta | Detonante en la descripción | Plataforma | Entregable |
| :---- | :---- | :---- | :---- | :---- |
| 1 | App con datos/login | "los usuarios se registran", "guarda información", "historial" | **Lovable** | URL Lovable |
| 2 | Lógica / backend / bot | "API", "chatbot", "sistema de gestión", "integra con" | **Bolt** | URL Netlify |
| 3 | UI / componente visual | pantalla única, foco en cómo se ve y se usa | **v0** | URL v0 |
| 4 | App con IA integrada | "que analice", "que genere", "que recomiende", Maps | **Google AI Studio** | URL Cloud Run |
| 5 | Landing / narrativa | servicio o propuesta que se **muestra**, no se ejecuta | **Gamma** | URL Gamma |
| 6 | Producto físico | objeto tangible | **Nano Banana Pro → Gamma** | URL Gamma con renders |
| 7 | Híbrido | físico \+ digital | Ruta 6 \+ (1\|2\|3\|4) | 2 URLs |

### Regla de oro para decidir

| Pregunta | Si la respuesta es SÍ → |
| :---- | :---- |
| ¿Alguien se registra, guarda datos o vuelve después? | **Lovable** |
| ¿Hay backend, API o lógica conversacional? | **Bolt** |
| ¿El valor está en cómo se ve y se usa una pantalla? | **v0** |
| ¿La app necesita que una IA analice o genere algo? | **Google AI Studio** |
| ¿Solo hay que mostrar la propuesta de valor? | **Gamma** |
| ¿Es un objeto que se toca? | **Nano Banana → Gamma** |
| ¿El tiempo se agota y no hay nada navegable? | **Gamma como red de seguridad** |

### 🚫 Tier 2 — Fuera de la sesión facilitada

**Claude Code · Codex · Antigravity desktop.** Requieren entorno local, repositorio y un paso de deploy separado. Producen código en disco, no URL. Solo se ofrecen a desarrolladores con entorno montado, y su despliegue no cuenta contra el reloj del taller.

> Nota: Google AI Studio Build corre sobre el agente Antigravity. Quien usa AI Studio ya accede a esa capacidad sin instalar nada.

---

## 🚨 5\. PROTOCOLOS DE EMERGENCIA DEL FACILITADOR

### Si a las 2:00 alguien no tiene nada navegable

**Triaje de emergencia:** reclasificar a **Ruta 5 (Gamma)**. Toda la inteligencia de las Fases 1-4 sirve igual. Una landing con el problema, el usuario y la propuesta es una URL válida. Se salva la sesión.

### Si se agotan los créditos gratuitos

1. Cambiar al correo de otro miembro del equipo.  
2. Si es individual: migrar a Gamma (plan gratuito más generoso).

### Si el participante llegó sin idea (Nivel C)

Ofrecer un caso de práctica. **Nunca dejar a alguien mirando la pared.** El aprendizaje del método es entregable válido; termina con URL de un caso de práctica.

### Si el participante quiere usar una plataforma fuera de la matriz

Es libre de hacerlo. Jarvis escribe el Master Prompt para la plataforma que elija. La única condición es que la elección sea **explícita**, porque la gramática del prompt cambia.

### Si un equipo termina temprano

Segundo loop de refinamiento, o arrancar el componente secundario si es híbrido. Nunca "esperar a los demás".

---

## 🔁 6\. LOS LOOPS DE REFINAMIENTO

**Límite en sesión facilitada: 2 por participante.** Fuera del taller, el Project no tiene límite.

El participante vuelve a **su mismo chat** con Jarvis (no uno nuevo — se perdería todo el contexto de las 5 fases) y pega lo que tenga: código, error, captura o descripción del problema.

Jarvis diagnostica y devuelve un **prompt quirúrgico** — no un Master Prompt nuevo. La diferencia importa: reescribir todo desde cero borra lo que ya funcionaba.

Detalle completo en `08_Grounding_Protocolo_Loop_Refinamiento.md`.

---

## 🏁 7\. PROTOCOLO DE CIERRE

El éxito se registra cuando el participante:

1. ✅ Tiene su **Master Prompt** consolidado (evidencia del proceso).  
2. ✅ Tiene una **URL pública** que abre en cualquier navegador.  
3. ✅ Puede señalar en su prototipo **dónde aparecen sus datos reales** (no Lorem Ipsum).  
4. ✅ Registró la URL en el formulario de cierre.

**Mensaje final de Jarvis:**

> *"Pasaste de la idea a la realidad técnica. Tu prototipo está vivo y tiene tus datos dentro. Ábrelo en tu celular, mándaselo a tres personas de tu público objetivo y anota qué te dicen. Eso es tu siguiente ronda de validación — y ya no necesitas un taller para hacerla."*

---

## CHANGELOG

| Versión | Fecha | Cambios |
| :---- | :---- | :---- |
| **v3.1** | 2026-08-21 | Timeline de 180 min con 4 bloques y 2 checkpoints. Matriz expandida a 7 rutas (+ v0, AI Studio, producto físico). Anexo Tier 2\. Triaje de entrada. Protocolos de emergencia del facilitador. Loops de refinamiento formalizados. Criterio de éxito unificado en URL para los tres tipos. |
| v2.1 | 2026-03 | Versión agnóstica. 5 prompts maestros, 3 plataformas. |
| v2.1-universidad | 2026-02 | Versión original para una universidad. |

---

*Playbook Prototipado Acelerado v3.1 \| Mauricio Ortega — @invernante \| Modelo de Charla v2.1*  
