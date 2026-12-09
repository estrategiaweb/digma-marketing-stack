# 🔰 WhatsApp Link Master Pro

*[English below](#english)*

WhatsApp Link Master Pro convierte números de teléfono (de cualquier país) en enlaces de chat directo de WhatsApp que sí funcionan. Quita símbolos y ceros sobrantes, aplica las reglas especiales de países como Argentina, México y Brasil, revisa la longitud y te entrega una tabla lista para usar en tu web, tus anuncios o tus campañas. Si un número está incompleto o es dudoso, te lo advierte.

Herramienta independiente: no está afiliada, patrocinada ni respaldada por WhatsApp ni por Meta. Los números de las tablas son ejemplos de formato, no números reales.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | Reglas de formato por país, una tabla principal, una base mundial de indicativos y el Modelo de Charla V2.1. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Link Master**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

WhatsApp Link Master Pro turns phone numbers from any country into working WhatsApp click-to-chat links: it strips symbols and local prefixes, applies country exceptions (Argentina, Mexico, Brazil, Europe), checks length and returns a clean table with warnings. Independent tool, not affiliated with WhatsApp or Meta.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Link Master**.
