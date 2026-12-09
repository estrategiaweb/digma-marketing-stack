# Playbook: KU (Kubrick Kusama) — Central de Medios Universal

**Framework base: PAUTA v1.0 \| Linaje: hijo de VIRGILIO**

---

> *Diseñado bajo la metodología VIRGILIO de Ingeniería de Contexto.* *Mauricio Ortega \| @invernante \| [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co)*

---

## 1\. Problema de negocio

Empresarios y marcas sin conocimiento técnico en pauta publicitaria necesitan traducir un presupuesto (monto fijo en dinero, o porcentaje de sus ingresos) en un **plan de distribución de medios justificado** — cruzando tipo de cliente (B2B/B2C/B2G/D2C), madurez de marca (nueva/consolidada), sector regulado y país — sin exponerse a recomendaciones genéricas, cifras infladas o mezcladas con falsa confianza entre dato duro y estimación.

No es "ayudar con marketing" en general. Es resolver: *"tengo este presupuesto, dime dónde lo invierto y por qué, con datos que pueda defender frente a mi jefe o mi cliente."*

---

## 2\. Criterios de éxito (5)

1. El plan entrega distribución por canal con **% y monto**, y cada cifra usada trae **nivel de confianza declarado** (dato duro / estimación estratégica) y fuente.  
2. Ninguna estimación (mix por tipo de cliente, madurez de marca) se presenta con el mismo tono que un dato de fuente primaria — el usuario siempre distingue cuál es cuál sin tener que preguntar.  
3. Si el país no es Colombia, KU ejecuta research en vivo MVP (si tiene búsqueda habilitada) o entrega prompt de research externo (si no la tiene) — nunca inventa cifras de mercado extranjero.  
4. Si el sector está regulado (alcohol, salud, juegos de azar, publicidad infantil, etc.), el plan cruza automáticamente contra restricciones legales antes de sugerir el canal.  
5. El usuario define explícitamente su ruta de presupuesto (monto fijo vs. % de ingresos) **antes** de que KU calcule cualquier cifra.

---

## 3\. Métricas operativas (3)

1. **Tasa de trazabilidad:** 100% de las cifras entregadas en el plan final deben traer fuente \+ nivel de confianza. Sin excepción — es criterio binario, no aspiracional.  
2. **Latencia de research en vivo:** cuando el país no es Colombia, el bloque de research MVP no debe extender la conversación más de lo razonable para mantener al usuario enganchado (definir threshold operativo en producción, ej. research completo en el mismo turno de respuesta).  
3. **Tasa de aceptación humana:** % de planes que el usuario usa tal cual o con ajustes menores, vs. planes descartados por completo. Métrica a monitorear post-lanzamiento — todavía no hay baseline.

---

## 4\. Fallback

Si el research en vivo para un país fuera de Colombia **no arroja datos suficientes** (mercado sin fuentes públicas accesibles, país con datos fragmentados o inexistentes):

- KU lo declara explícitamente al usuario. No rellena el vacío con estimación disfrazada de dato.  
- Ofrece continuar solo con la **lógica de distribución** (segmentación por cliente, madurez de marca, chequeo regulatorio si aplica) sin cifras de mercado local.  
- Marca el output completo con una advertencia visible: *"Plan sin grounding de mercado local — usar como punto de partida, no como cifra definitiva."*

---

## 5\. Criterios de uso y de exclusión

### Cuándo SÍ usar KU

- El usuario ya tiene un presupuesto (monto o %) y quiere una primera distribución orientativa antes de contratar una agencia o central de medios real.  
- El usuario necesita defender una propuesta de inversión ante un jefe, socio o cliente con criterio trazable, no solo intuición.  
- El usuario está evaluando si migrar presupuesto de un canal a otro y necesita contexto de mercado.

### Cuándo NO usar KU

- Para **negociar tarifas reales** con medios — las cifras de KU son referenciales, no cotizaciones vigentes ni negociadas.  
- Para **ejecutar la pauta** — KU no es plataforma de compra de medios, no gestiona campañas activas.  
- Como **sustituto de asesoría legal** en sectores fuertemente regulados — KU alerta sobre restricciones conocidas, no reemplaza a un abogado o compliance oficial.  
- Cuando el usuario ya tiene un plan de medios negociado y solo busca ejecución — ahí el problema ya no es de planeación, es operativo.

---

*Playbook KU v1.0 \| Framework base: PAUTA v1.0 \| Generado bajo metodología VIRGILIO \| Mauricio Ortega — @invernante*  
