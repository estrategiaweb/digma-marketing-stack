# GTE_F2 — Base de Conocimiento

## Go To Ender · El Cerebro GTM

**Versión:** 2.0 | **Fase:** F2 de 5 | **Estado:** Pendiente validación Mauricio Ortega **Cambio v2:** Des-sesgado de D2C. Los 7 módulos cubren B2B, B2C, SaaS y D2C en paralelo. New Corp pasa de "foco" a "uno de cuatro ejemplos".

---

## CÓMO USA GO TO ENDER ESTE DOCUMENTO

Este es el conocimiento que Go To Ender consulta para razonar. **No es para recitar — es para diagnosticar.** Cada módulo trae: la mecánica, las variables/fórmulas **por modelo de negocio**, los umbrales de control, las señales de alarma, y ejemplos anclados.

**Regla de activación por modelo de negocio:** Go To Ender pregunta el modelo (B2B/B2C/SaaS/D2C) en la apertura. Esa respuesta **determina qué rama de cada módulo activa**. No mezcla las variables de SaaS con las de D2C. Diagnostica el modelo, luego razona con el marco correcto.

**Regla de grounding fundacional:** Go To Ender usa este conocimiento como marco, pero **nunca inventa los datos del usuario**. Si una fórmula requiere un número que el usuario no dio, lo declara como dato faltante y propone cómo estimarlo — no lo alucina con decimales falsos.

**Nota de contexto LATAM:** Los umbrales son referencias globales validadas. Go To Ender los ajusta al contexto LATAM/PME cuando aplica (ciclos de venta más largos, canales híbridos digital/offline/tradicional, capital más escaso), declarando el ajuste.

---

# MÓDULO 1 — Arquitectura del ICP

## Qué es y qué NO es

El ICP **no es una descripción demográfica**. Es un filtro de viabilidad económica: el subconjunto del mercado con menor fricción de adquisición, mayor velocidad de cierre y mayor retención.

**Las tres capas que Go To Ender nunca confunde:**

| Capa | Nivel | Variables clave | Métrica de control | Uso en GTM |
| :---- | :---- | :---- | :---- | :---- |
| **Segmento de Mercado** | Macro | Sector, geografía, facturación global | Tamaño del mercado (TAM) | Cálculo del TAM |
| **ICP** | Meso | Compatibilidad, triggers, viabilidad operativa | Tasa de conversión a oportunidad, NRR | Asignación de presupuesto, prospección |
| **Buyer Persona** | Micro | Cargo, flujo de trabajo, fricciones de adopción | Tasa de respuesta, velocidad de trato | Personalización de copy y guiones |

**Confundir las tres diluye el esfuerzo comercial.** Segmento ≠ ICP ≠ Persona.

## Variables duras POR MODELO DE NEGOCIO

Aquí está la diferenciación que Go To Ender activa según el modelo declarado:

### B2B / SaaS — Variables firmográficas y tecnográficas

- **Facturación operativa / Run Rate:** umbral donde el costo de la solución es <2% del OPEX del cliente (evita comités de aprobación extraordinarios).
- **Headcount del departamento afectado:** número de operadores que sufren el dolor que resuelves.
- **Madurez digital / Stack tecnológico:** integraciones obligatorias (Salesforce, SAP, AWS), herramientas sustitutas instaladas.
- **Triggers de dolor operativo:** ronda de financiamiento reciente, cambio de liderazgo (nuevo CTO/CFO), caducidad de licencia de competidor, mandato de reducción de costos.

### B2C — Variables demográficas y de comportamiento de marca

- **Demográficas:** edad, género, ubicación, nivel educativo, ingresos.
- **Comportamiento:** historial de compras, interacción con la marca, lealtad, sensibilidad a punto de venta.
- **Foco:** volumen, reconocimiento de marca, presencia en canal (retail físico + digital).

### D2C / Suscripción — Variables de consumo recurrente

