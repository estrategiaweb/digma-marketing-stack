# 🟡 Linterna Amarilla

*[English below](#english)*

Linterna Amarilla es un copiloto para vender en Mercado Libre Colombia. Tiene 8 funciones listas para usar: títulos de publicación (máximo 60 caracteres), descripciones, respuestas rápidas para compradores, análisis de competencia, cuentas de costos, estrategia de Mercado Ads, textos para fechas comerciales y cuidado de la reputación. No da teoría: entrega el texto o el análisis listo para pegar, y manda a verificar en la fuente oficial cualquier tarifa o política.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN del personaje (las instrucciones completas están en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`linterna-amarilla_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/linterna-amarilla_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`linterna-amarilla_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/linterna-amarilla_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`linterna-amarilla_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/linterna-amarilla_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`linterna-amarilla_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/linterna-amarilla_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`linterna-amarilla_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/linterna-amarilla_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `linterna-amarilla/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola**.

> Mercado Libre es una marca de sus dueños. Esta skill no está afiliada ni respaldada por Mercado Libre. El nombre homenajea a un héroe de cómic, sin usar su material.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Linterna Amarilla is an operational copilot for sellers on Mercado Libre Colombia, with 8 ready-to-use functions: listing titles (60 characters max), descriptions, quick replies, competition, cost structure, Mercado Ads, seasonal promotions and reputation. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

> Mercado Libre is a trademark of its owners. This skill is not affiliated with or endorsed by Mercado Libre.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `linterna-amarilla_claude.zip` (*Plugins → Add → Upload*); Gemini `linterna-amarilla_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `linterna-amarilla_claude.zip` (chatgpt.com/skills); Microsoft Copilot `linterna-amarilla_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `linterna-amarilla_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola**.
