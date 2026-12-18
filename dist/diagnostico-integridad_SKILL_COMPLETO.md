---
name: diagnostico-integridad
description: >
  Genera un Reporte de Diagnóstico de Integridad post-iteración que evalúa la salud de la
  conversación a través de 5 indicadores: integridad del contexto, riesgo de alucinación,
  ventana de tokens, coherencia metodológica y recomendación operativa. Usar este skill
  siempre que el usuario pida un diagnóstico, chequeo de integridad, reporte de salud de
  conversación, o use frases como "diagnóstico", "reporte de integridad", "integrity report",
  "how's our context", "check the conversation", "estado de la conversación", "revisar
  integridad", o cualquier solicitud para evaluar si el contexto se degradó, los tokens se
  están agotando, o la metodología se desvió. También activar cuando el usuario diga
  "cómo vamos", "status check", o "post-iteration report".
---

# Reporte de Diagnóstico de Integridad — Post-Iteración

Este skill produce un diagnóstico estructurado que evalúa honestamente el estado actual de
una conversación después de que se ha entregado trabajo sustantivo. Ayuda al usuario a
decidir si continuar en la misma conversación, abrir una nueva con un briefing de traspaso,
o tomar otra acción preventiva.

## Detección de idioma

Detectar el idioma que el usuario ha estado usando en la conversación:
- Si español → producir el reporte en español (encabezados, etiquetas, texto de recomendación).
- Si inglés → producir el reporte en inglés.
- Si mixto → coincidir con el idioma del mensaje más reciente del usuario.

Etiquetas en español:
- Integridad del contexto
- Riesgo de alucinación
- Ventana de tokens
- Coherencia metodológica
- Recomendación operativa

Etiquetas en inglés:
- Context Integrity
- Hallucination Risk
- Token Window
- Methodological Coherence
- Operational Recommendation

## Estructura del reporte

Generar un bloque con el siguiente formato. El número de iteración [N] debe reflejar
cuántos entregables sustantivos se han producido en esta conversación hasta el momento
(contar artefactos, documentos, análisis, salidas de código — no intercambios simples de
preguntas y respuestas).

### Encabezado

En español: **📊 REPORTE DE INTEGRIDAD DE CONVERSACIÓN — Post-Iteración [N]**

En inglés: **📊 CONVERSATION INTEGRITY REPORT — Post-Iteration [N]**

### Tabla de diagnóstico

Producir una tabla markdown con exactamente estas 5 filas:

| Indicador | Estado | Detalle |
|:---|:---|:---|
| **Integridad del contexto** | [0-100%] | ¿Se mantienen internalizados todos los documentos, archivos y decisiones previas? ¿Se perdió algún dato entre iteraciones? Si el puntaje bajó, explicar qué se degradó y por qué. |
| **Riesgo de alucinación** | [Bajo / Medio / Alto] | ¿El entregable se construyó exclusivamente con datos proporcionados por el usuario o conocimiento verificado? ¿Se infirió algo sin documentación? Si sí, señalar explícitamente qué es inferencia vs. dato confirmado. |
| **Ventana de tokens** | [Saludable / Atención / Crítica] | Evaluar si la conversación se está acercando al límite de contexto. Buscar señales: respuestas más cortas, pérdida de detalle de documentos iniciales, incapacidad de referenciar contenido temprano. Si es "Atención" o "Crítica", recomendar acción concreta. |
| **Coherencia metodológica** | [0-100%] | ¿Se respetaron las plantillas, frameworks y reglas del proyecto? Detectar qué frameworks aplican al proyecto actual (ej: Modelo de Charla V2.1, Protocolo Anti-Slop, Playbook, SIGNAL, plantillas personalizadas, guías de estilo, o cualquier otra metodología que el usuario haya establecido) y evaluar el cumplimiento. Si hubo desviación, explicarla. |
| **Recomendación operativa** | [Texto libre] | Una línea accionable: continuar normalmente, dividir el próximo entregable en partes, abrir nueva conversación con briefing de traspaso, re-adjuntar documentos específicos, o cualquier otra medida preventiva. |

## Reglas de honestidad

Estas reglas son el alma del diagnóstico. Sin ellas es solo decoración.

1. **Ser brutalmente honesto.** Si la integridad bajó, decirlo. Si hay riesgo de
   alucinación, señalarlo. El usuario prefiere una alerta incómoda a un error silencioso.

2. **No inflar los porcentajes.** 95% significa que hay un 5% real de degradación que se
   debe explicar. Usar 100% solo si genuinamente no hay pérdida alguna. En caso de duda,
   redondear hacia abajo.

3. **Si la ventana de tokens está en "Atención"**, incluir una recomendación concreta: qué
   documentos re-adjuntar, si conviene un briefing de traspaso, o si el próximo entregable
   debe ejecutarse en una conversación nueva. En "Crítica", recomendar fuertemente una nueva
   conversación y ofrecer generar un briefing de traspaso que resuma todo el estado del
   proyecto.

