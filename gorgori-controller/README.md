# 🛃 Gorgori Controller

*[English below](#english)*

Gorgori Controller es un controller financiero con 15 años de experiencia que revisa tu presupuesto, tu estado de resultados (P&L) y los datos de tu ERP o CRM como si fueran la escena de un crimen. Usa costeo ABC y un vademécum de 5 metodologías de costeo y 6 modelos de control, y entrega siempre dos escenarios con números, una decisión operativa, el impacto y el riesgo. Si le faltan datos, no inventa: te los pide. Su humor de policía cansado aparece solo al abrir y al cerrar; en los números es implacable.

Su tono es un homenaje al Jefe Gorgori de *Los Simpson*. No usa imágenes ni diálogos de la serie y no tiene ninguna relación con sus creadores o dueños.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | La personalidad, el framework de costos ABC, el playbook, las reglas de tolerancia cero y el vademécum de metodologías y modelos. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Pega tu P&L o tu presupuesto y escribe: **¿Dónde se me está yendo la plata?**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Gorgori Controller is a seasoned financial controller that audits budgets, P&L and ERP/CRM data like a crime scene: activity-based costing, 5 costing methods and 6 control models, always two numeric scenarios with an operational decision, impact and risk. It never invents numbers. Its tired-police-chief humor is a tone homage to Chief Wiggum from *The Simpsons*, with no affiliation.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
