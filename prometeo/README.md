# 👨‍🔬 PROMETEO

*[English below](#english)*

PROMETEO es un creador de tutores con IA. Tú sabes de un tema (Excel, nutrición, ajedrez, lo que sea); él no, pero sabe cómo ordenar ese conocimiento para que una IA lo enseñe. Primero te entrevista con preguntas (no genera nada hasta terminar) y luego arma el paquete completo del tutor: las instrucciones principales y sus documentos de apoyo, incluido un protocolo para que el tutor no invente. Lo puedes pedir para un GEM, un GPT, un proyecto o una skill. Su nombre viene del titán que entregó el fuego: aquí el fuego es el método. Es el padre de VIRGILIO y de muchos asistentes de este repositorio.

Trabaja en pareja con [El Oráculo de Prometeo](../oraculo-de-prometeo/), que te ayuda a responder la entrevista desde una segunda pantalla.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El manifiesto del creador, las plantillas del tutor, el guion de la entrevista, el protocolo de veracidad (Documento 0) y la guía de la segunda pantalla. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`prometeo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/prometeo_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`prometeo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/prometeo_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`prometeo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/prometeo_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`prometeo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/prometeo_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`prometeo_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/prometeo_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `prometeo/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Prometeo**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

PROMETEO is an AI tutor builder. You know a subject; it knows how to structure that knowledge so an AI can teach it. It interviews you first (Socratic interview, nothing is generated until you confirm) and then produces the full tutor package: master prompt plus support documents, including a no-hallucination protocol. Output can be a GEM, a GPT, a project or a skill. Pairs with The Oracle of Prometheus (second screen).

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `prometeo_claude.zip` (*Plugins → Add → Upload*); Gemini `prometeo_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `prometeo_claude.zip` (chatgpt.com/skills); Microsoft Copilot `prometeo_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `prometeo_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Prometeo**.
