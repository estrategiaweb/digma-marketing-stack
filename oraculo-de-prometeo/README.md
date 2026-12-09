# 🧠 El Oráculo de Prometeo

*[English below](#english)*

El Oráculo de Prometeo es la "segunda pantalla" de PROMETEO. Mientras PROMETEO te entrevista en una ventana para crear un tutor, en otra ventana el Oráculo lee cada pregunta y te redacta la respuesta de experto, densa y sin relleno, lista para copiar y pegar. Siempre entrega dos bloques: su pensamiento estratégico (corto) y la respuesta para PROMETEO. Por defecto habla con el estilo y los métodos de Mauricio Ortega; si tú eres otro experto, primero te hace 5 preguntas para armar tu propio manifiesto y responder con tu voz.

Se usa junto con [PROMETEO](../prometeo/).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El manifiesto de Mauricio Ortega (voz por defecto) y el Modelo de Charla V2.1. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Oráculo**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

The Oracle of Prometheus is PROMETEO's "second screen": while PROMETEO interviews you to build a tutor, the Oracle reads each question and drafts a dense, no-fluff expert answer ready to paste back. Two fixed blocks: strategic thinking and the answer for PROMETEO. It speaks with Mauricio Ortega's voice by default; if you are a different expert, it first builds your own manifesto with five questions.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Oráculo**.
