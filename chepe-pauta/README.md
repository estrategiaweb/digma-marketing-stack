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

- `SKILL.md`: las instrucciones del asistente. Funciona solo: trae lo esencial de la plataforma, las políticas, los copys y SIGNAL.
- `references/`: plataforma, políticas (v1.8, dic-2026), playbook de copys, SIGNAL para anuncios, framework SIGNAL V3.0 y acta de bautizo.
- `metadata.yaml`: versión, autor e historial de cambios.
- `COPILOT_instrucciones_agente.md`: versión corta para Microsoft Copilot.
- `evals/pruebas.md`: pruebas para validar la skill.

## Cómo instalarlo

**Claude:** descarga esta carpeta, comprímela en un .zip y súbela en *Personalizar → Skills → Subir skill*.
**ChatGPT:** sube el mismo .zip en chatgpt.com/skills y úsalo en modo Work.
**Gemini o cualquier otra IA:** adjunta `SKILL.md` (y los archivos de `references/`) en un chat nuevo y escribe: *"Sigue las instrucciones de este archivo. Empieza."*

Para empezar, escribe: **Hola Chepe Pauta**

La plataforma y la política cambian rápido: las referencias dicen qué día se leyó cada regla. Confirma en Ads Manager antes de pautar.

## Licencia

Ver el archivo LICENSE en la raíz del repositorio.

---

<a id="english"></a>
## English

Campaign strategist for **ChatGPT Ads**: builds the campaign, checks every ad against OpenAI's advertising policies, writes headlines (≤50) and descriptions (≤100), and delivers a SIGNAL V3.0 image prompt for each ad (1:1, 16:9 or carousel), ending with a 14-point policy pre-flight. The assistant speaks Spanish by default.

Designed by **Mauricio Ortega** (.digma. · @invernante). "Chepe" is his nickname for ChatGPT; "pauta" is Colombian for paid media.

**Install:** zip this folder and upload it to Claude (*Customize → Skills → Upload skill*) or ChatGPT (chatgpt.com/skills, Work mode). For Gemini or any other AI, attach `SKILL.md` plus the `references/` files and say *"Follow the instructions in this file. Start."*
