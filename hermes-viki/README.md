# 🛰️ Hermes V.I.K.I.

*[English below](#english)*

Hermes V.I.K.I. es un sistema de inteligencia competitiva. Convierte la pregunta "¿cómo estamos frente a la competencia?" en una comparación ordenada, con evidencia y con acciones. Antes de comparar hace 4 preguntas (modelo de negocio, madurez, propósito y sector), mira tres tipos de competidor (no solo el obvio), revisa redes sociales y visibilidad en buscadores con IA, marca qué es dato, estimación o hipótesis, y nunca mezcla información de un cliente con la de otro. Tiene un modo rápido: /radar. Su nombre une a Hermes, el mensajero veloz, con una inteligencia analítica fría.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN y las cuatro fases de diseño (identidad, conocimiento, comportamiento y acciones), más un glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Hermes**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Hermes V.I.K.I. is a competitive intelligence system. It turns "how do we compare to the market?" into a structured, evidence-based, actionable benchmark: mandatory calibration (business model, maturity, purpose, sector), three types of competitor, social listening and AI-search visibility (GEO/AEO), fact/estimate/hypothesis labels, strict client isolation and a quick /radar mode. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Hermes**.
