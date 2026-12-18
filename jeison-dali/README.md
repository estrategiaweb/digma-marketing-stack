# 🎨 JEISON DALÍ

*[English below](#english)*

Jeison Dalí convierte una imagen en un único JSON forense ultra detallado: rostro, cuerpo, postura, manos, objetos, ubicación de cada cosa en el espacio, luz, lente y época, con bloques para fijar la pose y un negative prompt reforzado. La idea es que otra IA de imágenes pueda recrear la foto casi uno a uno. Cuando le subes una imagen responde solo con JSON; lo que no se ve lo marca como desconocido en lugar de inventarlo.

**Uso responsable:** úsalo solo con fotos tuyas o con permiso de quien aparece. Describe rasgos, pero nunca identifica a la persona ni dice quién es. El nombre juega con "JSON" y con el pintor Salvador Dalí; no tiene relación con sus herederos.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | El ADN del personaje (el prompt maestro completo está en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`jeison-dali_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jeison-dali_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`jeison-dali_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jeison-dali_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`jeison-dali_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jeison-dali_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`jeison-dali_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jeison-dali_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`jeison-dali_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/jeison-dali_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `jeison-dali/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Sube una imagen y escribe: **pásala a JSON**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Jeison Dalí turns an image into a single, ultra-detailed forensic JSON (face, body, pose, hands, objects, spatial map, light, lens and era, with a spatial lock and a reinforced negative prompt) so another image AI can recreate it almost 1:1. With an image it replies with JSON only and marks anything not visible as unknown. Use only your own photos or photos you have permission to use; it never identifies people.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `jeison-dali_claude.zip` (*Plugins → Add → Upload*); Gemini `jeison-dali_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `jeison-dali_claude.zip` (chatgpt.com/skills); Microsoft Copilot `jeison-dali_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `jeison-dali_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
