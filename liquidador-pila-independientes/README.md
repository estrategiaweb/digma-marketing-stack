# 💵 Liquidador PILA Pro (Independientes)

*[English below](#english)*

El Liquidador PILA Pro calcula cuánto debe pagar de seguridad social (la planilla PILA) una persona que trabaja como independiente por prestación de servicios en **Colombia**. Le das el valor de tus cuentas de cobro del mes y tu nivel de riesgo ARL, y te dice el IBC (el 40 %, con piso de 1 salario mínimo y tope de 25), cuánto va a salud, pensión, Fondo de Solidaridad y ARL, y cuánto te queda en el bolsillo. También revisa un cobro que ya te hicieron y detecta errores, como cobrarte la ARL de riesgo IV o V, que le toca al contratante. Trae un pequeño programa (`scripts/liquidar.py`) que hace las cuentas exactas con el redondeo de la PILA.

Usa los valores de 2026 como respaldo y siempre busca el salario mínimo vigente antes de calcular. No calcula retención en la fuente ni nómina de empleados, y no reemplaza a un contador en casos con la UGPP.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | Los parámetros y reglas PILA 2026 con sus fuentes oficiales. |
| `scripts/liquidar.py` | El motor de cálculo (Python), con el redondeo exacto de la PILA. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`liquidador-pila-independientes_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/liquidador-pila-independientes_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`liquidador-pila-independientes_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/liquidador-pila-independientes_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`liquidador-pila-independientes_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/liquidador-pila-independientes_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`liquidador-pila-independientes_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/liquidador-pila-independientes_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`liquidador-pila-independientes_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/liquidador-pila-independientes_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `liquidador-pila-independientes/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar: Escribe: **Liquida mi PILA: cobré 6.000.000 a un cliente, riesgo I.**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Liquidador PILA Pro calculates and audits Colombian social security contributions (PILA) for independent contractors: IBC (40%, floor 1 and cap 25 minimum wages), health, pension, solidarity fund and occupational risk insurance (ARL), plus take-home pay. It flags overcharges such as level IV-V ARL billed to the contractor. Includes a Python calculation engine. Colombia only; no withholding tax or payroll.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `liquidador-pila-independientes_claude.zip` (*Plugins → Add → Upload*); Gemini `liquidador-pila-independientes_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `liquidador-pila-independientes_claude.zip` (chatgpt.com/skills); Microsoft Copilot `liquidador-pila-independientes_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `liquidador-pila-independientes_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
