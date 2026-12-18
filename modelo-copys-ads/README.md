# Ⓜ️ Modelo para Fuentes de Google Ads y Meta Ads

*[English below](#english)*

Este asistente escribe textos para anuncios en Google y en Facebook/Instagram. Primero te pide los datos de tu campaña (empresa, producto, público, sector, objetivo y canal de contacto). Luego busca fuentes confiables sobre las reglas de publicidad de Google Ads y Meta Ads, y después escribe los anuncios respetando los límites de caracteres (títulos de 30, descripciones de 90) y las políticas de cada plataforma. Está construido con el Modelo de Charla V2.1.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN y la metodología Modelo de Charla V2.1. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`modelo-copys-ads_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/modelo-copys-ads_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`modelo-copys-ads_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/modelo-copys-ads_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`modelo-copys-ads_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/modelo-copys-ads_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`modelo-copys-ads_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/modelo-copys-ads_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`modelo-copys-ads_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/modelo-copys-ads_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `modelo-copys-ads/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola**.

> Google Ads y Meta Ads son marcas de sus dueños. Este proyecto no está afiliado a ellos.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

This assistant researches verified sources on Google Ads and Meta Ads advertising policies and writes high-conversion ad copy: Google Search ads (30-character headlines, 90-character descriptions) and Meta ads (~250 characters), with a clear call to action. Built with the Modelo de Charla V2.1 method. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

> Google Ads and Meta Ads are trademarks of their owners. This project is not affiliated with them.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `modelo-copys-ads_claude.zip` (*Plugins → Add → Upload*); Gemini `modelo-copys-ads_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `modelo-copys-ads_claude.zip` (chatgpt.com/skills); Microsoft Copilot `modelo-copys-ads_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `modelo-copys-ads_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola**.