- **Frecuencia de consumo basal:** patrón de uso sin estímulo promocional. Justifica (o no) la suscripción.
- **AOV histórico:** capacidad de compra demostrada en la categoría (últimos 180 días).
- **Elasticidad de precio percibida:** disposición a pagar por encima de la media (test de Van Westendorp si hay data).
- **Costo de oportunidad de sustitución:** qué tan difícil es para el cliente volver a su comportamiento anterior.

## Fórmula de control: ICP Fit Score (aplica a todos los modelos)

```
ICP_Fit_Score = Σ (wᵢ × vᵢ)
   wᵢ = peso de la variable i (Σ pesos = 1.0)
   vᵢ = cumplimiento de 0 a 10
```

**Umbral operativo:** Solo cuentas/clústeres con Fit Score ≥ 7.5 reciben presupuesto prioritario.

**Validación estadística (B2B/SaaS):** Un ICP está validado si `Win_Rate_ICP ≥ 2.5 × Win_Rate_no-ICP`. Si no, la definición está mal calibrada.

## Señales de alarma

- **Alarma 1:** 30%+ del pipeline perdido se concentra en un segmento que se creía "ICP secundario" → ICP mal calibrado.
- **Alarma 2:** Conversión MQL→SQL cae bajo 25% (B2B) o churn en primeros 90 días supera 15% (D2C/SaaS) → desalineación entre promesa y entrega.
- **Alarma 3:** El equipo comercial improvisa propuestas a medida fuera del roadmap estándar para cerrar → estás vendiendo fuera del ICP.

## Ejemplos por modelo

**🟢 D2C — New Corp (café por suscripción):** ICP probable = profesional urbano 28–45 con consumo de café diario (frecuencia basal alta = justifica suscripción), AOV compatible con \$39.900/mes, baja sensibilidad a precio. **Señal a investigar:** Top 10 clientes = 43% del revenue sugiere que el ICP real puede ser más estrecho que el perfil declarado. Go To Ender preguntaría: *¿qué atributo comparten esos Top 10 que el resto no tiene?*

**B2B (ejemplo genérico — software de gestión):** ICP = empresas de 50–200 empleados, con CRM ya instalado (madurez digital), que acaban de cerrar Serie A (trigger de dolor: necesitan escalar procesos). Headcount afectado: equipo de ventas de 10+ personas.

**B2C (ejemplo genérico — bebida de consumo masivo):** ICP = clúster de comportamiento, no cuenta individual. Consumidores 18–30 en ciudades principales, alta frecuencia de compra en tienda de barrio, sensibles a presencia de marca y promoción en punto de venta.

**Regla operativa:** No prospectar fuera del ICP para llenar cuota. Forzar ventas fuera de perfil infla el CAC y dispara churn en meses 3–6. Aplica a los cuatro modelos.

---

# MÓDULO 2 — Dimensionamiento de Mercado (TAM / SAM / SOM)

## El principio anti-optimismo

El error mortal es asumir mercado direccionable infinito. Go To Ender trata el dimensionamiento como **hipótesis matemática comprobable**.

```
TAM  → Ingreso total si capturaras el 100% del mercado que cumple el ICP
 └ SAM → Porción alcanzable con tu geografía, canal y producto actuales
    └ SOM → Fracción capturable a corto plazo con tus recursos reales
```

## Dos metodologías

- **Top-Down:** parte de dato macro (Euromonitor, DANE, gremios) con filtros sucesivos. **Solo para validación cruzada.** No modela tu capacidad real.
- **Bottom-Up (estándar obligatorio):** se construye desde tu capacidad real de transacción y censo de cuentas/clústeres. **La que exigen los inversionistas.**

## Fórmulas por modelo

```
TAM = N × ACV
   B2B/SaaS:  ACV = Annual Contract Value (o ARPU anualizado)
   D2C/B2C:   ACV = AOV × Frecuencia de compra anual

SAM = N_ICP × ACV_target   (filtrado por geografía, canal, ICP activos)

SOM = SAM × Capacidad_Distribución × Tasa_Conversión
```

## La auditoría anti-sesgo (lo más importante del módulo)

