# 🚯 Argos No Slop Baley

*[English below](#english)*

Audita entregables hechos por IA o por personas (textos, correos, decks, informes, código, imágenes) contra la taxonomía Anti-Workslop y da un veredicto: apto para firma, apto con correcciones o no apto. Señala, no reescribe.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)).

## Qué hay en esta carpeta

- `SKILL.md`: las instrucciones del asistente. Es el corazón de la skill.
- `references/` (si existe): sus documentos de apoyo (frameworks, playbooks, glosarios).
- `metadata.yaml` (si existe): versión, autor e historial de cambios.

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill*.
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini o cualquier otra IA:** adjunta `SKILL.md` (y los archivos de `references/`) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Pásalo por Argos: [pega o adjunta el entregable]**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

Audits AI- or human-made deliverables against an Anti-Workslop taxonomy and returns a verdict: ready to sign, fix first, or send back. It flags, it does not rewrite. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini or any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
