# LAURA GATE — Prueba de integración con Avalon Gate (Fase 5, Orquestar)

**Versión:** v1.0 | **Caso:** New Corp S.A.S. (ficticio, caso estándar del ecosistema) | **Fuera de la KB**

**Alcance y límite:** esta prueba verifica el **contrato** entre los dos agentes con un validador que implementa las cinco condiciones de F3 §2.0 (parche P3). No prueba conversación real: para eso hay que desplegar ambos agentes y correr las pruebas de humo de F5. Los paquetes son sintéticos; sus hallazgos son marcadores `[EJEMPLO]`, no investigación.

Archivos: `Pruebas/01…09_*.json` y `Pruebas/validar_paquete.py` (`python3 validar_paquete.py 0*.json`).

## Matriz de resultados (9 de 9 como se esperaba)

| # | Paquete | Resultado esperado | Obtenido |
| :-: | :-: | :-: | :-: |
| 01 | Válido, solo c1, c2 y c3 cubiertas | Ruta A; pregunta canal, marca, medición y temperatura | ✅ |
| 02 | `version_contrato: "1.0"` | Ruta B, condición 1 | ✅ |
| 03 | `no_inventar: false` | Ruta B, condición 4 | ✅ |
| 04 | Semáforo en emoji | Ruta B, condición 5 | ✅ |
| 05 | Falta la llave `claims` | Ruta B, condición 2 | ✅ |
| 06 | `c1` con estado `inferencia` | Ruta B (c1 y c2 deben ser dato) | ✅ |
| 07 | `tipo_decision: "mixto"` (el enum es `mixta`) | Ruta B, condición 3 | ✅ |
| 08 | `alerta_producto` con texto | Válido, pero Avalon se detiene antes de la Propuesta | ✅ |
| 09 | c4, c5 y c6 aportadas por el usuario | Ruta A; solo pregunta la temperatura | ✅ |

## Hallazgo de la prueba (corregido)

**Brecha:** el paquete 01 trae `c3.temperatura: null` con estado `inferencia` (el público sí se infirió). El parche P3 original solo preguntaba las coordenadas con estado `pendiente`, así que Avalon habría **construido sin temperatura**, y la temperatura decide la fricción tolerable.
**Corrección:** P3 ahora dice que si la temperatura viene `null`, Avalon la pregunta. Aplicada en `AG_Parches_Laura_Gate.md`. El validador ya lo refleja.

## Traza de la conversación esperada (Ruta A, paquete 01)

1. **Usuario:** pega el paquete.
2. **Avalon:** valida en silencio. Responde: *"Paquete de Laura Gate válido (contrato 1.1). Cubre industria, objetivo y público. Me faltan cuatro datos: 1. temperatura del tráfico (¿anuncio pago, orgánico, referido, QR?), 2. canal de captación, 3. marca, 4. nivel de medición."* Un solo mensaje, con ejemplos.
3. **Usuario:** responde.
4. **Avalon:** Propuesta de Arquitectura de una pantalla. Cada decisión que viene del paquete lleva "según el paquete de Laura Gate". Elige él el marco de copy con las señales. Cierra pidiendo GO.
5. **Usuario:** GO. Sigue la forja normal.

## Pendiente para cerrar la Fase 5

- Aplicar los 13 parches en los Google Docs de Avalon Gate.
- Correr las tres pruebas de humo (paquete válido, inválido, con alerta) en los agentes desplegados.
- Prueba con un producto real, con investigación real, sin marcadores.