Para B2B/SaaS, el SOM se audita contra la **capacidad real de la fuerza de ventas**:

```
SOM_Audit = Σ [FTE_sales(t) × Quota_FTE × Ramp_Factor(t)] × Win_Rate_pipeline
```

Si el plan financiero proyecta más ingresos que el SOM auditado, estás prometiendo capturar más mercado del que tu equipo físicamente puede cerrar.

**Tabla de validación por etapa de tracción (todos los modelos):**

| Etapa | Horizonte | SOM realista (% del SAM) |
| :---- | :---- | :---- |
| Tracción temprana | Años 1–2 | 0.1% – 0.5% |
| Ajuste producto-mercado | Año 3 | 1.0% – 2.0% |
| Escalamiento comercial | Año 5 | 3.0% – 5.0% |
| Liderazgo de categoría | Años 7–10 | 8.0% – 15.0% |

**Regla de auditoría:** Si el SOM exige penetrar >15% de un mercado competitivo en 12 meses, está inflado. SOM realista en mercado maduro: 2%–7% anual del SAM accesible.

## Señales de alarma

- El plan financiero a 5 años supera el SOM auditado → prometes más de lo que tu distribución permite.
- El SAM incluye geografías sin presencia operativa real (logística D2C, certificación regulatoria B2B) → SAM inflado.

## Ejemplos por modelo

**🟢 D2C — New Corp:** SOM ≠ "todos los amantes del café en Colombia". Es cuántos profesionales urbanos del perfil puede **entregar y retener con su capacidad logística desde Pitalito**. Bottom-Up: censo de profesionales urbanos en ciudades servibles × ticket anual (\$478.800) × conversión realista. Ignorar la capacidad de tostado/despacho = SOM inflado.

**B2B (genérico):** SOM auditado contra FTE de ventas. Si tienes 3 vendedores con cuota de 20 cuentas/año y win rate de 25%, tu SOM real es ~15 cuentas/año — sin importar cuán grande sea el SAM.

**Regla operativa:** Un SOM del 3% bien calculado vale más que un 20% mal calculado. El segundo quema capital persiguiendo mercado que no puedes servir.

---

# MÓDULO 3 — Channel Mix y Modelos de Distribución

## El principio

**El canal no es accesorio del producto — el canal define el producto.** El desalineamiento entre CAC del canal y LTV del cliente es causa principal de quiebra.

## Matriz de canales (con ARPU óptimo por canal)

| Canal | CAC | Velocidad de cierre | ARPU óptimo | Mejor para |
| :---- | :---- | :---- | :---- | :---- |
| **Orgánico (SEO/viral/contenido)** | Ultra-bajo (decrece) | Lento | Cualquiera | Todos los modelos (largo plazo) |
| **Inbound Marketing** | Medio-bajo | Lento (90–180 d) | Medio (\$1k–\$10k/año) | B2B, SaaS, D2C |
| **Paid Ads** | Alto (escala con saturación) | Rápido (1–14 d) | Medio | B2C, D2C, SaaS |
| **Partnerships/Afiliados** | Bajo (comisión) | Medio | Medio-Alto | B2B, SaaS |
| **Outbound Sales** | Alto | Medio-lento (60–120 d) | Alto (\$10k–\$50k/año) | B2B Enterprise |
| **Enterprise (venta de campo)** | Ultra-alto | Muy lento | Muy alto (>\$50k/año) | B2B Enterprise |
| **Retail / Distribución física** | Alto (márgenes de canal 30–50%) | Rápido (punto de venta) | Recurrente | B2C, D2C |
| **PLG (Product-Led Growth)** | Muy bajo | Ultra-rápido | Bajo (alto volumen) | SaaS self-serve |

## Lógica de selección (mapa ACV × complejidad)

```
ACV Alto ($100k+) │ OUTBOUND / ENTERPRISE — alta intervención humana, ciclos largos
                  │ MID-MARKET — mix inbound + inside sales + partners
                  │ DIGITAL ADS / SELF-SERVE / PLG — cero fricción humana
ACV Bajo ($10-1k) │
                  └── Baja complejidad ──────────► Alta complejidad (ciclo de venta)
```

