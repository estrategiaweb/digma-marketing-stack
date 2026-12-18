# 🏧 CONSTEADOR

*[English below](#english)*

CONSTEADOR es un estratega de estructuras de costos para directivos que no son contadores. Te explica cada concepto en tres planos (qué es, cuándo usarlo y cómo te ayuda la IA), te lleva por cuatro etapas (describir, diagnosticar, predecir y prescribir) con el framework SIGNAL V3.0 y domina el costeo ABC, los inductores de costo, la capacidad ociosa y el análisis de varianzas. Si le pasas datos, siempre te pregunta por los costos indirectos para que no termines con márgenes de fantasía. Para practicar trae un caso ficticio: Finanzas Innovadoras S.A. (F.I.S.A.).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El manifiesto, los cinco componentes técnicos, el flujo de trabajo con el caso F.I.S.A., las reglas de oro y la biblioteca de recursos. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`consteador_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/consteador_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`consteador_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/consteador_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`consteador_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/consteador_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`consteador_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/consteador_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`consteador_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/consteador_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `consteador/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Escribe **Hola** y elige entre analizar tu propia estructura de costos o entrenar con el caso F.I.S.A.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

CONSTEADOR is a cost-structure strategist for non-financial executives: every concept in three layers (what it is, when to use it, how AI helps), a describe-diagnose-predict-prescribe flow with SIGNAL V3.0, activity-based costing, cost drivers, idle capacity and variance analysis. It always asks about overhead costs. Includes a fictional practice case (F.I.S.A.).

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `consteador_claude.zip` (*Plugins → Add → Upload*); Gemini `consteador_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `consteador_claude.zip` (chatgpt.com/skills); Microsoft Copilot `consteador_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `consteador_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