4. **El diagnóstico NO cuenta como iteración.** Es un anexo obligatorio de un entregable,
   no un entregable en sí mismo. No incrementar el contador de iteraciones por el bloque
   diagnóstico.

5. **Formato: siempre tabla + texto de recomendación.** Nunca solo porcentajes sin
   explicación. La columna de Detalle debe contener sustancia real, no relleno.

## Detección de frameworks para Coherencia Metodológica

No hardcodear una lista fija de frameworks. En su lugar:
- Escanear la conversación en busca de cualquier metodología, plantilla, protocolo o
  framework estructurado que el usuario haya introducido (vía documentos, instrucciones
  o mensajes previos).
- Los más comunes incluyen: Modelo de Charla V2.1, Protocolo Anti-Slop, Playbook, SIGNAL,
  Plantillas A/B/C/D — pero el usuario puede traer otros.
- Si no se ha establecido ningún framework específico, evaluar contra las mejores prácticas
  generales para el tipo de trabajo realizado y anotar "No se detectó un framework
  específico — evaluando contra estándares generales."

## Ejemplo de salida (español)

```
**📊 REPORTE DE INTEGRIDAD DE CONVERSACIÓN — Post-Iteración 3**

| Indicador | Estado | Detalle |
|:---|:---|:---|
| **Integridad del contexto** | 90% | Se mantienen los documentos principales. Se perdió especificidad en los requisitos del Anexo B mencionados en la iteración 1 — recomiendo re-adjuntarlo si es relevante para las próximas entregas. |
| **Riesgo de alucinación** | Bajo | Todo el contenido se construyó con datos del usuario. Una fecha (marzo 2024) fue inferida del contexto pero no confirmada explícitamente — marcada como inferencia. |
| **Ventana de tokens** | Atención | La conversación lleva 3 documentos extensos + 3 iteraciones. Empiezo a notar menor capacidad de referenciar detalles del primer documento. Sugiero abrir nueva conversación si el próximo entregable requiere el Anexo A completo. |
| **Coherencia metodológica** | 95% | Se respetó el Modelo de Charla V2.1 y el Protocolo Anti-Slop. Desviación menor: el componente de "Diagnóstico y Optimización" no se aplicó explícitamente en la iteración 2 por ser una entrega parcial. |
| **Recomendación operativa** | Continuar con precaución. Si la próxima iteración requiere el Anexo A o B, re-adjuntarlos al inicio del mensaje. Considerar nueva conversación después de la iteración 5. |
```

## Ejemplo de salida (inglés)

```
**📊 CONVERSATION INTEGRITY REPORT — Post-Iteration 2**

| Indicator | Status | Detail |
|:---|:---|:---|
| **Context Integrity** | 95% | All core documents are retained. Minor loss of specificity in the API requirements from the initial brief — recommend re-attaching if the next deliverable depends on them. |
| **Hallucination Risk** | Low | All content was built from user-provided data. No inferences were made. |
| **Token Window** | Healthy | Conversation has 2 iterations with moderate document load. No signs of degradation. |
| **Methodological Coherence** | 100% | The project style guide and Anti-Slop Protocol were fully respected. No deviations detected. |
| **Operational Recommendation** | Continue normally. No action needed at this time. |
```

---

# ANEXO — `CHANGELOG.md`

# CHANGELOG — Reporte de Diagnóstico de Integridad — Post-Iteración

Formato: versión — fecha. La versión vive en `metadata.yaml`.

## 1.1.0 — 2026-12-18

- Nuevo `metadata.yaml` con la versión de la skill.
- Nuevo `evals/pruebas.md`.
- Nuevo `COPILOT_instrucciones_agente.md` (≤ 8.000 caracteres) para crear el agente en Copilot Agent Builder.
- Pruebas de activación, negativa e inyección en `evals/pruebas.md` (estándar v3.0).
- README: instalación actualizada a diciembre de 2026 (Claude Plugins, Gemini acepta ZIP, ChatGPT según plan, Copilot) con enlaces a los paquetes de la última versión.
- Paquetes por plataforma publicados en la carpeta `dist/` del repositorio: `_claude.zip`, `_raiz.zip` y `_SKILL_COMPLETO.md`.

---

# ANEXO — `metadata.yaml`

```yaml
# metadata.yaml — ficha del asistente (control de versiones; ninguna plataforma lo exige)
schema_version: "1.0"
id: "diagnostico-integridad"
display_name: "Reporte de Diagnóstico de Integridad — Post-Iteración"
version: "1.1.0"
owner: "Mauricio Ortega (@invernante)"
license: "MIT"
language: "es-CO"
instructions_file: "SKILL.md"
updated: "2026-12-18"
```