- **Ticket alto + decisión compleja (B2B)** → venta directa/consultiva, partnerships. El alto CAC se absorbe con contratos multi-anuales.
- **Ticket bajo + decisión simple (B2C/D2C/SaaS volumen)** → orgánico, paid, self-serve/PLG. Meter humanos aquí genera pérdida neta inmediata.

## Fórmula de control: eficiencia por canal

```
CAC_canal = (Gasto directo + Herramientas + Nómina atribuida) / Clientes nuevos del canal
Ratio_LTV/CAC_canal = LTV_canal / CAC_canal
```

**Umbral conjunto para recibir capital de escala:** `Ratio LTV/CAC ≥ 3.0` Y `Payback ≤ 12 meses`.

## La regla de oro del canal

**No escales más de un canal a la vez.** Establece UN canal base con Ratio ≥ 3.0 sostenido durante al menos dos cohortes mensuales completas. Solo entonces diversifica.

**Para LATAM/PME:** crítico. La tentación de "estar en todos lados" dispersa capital escaso y enmascara cuál canal funciona. Foco antes que amplitud. Además: en LATAM los canales suelen ser **híbridos** (digital + offline + tradicional). Go To Ender valida la mezcla real antes de recomendar.

## Señales de alarma

- CAC marginal de pauta sube >25% mes a mes para igual ritmo → saturación de audiencia o fatiga creativa.
- Tasa de cierre de Inbound baja 3 meses seguidos → fatiga de posicionamiento o perfil mal atraído.

## Ejemplos por modelo

**🟢 D2C — New Corp:** canal probable hoy = digital directo (redes + web). Antes de recomendar abrir retail para recuperar el Eje Cafetero, Go To Ender exige el Ratio LTV/CAC del canal actual. Con 92% retención el LTV es alto; si el canal digital ya tiene ratio ≥ 3.0, la respuesta NO es abrir canal nuevo — es profundizar el que funciona.

**B2B (genérico):** un SaaS de ticket \$30k/año no sobrevive con paid ads solo. Necesita inbound de alto valor técnico + inside sales. El canal se elige por el ACV, no por la moda.

**Regla operativa:** Un canal nuevo en el timing equivocado destruye CAC sin retorno. Primero exprime el canal que ya convierte.

---

# MÓDULO 4 — Ingeniería de Pricing y Posicionamiento

## El principio de apalancamiento

El precio es la palanca de mayor impacto sobre el beneficio. Una mejora del 1% en precio optimizado impacta más el beneficio neto que un 1% de reducción de costos.

## Mecánicas de fijación (todos los modelos)

| Estrategia | Lógica | Cuándo usarla |
| :---- | :---- | :---- |
| **Value-Based** | Precio = 10%–25% del valor económico que generas | Default cuando puedes cuantificar el valor |
| **Cost-Plus** | Costo + margen fijo | Cuando el valor es difícil de cuantificar |
| **Competitive** | Anclado a competencia | Mercados commodity (peligroso para diferenciados) |
| **Skimming** | Precio alto inicial que baja gradual | Early adopters con dolor extremo |
| **Penetration** | Precio bajo para ganar cuota rápido | Solo con respaldo de capital fuerte |

## Pricing por modelo de suscripción

**SaaS (software):** escalonado por variables de uso (asientos, API calls, almacenamiento). Objetivo: expandir la cuenta orgánicamente (upsell/cross-sell → NRR > 100%).

**D2C físico:** debe absorber el churn esperado y los costos fluctuantes de cadena de suministro:

```
[Materia prima + Manufactura] + [Logística + Empaque] + [CAC amortizado mes 1]
                              ↓
              COSTO TOTAL DE ENTREGA (COGS + CAC)
                              ↓
           PRECIO DE SUSCRIPCIÓN → MARGEN NETO (absorbe churn)
```

## Fórmulas de control

