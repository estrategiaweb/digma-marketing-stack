# 📐 SIGNAL V3.0

*[English below](#english)*

Framework anti-workslop para escribir prompts de presentaciones e infografías en NotebookLM, Gemini y otras IAs: 8 pilares, presets visuales y bloques JSON. Stop the Slop. Send a SIGNAL.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)).

## Qué hay en esta carpeta

- `SKILL.md`: las instrucciones del asistente. Es el corazón de la skill.
- `references/` (si existe): sus documentos de apoyo (frameworks, playbooks, glosarios).
- `metadata.yaml` (si existe): versión, autor e historial de cambios.

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`signal-v3_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/signal-v3_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`signal-v3_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/signal-v3_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`signal-v3_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/signal-v3_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`signal-v3_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/signal-v3_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`signal-v3_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/signal-v3_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `signal-v3/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **SIGNAL: hazme el prompt de las slides sobre [tema]**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

Anti-workslop framework for writing slide-deck and infographic prompts for NotebookLM, Gemini and other AIs: 8 pillars, visual presets and JSON blocks. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `signal-v3_claude.zip` (*Plugins → Add → Upload*); Gemini `signal-v3_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `signal-v3_claude.zip` (chatgpt.com/skills); Microsoft Copilot `signal-v3_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `signal-v3_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
