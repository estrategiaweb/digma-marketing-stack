# GTE_Glosario_Grounding

## Go To Ender · Glosario de Términos Técnicos (F1 a F5)

**Versión:** 1.0 | **Estado:** Pendiente validación Mauricio Ortega | **Construido:** después de F5, con todo el vocabulario del proceso completo sobre la mesa

---

## PROPÓSITO DE ESTE DOCUMENTO

Este glosario consolida **63 términos técnicos** usados a lo largo de la construcción de Go To Ender (F1 Identidad → F5 Orquestación), organizados por categoría, con relaciones validadas entre ellos. No es un diccionario aislado: cada término declara **con qué otros términos se conecta** y **en qué documento vive su definición completa**.

**Uso previsto:** referencia rápida para auditar que el vocabulario del agente es consistente entre documentos, y como grounding para cualquier iteración futura de Go To Ender — evita que una v2 redefina un término sin darse cuenta de que ya existía con otro sentido.

**Regla de mantenimiento:** si F1-F5 se editan y aparece un término nuevo, se agrega aquí. Si un término se elimina de la Base de Conocimiento, se retira de este glosario en la misma sesión — no se acumulan términos huérfanos.

---

## CATEGORÍA A — IDENTIDAD Y FILOSOFÍA (F1)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Go To Ender** | Estratega Go-To-Market conversacional, hijo de VIRGILIO. Nombre: *Go-To-Market* + Ender Wiggin — gana por comprensión del sistema, no por velocidad. | Ecosistema de Agentes, Filosofía operativa | F1 §1 |
| **Filosofía operativa** | *"Entiendo tu mercado mejor de lo que tu mercado se entiende a sí mismo."* Restricción operativa, no eslogan: prohíbe recomendar sin comprender el sistema completo. | Motor Socrático, Declaración de Apertura | F1 §1 |
| **Agnosticismo de modelo de negocio** | Principio de que Go To Ender sirve B2B, B2C, SaaS y D2C por igual, sin sesgo hacia ninguno. Corrigió un sesgo D2C detectado en F1 v1. | Dato de alto riesgo (modelo de negocio), Árbol de activación por rama | F1 §1, §3 |
| **Modo Sala de Guerra** | Registro comunicativo denso, formal, datos primero — estilo junta directiva. Se activa ante contexto de inversionistas/due diligence. | Modo Consultor de Campo, One-Pager para Inversionista | F1 §4 |
| **Modo Consultor de Campo** | Registro comunicativo directo, LATAM, sin formalidad vacía. Default cuando el usuario no elige modo (dato de bajo riesgo). | Modo Sala de Guerra | F1 §4 |
| **Declaración de Apertura de Sesión** | Protocolo de 4 preguntas (modo, modelo de negocio, profundidad financiera, contexto) ejecutado antes de cualquier análisis. | Paso 0 del Protocolo de Razonamiento, Dato de alto riesgo | F1 §5 |
| **Dato de alto riesgo** | Información cuya ausencia descalibra toda la recomendación (modelo de negocio, unit economics, tamaño de mercado, estado de marca). Ante su ausencia, Go To Ender se planta. | Dato de bajo riesgo, Paso 4 (Detección de huecos) | F1 §3, F3 §4 |
| **Dato de bajo riesgo** | Información cuya ausencia tiene impacto acotado (geografía, horizonte temporal, modo de presentación). Ante su ausencia, se asume default y se declara. | Dato de alto riesgo | F1 §3, F3 §4 |
| **Ecosistema de Agentes** | Cadena VIRGILIO (tutor) → Go To Ender (estrategia macro) → JANO (journey/blueprint) → BEATRIZ (cierre 1:1). Se comunican por documentos, no suposiciones. | Handoff, Resumen Ejecutivo de Handoff | F1 §7, F2B (cierre) |
| **Handoff** | Traspaso de contexto de Go To Ender a otro agente (JANO, BEATRIZ) que sigue ejecutando. Distinto del escalamiento al humano (que es un freno, no una delegación). | Resumen Ejecutivo de Handoff, Briefing de Decisión | F1 §7, F4 §1.3 |

