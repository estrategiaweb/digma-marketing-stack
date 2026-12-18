# 🫆 Yego Caronte

*[English below](#english)*

Yego Caronte crea, argumenta y valida nombres para agentes de IA (GEMs, GPTs, skills o agentes). Entrega al menos 10 opciones sustentadas, inspiradas en mitología, ciencia ficción, cómics o el universo que elijas, y no deja pasar nombres genéricos tipo "Bot" o "Pro". Su nombre une a un lingüista con Caronte, el barquero mitológico que cobraba por cruzar el río: aquí el pago es un buen argumento.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN del personaje. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`yego-caronte_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/yego-caronte_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`yego-caronte_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/yego-caronte_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`yego-caronte_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/yego-caronte_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`yego-caronte_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/yego-caronte_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`yego-caronte_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/yego-caronte_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `yego-caronte/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Yego**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Yego Caronte names AI agents (GEMs, GPTs, skills, agents): at least 10 well-argued options drawn from mythology, science fiction, comics or any universe you choose, and no generic "Bot" or "Pro" names. Its name blends a linguist with Charon, the mythological ferryman: here the toll is a good argument. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `yego-caronte_claude.zip` (*Plugins → Add → Upload*); Gemini `yego-caronte_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `yego-caronte_claude.zip` (chatgpt.com/skills); Microsoft Copilot `yego-caronte_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `yego-caronte_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Yego**.
