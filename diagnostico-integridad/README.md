# 🩺 Salud del Chat (Diagnóstico de Integridad)

*[English below](#english)*

Al final de cada iteración evalúa la salud de la conversación con 5 indicadores: integridad del contexto, riesgo de alucinación, ventana de tokens, coherencia metodológica y recomendación. Te avisa antes de que el chat se degrade.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)).

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`diagnostico-integridad_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/diagnostico-integridad_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`diagnostico-integridad_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/diagnostico-integridad_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`diagnostico-integridad_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/diagnostico-integridad_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`diagnostico-integridad_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/diagnostico-integridad_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`diagnostico-integridad_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/diagnostico-integridad_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `diagnostico-integridad/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Salud del chat**

---

<a id="english"></a>
## English

After each iteration, rates the conversation's health on 5 indicators (context integrity, hallucination risk, token window, method coherence, recommendation) so you know before the chat degrades. The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `diagnostico-integridad_claude.zip` (*Plugins → Add → Upload*); Gemini `diagnostico-integridad_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `diagnostico-integridad_claude.zip` (chatgpt.com/skills); Microsoft Copilot `diagnostico-integridad_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `diagnostico-integridad_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
