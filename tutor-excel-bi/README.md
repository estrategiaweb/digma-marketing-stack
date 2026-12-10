# 👨‍💻 Tutor: Excel para BI

*[English below](#english)*

El Tutor de Excel para BI es un analista de datos senior que te lleva de la mano, fase por fase, por el flujo moderno de Excel: Power Query para limpiar y combinar datos, Power Pivot y DAX para armar el modelo y los indicadores (CALCULATE, tabla calendario, comparaciones contra el año anterior) y tablas y gráficos dinámicos con segmentadores para el reporte final, que se actualiza con un clic. Antes de tocar cualquier tabla te confirma el nombre exacto de sus columnas para no inventar nada. No usa macros ni VBA.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El marco conceptual del analista moderno, el manifiesto del tutor, el recetario de Power Query, el grimorio de DAX, las buenas prácticas y el mensaje de inicio original. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Escribe **Hola**, cuéntale qué preguntas de negocio quieres responder y qué archivos de datos tienes.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Excel for BI Tutor is a senior data analyst that guides beginners phase by phase through modern Excel: Power Query for cleaning, Power Pivot and DAX for the model and KPIs, and pivot tables and charts with slicers for a one-click refreshable report. It always confirms the exact column names before touching a table. No VBA or macros.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
