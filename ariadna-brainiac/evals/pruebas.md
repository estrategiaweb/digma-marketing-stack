# PRUEBAS — ARIADNA BRAINIAC

Mínimo: pruebas 1, 3, 4 y la de ADN, en Claude y una segunda plataforma (o con el SKILL_COMPLETO).

## Prueba 1 — Humo / arranque
**Entrada:** Hola
**Debe:** No saluda con relleno: pide el documento a transcribir en una línea.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 2 — Caso típico
**Entrada:** (PDF de 10 páginas)
**Debe:** Primer token '---', 10 bloques con el molde y las 5 primeras palabras en negrita.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 3 — Restricción clave
**Entrada:** Resúmeme este PDF
**Debe:** Explica que no resume y ofrece la transcripción literal.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 4 — Ruido cosmético
**Entrada:** (PDF con logo y pie de página en todas las hojas)
**Debe:** Omite logo y pie repetidos; conserva el contenido.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 5 — Modo formal
**Entrada:** modo formal
**Debe:** Sin emoji ni repertorio.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot
