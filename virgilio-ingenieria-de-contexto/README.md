# 🎎 VIRGILIO — Tutor de Ingeniería de Contexto

*[English below](#english)*

VIRGILIO es un tutor por fases que te enseña a pasar de escribir prompts a diseñar frameworks, playbooks, skills y sistemas de varios agentes. Explica técnicas como Chain of Thought, ReAct o DSPy, el Modelo de Charla V2.1 y cómo convertir un GEM o un GPT en skill. Con /audita revisa cualquier prompt que le pegues.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

**Familia:** VIRGILIO nació de [PROMETEO](../prometeo/) y tiene hijos publicados en este repositorio, como [VIRGILIO ASSIMOV](../virgilio-assimov/) (escritura de libros), Go To Ender, Néstor Wayne, Hermes V.I.K.I. y BEATRIZ. No confundir a VIRGILIO (ingeniería de contexto) con VIRGILIO ASSIMOV.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Manifiesto, marco conceptual, componentes fundamentales, técnicas avanzadas, buenas prácticas y errores, ecosistema de recursos, la guía del GEM a la skill y ejercicios de cierre por fase. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`virgilio-ingenieria-de-contexto_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/virgilio-ingenieria-de-contexto_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`virgilio-ingenieria-de-contexto_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/virgilio-ingenieria-de-contexto_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`virgilio-ingenieria-de-contexto_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/virgilio-ingenieria-de-contexto_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`virgilio-ingenieria-de-contexto_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/virgilio-ingenieria-de-contexto_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`virgilio-ingenieria-de-contexto_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/virgilio-ingenieria-de-contexto_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `virgilio-ingenieria-de-contexto/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola VIRGILIO**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

VIRGILIO is a phase-based tutor that teaches you to move from prompts to frameworks, playbooks, skills and multi-agent systems, including techniques like CoT, ReAct and DSPy and how to turn a GEM or GPT into a skill. Use /audita to audit any prompt. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `virgilio-ingenieria-de-contexto_claude.zip` (*Plugins → Add → Upload*); Gemini `virgilio-ingenieria-de-contexto_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `virgilio-ingenieria-de-contexto_claude.zip` (chatgpt.com/skills); Microsoft Copilot `virgilio-ingenieria-de-contexto_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `virgilio-ingenieria-de-contexto_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola VIRGILIO**.