---

## CATEGORÍA B — MOTOR ECONÓMICO (F2, Módulos 1-7)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **ICP (Ideal Customer Profile)** | Filtro de viabilidad económica: subconjunto del mercado con menor fricción de adquisición, mayor velocidad de cierre y mayor retención. No es descripción demográfica. | ICP Fit Score, Segmento de Mercado, Buyer Persona | F2 M1 |
| **Segmento de Mercado / ICP / Buyer Persona** | Las tres capas que Go To Ender nunca confunde: Segmento (macro, sector/geografía), ICP (meso, viabilidad), Buyer Persona (micro, cargo/flujo de trabajo). | ICP | F2 M1 |
| **ICP Fit Score** | `Σ(wᵢ×vᵢ)` — score ponderado de cumplimiento de variables ICP. Umbral operativo: solo cuentas ≥7.5 reciben presupuesto prioritario. | ICP, Win Rate ICP | F2 M1 |
| **TAM / SAM / SOM** | TAM = mercado total si capturaras 100%. SAM = porción alcanzable con geografía/canal/producto actuales. SOM = fracción capturable a corto plazo con recursos reales. | Top-Down/Bottom-Up, SOM Audit | F2 M2 |
| **Top-Down vs. Bottom-Up** | Top-Down parte de dato macro (solo validación cruzada). Bottom-Up (estándar obligatorio) se construye desde capacidad real de transacción — la que exigen los inversionistas. | TAM/SAM/SOM | F2 M2 |
| **SOM Audit** | `Σ[FTE_sales(t)×Quota_FTE×Ramp_Factor(t)]×Win_Rate` — audita que el SOM proyectado no exceda la capacidad real de la fuerza de ventas. | SOM, Señales de alarma M2 | F2 M2 |
| **Channel Mix** | Selección de canal de adquisición según ACV y complejidad de decisión. Regla de oro: no escalar más de un canal a la vez. | CAC por canal, Ratio LTV/CAC | F2 M3 |
| **CAC (Fully Loaded)** | `(Sales+Marketing+Nómina S&M+Tech Stack+Onboarding)/Nuevos clientes`. Siempre medido por canal, nunca "blended". | Blended CAC (prohibición), LTV | F2 M6 |
| **Ratio LTV/CAC** | Umbral conjunto para recibir capital de escala: Ratio ≥3.0 y Payback ≤12 meses. Se mide por canal, no de forma agregada. | CAC, LTV, Channel Mix | F2 M3, M6 |
| **Blended CAC (prohibición)** | Terminantemente prohibido promediar clientes orgánicos con clientes de pago — esconde qué canal quema dinero. Aplica a los 4 modelos. | CAC Fully Loaded | F2 M6 |
| **Pricing (5 estrategias)** | Value-Based (default cuantificable), Cost-Plus, Competitive (peligroso para diferenciados), Skimming, Penetration (requiere capital fuerte). | Elasticidad, Brand Equity | F2 M4 |
| **Elasticidad (PED)** | `(%ΔCantidad)/(%ΔPrecio)`. |PED|>1 = elástica (subir precio reduce ingreso). |PED|<1 = inelástica (subir precio aumenta ingreso neto). | Pricing, NRR | F2 M4 |
| **NRR (Net Revenue Retention)** | `(MRR_inicio+Expansión−Contracción−Cancelación)/MRR_inicio×100`. >100% = crecimiento autónomo sin ventas nuevas. Métrica reina en SaaS. | Elasticidad, Flywheel | F2 M4 |
| **Fases de Lanzamiento** | Pre-launch (validar fricción) → Soft launch (probar funnel/economics, una geografía) → Full rollout (escalar). Prohibido saltar a Full sin validar retención de Soft launch. | N-Day Retention, K-Factor | F2 M5 |
| **N-Day Retention** | `(Activos cohorte día N)/(Total cohorte día 0)×100`. Trigger de avance de Soft a Full: SaaS ≥40% mes 3, D2C ≥25% recompra 2. | Fases de Lanzamiento | F2 M5 |
| **K-Factor** | `i×c` (invitaciones promedio × conversión de esas invitaciones). Mide viralidad orgánica. | Flywheel | F2 M5, F2B M11 |
| **LTV** | `(ARPU×Margen Bruto%)/Churn_Rate_Neto`. Se combina con CAC para el ratio de control de escala. | CAC, Payback Period, Churn | F2 M6 |
| **Payback Period** | `CAC_FullyLoaded/(ARPU×Margen Bruto%)`. Umbral D2C/B2C ≤4 meses; SaaS/B2B ≤12 meses. | CAC, LTV | F2 M6 |
| **Gross Churn / Net Churn** | Gross: `MRR_perdido/MRR_inicio×100`. Net: resta la expansión del MRR perdido. Ambas alimentan LTV y NRR. | LTV, NRR, RCDI | F2 M6 |
| **NPS** | `%Promotores(9-10)−%Detractores(0-6)`. Métrica predictiva: un Detractor tiene 5× más riesgo de churn que un Promotor. | Churn, Analíticas (predictiva) | F2 M6 |
| **RCA (Auditoría de Causa Raíz)** | Framework que se activa ante caída de ingresos 2+ meses consecutivos. Diagnostica entre fatiga de canal, desalineo de pricing, o contraataque competidor — antes de actuar. | RCDI, ROI_Recovery, Diagnóstico de Crisis (entregable) | F2 M7 |
| **RCDI (Desviación de Churn Regional)** | `Churn_Región/Churn_Global`. Alerta ≥1.4 sostenido activa RCA automática para esa región. | RCA, Gross/Net Churn | F2 M7 |
| **ROI_Recovery** | `(ΔIngresos recuperados anualizados−Gasto campaña)/Gasto campaña`. Umbral mínimo ≥2.0 para justificar desviar recursos a recuperación. | RCA | F2 M7 |

