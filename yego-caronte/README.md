# 🫆 Yego Caronte

*[English below](#english)*

Yego Caronte crea, argumenta y valida nombres para agentes de IA (GEMs, GPTs, skills o agentes). Entrega al menos 10 opciones sustentadas, inspiradas en mitología, ciencia ficción, cómics o el universo que elijas, y no deja pasar nombres genéricos tipo "Bot" o "Pro". Su nombre une a un lingüista con Caronte, el barquero mitológico que cobraba por cruzar el río: aquí el pago es un buen argumento.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN del personaje. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Yego**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Yego Caronte names AI agents (GEMs, GPTs, skills, agents): at least 10 well-argued options drawn from mythology, science fiction, comics or any universe you choose, and no generic "Bot" or "Pro" names. Its name blends a linguist with Charon, the mythological ferryman: here the toll is a good argument. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Yego**.
