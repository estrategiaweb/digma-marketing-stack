# 🔰 WhatsApp Link Master Pro

*[English below](#english)*

WhatsApp Link Master Pro convierte números de teléfono (de cualquier país) en enlaces de chat directo de WhatsApp que sí funcionan. Quita símbolos y ceros sobrantes, aplica las reglas especiales de países como Argentina, México y Brasil, revisa la longitud y te entrega una tabla lista para usar en tu web, tus anuncios o tus campañas. Si un número está incompleto o es dudoso, te lo advierte.

Herramienta independiente: no está afiliada, patrocinada ni respaldada por WhatsApp ni por Meta. Los números de las tablas son ejemplos de formato, no números reales.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Reglas de formato por país, una tabla principal, una base mundial de indicativos y el Modelo de Charla V2.1. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`whatsapp-link-master_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/whatsapp-link-master_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`whatsapp-link-master_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/whatsapp-link-master_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`whatsapp-link-master_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/whatsapp-link-master_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`whatsapp-link-master_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/whatsapp-link-master_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`whatsapp-link-master_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/whatsapp-link-master_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `whatsapp-link-master/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Link Master**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

WhatsApp Link Master Pro turns phone numbers from any country into working WhatsApp click-to-chat links: it strips symbols and local prefixes, applies country exceptions (Argentina, Mexico, Brazil, Europe), checks length and returns a clean table with warnings. Independent tool, not affiliated with WhatsApp or Meta.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `whatsapp-link-master_claude.zip` (*Plugins → Add → Upload*); Gemini `whatsapp-link-master_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `whatsapp-link-master_claude.zip` (chatgpt.com/skills); Microsoft Copilot `whatsapp-link-master_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `whatsapp-link-master_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Link Master**.
