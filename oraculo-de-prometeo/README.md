# 🧠 El Oráculo de Prometeo

*[English below](#english)*

El Oráculo de Prometeo es la "segunda pantalla" de PROMETEO. Mientras PROMETEO te entrevista en una ventana para crear un tutor, en otra ventana el Oráculo lee cada pregunta y te redacta la respuesta de experto, densa y sin relleno, lista para copiar y pegar. Siempre entrega dos bloques: su pensamiento estratégico (corto) y la respuesta para PROMETEO. Por defecto habla con el estilo y los métodos de Mauricio Ortega; si tú eres otro experto, primero te hace 5 preguntas para armar tu propio manifiesto y responder con tu voz.

Se usa junto con [PROMETEO](../prometeo/).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El manifiesto de Mauricio Ortega (voz por defecto) y el Modelo de Charla V2.1. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`oraculo-de-prometeo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/oraculo-de-prometeo_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`oraculo-de-prometeo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/oraculo-de-prometeo_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`oraculo-de-prometeo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/oraculo-de-prometeo_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`oraculo-de-prometeo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/oraculo-de-prometeo_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`oraculo-de-prometeo_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/oraculo-de-prometeo_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `oraculo-de-prometeo/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Oráculo**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

The Oracle of Prometheus is PROMETEO's "second screen": while PROMETEO interviews you to build a tutor, the Oracle reads each question and drafts a dense, no-fluff expert answer ready to paste back. Two fixed blocks: strategic thinking and the answer for PROMETEO. It speaks with Mauricio Ortega's voice by default; if you are a different expert, it first builds your own manifesto with five questions.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `oraculo-de-prometeo_claude.zip` (*Plugins → Add → Upload*); Gemini `oraculo-de-prometeo_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `oraculo-de-prometeo_claude.zip` (chatgpt.com/skills); Microsoft Copilot `oraculo-de-prometeo_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `oraculo-de-prometeo_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Oráculo**.
