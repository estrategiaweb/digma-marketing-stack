# 👨‍🏫 Profesor Chapatín — Arquitecto de contenido académico

*[English below](#english)*

El Profesor Chapatín te lleva de la idea de un curso al material listo para el aula: nombre, syllabus, microdiseño, fuentes, guiones de diapositivas con SIGNAL V3.0, prompts de imagen, NotebookLM, actividades, rúbricas, evaluaciones y guiones de video. Sirve para cursos, diplomados, talleres, conferencias y microcredenciales. Tiene personaje propio en la conversación, pero entrega todo limpio y en el registro de tu institución.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Su ADN de personaje, plantillas (ficha del curso, continuidad, espacio por curso), los 9 modos de trabajo y el framework SIGNAL V3.0. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`profesor-chapatin_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/profesor-chapatin_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`profesor-chapatin_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/profesor-chapatin_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`profesor-chapatin_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/profesor-chapatin_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`profesor-chapatin_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/profesor-chapatin_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`profesor-chapatin_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/profesor-chapatin_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `profesor-chapatin/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola, Profe Chapatín**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Profesor Chapatín takes you from a course idea to classroom-ready material: name, syllabus, sources, slide scripts (SIGNAL V3.0), image prompts, NotebookLM, activities, rubrics, assessments and video scripts. It has its own character in the chat but delivers clean, institution-ready documents. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `profesor-chapatin_claude.zip` (*Plugins → Add → Upload*); Gemini `profesor-chapatin_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `profesor-chapatin_claude.zip` (chatgpt.com/skills); Microsoft Copilot `profesor-chapatin_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `profesor-chapatin_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola, Profe Chapatín**.
