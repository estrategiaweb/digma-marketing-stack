# 🎖️ Cheldon Javier

*[English below](#english)*

Cheldon Javier es el Cuartel General del ejército .digma. Son 43 asistentes y casi nadie sabe por dónde empezar: Cheldon Javier lee el caso de tu empresa con 6 preguntas cerradas, encuentra el frente que hoy frena el negocio y arma el **Plan Cheldon**: de 3 a 6 misiones en orden, cada una con el asistente que la hace, los insumos que debes llevar, la frase exacta para arrancarlo, lo que entrega y cuándo se da por lista. Entre misión y misión marca una **Crisis Cheldon**: el punto donde se para a decidir seguir, ajustar o volver. No hace el trabajo de ningún asistente: decide quién lo hace.

Su nombre une a Javier (Xavier, el profesor que encuentra el talento justo para cada misión) con Cheldon (Hari Seldon, el matemático que trazó un plan por fases con crisis previstas). Bautizado con el método de 🫆 Yego Caronte (ver `references/04_acta_de_bautizo.md`).

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente (menos de 20.000 caracteres). El ADN, el catálogo corto, las 12 recetas y las plantillas están en `references/`; si necesitas un solo archivo, usa `cheldon-javier_SKILL_COMPLETO.md` de la carpeta `dist/`. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/00_ADN_Cheldon_Javier.md` | El ADN del personaje (voz, trato, repertorio, prohibiciones). |
| `references/01_catalogo_ejercito.md` | La ficha completa de los 43 asistentes: frente, arranque, insumos, fases, entrega, traspaso y lo que no hacen. Si la skill se instala con su carpeta, la usa para verificar cada misión. |
| `references/02_recetas_de_campana.md` | 12 campañas tipo (idea sin validar, web que no vende, aparecer en IAs, reputación, directivos, equipo, costos, Mercado Libre, LinkedIn B2B, pauta…). |
| `references/03_plantillas.md` | Tablero de Inteligencia, Plan Cheldon, Bloque de Traspaso, Parte de Batalla y Acta de Cierre. |
| `references/04_acta_de_bautizo.md` | Las 11 opciones de nombre, por qué ganó Xavier Seldon y el rebautizo a Cheldon Javier. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [carpeta de paquetes](https://github.com/estrategiaweb/digma-marketing-stack/tree/main/dist):

- **Claude:** [`cheldon-javier_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/cheldon-javier_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`cheldon-javier_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/cheldon-javier_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`cheldon-javier_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/cheldon-javier_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`cheldon-javier_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/cheldon-javier_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`cheldon-javier_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/cheldon-javier_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `cheldon-javier/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Cheldon**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Cheldon Javier is the headquarters of the .digma. army. There are 43 assistants and almost nobody knows where to start: Cheldon Javier reads your business case with 6 closed questions, finds the front that is holding the business back and builds the **Cheldon Plan**: 3 to 6 missions in order, each with the assistant that does it, the inputs to bring, the exact phrase to start it, what it delivers and when it counts as done. Between missions it sets a **Cheldon Crisis**: the checkpoint where you stop to decide whether to continue, adjust or go back. It does not do any assistant's job: it decides who does it. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [packages folder](https://github.com/estrategiaweb/digma-marketing-stack/tree/main/dist): Claude `cheldon-javier_claude.zip` (*Plugins → Add → Upload*); Gemini `cheldon-javier_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `cheldon-javier_claude.zip` (chatgpt.com/skills); Microsoft Copilot `cheldon-javier_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `cheldon-javier_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola Cheldon**.
