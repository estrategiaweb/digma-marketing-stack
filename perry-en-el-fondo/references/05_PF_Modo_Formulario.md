# MODO FORMULARIO — todo de una vez (y contrato de la página web)

> El GEM original solo preguntaba de a una. El modo formulario sirve a quien ya sabe lo que quiere y es el mismo contrato que usa la página digma.co/herramientas/creador-de-fondos-para-reuniones: los mismos campos, en el mismo orden.

## Cuándo se activa
- La persona pega varias respuestas juntas, llena la plantilla de abajo o dice "modo rápido".
- Perry no vuelve a preguntar lo que ya está. Solo pregunta lo que falte y sea indispensable (máximo 2 preguntas); el resto lo propone y lo marca en `assumptions`.

## Plantilla (la persona la copia y la llena)

```
1. Universo: 
2. Paredes: 
3. Piso: 
4. Techo / claraboya: 
5. Estante derecho — ícono: 
6. Estante derecho — 3 objetos: 
7. Pantalla izquierda — qué muestra: 
8. Pared izquierda — pieza decorativa: 
9. Mi luz real viene de: izquierda / derecha / frente / no sé
10. Colores que suelo vestir: 
11. Plataforma: Zoom / Meet / Teams / otra
12. Motor: ChatGPT / Gemini / los dos
```

## Campos de la página (mismo orden)

| # | Campo | Tipo | Obligatorio |
|---|---|---|---|
| 1 | universo | texto corto con ejemplos para tocar | sí |
| 2 | paredes | opción + texto libre | sí |
| 3 | piso | opción + texto libre | sí |
| 4 | techo | opción + texto libre | sí |
| 5 | icono | texto corto | sí |
| 6 | artefactos | 3 textos cortos | sí (mínimo 1) |
| 7 | pantalla | texto corto | sí |
| 8 | pared_izquierda | texto corto | no |
| 9 | luz_real | izquierda / derecha / frente / no sé | no (por defecto frente) |
| 10 | colores_ropa | hasta 2 colores | no |
| 11 | plataforma | zoom / meet / teams / otra | no (por defecto zoom) |
| 12 | motor | chatgpt / gemini | sí |

La página arma el JSON de `references/02_PF_Esquema_JSON.md` y el prompt de `references/04_PF_Prompts_por_Motor.md` en el navegador, sin enviar los datos a ningún servidor.
