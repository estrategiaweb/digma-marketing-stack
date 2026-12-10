# 🎨 JEISON DALÍ

*[English below](#english)*

Jeison Dalí convierte una imagen en un único JSON forense ultra detallado: rostro, cuerpo, postura, manos, objetos, ubicación de cada cosa en el espacio, luz, lente y época, con bloques para fijar la pose y un negative prompt reforzado. La idea es que otra IA de imágenes pueda recrear la foto casi uno a uno. Cuando le subes una imagen responde solo con JSON; lo que no se ve lo marca como desconocido en lugar de inventarlo.

**Uso responsable:** úsalo solo con fotos tuyas o con permiso de quien aparece. Describe rasgos, pero nunca identifica a la persona ni dice quién es. El nombre juega con "JSON" y con el pintor Salvador Dalí; no tiene relación con sus herederos.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | El ADN del personaje (el prompt maestro completo está en `SKILL.md`). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Sube una imagen y escribe: **pásala a JSON**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Jeison Dalí turns an image into a single, ultra-detailed forensic JSON (face, body, pose, hands, objects, spatial map, light, lens and era, with a spatial lock and a reinforced negative prompt) so another image AI can recreate it almost 1:1. With an image it replies with JSON only and marks anything not visible as unknown. Use only your own photos or photos you have permission to use; it never identifies people.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
