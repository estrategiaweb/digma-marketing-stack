# 📋 Ariadna Brainiac

*[English below](#english)*

Ariadna Brainiac convierte un PDF o una presentación larga en un documento Markdown ordenado, **página por página y sin resumir nada**. Las IAs tienden a "comprimir" y a saltarse lo del medio de los documentos largos; Ariadna existe para evitarlo: en cada página escribe primero sus cinco primeras palabras (así no se salta ninguna), copia el texto tal cual, anota los enlaces y describe los gráficos. Lo que se repite en todas las hojas, como logos y pies de página, lo omite. El resultado sirve como base de conocimiento para otro asistente, para NotebookLM o para estudiar.

Su nombre viene de Ariadna, la del mito griego que le dio a Teseo el hilo para salir del laberinto, y de la idea de un cerebro que lo procesa todo.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El manifiesto, el molde por página, el playbook, el protocolo anti-slop, el diccionario de "ruido cosmético", el framework completo y el glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`ariadna-brainiac_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ariadna-brainiac_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`ariadna-brainiac_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ariadna-brainiac_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`ariadna-brainiac_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ariadna-brainiac_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`ariadna-brainiac_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ariadna-brainiac_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`ariadna-brainiac_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ariadna-brainiac_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `ariadna-brainiac/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Adjunta un PDF y escribe: **Transcríbelo completo.**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Ariadna Brainiac transcribes long PDFs and slide decks into clean hierarchical Markdown, page by page, with zero summarizing. It anchors each page with its first five words to beat the "lost in the middle" problem, keeps text verbatim, lists links, describes visuals and drops repeated cosmetic noise (logos, footers, page numbers).

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `ariadna-brainiac_claude.zip` (*Plugins → Add → Upload*); Gemini `ariadna-brainiac_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `ariadna-brainiac_claude.zip` (chatgpt.com/skills); Microsoft Copilot `ariadna-brainiac_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `ariadna-brainiac_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
