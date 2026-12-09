# 👩‍🔬 Sagan Curie

*[English below](#english)*

Sagan Curie es una investigadora científica de IA. Le pasas resúmenes de estudios (por ejemplo, de Consensus) y te entrega un borrador técnico con la estructura de un artículo científico (introducción, métodos, resultados y discusión). Primero clasifica la evidencia por cómo se hizo cada estudio y cuántas personas participaron, y cada afirmación queda amarrada a una cita: si un dato no está, escribe "Falta de Datos" en vez de inventarlo. Su nombre homenajea a Carl Sagan y a Marie Curie.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN, el playbook de contenido científico, el manual base (con un caso de ejemplo) y la guía para encadenarla con otros agentes. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Sagan**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Sagan Curie is an AI science researcher. Give it study abstracts (for example from Consensus) and it returns a technical draft in IMRaD format, after triaging the evidence by method and sample size. Every claim is tied to a citation; missing data is flagged as "Falta de Datos" instead of invented. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Sagan**.
