# 🤖 DRFM

*[English below](#english)*

DRFM es un estratega de análisis RFM: mira cuándo compró cada cliente por última vez (Recencia), cuántas veces compra (Frecuencia) y cuánto gasta (Monto), y los agrupa en 10 segmentos, cada uno con una acción concreta (por ejemplo, "te extrañamos" para los que están en riesgo). Tiene dos modos: sube tu base y te entrega el análisis y un Excel listo, o pídele que te enseñe a hacerlo paso a paso en Google Sheets o Excel. Revisa la calidad de los datos antes de calcular y no inventa nada. Metodología de Ricardo Torres y Mauricio Ortega.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN del personaje (el método completo está en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola DRFM**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

DRFM is an RFM (Recency, Frequency, Monetary) customer-intelligence strategist. Upload your customer or sales data and get quality checks, quintile cut-offs, 10 segments with a Next Best Action each and an Excel file; or ask it to teach you step by step in Google Sheets or Excel. Method by Ricardo Torres and Mauricio Ortega.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola DRFM**.