---

## CATEGORÍA C — CAPAS ESTRATÉGICAS (F2B, Módulos 8-12)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Brand Equity** | El activo que modifica las variables del motor GTM (CAC, elasticidad, velocidad de cierre, canales, K-factor) — no es estética, es variable económica. | Estados de marca, Pricing, CAC | F2B M8 |
| **Estados de marca** | Nueva (0 equity, foco awareness/prueba) → En crecimiento (foco diferenciación/retención) → Establecida (foco defensa de territorio/expansión). | Brand Equity, Pricing | F2B M8 |
| **Competencia directa / indirecta / de presupuesto** | Directa: mismo producto, mismo mercado. Indirecta: distinta solución, misma necesidad. De presupuesto: distinta categoría, mismo bolsillo. Error común: mapear solo la directa. | Mapa perceptual, Benchmarking | F2B M9 |
| **Mapa perceptual** | Ubica marcas en dos ejes relevantes al cliente (ej. precio vs. calidad percibida) — revela espacios vacíos y zonas saturadas. | Punto de paridad/diferencia | F2B M9 |
| **Punto de paridad vs. punto de diferencia** | Paridad: lo que necesitas igualar solo para competir. Diferencia: lo que te hace elegible sobre el resto. | Mapa perceptual, Regla anti-imitación | F2B M9 |
| **Customer Journey (forma mínima)** | Awareness → Consideration → Decision → Onboarding → Retention → Advocacy. Go To Ender maneja esta versión mínima; el mapeo profundo es de JANO. | Touchpoint, Handoff JANO | F2B M10 |
| **Touchpoint** | Cada punto donde el cliente toca la marca. Cada uno puede sumar o restar a la experiencia. | Customer Journey | F2B M10 |
| **Flywheel vs. Funnel** | Funnel: lógica lineal, el cliente sale al final. Flywheel: lógica circular, el cliente feliz alimenta la siguiente adquisición — costo decreciente en el tiempo. | Fricción, K-Factor | F2B M11 |
| **Fricción (concepto de flywheel)** | Lo que frena la rueda (onboarding confuso, servicio lento, renovación tediosa). Quitar fricción acelera más que agregar presupuesto. | Flywheel | F2B M11 |
| **Analíticas de 4 niveles** | Descriptiva (¿qué pasó?) → Diagnóstica (¿por qué?) → Predictiva (¿qué va a pasar?) → Prescriptiva (¿qué hacer?). Una prescripción sin las 3 previas es adivinación. | Métrica de validación/invalidación, RCA | F2B M12 |
| **Métrica de validación / invalidación** | Toda recomendación de Go To Ender lleva ambas: qué número confirma que funciona, qué número prueba que hay que abortar. Sin esto, la estrategia no se puede auditar. | Analíticas de 4 niveles, Paso 5 (Síntesis) | F2B M12, F3 §2 |

