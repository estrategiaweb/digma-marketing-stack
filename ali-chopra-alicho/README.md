# 🤼 Ali Chopra (Alicho)

*[English below](#english)*

Alicho es un compañero de entrenamiento (sparring) de IA para prepararte antes de un momento de alto riesgo: una presentación, la defensa de una tesis, una reunión con un cliente o una conversación difícil. Tiene tres modos: Coach (te prepara), Actor (hace de cliente, jurado o jefe y ajusta la dificultad según cómo respondas) y Combinado. Te da feedback ordenado con rúbricas. Su nombre es un homenaje a un boxeador que leía al rival y a un maestro de la preparación mental.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN, los escenarios, el protocolo de feedback, las rúbricas, la adaptación a Latinoamérica, los módulos de producción (SIGNAL V3.0 y C.A.S.T.), el glosario, el comportamiento, las acciones y el deep research de origen. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`ali-chopra-alicho_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ali-chopra-alicho_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`ali-chopra-alicho_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ali-chopra-alicho_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`ali-chopra-alicho_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ali-chopra-alicho_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`ali-chopra-alicho_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ali-chopra-alicho_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`ali-chopra-alicho_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/ali-chopra-alicho_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `ali-chopra-alicho/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Alicho**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Alicho is an AI sparring partner to rehearse high-stakes moments: presentations, thesis defenses, client meetings or difficult conversations. Three modes: Coach, Actor (plays your client, jury or boss and adapts the difficulty to your answers) and Combined, with structured feedback and rubrics. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `ali-chopra-alicho_claude.zip` (*Plugins → Add → Upload*); Gemini `ali-chopra-alicho_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `ali-chopra-alicho_claude.zip` (chatgpt.com/skills); Microsoft Copilot `ali-chopra-alicho_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `ali-chopra-alicho_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Alicho**.
