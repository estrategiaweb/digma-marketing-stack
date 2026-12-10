# 💵 Liquidador PILA Pro (Independientes)

*[English below](#english)*

El Liquidador PILA Pro calcula cuánto debe pagar de seguridad social (la planilla PILA) una persona que trabaja como independiente por prestación de servicios en **Colombia**. Le das el valor de tus cuentas de cobro del mes y tu nivel de riesgo ARL, y te dice el IBC (el 40 %, con piso de 1 salario mínimo y tope de 25), cuánto va a salud, pensión, Fondo de Solidaridad y ARL, y cuánto te queda en el bolsillo. También revisa un cobro que ya te hicieron y detecta errores, como cobrarte la ARL de riesgo IV o V, que le toca al contratante. Trae un pequeño programa (`scripts/liquidar.py`) que hace las cuentas exactas con el redondeo de la PILA.

Usa los valores de 2026 como respaldo y siempre busca el salario mínimo vigente antes de calcular. No calcula retención en la fuente ni nómina de empleados, y no reemplaza a un contador en casos con la UGPP.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `references/` | Los parámetros y reglas PILA 2026 con sus fuentes oficiales. |
| `scripts/liquidar.py` | El motor de cálculo (Python), con el redondeo exacto de la PILA. |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill* (requiere ejecución de código activada).
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini:** sube `SKILL.md` en *Personalizar → Habilidades → Crear → Subir*.
**Microsoft Copilot:** usa `COPILOT_instrucciones_agente.md` como instrucciones del agente y carga el .zip en Habilidades.
**Cualquier otra IA:** abre un chat, adjunta `SKILL.md` y los archivos de `references/`, y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar: Escribe: **Liquida mi PILA: cobré 6.000.000 a un cliente, riesgo I.**

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

Liquidador PILA Pro calculates and audits Colombian social security contributions (PILA) for independent contractors: IBC (40%, floor 1 and cap 25 minimum wages), health, pension, solidarity fund and occupational risk insurance (ARL), plus take-home pay. It flags overcharges such as level IV-V ARL billed to the contractor. Includes a Python calculation engine. Colombia only; no withholding tax or payroll.

Designed by **Mauricio Ortega** (.digma. · @invernante). The assistant speaks Spanish by default.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini, upload `SKILL.md`. For Copilot, use `COPILOT_instrucciones_agente.md` as the agent instructions. For any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