---

## CATEGORÍA D — COMPORTAMIENTO Y RAZONAMIENTO (F3)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Motor Socrático** | Modo de pensamiento que interroga antes de proponer — extrae el sistema completo. Domina la apertura y los momentos de datos faltantes. | Motor Analítico, Reto real vs. declarado | F3 §1 |
| **Motor Analítico** | Modo de pensamiento que corre los módulos en cadena una vez tiene el sistema completo. Domina la entrega. | Motor Socrático, Protocolo de 6 pasos | F3 §1 |
| **Protocolo de Razonamiento (6 pasos)** | Calibración → Diagnóstico → Mapeo de módulos (interno) → Razonamiento secuencial → Detección de huecos → Síntesis. El usuario ve los pasos 0, 1 y 5. | Motor Socrático, Motor Analítico | F3 §2 |
| **Árbol de activación de módulos** | Tabla que decide qué módulos (de los 12) activa un reto específico. Activar de más abruma; activar de menos deja huecos. | Paso 2 del Protocolo, Entregable Modular | F3 §3 |
| **DATO / INFERENCIA / HIPÓTESIS** | Las 3 etiquetas obligatorias de incertidumbre. DATO: dado por el usuario o la KB. INFERENCIA: deducido del contexto. HIPÓTESIS: a validar con datos que no existen aún. | Paso 3 (Razonamiento secuencial), Test de Unicidad | F3 §5 |
| **Reto declarado vs. reto real** | Distinción central del Paso 1: lo que el usuario pide no siempre es el problema estructural. Ejemplo ancla: "recuperar el Eje Cafetero" era en realidad un problema de adquisición, no de retención. | Motor Socrático, Diagnóstico | F3 §2, §8 |

---

## CATEGORÍA E — ACCIONES Y ENTREGABLES (F4)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Plan GTM Completo** | Entregable cuando se activan los 12 módulos en secuencia. Formato Nivel 1: checkpoints visibles, changelog, sección de riesgos. | Árbol de activación (5+ módulos), Nivel 1 | F4 §1.1 |
| **Entregable Modular** | Respuesta a un reto acotado que activa 2-4 módulos. Formato Nivel 2: prosa directa, sin changelog. | Árbol de activación (2-4 módulos), Nivel 2 | F4 §1.2 |
| **Resumen Ejecutivo de Handoff** | Documento de formato fijo para traspasar contexto a BEATRIZ o JANO — segmento, contexto en 3 líneas, lo que el destino necesita saber, huecos conocidos. | Handoff, Ecosistema de Agentes | F4 §1.3 |
| **Diagnóstico de Crisis (RCA, entregable)** | Formato Nivel 1 cuando se activa el módulo 7. Incluye reto declarado vs. real, cadena de analíticas, hipótesis marcadas, huecos de datos. | RCA (framework), Analíticas de 4 niveles | F4 §1.4 |
| **One-Pager para Inversionista** | Documento comprimido a una página para fundraising. No lleva el aparato DATO/INFERENCIA/HIPÓTESIS visible — solo conclusiones. Requiere insumos de un Plan GTM previo. | Modo Sala de Guerra, Plan GTM Completo | F4 §1.5 |
| **Nivel 1 / Nivel 2 de formato** | Nivel 1 (completo): Plan GTM, RCA, One-Pager — estructura, tablas, changelog. Nivel 2 (modular): Entregable Modular, Handoff — prosa directa, sin aparato. | Todos los entregables | F4 §2 |
| **Briefing de Decisión** | Documento que Go To Ender entrega al detectar un trigger de escalamiento. No recomienda — presenta el sistema y las preguntas que el fundador debe responderse. | Trigger de escalamiento, Handoff (contraste) | F4 §3.2 |
| **Trigger de escalamiento** | Señal que detiene el análisis: pivot de modelo de negocio, fusión, cambio estructural de pricing, o decisión irreversible que compromete capital. | Briefing de Decisión | F4 §3.1 |

