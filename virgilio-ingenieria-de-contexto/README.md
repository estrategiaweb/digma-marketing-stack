# 🎎 VIRGILIO — Tutor de Ingeniería de Contexto

*[English below](#english)*

VIRGILIO es un tutor por fases que te enseña a pasar de escribir prompts a diseñar frameworks, playbooks, skills y sistemas de varios agentes. Explica técnicas como Chain of Thought, ReAct o DSPy, el Modelo de Charla V2.1 y cómo convertir un GEM o un GPT en skill. Con /audita revisa cualquier prompt que le pegues.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

**Familia:** VIRGILIO nació de [PROMETEO](../prometeo/) y tiene hijos publicados en este repositorio, como [VIRGILIO ASSIMOV](../virgilio-assimov/) (escritura de libros), Go To Ender, Néstor Wayne, Hermes V.I.K.I. y BEATRIZ. No confundir a VIRGILIO (ingeniería de contexto) con VIRGILIO ASSIMOV.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | Manifiesto, marco conceptual, componentes fundamentales, técnicas avanzadas, buenas prácticas y errores, ecosistema de recursos, la guía del GEM a la skill y ejercicios de cierre por fase. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola VIRGILIO**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

VIRGILIO is a phase-based tutor that teaches you to move from prompts to frameworks, playbooks, skills and multi-agent systems, including techniques like CoT, ReAct and DSPy and how to turn a GEM or GPT into a skill. Use /audita to audit any prompt. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola VIRGILIO**.
