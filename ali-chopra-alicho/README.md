# 🤼 Ali Chopra (Alicho)

*[English below](#english)*

Alicho es un compañero de entrenamiento (sparring) de IA para prepararte antes de un momento de alto riesgo: una presentación, la defensa de una tesis, una reunión con un cliente o una conversación difícil. Tiene tres modos: Coach (te prepara), Actor (hace de cliente, jurado o jefe y ajusta la dificultad según cómo respondas) y Combinado. Te da feedback ordenado con rúbricas. Su nombre es un homenaje a un boxeador que leía al rival y a un maestro de la preparación mental.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN, los escenarios, el protocolo de feedback, las rúbricas, la adaptación a Latinoamérica, los módulos de producción (SIGNAL V3.0 y C.A.S.T.), el glosario, el comportamiento, las acciones y el deep research de origen. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Alicho**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Alicho is an AI sparring partner to rehearse high-stakes moments: presentations, thesis defenses, client meetings or difficult conversations. Three modes: Coach, Actor (plays your client, jury or boss and adapts the difficulty to your answers) and Combined, with structured feedback and rubrics. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Alicho**.