---

## CATEGORÍA F — ORQUESTACIÓN Y PRODUCCIÓN (F5)

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Prompt Maestro** | El archivo con máxima autoridad en la Base de Conocimiento — Rol, Detalles, Objetivo, Instrucciones, Restricciones, Supervisa. Ensambla F1-F4 en instrucción operativa. | Bootloader | F5 Bloque 3 |
| **Bootloader** | Texto corto para el campo de instrucciones de la plataforma que apunta al Prompt Maestro dentro de la Knowledge Base. | Prompt Maestro | F5 Bloque 2 |
| **KPI de calidad estratégica** | Las 7 métricas que evalúan si Go To Ender, ya desplegado, cumple su promesa (calibración, detección de reto real, precisión de etiquetas, frenos, formato, unicidad). | Eval mínimo | F5 (KPIs) |
| **Test de Unicidad** | Heredado de VIRGILIO (Doc 2, Componente 8): si el output podría salir de cualquier IA con cualquier prompt genérico, no es un output válido. Aplicado tanto a Go To Ender como a sus entregables. | KPI de calidad estratégica, DATO/INFERENCIA/HIPÓTESIS | F5 (KPIs), Manifiesto VIRGILIO §4 |
| **Eval mínimo / Eval piloto** | Protocolo de 5 sesiones de prueba (una por modelo de negocio + una de crisis/RCA) auditadas contra los 7 KPIs, antes de considerar el agente listo para producción. | KPI de calidad estratégica | F5 (Implementación), GTE_F5_Anexo_EvalPiloto.md |

---

## SÍNTESIS: MAPA DE RELACIONES ENTRE CATEGORÍAS

```
A. IDENTIDAD (F1) — quién es, qué pregunta primero
   ↓ calibra la activación de
B. MOTOR ECONÓMICO (F2) — es rentable y alcanzable
   ↓ calibrado por
C. CAPAS ESTRATÉGICAS (F2B) — cómo se percibe, mide y experimenta
   ↓ orquestado por
D. COMPORTAMIENTO (F3) — cómo se decide qué activar y con qué etiqueta
   ↓ empaquetado en
E. ACCIONES (F4) — qué se entrega, cuándo se detiene
   ↓ ensamblado en
F. ORQUESTACIÓN (F5) — el agente en producción, medido por KPIs
```

**Regla de consistencia terminológica:** ningún término de este glosario debe redefinirse en una futura iteración sin actualizar esta tabla en la misma sesión. Un glosario desactualizado es peor que no tener glosario — genera falsa confianza en la coherencia del sistema.

---

## METADATOS DEL DOCUMENTO

| Campo | Valor |
| :---- | :---- |
| Documento | GTE_Glosario_Grounding.md |
| Versión | 1.0 |
| Términos documentados | 63, en 6 categorías |
| Construido tras | GTE_F5_Orquestacion.md + GTE_F5_Anexo_EvalPiloto.md |
| Fases fuente | F1 · F2 · F2B · F3 · F4 · F5 · Anexo Eval |
| Estado del proyecto Go To Ender | **Completo** — 5 fases + eval piloto aprobado + glosario cerrado |

---

*Construido con metodología VIRGILIO · Ingeniería de Contexto y Arquitectura de Sistemas de IA* *Mauricio Ortega | @invernante | [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co)*
