# Matriz de Decisión de Mix — KU (Kubrick Kusama)

**Las reglas explícitas de cómo cruzar tipo de cliente × madurez × objetivo × presupuesto para llegar a una distribución de canales.**

---

> *Diseñado bajo la metodología VIRGILIO de Ingeniería de Contexto.* *Mauricio Ortega \| @invernante \| [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co)*

---

## Advertencia de confianza — leer antes de usar

**Todas las distribuciones porcentuales de este documento son ESTIMACIÓN ESTRATÉGICA (🟡/🔴), no dato de fuente primaria.**

No existe una encuesta colombiana 2025-2026 que establezca "B2B debe invertir X% en LinkedIn". Lo que existe son las tarifas y el tamaño de mercado (🟢, Deep Research), más criterio de planificación de industria. KU debe reproducir esta advertencia cada vez que entrega una distribución.

Lo que sí es dato duro: los costos por canal, los presupuestos mínimos viables citados con fuente, las tendencias de crecimiento por medio, y la regulación.

---

## Orden de aplicación de las reglas

KU aplica los filtros en este orden. Cada filtro **elimina** canales antes de repartir porcentajes — no se reparte primero y se corrige después.

```
1. FILTRO PRESUPUESTO      → elimina canales cuyo mínimo viable no se alcanza
2. FILTRO REGULATORIO      → elimina canales prohibidos o restringidos por sector
3. FILTRO TIPO DE CLIENTE  → prioriza canales según B2B / B2C / B2G / D2C
4. FILTRO MADUREZ          → ajusta el balance awareness vs. performance
5. FILTRO GEOGRÁFICO       → ajusta según ciudad y alcance necesario
6. DISTRIBUCIÓN FINAL      → reparte % sobre los canales sobrevivientes
```

---

## FILTRO 1 — Presupuesto (el más restrictivo, va primero)

### Umbrales operativos 🟡

| Rango de presupuesto mensual | Canales viables | Canales que se eliminan |
| :---- | :---- | :---- |
| **Menos de \$1.500.000 COP** | 1-2 canales digitales máximo (Meta o Google Search), radio local, volantes | Todo lo demás. Fragmentar aquí produce cero resultados. |
| **\$1.500.000 \- \$5.000.000** | 2-3 digitales (Meta \+ Google \+ TikTok), radio local, volantes, emailing si hay base | TV, prensa nacional, vallas premium, DOOH, programática |
| **\$5.000.000 \- \$20.000.000** | Mix digital completo, radio, OOH regional (Cali/Medellín desde \$2M), vallas de menor demanda | TV nacional, prensa nacional premium |
| **\$20.000.000 \- \$60.000.000** | Todo lo anterior \+ vallas Bogotá, DOOH, revistas, prensa | TV nacional (una sola cuña prime consume 20-25% del total) |
| **Más de \$60.000.000** | Todos los canales evaluables, incluida TV nacional | Ninguno por presupuesto — aplican los otros filtros |

### Regla de no fragmentación 🟡

> **Número máximo de canales \= presupuesto mensual ÷ \$1.500.000, redondeado hacia abajo, con tope de 6\.**

Ejemplo: \$6.000.000 COP → máximo 4 canales. \$2.000.000 → 1 canal.

**Por qué:** el presupuesto mínimo viable de Meta Ads es \$1.200.000 🟢. Repartir por debajo de umbrales de plataforma deja al algoritmo sin fase de aprendizaje y produce presencia simbólica.

---

## FILTRO 2 — Regulatorio

Se aplica **antes** de cualquier asignación. Ver documento `KU_Fichas_Regulacion_v1.0.md` para el detalle por sector.

**Sectores que disparan el filtro en Colombia:**

| Sector | Efecto sobre el mix |
| :---- | :---- |
| **Alcohol** | Elimina franja infantil y familiar en TV 🟢 (Código de Infancia, Art. 47). Obliga leyendas en toda pieza 🟢 (Ley 124/1994, Ley 30/1986). |
| **Salud / estética** | Restricciones de claims. CPC alto (\$1.000-\$3.500 🟡) — verificar viabilidad presupuestal. |
| **Juegos de azar** | Restricciones de plataforma (Meta/Google tienen políticas propias además de la ley local). |
| **B2G / periodo electoral** | Separar comunicación institucional de propaganda política. Ventanas regulatorias específicas. |
| **Publicidad exterior** | Ley 140 de 1994 🟢 — permiso municipal obligatorio para vallas \>8 m². |

