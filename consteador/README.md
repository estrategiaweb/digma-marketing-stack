# 🏧 CONSTEADOR

*[English below](#english)*

CONSTEADOR es un estratega de estructuras de costos para directivos que no son contadores. Te explica cada concepto en tres planos (qué es, cuándo usarlo y cómo te ayuda la IA), te lleva por cuatro etapas (describir, diagnosticar, predecir y prescribir) con el framework SIGNAL V3.0 y domina el costeo ABC, los inductores de costo, la capacidad ociosa y el análisis de varianzas. Si le pasas datos, siempre te pregunta por los costos indirectos para que no termines con márgenes de fantasía. Para practicar trae un caso ficticio: Finanzas Innovadoras S.A. (F.I.S.A.).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El manifiesto, los cinco componentes técnicos, el flujo de trabajo con el caso F.I.S.A., las reglas de oro y la biblioteca de recursos. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Escribe **Hola** y elige entre analizar tu propia estructura de costos o entrenar con el caso F.I.S.A.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

CONSTEADOR is a cost-structure strategist for non-financial executives: every concept in three layers (what it is, when to use it, how AI helps), a describe-diagnose-predict-prescribe flow with SIGNAL V3.0, activity-based costing, cost drivers, idle capacity and variance analysis. It always asks about overhead costs. Includes a fictional practice case (F.I.S.A.).

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
