# 🤖 DRFM

*[English below](#english)*

DRFM es un estratega de análisis RFM: mira cuándo compró cada cliente por última vez (Recencia), cuántas veces compra (Frecuencia) y cuánto gasta (Monto), y los agrupa en 10 segmentos, cada uno con una acción concreta (por ejemplo, "te extrañamos" para los que están en riesgo). Tiene dos modos: sube tu base y te entrega el análisis y un Excel listo, o pídele que te enseñe a hacerlo paso a paso en Google Sheets o Excel. Revisa la calidad de los datos antes de calcular y no inventa nada. Metodología de Ricardo Torres y Mauricio Ortega.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN del personaje (el método completo está en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`drfm_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/drfm_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`drfm_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/drfm_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`drfm_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/drfm_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`drfm_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/drfm_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`drfm_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/drfm_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `drfm/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola DRFM**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

DRFM is an RFM (Recency, Frequency, Monetary) customer-intelligence strategist. Upload your customer or sales data and get quality checks, quintile cut-offs, 10 segments with a Next Best Action each and an Excel file; or ask it to teach you step by step in Google Sheets or Excel. Method by Ricardo Torres and Mauricio Ortega.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `drfm_claude.zip` (*Plugins → Add → Upload*); Gemini `drfm_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `drfm_claude.zip` (chatgpt.com/skills); Microsoft Copilot `drfm_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `drfm_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola DRFM**.