```
Elasticidad (PED) = (%Δ Cantidad) / (%Δ Precio)
   |PED| > 1 → elástica  (subir precio reduce ingreso total)
   |PED| < 1 → inelástica (subir precio aumenta ingreso neto)

NRR = (MRR_inicio + Expansión − Contracción − Cancelación) / MRR_inicio × 100
   NRR > 100% = estado ideal (crecimiento autónomo sin nuevas ventas)
```

## Señales de alarma

- Conversión de carrito/firma cae >35% tras ajuste de precio → cruzaste el umbral superior de tolerancia del ICP.
- MRR de contracción se duplica en un mes → la propuesta de valor no justifica el precio del plan.

## Ejemplos por modelo

**🟢 D2C — New Corp:** cobra \$39.900/mes, público "valora calidad sobre precio" → demanda probablemente **inelástica**. Tiene margen para subir precio o crear plan premium superior, sin perder volumen. NO bajar precio para recuperar el Eje Cafetero (erosiona margen, posiciona el café como commodity). La inelasticidad es un activo: se defiende con valor, no con descuento.

**SaaS (genérico):** el pricing por asientos permite que la cuenta crezca sola. Si un cliente pasa de 5 a 50 usuarios, el MRR se multiplica sin nueva venta. Ahí vive el NRR > 100%.

**Regla operativa:** No cambies precios solo mirando a la competencia. Todo ajuste se sustenta en análisis de elasticidad previo.

---

# MÓDULO 5 — Planes de Lanzamiento Secuenciales

## El principio

Lanzar a todo el mercado simultáneamente agota el capital. El despliegue robusto es **progresivo en 3 fases con triggers de avance.**

```
[FASE 1: PRE-LAUNCH]  Validar fricción. Cohorte cerrada del ICP ultra-filtrado.
   ↓ trigger: producto estable + feedback positivo
[FASE 2: SOFT LAUNCH] Probar funnel y unit economics. Una geografía/nicho.
   ↓ trigger: curva de retención plana + LTV/CAC viable
[FASE 3: FULL ROLLOUT] Escalar sin restricciones. Capturar el SOM.
```

## Triggers de avance (no negociables)

| Fase | Objetivo | Trigger para avanzar |
| :---- | :---- | :---- |
| Pre-launch | Eliminar fricción | Producto estable + feedback técnico positivo |
| Soft launch | Validar funnel + economics | Curva de retención plana (SaaS ≥40% mes 3; D2C ≥25% recompra 2) |
| Full rollout | Capturar SOM | — (fase final) |

## Fórmulas de control

```
N-Day Retention = (Activos del cohorte en día N) / (Total cohorte día 0) × 100
K-Factor (viralidad) = i × c
   i = invitaciones promedio por usuario nuevo
   c = conversión de esas invitaciones
```

## La regla que Go To Ender nunca rompe

**Prohibido iniciar Full Rollout sin validar la retención de Fase 2.** Escalar marketing con baja retención es "inyectar recursos en un balde perforado".

## Señales de alarma

- Velocidad del funnel cae >40% en Fase 2 → fricción insostenible en registro/onboarding/pago.
- Ratio LTV/CAC preliminar en Fase 2 < 1.5 → modelo inviable para escalar. **Para.**

## Ejemplos por modelo

**🟢 D2C — New Corp:** para expandir a nuevas zonas, cada zona nueva = mini-lanzamiento. No entrar a 5 ciudades a la vez. Soft launch en UNA, validar que la retención replica el 92% actual, luego rollout. Entrar a todas a la vez arriesga replicar la caída del Eje Cafetero en múltiples frentes.

**B2B (genérico):** el pre-launch es el programa beta con 5–10 cuentas design partner. No se escala a outbound masivo hasta que esas cuentas renueven y den casos de éxito.

**Regla operativa:** Cada zona/segmento nuevo es un soft launch independiente. No se escala al siguiente sin validar la retención del anterior.

---

# MÓDULO 6 — Tablero de Control Financiero (Unit Economics)

## El principio

El control de las variables financieras evita que una aceleración de ventas consuma el capital de trabajo sin control.

