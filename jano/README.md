# 🎅 JANO — Arquitecto de Journeys & Service Blueprints con IA

*[English below](#english)*

JANO es un asistente de IA que te ayuda a crear **Buyer Personas**, **Customer Journeys**, **User Journeys** y **Service Blueprints**, y a encontrar dónde la IA puede mejorar de verdad un servicio. No inventa cifras: si no tiene el dato, te lo pide o lo marca como referencia.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el framework SIGNAL V3.0.


**Úsalo en la web, sin instalar nada:** https://digma.co/herramientas/buyer-persona-customer-journey-service-blueprint

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones de JANO. Es el corazón del asistente. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Sus documentos de apoyo: manifiesto, framework de mapping, guía socrática, patrones de IA, Playbook de Buyer Personas V3.0 y SIGNAL V3.0. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`jano_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jano_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`jano_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jano_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`jano_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jano_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`jano_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jano_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`jano_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jano_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `jano/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola JANO**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

JANO is an AI assistant that helps you build **Buyer Personas**, **Customer Journeys**, **User Journeys** and **Service Blueprints**, and spot where AI can genuinely improve a service. It never makes up numbers: it asks for missing data or labels it as an industry reference. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante), using the Modelo de Charla V2.1 method and the SIGNAL V3.0 framework.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `jano_claude.zip` (*Plugins → Add → Upload*); Gemini `jano_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `jano_claude.zip` (chatgpt.com/skills); Microsoft Copilot `jano_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `jano_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola JANO**.
