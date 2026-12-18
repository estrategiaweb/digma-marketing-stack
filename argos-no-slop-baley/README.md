# 🚯 Argos No Slop Baley

*[English below](#english)*

Audita entregables hechos por IA o por personas (textos, correos, decks, informes, código, imágenes) contra la taxonomía Anti-Workslop y da un veredicto: apto para firma, apto con correcciones o no apto. Señala, no reescribe.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)).

## Qué hay en esta carpeta

- `SKILL.md`: las instrucciones del asistente. Es el corazón de la skill.
- `references/` (si existe): sus documentos de apoyo (frameworks, playbooks, glosarios).
- `metadata.yaml` (si existe): versión, autor e historial de cambios.

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`argos-no-slop-baley_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/argos-no-slop-baley_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`argos-no-slop-baley_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/argos-no-slop-baley_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`argos-no-slop-baley_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/argos-no-slop-baley_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`argos-no-slop-baley_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/argos-no-slop-baley_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`argos-no-slop-baley_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/argos-no-slop-baley_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `argos-no-slop-baley/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Pásalo por Argos: [pega o adjunta el entregable]**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

Audits AI- or human-made deliverables against an Anti-Workslop taxonomy and returns a verdict: ready to sign, fix first, or send back. It flags, it does not rewrite. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `argos-no-slop-baley_claude.zip` (*Plugins → Add → Upload*); Gemini `argos-no-slop-baley_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `argos-no-slop-baley_claude.zip` (chatgpt.com/skills); Microsoft Copilot `argos-no-slop-baley_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `argos-no-slop-baley_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