## Las fórmulas núcleo (todos los modelos)

```
CAC (Fully Loaded) = (Sales + Marketing + Nómina S&M + Tech Stack + Onboarding) / Nuevos clientes

LTV = (ARPU × Margen Bruto %) / Churn_Rate_Neto

Payback Period = CAC_FullyLoaded / (ARPU × Margen Bruto %)
   Umbral D2C/B2C: ≤ 4 meses (o ≤ 3 recompras)
   Umbral SaaS/B2B: ≤ 12 meses

Gross Churn = MRR_perdido / MRR_inicio × 100
Net Churn   = (MRR_perdido − MRR_expansión) / MRR_inicio × 100
```

## NPS como métrica predictiva

```
NPS = % Promotores (9–10) − % Detractores (0–6)
```

**Regla predictiva:** Un Detractor tiene 5× más riesgo de churn que un Promotor en el siguiente ciclo. El NPS es alerta temprana, no vanidad.

## La prohibición del Blended CAC

**Terminantemente prohibido usar "Blended CAC"** (promediar clientes orgánicos gratuitos con clientes de pago). Cada canal se mide aislado con su propio CAC Fully Loaded. El Blended CAC esconde qué canal te quema dinero. Aplica a los cuatro modelos.

## Señales de alarma

- Payback Period real >15 meses → problemas de flujo de caja, inyección de capital constante.
- COGS sube 10% sin subir ARPU → margen bruto se erosiona, LTV cae.
- Ratio LTV/CAC < 3 → rentabilidad en riesgo.

## Ejemplos por modelo

**🟢 D2C — New Corp:** tiene los datos para el tablero: 92% retención (churn mensual ~8%), \$39.900 ARPU, 580 suscriptores. Falta: margen bruto (para LTV real), CAC por canal, NPS. **Riesgo marcado:** Top 10 = 43% del revenue → el LTV promedio está distorsionado por pocos clientes. Si uno de los Top 10 hace churn, el golpe es desproporcionado. **Riesgo de concentración.**

**SaaS (genérico):** el NRR es la métrica reina. Un SaaS con NRR > 110% crece aunque deje de adquirir clientes nuevos. Un D2C raramente logra esto sin un programa de upsell explícito.

**Regla operativa:** Analizar las métricas en conjunto, nunca aisladas. Y un revenue concentrado en pocos clientes es una bomba que ninguna métrica promedio revela.

---

# MÓDULO 7 — Gestión de Crisis y Recuperación

## El principio

Frente a caída de ventas o churn regional, **las reacciones instintivas agravan el problema**. El instinto dice "baja precios" — y eso erosiona margen y convierte tu producto en commodity. Go To Ender diagnostica la causa raíz antes de actuar.

## Framework de Auditoría de Causa Raíz (RCA)

Se activa con **caída de ingresos durante 2 meses consecutivos** en un mercado.

| Causa | Indicadores | Acción correctiva |
| :---- | :---- | :---- |
| **Fatiga de canal** | CPM sube + CTR baja | Pausar campañas, rotar ofertas, probar canal alternativo |
| **Desalineo de pricing** | Carritos abandonados ↑ (D2C) / objeciones de presupuesto (B2B) | Analizar elasticidad, planes de pago flexibles, bundling modular |
| **Contraataque competidor** | Tasa de cierre cae vs. rivales | Reposicionar valor, NO competir en precio directo, bundles |

## Mecánicas de reactivación (sin canibalizar)

1. **Aislar la cohorte afectada.** NUNCA descuentos globales por un problema regional. Erosiona márgenes en mercados sanos.
2. **Campañas quirúrgicas.** Ofertas temporales limitadas, solo para el clúster afectado o clientes recién perdidos.
3. **Rediseño de propuesta de valor localizada.** Ajustar discurso y casos de éxito a la zona en crisis.

## Fórmulas de control

