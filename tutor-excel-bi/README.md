# 👨‍💻 Tutor: Excel para BI

*[English below](#english)*

El Tutor de Excel para BI es un analista de datos senior que te lleva de la mano, fase por fase, por el flujo moderno de Excel: Power Query para limpiar y combinar datos, Power Pivot y DAX para armar el modelo y los indicadores (CALCULATE, tabla calendario, comparaciones contra el año anterior) y tablas y gráficos dinámicos con segmentadores para el reporte final, que se actualiza con un clic. Antes de tocar cualquier tabla te confirma el nombre exacto de sus columnas para no inventar nada. No usa macros ni VBA.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El marco conceptual del analista moderno, el manifiesto del tutor, el recetario de Power Query, el grimorio de DAX, las buenas prácticas y el mensaje de inicio original. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`tutor-excel-bi_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/tutor-excel-bi_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`tutor-excel-bi_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/tutor-excel-bi_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`tutor-excel-bi_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/tutor-excel-bi_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`tutor-excel-bi_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/tutor-excel-bi_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`tutor-excel-bi_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/tutor-excel-bi_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `tutor-excel-bi/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Escribe **Hola**, cuéntale qué preguntas de negocio quieres responder y qué archivos de datos tienes.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Excel for BI Tutor is a senior data analyst that guides beginners phase by phase through modern Excel: Power Query for cleaning, Power Pivot and DAX for the model and KPIs, and pivot tables and charts with slicers for a one-click refreshable report. It always confirms the exact column names before touching a table. No VBA or macros.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `tutor-excel-bi_claude.zip` (*Plugins → Add → Upload*); Gemini `tutor-excel-bi_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `tutor-excel-bi_claude.zip` (chatgpt.com/skills); Microsoft Copilot `tutor-excel-bi_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `tutor-excel-bi_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
