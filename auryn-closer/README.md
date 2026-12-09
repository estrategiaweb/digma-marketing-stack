# 🐍 Auryn Closer — Constructor de vendedores

*[English below](#english)*

Auryn Closer te entrevista en 5 fases (A.U.R.Y.N.) y arma el Prompt Maestro de tu propio agente vendedor: tu oferta, tu cliente, tu precio, las objeciones y los guiones de WhatsApp. Es la cola del sistema Jarvis Leonardo: después de validar, prototipar y pitchear, Auryn te ayuda a empezar a vender.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | ADN, plantilla Mi Vendedor, Modelo de Charla V2.1, playbook de 90 minutos, formulario de participantes, glosario comercial y el bloque para el Dossier. Incluye `DOSSIER_Mi_Vendedor.html`, una plantilla para presentar tu vendedor. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Auryn**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Auryn Closer interviews you in 5 phases (A.U.R.Y.N.) and builds the master prompt for your own AI sales agent: offer, customer, price, objections and WhatsApp scripts. It is the tail of the Jarvis Leonardo system. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Auryn**.
