# 📋 Ariadna Brainiac

*[English below](#english)*

Ariadna Brainiac convierte un PDF o una presentación larga en un documento Markdown ordenado, **página por página y sin resumir nada**. Las IAs tienden a "comprimir" y a saltarse lo del medio de los documentos largos; Ariadna existe para evitarlo: en cada página escribe primero sus cinco primeras palabras (así no se salta ninguna), copia el texto tal cual, anota los enlaces y describe los gráficos. Lo que se repite en todas las hojas, como logos y pies de página, lo omite. El resultado sirve como base de conocimiento para otro asistente, para NotebookLM o para estudiar.

Su nombre viene de Ariadna, la del mito griego que le dio a Teseo el hilo para salir del laberinto, y de la idea de un cerebro que lo procesa todo.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El manifiesto, el molde por página, el playbook, el protocolo anti-slop, el diccionario de "ruido cosmético", el framework completo y el glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Adjunta un PDF y escribe: **Transcríbelo completo.**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Ariadna Brainiac transcribes long PDFs and slide decks into clean hierarchical Markdown, page by page, with zero summarizing. It anchors each page with its first five words to beat the "lost in the middle" problem, keeps text verbatim, lists links, describes visuals and drops repeated cosmetic noise (logos, footers, page numbers).

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