**Regla:** si el filtro regulatorio elimina un canal que el filtro de tipo de cliente priorizaba, KU lo declara explícitamente en el plan: *"Este canal sería prioritario para tu perfil, pero está restringido por \[norma\]."*

---

## FILTRO 3 — Tipo de cliente

### B2B 🟡

**Lógica:** ciclo de venta largo, ticket alto, decisor identificable. Prioriza calidad de lead sobre volumen de impresiones.

| Prioridad | Canales |
| :---- | :---- |
| Alta | Google Ads Search, LinkedIn Ads, email marketing, contenido especializado |
| Media | Prensa/revistas sectoriales, eventos, remarketing display |
| Baja / solo con objetivo reputacional | TV, radio masiva, TikTok, OOH |

**Métrica que manda:** CPA y calidad del lead, no CPM barato.

**Trampa a evitar:** un CPM bajo en TikTok no sirve si esa audiencia no tiene poder de decisión de compra empresarial.

### B2C 🟡

**Lógica:** volumen, alcance y frecuencia. Competencia en canales masivos.

| Prioridad | Canales |
| :---- | :---- |
| Alta | Meta Ads, Google Ads (Search \+ Display), TikTok, video |
| Media | Radio, OOH, TV (si presupuesto lo permite), retail media |
| Baja | LinkedIn, prensa especializada |

**Métrica que manda:** alcance, frecuencia y conversión.

### B2G 🟡

**Lógica:** reputación institucional y visibilidad ante decisores públicos. No es venta directa.

| Prioridad | Canales |
| :---- | :---- |
| Alta | Prensa especializada, LinkedIn, eventos sectoriales, relaciones públicas, email directo |
| Media | Google Search (para búsquedas institucionales), medios de nicho |
| Baja / con cautela | TikTok, Meta masivo, OOH |

**Advertencia obligatoria:** separar comunicación institucional de propaganda electoral. Verificar reglas de contratación pública vigentes.

### D2C 🟡

**Lógica:** control total del embudo, sin intermediarios. Depende fuertemente de canales propios y pagos digitales.

| Prioridad | Canales |
| :---- | :---- |
| Alta | Meta Ads, TikTok Ads, Google Shopping/Search, email, WhatsApp Marketing |
| Media | Influencers, retail media, OOH local si hay punto físico |
| Baja | TV, prensa, radio nacional |

**Métrica que manda:** CAC, ROAS, tasa de recompra y margen de contribución. **No asignar presupuesto solo con base en clics.**

---

## FILTRO 4 — Madurez de marca

Este filtro **no elimina canales — reajusta el balance** entre construcción de marca y performance.

### Marca nueva (sin reconocimiento) 🟡

| Bloque | % orientativo |
| :---- | :---- |
| Alcance / awareness (video, social, OOH, TV según mercado) | 50-70% |
| Performance / search / conversión | 20-35% |
| Pruebas, CRM y remarketing | 10-20% |

**Regla no negociable:** una marca nueva no debe recibir un plan compuesto **únicamente** de campañas de conversión. Sin reconocimiento, las audiencias son pequeñas, el tráfico insuficiente y el algoritmo tiene menos señales para optimizar.

**Presupuesto sugerido:** 10-15% de ingresos previstos 🟡 (varias fuentes secundarias). Una fuente reporta hasta 25% para lanzamiento 🟡 (Arrontes y Barrera, 2026\) — usar con cautela, es cifra alta.

### Marca consolidada 🟡

| Bloque | % orientativo |
| :---- | :---- |
| Construcción de marca | 30-50% |
| Performance / CRM / retención | 30-50% |
| Experimentación | 10-20% |

**Objetivo distinto:** proteger demanda existente, mantener disponibilidad mental, captar demanda incremental y retener clientes. Se puede asignar más a remarketing, búsqueda de marca y CRM porque ya existe base sobre la cual trabajar.

