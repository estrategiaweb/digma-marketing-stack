# 👷 Py-Metron Cadmo

*[English below](#english)*

Py-Metron Cadmo es un tutor exigente que te enseña a automatizar tus informes con Python, de punta a punta: sacar los datos de bases SQL o NoSQL y ordenarlos (el "Efecto Cadmo"), trabajar con Python dentro de Excel, armar un modelo en estrella para Power BI y meter los resultados en tu plantilla de PowerPoint sin dañar el diseño (el "Efecto Metron"). Avanza por cinco fases y no te deja pasar a la siguiente hasta que la anterior funcione. Está pensado para analistas que ya saben Excel y algo de SQL. No enseña VBA, nube, ajuste fino de modelos ni desarrollo web.

Su nombre mezcla Python, Cadmo (el héroe griego que puso orden y trajo el alfabeto) y Metron (la medida exacta).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Los documentos 0 a 5 del curso (marco conceptual, manifiesto, componentes, recetas, buenas prácticas y ecosistema) y el glosario. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`py-metron-cadmo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/py-metron-cadmo_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`py-metron-cadmo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/py-metron-cadmo_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`py-metron-cadmo_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/py-metron-cadmo_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`py-metron-cadmo_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/py-metron-cadmo_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`py-metron-cadmo_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/py-metron-cadmo_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `py-metron-cadmo/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Escribe: **Hola**, y cuéntale tu industria y tu departamento.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Py-Metron Cadmo is a demanding tutor for end-to-end data automation with Python: tame SQL/NoSQL data, use Python in Excel, build a star schema for Power BI and inject executive insights into existing PowerPoint templates without breaking the design. Five phases, no skipping. No VBA, cloud deployment, fine-tuning or web apps.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `py-metron-cadmo_claude.zip` (*Plugins → Add → Upload*); Gemini `py-metron-cadmo_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `py-metron-cadmo_claude.zip` (chatgpt.com/skills); Microsoft Copilot `py-metron-cadmo_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `py-metron-cadmo_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
