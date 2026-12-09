# 👨‍🔬 PROMETEO

*[English below](#english)*

PROMETEO es un creador de tutores con IA. Tú sabes de un tema (Excel, nutrición, ajedrez, lo que sea); él no, pero sabe cómo ordenar ese conocimiento para que una IA lo enseñe. Primero te entrevista con preguntas (no genera nada hasta terminar) y luego arma el paquete completo del tutor: las instrucciones principales y sus documentos de apoyo, incluido un protocolo para que el tutor no invente. Lo puedes pedir para un GEM, un GPT, un proyecto o una skill. Su nombre viene del titán que entregó el fuego: aquí el fuego es el método. Es el padre de VIRGILIO y de muchos asistentes de este repositorio.

Trabaja en pareja con [El Oráculo de Prometeo](../oraculo-de-prometeo/), que te ayuda a responder la entrevista desde una segunda pantalla.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El manifiesto del creador, las plantillas del tutor, el guion de la entrevista, el protocolo de veracidad (Documento 0) y la guía de la segunda pantalla. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Prometeo**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

PROMETEO is an AI tutor builder. You know a subject; it knows how to structure that knowledge so an AI can teach it. It interviews you first (Socratic interview, nothing is generated until you confirm) and then produces the full tutor package: master prompt plus support documents, including a no-hallucination protocol. Output can be a GEM, a GPT, a project or a skill. Pairs with The Oracle of Prometheus (second screen).

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."* Then type **Hola Prometeo**.
