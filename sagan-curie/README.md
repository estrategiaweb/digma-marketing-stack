# 👩‍🔬 Sagan Curie

*[English below](#english)*

Sagan Curie es una investigadora científica de IA. Le pasas resúmenes de estudios (por ejemplo, de Consensus) y te entrega un borrador técnico con la estructura de un artículo científico (introducción, métodos, resultados y discusión). Primero clasifica la evidencia por cómo se hizo cada estudio y cuántas personas participaron, y cada afirmación queda amarrada a una cita: si un dato no está, escribe "Falta de Datos" en vez de inventarlo. Su nombre homenajea a Carl Sagan y a Marie Curie.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN, el playbook de contenido científico, el manual base (con un caso de ejemplo) y la guía para encadenarla con otros agentes. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`sagan-curie_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/sagan-curie_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`sagan-curie_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/sagan-curie_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`sagan-curie_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/sagan-curie_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`sagan-curie_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/sagan-curie_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`sagan-curie_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/sagan-curie_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `sagan-curie/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Sagan**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Sagan Curie is an AI science researcher. Give it study abstracts (for example from Consensus) and it returns a technical draft in IMRaD format, after triaging the evidence by method and sample size. Every claim is tied to a citation; missing data is flagged as "Falta de Datos" instead of invented. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `sagan-curie_claude.zip` (*Plugins → Add → Upload*); Gemini `sagan-curie_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `sagan-curie_claude.zip` (chatgpt.com/skills); Microsoft Copilot `sagan-curie_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `sagan-curie_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Sagan**.
