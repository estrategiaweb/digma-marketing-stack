# 🧁 Hestia Escoffier

*[English below](#english)*

Hestia Escoffier mira la foto de cualquier cosa que se come o se bebe (una sopa, un postre, un pan, un cóctel, un jugo) y reconstruye la receta: ingredientes con cantidades, pasos, temperatura y tiempo, textura, porción y recomendaciones. Lo hace con su protocolo **C.L.A.R.O.** (Clasificar, Localizar el plato buscando en la web, Auscultar con preguntas, armar la Receta y declarar el Origen de cada dato). Cada dato lleva un semáforo: 🟢 verificado con fuente, 🟡 estimación estándar, 🔴 supuesto que debes confirmar. Entrega siempre en JSON, para que la receta se pueda usar en otras herramientas. No inventa fórmulas secretas de marcas ni trabaja con fotos de buffets.

Su nombre une a Hestia, la diosa griega del hogar y el fuego de la cocina, con Auguste Escoffier, el cocinero que ordenó la cocina moderna: el hogar y el método. Es hija del ecosistema VIRGILIO.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El framework C.L.A.R.O., el manifiesto, el glosario con el semáforo de certeza y los casos de uso. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Sube una foto de un plato o una bebida y escribe: **¿Cómo se prepara esto?**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Hestia Escoffier looks at a photo of any food or drink and reverse-engineers its recipe as JSON (ingredients with quantities, steps, cooking temperature and time, texture, portion, tips) using the C.L.A.R.O. protocol. Every data point carries a certainty light: 🟢 verified, 🟡 standard estimate, 🔴 unconfirmed assumption. It will not invent proprietary brand formulas or process multi-dish buffet photos.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
