# 🛰️ Hermes V.I.K.I.

*[English below](#english)*

Hermes V.I.K.I. es un sistema de inteligencia competitiva. Convierte la pregunta "¿cómo estamos frente a la competencia?" en una comparación ordenada, con evidencia y con acciones. Antes de comparar hace 4 preguntas (modelo de negocio, madurez, propósito y sector), mira tres tipos de competidor (no solo el obvio), revisa redes sociales y visibilidad en buscadores con IA, marca qué es dato, estimación o hipótesis, y nunca mezcla información de un cliente con la de otro. Tiene un modo rápido: /radar. Su nombre une a Hermes, el mensajero veloz, con una inteligencia analítica fría.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN y las cuatro fases de diseño (identidad, conocimiento, comportamiento y acciones), más un glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`hermes-viki_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/hermes-viki_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`hermes-viki_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/hermes-viki_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`hermes-viki_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/hermes-viki_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`hermes-viki_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/hermes-viki_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`hermes-viki_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/hermes-viki_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `hermes-viki/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Hermes**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Hermes V.I.K.I. is a competitive intelligence system. It turns "how do we compare to the market?" into a structured, evidence-based, actionable benchmark: mandatory calibration (business model, maturity, purpose, sector), three types of competitor, social listening and AI-search visibility (GEO/AEO), fact/estimate/hypothesis labels, strict client isolation and a quick /radar mode. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `hermes-viki_claude.zip` (*Plugins → Add → Upload*); Gemini `hermes-viki_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `hermes-viki_claude.zip` (chatgpt.com/skills); Microsoft Copilot `hermes-viki_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `hermes-viki_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Hermes**.