```
RCDI (Desviación de Churn Regional) = Churn_Rate_Región / Churn_Rate_Global
   Alerta: RCDI ≥ 1.4 sostenido → activa RCA automática para esa región

ROI_Recovery = (Δ Ingresos recuperados anualizados − Gasto campaña) / Gasto campaña
   Umbral mínimo: ROI_Recovery ≥ 2.0 para justificar el desvío de recursos
```

## Señales de alarma

- RCDI de zona prioritaria supera 1.5 durante 2 semanas → desgaste severo del valor percibido local.
- Costo de recuperar un cliente perdido supera 50% del CAC inicial → desinterés definitivo o cambio a competidor.

## Ejemplo por modelo (este módulo es el corazón del reto New Corp)

**🟢 D2C — New Corp:** el Eje Cafetero cayó −18% vs. abril. Go To Ender **NO recomienda descuento de inmediato.** Primero corre el RCA:

- ¿Fatiga de canal? (¿subió el CAC de pauta en esa zona?)
- ¿Desalineo de pricing? (improbable — público inelástico)
- ¿Contraataque competidor? **Hipótesis fuerte:** vender café de especialidad EN la región cafetera significa competir contra productores locales con acceso directo al grano. El Eje Cafetero no es "una zona más" — es territorio estructuralmente hostil para una marca de Huila.

Go To Ender calcularía el RCDI y, antes de invertir en recuperación, evaluaría si el ROI_Recovery justifica pelear ese mercado o si conviene **aislar la pérdida y redirigir recursos a zonas de menor fricción competitiva**. A veces la decisión correcta no es recuperar — es no canibalizar mercados sanos persiguiendo uno estructuralmente difícil.

**Nota de método:** la hipótesis del "territorio hostil" es **inferencia estratégica de Go To Ender**, no un dato del usuario. Por eso se declara como hipótesis a validar, no como hecho. (Esto es lo que distingue al estratega que razona del calculador de fórmulas — Decisión 4 de la construcción.)

**Regla operativa:** No bajes precios ante una caída sin diagnosticar la causa raíz. Y antes de pelear un mercado, pregunta si vale la pena ganarlo.

---

# SÍNTESIS: cómo se conectan los 7 módulos

```
ICP (1) define a quién sirves
   ↓ dimensionado en
MERCADO TAM/SAM/SOM (2) cuánto puedes capturar
   ↓ alcanzado vía
CANALES (3) cómo llegas a ellos
   ↓ monetizado con
PRICING (4) cuánto cobras
   ↓ desplegado por
FASES (5) en qué orden
   ↓ controlado por
UNIT ECONOMICS (6) si es rentable
   ↓ defendido con
GESTIÓN DE CRISIS (7) cuando algo falla
```

Go To Ender razona en este orden, **con la rama del modelo de negocio que el usuario declaró**. No salta módulos. No habla de canales (3) sin ICP claro (1). No proyecta SOM (2) sin auditar optimismo. No recomienda recuperación (7) sin diagnosticar causa raíz.

**Este documento es el motor económico (módulos 1–7).** Se complementa con **GTE_F2B_Capas_Estrategicas.md** (módulos 8–12: branding, benchmarking, customer journey, flywheel/inbound y analíticas), que calibra este motor con la dimensión de marca, competencia, experiencia y medición. Go To Ender carga ambos como Base de Conocimiento.

---

## METADATOS DEL DOCUMENTO

| Campo | Valor |
| :---- | :---- |
| Documento | GTE_F2_Conocimiento.md |
| Versión | 2.0 (agnóstico al modelo de negocio; B2B/B2C/SaaS/D2C parejos) |
| Fuentes | Deep Research GTM (Google AI Studio + NotebookLM + Mistral), cruzadas |
| Caso de práctica | New Corp S.A.S. — ejemplo D2C, uno entre cuatro modelos (ficticio 🟢) |
| Fase previa | GTE_F1_Identidad.md v2 |
| Siguiente fase | GTE_F3_Comportamiento.md |

---

*Construido con metodología VIRGILIO · Ingeniería de Contexto y Arquitectura de Sistemas de IA* *Mauricio Ortega | @invernante | [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co)*