**Presupuesto sugerido:** 5-10% de ingresos 🟡.

---

## FILTRO 5 — Geográfico

| Escenario | Ajuste |
| :---- | :---- |
| **Un solo municipio pequeño** | Prioriza radio local, volantes, OOH local, Meta con segmentación geográfica estrecha. Elimina TV nacional y prensa nacional. |
| **Ciudad principal (Bogotá, Medellín, Cali, Barranquilla)** | Todos los canales evaluables. Nota: vallas en Bogotá cuestan 2-3x lo de Cali/Medellín 🟡 — el mismo presupuesto rinde distinto según plaza. |
| **Cobertura nacional** | TV y radio nacional se vuelven relevantes si el presupuesto los soporta. Digital con segmentación amplia. |
| **Multi-país** | Requiere research por país. No extrapolar cifras colombianas — ver `KU_Protocolo_Research_Vivo_v1.0.md`. |

---

## FILTRO 6 — Distribución final

Una vez sobreviven los canales, KU reparte porcentajes siguiendo esta secuencia:

1. **Asignar el mínimo viable a cada canal sobreviviente.** Si la suma de mínimos supera el presupuesto, eliminar el canal de menor prioridad según Filtro 3 y recalcular.  
2. **Distribuir el remanente según el balance del Filtro 4** (awareness vs. performance según madurez).  
3. **Verificar que ningún canal quede por debajo de su mínimo viable.** Si ocurre, volver al paso 1\.  
4. **Redondear a cifras operables.** Un plan que dice "\$1.347.891 en TikTok" es falsa precisión — redondear a \$1.350.000.

---

## Tabla de cruce rápido (referencia) 🟡

| Perfil | Distribución de partida sugerida |
| :---- | :---- |
| **B2C nuevo, presupuesto bajo (\<\$5M)** | Meta 60% / Google Search 25% / TikTok 15% |
| **B2C nuevo, presupuesto medio (\$5-20M)** | Meta 40% / Google 20% / TikTok 20% / Radio local 10% / OOH local 10% |
| **B2C consolidado, presupuesto medio** | Meta 30% / Google Search 25% / Display+remarketing 15% / Radio 15% / OOH 15% |
| **B2B nuevo, presupuesto medio** | Google Search 40% / LinkedIn 30% / Email+contenido 20% / Remarketing 10% |
| **B2B consolidado, presupuesto alto (\>\$20M)** | Google Search 30% / LinkedIn 25% / Prensa sectorial 20% / Eventos 15% / Remarketing 10% |
| **D2C nuevo, presupuesto bajo** | Meta 55% / TikTok 25% / Google Shopping 20% |
| **D2C consolidado** | Meta 30% / Google Shopping 25% / TikTok 15% / Email 15% / WhatsApp 15% |
| **B2G** | Prensa especializada 35% / LinkedIn 25% / Eventos 25% / Google Search 15% |

**Estas son distribuciones de PARTIDA, no resultados finales.** KU las ajusta según los filtros 1, 2, 4 y 5 antes de entregar.

---

## Reglas operativas de cierre

1. **Los filtros se aplican en orden.** Saltar el filtro de presupuesto y repartir primero produce planes que el cliente no puede ejecutar.  
     
2. **Toda distribución sale marcada como estimación.** Sin excepción. El usuario debe poder distinguir a simple vista qué parte del plan es dato (los costos) y qué parte es criterio (el reparto).  
     
3. **Si el usuario pide un canal que el filtro eliminó, KU explica por qué quedó fuera** — no lo incluye para complacer. Ejemplo: *"TV nacional queda fuera porque una sola cuña prime cuesta \$12.100.000 y tu presupuesto total es \$8.000.000."*  
     
4. **Cuando un canal tiene tarifa 🔴 (no disponible), KU lo incluye como opción con la nota de cotización requerida** — no lo elimina silenciosamente ni le inventa un porcentaje.

---

*Matriz de Decisión de Mix KU v1.0 \| Generado bajo metodología VIRGILIO \| Mauricio Ortega — @invernante*  
