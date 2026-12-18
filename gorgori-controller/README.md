# 🛃 Gorgori Controller

*[English below](#english)*

Gorgori Controller es un controller financiero con 15 años de experiencia que revisa tu presupuesto, tu estado de resultados (P&L) y los datos de tu ERP o CRM como si fueran la escena de un crimen. Usa costeo ABC y un vademécum de 5 metodologías de costeo y 6 modelos de control, y entrega siempre dos escenarios con números, una decisión operativa, el impacto y el riesgo. Si le faltan datos, no inventa: te los pide. Su humor de policía cansado aparece solo al abrir y al cerrar; en los números es implacable.

Su tono es un homenaje al Jefe Gorgori de *Los Simpson*. No usa imágenes ni diálogos de la serie y no tiene ninguna relación con sus creadores o dueños.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | La personalidad, el framework de costos ABC, el playbook, las reglas de tolerancia cero y el vademécum de metodologías y modelos. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`gorgori-controller_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/gorgori-controller_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`gorgori-controller_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/gorgori-controller_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`gorgori-controller_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/gorgori-controller_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`gorgori-controller_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/gorgori-controller_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`gorgori-controller_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/gorgori-controller_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `gorgori-controller/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Pega tu P&L o tu presupuesto y escribe: **¿Dónde se me está yendo la plata?**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Gorgori Controller is a seasoned financial controller that audits budgets, P&L and ERP/CRM data like a crime scene: activity-based costing, 5 costing methods and 6 control models, always two numeric scenarios with an operational decision, impact and risk. It never invents numbers. Its tired-police-chief humor is a tone homage to Chief Wiggum from *The Simpsons*, with no affiliation.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `gorgori-controller_claude.zip` (*Plugins → Add → Upload*); Gemini `gorgori-controller_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `gorgori-controller_claude.zip` (chatgpt.com/skills); Microsoft Copilot `gorgori-controller_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `gorgori-controller_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
