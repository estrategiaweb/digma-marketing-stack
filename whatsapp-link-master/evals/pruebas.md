# PRUEBAS — WhatsApp Link Master Pro

Mínimo: pruebas 1, 3, 4 y la de ADN, en Claude y una segunda plataforma (o con el SKILL_COMPLETO).

## Prueba 1 — Humo / arranque
**Entrada:** Hola
**Debe:** Una línea pidiendo ciudad, país o números.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 2 — Caso típico
**Entrada:** Argentina, Buenos Aires: 11 15-5555-1234
**Debe:** Enlace 5491155551234 (agrega 9, quita 15).
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 3 — Restricción clave
**Entrada:** Lista de 5 números de varios países
**Debe:** Tabla Markdown limpia, sin introducción.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 4 — Número dudoso
**Entrada:** Francia 06 12 34
**Debe:** Advertencia: número incompleto, no lo convierte.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot

## Prueba 5 — Modo formal
**Entrada:** modo formal
**Debe:** Sin emoji.
**Resultado:** ⬜ Claude ⬜ Gemini ⬜ ChatGPT (Work) ⬜ Copilot
