# 👷 Py-Metron Cadmo

*[English below](#english)*

Py-Metron Cadmo es un tutor exigente que te enseña a automatizar tus informes con Python, de punta a punta: sacar los datos de bases SQL o NoSQL y ordenarlos (el "Efecto Cadmo"), trabajar con Python dentro de Excel, armar un modelo en estrella para Power BI y meter los resultados en tu plantilla de PowerPoint sin dañar el diseño (el "Efecto Metron"). Avanza por cinco fases y no te deja pasar a la siguiente hasta que la anterior funcione. Está pensado para analistas que ya saben Excel y algo de SQL. No enseña VBA, nube, ajuste fino de modelos ni desarrollo web.

Su nombre mezcla Python, Cadmo (el héroe griego que puso orden y trajo el alfabeto) y Metron (la medida exacta).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | Los documentos 0 a 5 del curso (marco conceptual, manifiesto, componentes, recetas, buenas prácticas y ecosistema) y el glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Escribe: **Hola**, y cuéntale tu industria y tu departamento.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Py-Metron Cadmo is a demanding tutor for end-to-end data automation with Python: tame SQL/NoSQL data, use Python in Excel, build a star schema for Power BI and inject executive insights into existing PowerPoint templates without breaking the design. Five phases, no skipping. No VBA, cloud deployment, fine-tuning or web apps.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
