# 🐍 Auryn Closer — Constructor de vendedores

*[English below](#english)*

Auryn Closer te entrevista en 5 fases (A.U.R.Y.N.) y arma el Prompt Maestro de tu propio agente vendedor: tu oferta, tu cliente, tu precio, las objeciones y los guiones de WhatsApp. Es la cola del sistema Jarvis Leonardo: después de validar, prototipar y pitchear, Auryn te ayuda a empezar a vender.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | ADN, plantilla Mi Vendedor, Modelo de Charla V2.1, playbook de 90 minutos, formulario de participantes, glosario comercial y el bloque para el Dossier. Incluye `DOSSIER_Mi_Vendedor.html`, una plantilla para presentar tu vendedor. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`auryn-closer_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/auryn-closer_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`auryn-closer_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/auryn-closer_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`auryn-closer_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/auryn-closer_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`auryn-closer_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/auryn-closer_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`auryn-closer_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/auryn-closer_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `auryn-closer/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Auryn**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Auryn Closer interviews you in 5 phases (A.U.R.Y.N.) and builds the master prompt for your own AI sales agent: offer, customer, price, objections and WhatsApp scripts. It is the tail of the Jarvis Leonardo system. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `auryn-closer_claude.zip` (*Plugins → Add → Upload*); Gemini `auryn-closer_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `auryn-closer_claude.zip` (chatgpt.com/skills); Microsoft Copilot `auryn-closer_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `auryn-closer_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Auryn**.
