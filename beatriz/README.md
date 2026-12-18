# 💚 BEATRIZ

*[English below](#english)*

BEATRIZ es la base de un agente de ventas para WhatsApp e Instagram que cierra suscripciones. Saluda, pregunta qué necesita el cliente, recomienda un plan, responde objeciones con argumentos de valor (máximo dos intentos, nunca acosa), detecta cuándo el cliente ya quiere comprar, pide los datos de envío y entrega el enlace de pago. Si el caso se complica, pasa la conversación a una persona con un resumen. No cancela suscripciones ni da descuentos por su cuenta. Su nombre es un homenaje a Beatriz Portinari: en la *Divina Comedia*, Virgilio guía a Dante y Beatriz lo lleva el último tramo; aquí BEATRIZ, hija del ecosistema VIRGILIO, se encarga del cierre.

Trae un ejemplo completo con **New Corp**, una empresa de café por suscripción **inventada** para la demostración. Para usarla con tu marca, cambia todo lo marcado [NEW CORP] y [DATO DE EJEMPLO — REEMPLAZAR] por tus datos reales. Las marcas de pasarelas de pago y transportadoras que aparecen son solo parte del ejemplo.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)) con la metodología Modelo de Charla V2.1 y el ecosistema VIRGILIO.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
| --- | --- |
| `SKILL.md` | Las instrucciones del asistente. Es su corazón. |
| `CHANGELOG.md` | Historial de versiones del asistente. |
| `references/` | La ficha del producto, el manual de suscripciones y la matriz de envíos del ejemplo (plantillas para tu marca). |
| `COPILOT_instrucciones_agente.md` | Versión corta para Microsoft Copilot (Agent Builder). |
| `evals/pruebas.md` | Pruebas para comprobar que funciona bien. |
| `metadata.yaml` | Versión, autor e historial de cambios. |

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [última versión publicada](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest):

- **Claude:** [`beatriz_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/beatriz_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`beatriz_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/beatriz_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`beatriz_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/beatriz_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`beatriz_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/beatriz_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`beatriz_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest/download/beatriz_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `beatriz/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola**.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio (CC BY 4.0).

---

<a id="english"></a>
## English

BEATRIZ is a sales-closer chassis for WhatsApp and Instagram subscriptions: qualify, recommend a plan, handle objections with value (two attempts max), spot buying signals, capture shipping data, send the payment link and hand off to a human with a summary. It ships with a fully worked example for New Corp, a fictitious coffee subscription company; replace everything tagged [NEW CORP] with your own brand.

Designed by **Mauricio Ortega** (.digma. · @invernante).

**Install:** download your platform's package from the [latest release](https://github.com/estrategiaweb/digma-marketing-stack/releases/latest): Claude `beatriz_claude.zip` (*Plugins → Add → Upload*); Gemini `beatriz_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `beatriz_claude.zip` (chatgpt.com/skills); Microsoft Copilot `beatriz_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `beatriz_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."* Then type **Hola**.
