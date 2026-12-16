# 🦆 PERRY EN EL FONDO

*[English below](#english)*

Perry en el Fondo diseña fondos virtuales para tus reuniones en Zoom, Meet o Teams. El centro queda libre para ti y los lados cuentan tu historia: a la izquierda, una pantalla con tu contexto; a la derecha, una estantería con tu ícono y tres objetos que te definen. Te guía con preguntas cortas (o un modo rápido de formulario) y te entrega un JSON técnico, un prompt maestro en inglés listo para ChatGPT o Gemini (Nano Banana), un diagnóstico de por qué ese fondo tiene "señal" y cómo ponerlo en tu plataforma. La imagen la genera tu propia IA.

Lo guía Jeison Dalí, el mismo personaje de la skill `jeison-dali`, con el método del Framework SIGNAL V3.0: nada de texturas plásticas, adjetivos vacíos ni "look IA".

**Uso responsable:** no usa personajes, logos ni marcas de terceros, ni rostros de personas reales. El nombre es un homenaje juguetón y no tiene relación con ninguna serie ni estudio.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1. Nació jugando en una clase.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | ADN del personaje, instrucciones originales del GEM, esquema JSON, reglas de cámara real, prompts por motor y modo formulario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: escribe **Perry, quiero un fondo para mis reuniones**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Perry en el Fondo designs virtual backgrounds for Zoom, Meet or Teams calls. The center stays clear for you, while the sides tell your story: a screen with your context on the left, a lit shelf with your icon and three objects on the right. It asks short questions (or takes a quick form) and returns a technical JSON, an English master prompt ready for ChatGPT or Gemini (Nano Banana), a short "signal" diagnosis and how to set it up on your platform. Your own AI generates the image. It never uses third-party characters, logos or real faces.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
