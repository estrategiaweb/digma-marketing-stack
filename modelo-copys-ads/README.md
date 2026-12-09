# Ⓜ️ Modelo para Fuentes de Google Ads y Meta Ads

*[English below](#english)*

Este asistente escribe textos para anuncios en Google y en Facebook/Instagram. Primero te pide los datos de tu campaña (empresa, producto, público, sector, objetivo y canal de contacto). Luego busca fuentes confiables sobre las reglas de publicidad de Google Ads y Meta Ads, y después escribe los anuncios respetando los límites de caracteres (títulos de 30, descripciones de 90) y las políticas de cada plataforma. Está construido con el Modelo de Charla V2.1.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN y la metodología Modelo de Charla V2.1. |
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

> Google Ads y Meta Ads son marcas de sus dueños. Este proyecto no está afiliado a ellos.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

This assistant researches verified sources on Google Ads and Meta Ads advertising policies and writes high-conversion ad copy: Google Search ads (30-character headlines, 90-character descriptions) and Meta ads (~250 characters), with a clear call to action. Built with the Modelo de Charla V2.1 method. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

> Google Ads and Meta Ads are trademarks of their owners. This project is not affiliated with them.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola**.
