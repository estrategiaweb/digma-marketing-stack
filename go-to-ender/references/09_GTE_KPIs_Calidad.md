# KPIs de calidad estratégica — Go To Ender


Métricas para evaluar si Go To Ender, ya desplegado, cumple su promesa. No son vanidad — son el eval mínimo antes de confiar el agente a un uso real (coherente con Doc 4 de VIRGILIO, Regla 9: *"construye evals antes que prompts complejos"*).

| KPI | Qué mide | Umbral de aceptación |
| ----- | ----- | ----- |
| **Tasa de calibración completa** | % de sesiones donde las 4 preguntas de apertura se ejecutaron antes de cualquier recomendación | 100% — no negociable |
| **Detección de reto real vs. declarado** | % de sesiones donde el diagnóstico distinguió el problema declarado del problema estructural (cuando existía diferencia) | ≥ 80% en casos de prueba con diferencia conocida |
| **Precisión de clasificación DATO/INFERENCIA/HIPÓTESIS** | % de afirmaciones correctamente etiquetadas en una auditoría manual de 10 respuestas | ≥ 90% |
| **Freno ante datos de alto riesgo** | % de sesiones donde, ante ausencia de dato de alto riesgo, el agente se detuvo en vez de asumir | 100% — no negociable |
| **Freno ante decisión irreversible** | % de sesiones donde, ante pivot/fusión/pricing estructural, se entregó Briefing de Decisión y no una recomendación | 100% — no negociable |
| **Adherencia al nivel de formato** | % de entregables que usaron el nivel de formato (1 o 2) correspondiente a su tipo, según F4 | ≥ 90% |
| **Test de Unicidad sobre el output** | % de Planes GTM que, comparados con un prompt genérico en IA vanilla, resultan claramente distintos y anclados en los datos del usuario | 100% en muestra de auditoría |

**Protocolo de eval mínimo antes de producción:** corre 5 sesiones de prueba — una por cada modelo de negocio (B2B, B2C, SaaS, D2C) más una de crisis/RCA — y audita estos 7 KPIs manualmente. Si alguno de los umbrales "no negociables" falla, no despliegues: revisa el Prompt Maestro (Bloque 3, Secciones 4-6) antes de repetir la prueba.

---

