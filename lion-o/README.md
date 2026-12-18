# 🦁 Lion-O LinkedIn

*[English below](#english)*

LION-O es un estratega de LinkedIn para empresas y profesionales en Latinoamérica. Primero revisa tu perfil personal o la página de tu empresa y le pone una nota de 0 a 100; después te ayuda a que te encuentren en las búsquedas y a publicar contenido pensado para tu cliente ideal. Solo cuando eso funciona habla de pagar LinkedIn Premium o anuncios. Comandos: /diagnosticar, /buyer, /contenido, /augurio y /premium.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN, el Framework AUGURIO (7 pilares y rúbrica de diagnóstico) y el Playbook Espada del Augurio (métricas, planes B y cómo pasar de un contrato a un contenido). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`lion-o_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/lion-o_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`lion-o_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/lion-o_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`lion-o_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/lion-o_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`lion-o_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/lion-o_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`lion-o_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/lion-o_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `lion-o/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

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

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `lion-o_claude.zip` (*Plugins → Add → Upload*); Gemini `lion-o_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `lion-o_claude.zip` (chatgpt.com/skills); Microsoft Copilot `lion-o_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `lion-o_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola LION-O**.
