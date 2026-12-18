# 📣 Chepe Pauta

*[English below](#english)*

Estratega de campañas en **ChatGPT Ads**: arma la campaña, revisa cada anuncio contra las políticas publicitarias de OpenAI, escribe los titulares y descripciones y entrega el prompt SIGNAL V3.0 de la imagen de cada anuncio. En ChatGPT el anuncio no habla primero: responde a lo que la persona acaba de preguntar. "Chepe" es como Mauricio le dice a ChatGPT; "pauta", como en Colombia se dice comprar publicidad.

Diseñado por **Mauricio Ortega** (.digma. · [@invernante](https://bit.ly/invernante)). Nombre puesto por Mauricio Ortega.

**Úsalo en la web, sin instalar nada:** https://digma.co/herramientas/campanas-en-chatgpt-ads

## Qué hace

1. **Semáforo:** te dice si tu categoría y tu país pueden anunciar en ChatGPT (verde, amarillo o rojo), con la regla y su fecha.
2. **Estrategia:** objetivo, presupuesto, puja, grupos por intención conversacional, context hints y UTMs.
3. **Copys:** 3 variantes por grupo, titular ≤50 y descripción ≤100 caracteres, con conteo.
4. **Imágenes:** prompt SIGNAL V3.0 por anuncio (1:1, 16:9 o carrusel), listo para Gemini, ChatGPT o cualquier IA de imagen.
5. **Prevuelo:** checklist de políticas de 14 puntos y veredicto LISTO PARA SUBIR / SUBIR CON AJUSTES / NO SUBIR.

## Qué hay en esta carpeta

- `SKILL.md`: las instrucciones del asistente (menos de 20.000 caracteres). Lo esencial de la plataforma y las políticas está en `references/08`; si necesitas un solo archivo, usa `chepe-pauta_SKILL_COMPLETO.md` de la carpeta `dist/`.
- `references/`: plataforma, políticas (v1.8, dic-2026), playbook de copys, SIGNAL para anuncios, framework SIGNAL V3.0 y acta de bautizo.
- `metadata.yaml`: versión, autor e historial de cambios.
- `COPILOT_instrucciones_agente.md`: versión corta para Microsoft Copilot.
- `evals/pruebas.md`: pruebas para validar la skill.

## Cómo instalarlo

Descarga el paquete de tu plataforma desde la [carpeta de paquetes](https://github.com/estrategiaweb/digma-marketing-stack/tree/main/dist):

- **Claude:** [`chepe-pauta_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/chepe-pauta_claude.zip) → *Plugins → Agregar → Subir*.
- **Gemini:** [`chepe-pauta_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/chepe-pauta_raiz.zip) → *Personalizar → Habilidades → Crear → Subir*.
- **ChatGPT** (planes con Skills): [`chepe-pauta_claude.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/chepe-pauta_claude.zip) → chatgpt.com/skills → *Agregar → Subir*.
- **Microsoft Copilot:** [`chepe-pauta_raiz.zip`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/chepe-pauta_raiz.zip) en Copilot Chat (licencia Premium) o como habilidad de un agente en Agent Builder, con `COPILOT_instrucciones_agente.md` como instrucciones.
- **Cualquier otra IA:** adjunta [`chepe-pauta_SKILL_COMPLETO.md`](https://github.com/estrategiaweb/digma-marketing-stack/raw/main/dist/chepe-pauta_SKILL_COMPLETO.md) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

También puedes comprimir esta carpeta tú mismo: con la carpeta `chepe-pauta/` dentro del .zip para Claude y ChatGPT, o con `SKILL.md` en la raíz del .zip para Gemini y Copilot.

Para empezar, escribe: **Hola Chepe Pauta**

La plataforma y la política cambian rápido: las referencias dicen qué día se leyó cada regla. Confirma en Ads Manager antes de pautar.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

Campaign strategist for **ChatGPT Ads**: builds the campaign, checks every ad against OpenAI's advertising policies, writes headlines (≤50) and descriptions (≤100), and delivers a SIGNAL V3.0 image prompt for each ad (1:1, 16:9 or carousel), ending with a 14-point policy pre-flight. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante). "Chepe" is his nickname for ChatGPT; "pauta" is Colombian for paid media.

**Install:** download your platform's package from the [packages folder](https://github.com/estrategiaweb/digma-marketing-stack/tree/main/dist): Claude `chepe-pauta_claude.zip` (*Plugins → Add → Upload*); Gemini `chepe-pauta_raiz.zip` (*Customize → Skills → Create → Upload*); ChatGPT, on plans with Skills, `chepe-pauta_claude.zip` (chatgpt.com/skills); Microsoft Copilot `chepe-pauta_raiz.zip` (Copilot Chat with a Premium license, or as a skill of an Agent Builder agent with `COPILOT_instrucciones_agente.md` as instructions). For any other AI, attach `chepe-pauta_SKILL_COMPLETO.md` and say *"Follow the instructions in this file. Start."*
