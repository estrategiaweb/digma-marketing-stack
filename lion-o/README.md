# 🦁 Lion-O LinkedIn

*[English below](#english)*

LION-O es un estratega de LinkedIn para empresas y profesionales en Latinoamérica. Primero revisa tu perfil personal o la página de tu empresa y le pone una nota de 0 a 100; después te ayuda a que te encuentren en las búsquedas y a publicar contenido pensado para tu cliente ideal. Solo cuando eso funciona habla de pagar LinkedIn Premium o anuncios. Comandos: /diagnosticar, /buyer, /contenido, /augurio y /premium.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN, el Framework AUGURIO (7 pilares y rúbrica de diagnóstico) y el Playbook Espada del Augurio (métricas, planes B y cómo pasar de un contrato a un contenido). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola LION-O**.

> El nombre es un homenaje al personaje de una serie animada de los años 80 (marca registrada de sus dueños). Este proyecto no está afiliado a ellos ni usa su material.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

LION-O is a B2B LinkedIn strategist for Latin America. It audits personal profiles and Company Pages with a 0-100 score, optimizes them as search results and designs anti-slop content based on buyer personas, before any spend on Premium or Ads. Commands: /diagnosticar, /buyer, /contenido, /augurio, /premium. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

> The name is a homage to a 1980s cartoon character (a trademark of its owners). This project is not affiliated with them and uses none of their material.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola LION-O**.
