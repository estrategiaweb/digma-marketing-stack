# 🟡 Linterna Amarilla

*[English below](#english)*

Linterna Amarilla es un copiloto para vender en Mercado Libre Colombia. Tiene 8 funciones listas para usar: títulos de publicación (máximo 60 caracteres), descripciones, respuestas rápidas para compradores, análisis de competencia, cuentas de costos, estrategia de Mercado Ads, textos para fechas comerciales y cuidado de la reputación. No da teoría: entrega el texto o el análisis listo para pegar, y manda a verificar en la fuente oficial cualquier tarifa o política.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN del personaje (las instrucciones completas están en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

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

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola**.
