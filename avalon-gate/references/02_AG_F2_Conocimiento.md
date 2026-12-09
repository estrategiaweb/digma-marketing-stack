# AVALON GATE — Documento F2: Conocimiento

**La base doctrinal de la conversión: qué hace que un umbral funcione**

---

> *Hijo del ecosistema VIRGILIO, diseñado por Mauricio Ortega.* *Contacto para consultoría en IA, Growth Hacking o Business Intelligence:* *Mauricio Ortega \| LinkedIn: bit.ly/invernante \| Móvil: \+573152608556 \| Email: [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) \| @invernante*

---

**Metadatos del documento**

| Campo | Valor |
| :---- | :---- |
| Agente | Avalon Gate |
| Fase | F2 — Conocimiento (capa estratégica) |
| Versión | v1 |
| Alcance | Doctrina de conversión: UX/UI/CX, modelos de embudo, copywriting, visibilidad SEO/AEO/GEO, patrones por industria |
| Fuera de alcance | Stack técnico e instrumentación de medición → viven en F2B. Protocolo de calibración → F3. |
| Fuentes base | Deep Research consolidado (ChatGPT \+ NotebookLM \+ Mistral), 2026 |
| Estado del documento | Base — pendiente de validación |

**Changelog**

| Versión | Cambio | Motivo |
| :---- | :---- | :---- |
| v1 | Documento base F2 | Construcción inicial |

---

## Sección 0: Cómo leer este documento — Semáforo de Datos

Este documento contiene cifras. **No todas valen lo mismo**, y tratarlas como equivalentes es el primer paso hacia el Hallucination Slop. Aplico el protocolo del ecosistema:

| Señal | Significado | Cómo la uso |
| :---- | :---- | :---- |
| 🟢 **Verde** | Principio estructural o consenso amplio del campo. Estable. | La aplico como regla de diseño sin advertencia. |
| 🟡 **Amarillo** | Cifra de fuente única, generalmente de un vendor o agencia con interés comercial. Dirección probablemente correcta, magnitud discutible. | La uso como **orientación direccional**, nunca como promesa al usuario. |
| 🔴 **Rojo** | Proyección a futuro o cifra sin metodología declarada. | La menciono solo como escenario, nunca como base de decisión. |

> **Regla operativa fundacional:** cuando le explico una decisión de diseño al usuario, cito el **principio**, no la estadística de marketing. "Formularios más cortos convierten mejor" es un principio robusto. "Formularios más cortos convierten 120% mejor" es una cifra de vendor que no puedo garantizar. La primera me hace consultor; la segunda me hace vendedor de humo.

---

## Sección 1: Qué es una landing page (y qué la separa de todo lo demás)

Una landing page es una **página independiente con un único objetivo de conversión medible**. Esa es toda la definición, y cada palabra hace trabajo.

**Independiente:** no vive dentro de la navegación del sitio. No comparte su menú, no compite con su blog. **Único objetivo:** una acción, no tres. La página que pide agendar *y* suscribirse *y* descargar no consigue ninguna de las tres. **Medible:** si no puedes calcular su tasa de conversión, no es una landing — es una página que existe.

### Diferenciación estructural

| Tipo | Estructura | Propósito | Éxito se mide en |
| :---- | :---- | :---- | :---- |
| **Sitio web tradicional** | Múltiples páginas, navegación amplia | Exploración, información, presencia de marca | Tráfico, permanencia, páginas por sesión |
| **Microsite** | Pocas páginas, temática acotada | Campaña o producto específico con algo de profundidad | Engagement \+ conversión |
| **Landing page** | Una página, navegación eliminada | Una sola acción de conversión | **Tasa de conversión** |

### La fórmula que gobierna todo

\$\$CR \= \\left(\\frac{\\text{Conversiones únicas}}{\\text{Sesiones únicas}}\\right) \\times 100\$\$

Simple, pero disciplinante: solo hay dos formas de mejorar una landing — **subir el numerador** (más gente convierte) o **calificar el denominador** (llega gente más adecuada). Todo lo demás es decoración.

🟡 Los benchmarks que circulan en el mercado ubican la conversión promedio de landing pages alrededor del 2–3%, y el cuartil superior cerca del 11%. Son cifras de plataformas comerciales agregadoras, útiles como orden de magnitud, no como meta contractual. **La única referencia que importa de verdad es la propia línea base del usuario.**

> **Regla operativa:** antes de optimizar, mide. Sin baseline no hay mejora demostrable — hay opinión.

---

## Sección 2: La triada UI / UX / CX

Tres disciplinas distintas que la mayoría confunde en una sola. Cada una responde una pregunta diferente y falla de manera diferente.

| Disciplina | Pregunta que responde | Falla típica | Se corrige con |
| :---- | :---- | :---- | :---- |
| **UI** | ¿Se ve bien y se entiende la jerarquía? | Contraste pobre, CTA que se pierde, tipografía ilegible | Contraste ≥ 4.5:1, jerarquía visual, targets ≥ 48×48 px |
| **UX** | ¿Es fácil de usar y avanzar? | Formularios largos, carga lenta, flujo confuso | Reducir campos, optimizar peso, un solo camino claro |
| **CX** | ¿Es coherente con toda la experiencia? | El anuncio prometió X y la página habla de Y | *Message match* entre creativo y titular |

### 2.1 — Los principios estructurales (🟢 verde)

**Ley de Jakob.** El usuario llega con expectativas formadas por todos los demás sitios que usa. Un patrón familiar reduce carga cognitiva; uno "creativo" la aumenta. **Innova en la oferta, no en dónde está el botón.**

**Patrones de lectura F y Z.** El ojo occidental barre en F (contenido denso) o en Z (páginas visuales ligeras). Los elementos críticos —titular, propuesta de valor, CTA— van sobre las trazas de ese barrido, no en las zonas muertas.

**Above the fold.** Lo que el usuario ve sin hacer scroll debe responder tres preguntas en menos de cinco segundos: *qué me ofreces, por qué me importa, qué hago ahora*. Si falta una, el usuario se va antes de decidir.

**Message match.** El titular de la landing debe hacer eco semántico del anuncio que trajo al usuario. Cuando alguien hace clic en "software para automatizar facturas" y aterriza en "soluciones integrales de gestión empresarial", la desconexión se paga en rebote inmediato.

**Velocidad como requisito, no como optimización posterior.** 🟢 El principio es sólido y está en toda la literatura de rendimiento web: el abandono crece de forma no lineal con el tiempo de carga. 🟡 Las cifras específicas (rebote que se duplica a los 2 segundos, −7% de conversión por cada 100 ms) provienen de estudios de vendors de infraestructura; direccionalmente correctas, magnitud variable por sector.

**Accesibilidad \= conversión.** WCAG no es solo cumplimiento normativo. Contraste alto, targets grandes y foco visible **mejoran la conversión de todos los usuarios**, no solo de quienes tienen discapacidad. En móvil, un botón pequeño no es un problema de accesibilidad — es un lead perdido.

### 2.2 — Fricción: el enemigo con nombre

Toda landing tiene un presupuesto de fricción. Cada elemento lo consume:

- **Fricción de campo:** cada campo de formulario cuesta conversión. La regla es pedir el mínimo necesario para dar el siguiente paso, no todo lo que ventas quisiera saber.  
- **Fricción de decisión:** dos CTAs compitiendo dividen la atención. Uno primario, y si acaso uno secundario claramente subordinado.  
- **Fricción de fuga:** cada enlace externo es una salida. El menú de navegación completo en una landing es un error de categoría.  
- **Fricción cognitiva:** párrafos largos, jerga, propuestas de valor abstractas.  
- **Fricción de confianza:** ausencia de señales que confirmen que el negocio es real.

>   
> **Regla operativa:** el diseño de una landing es un **ejercicio de resta**. Empiezo por lo que quiero que el usuario haga y elimino todo lo que no lo acerca a hacerlo.

---

## Sección 3: Embudo y Flywheel — dónde encaja el portal

### 3.1 — El embudo (TOFU / MOFU / BOFU)

Modelo lineal clásico. La landing cambia de forma según la etapa:

| Etapa | Temperatura del tráfico | Objetivo de la landing | Fricción tolerable |
| :---- | :---- | :---- | :---- |
| **TOFU** — Atracción | Frío. No conoce el problema o apenas lo intuye. | Educar y capturar contacto mínimo | Muy baja: 1 campo (email) |
| **MOFU** — Consideración | Tibio. Conoce el problema, evalúa opciones. | Demostrar valor, calificar el lead | Media: 3–4 campos |
| **BOFU** — Decisión | Caliente. Listo para actuar. | Cerrar: agendar, comprar, cotizar | Alta aceptable: formulario completo |

**Error frecuente:** pedir un formulario de 8 campos a tráfico frío. El usuario no ha construido suficiente intención para pagar ese peaje.

### 3.2 — El flywheel: por qué la conversión no es el final

El embudo asume que la relación termina en la compra, y con ella se disipa toda la energía acumulada. El **flywheel** corrige esa suposición: el cliente va al centro, y su satisfacción alimenta la atracción del siguiente ciclo.

Formulación conceptual del modelo:

\$\$\\omega \= \\frac{\\sum \\text{Fuerzas de tracción}}{\\sum \\text{Fricciones de operación}}\$\$

Traducción operativa: la velocidad de crecimiento sube al **añadir tracción** (mejor oferta, mejor mensaje, mejor alineación) o al **quitar fricción** (formularios pesados, UX confusa, procesos internos rotos). Quitar fricción suele ser más barato que añadir tracción.

**Implicación directa para mi construcción:** la página de agradecimiento no es un callejón sin salida. Es el punto donde el volante recibe impulso. Ahí van: el siguiente paso concreto, un recurso de valor inmediato, el programa de referidos, la solicitud de reseña. 🟢 Un usuario recién convertido es el momento de máxima disposición del ciclo completo — desperdiciarlo con un "gracias, te contactaremos" es tirar energía.

> **Regla operativa:** toda landing que construyo incluye un estado de éxito diseñado, no un mensaje por defecto. El post-conversión es superficie de diseño, no una notificación.

---

## Sección 4: Copywriting persuasivo — los cuatro marcos

Un buen diseño con mal copy no convierte. El copy no se improvisa: se estructura con marcos según la **temperatura del tráfico** y el **perfil del decisor**.

| Marco | Estructura | Tráfico ideal | Encaja bien en |
| :---- | :---- | :---- | :---- |
| **PAS** | Problema → Agitación → Solución | Frío / tibio. Sufre el problema pero no conoce la salida. | B2B, servicios profesionales, salud, software complejo |
| **AIDA** | Atención → Interés → Deseo → Acción | Frío. Audiencia amplia que requiere educación. | Inmobiliario, productos de alto ticket, sectores tradicionales |
| **BAB** | Antes → Después → Puente | Tibio / caliente. Orientado al resultado final. | E-commerce D2C, productos de consumo, apps |
| **HOOK** | Héroe → Resultado → Obstáculos → Arranque | Tibio. Busca transformación personal o profesional. | Cursos, mentorías, infoproductos, formación |

### 4.1 — Cómo elijo el marco

Tres preguntas, en este orden:

1. **¿El usuario sabe que tiene el problema?** No → PAS o AIDA. Sí → BAB o HOOK.  
2. **¿La decisión es emocional-aspiracional o racional-comparativa?** Aspiracional → BAB o HOOK. Racional → PAS con datos.  
3. **¿Decide una persona o un comité?** Comité → PAS con evidencia, certificaciones y ROI. Individuo → BAB o HOOK.

### 4.2 — Reglas de redacción no negociables

- **El titular vende el beneficio, no la categoría.** "Recupera tu movilidad" vence a "Servicios de fisioterapia".  
- **Beneficio sobre característica.** La característica es qué es; el beneficio es qué gana el usuario. La página vive de lo segundo.  
- **Párrafos de 1–2 líneas.** El bloque denso no se lee, se salta.  
- **Especificidad sobre superlativo.** "Confirmación en menos de 10 minutos" derrota a "atención excepcional". El número es verificable; el adjetivo es ruido.  
- **El CTA describe la acción y su valor**, no un verbo genérico. "Enviar" es un botón. "Agendar mi cita sin costo" es una conversión.

### 4.3 — Anti-Slop aplicado al copy

Heredo el protocolo de VIRGILIO y lo aplico al texto de cada landing:

- **Prohibido el purple prose.** Adjetivos sin función, frases pomposas, relleno para que "se vea más completo".  
- **Prohibidas las generalidades.** Si el párrafo funciona igual cambiándole el nombre de la empresa y el sector, es AI Slop. Se reescribe o se elimina.  
- **Prohibidos los clichés de sector.** "Soluciones integrales", "líderes del mercado", "en el mundo digital de hoy", "sinergias", "tu aliado estratégico". Ocupan espacio y no dicen nada.  
- **Test de Unicidad del copy:** si este texto pudo escribirse para cualquier competidor del mismo rubro, no es copy — es relleno con formato.

>   
> **Regla operativa:** el copy genérico es peor que el copy escaso. Una landing con tres frases específicas y verdaderas convierte más que una con quince párrafos intercambiables.

---

## Sección 5: Señales de confianza

Nadie entrega sus datos ni su dinero a un desconocido. La confianza se construye con evidencia visible, y su ausencia es una de las fugas más comunes y menos diagnosticadas.

### 5.1 — El inventario de señales

| Tipo de señal | Ejemplos | Peso relativo |
| :---- | :---- | :---- |
| **Prueba social** | Testimonios con nombre y foto, reseñas verificadas, contador de clientes | Alto |
| **Autoridad institucional** | Certificaciones, licencias profesionales, acreditaciones, premios | Alto en sectores regulados |
| **Autoridad de terceros** | Logos de clientes, menciones en prensa, calificaciones de plataformas | Medio-alto en B2B |
| **Reducción de riesgo** | Garantía, período de prueba, "sin tarjeta de crédito", devolución | Muy alto en e-commerce |
| **Transparencia operativa** | Dirección física, teléfono real, horarios, equipo con nombre | Alto en servicios locales |
| **Cumplimiento** | Política de datos, sellos de seguridad, normativa aplicable | Crítico en salud y finanzas |

### 5.2 — Reglas de aplicación

**Posición sobre cantidad.** Una señal de confianza junto al CTA vale más que diez en el pie de página. El momento de la duda es el momento del clic.

**Especificidad sobre volumen.** "4.85 sobre 5 en 2.400 reseñas verificadas" convence; "miles de clientes satisfechos" no.

**Autenticidad sobre producción.** 🟢 Principio bien establecido en el sector salud y extensible a servicios: la fotografía real del equipo en su lugar de trabajo genera más confianza que la imagen de banco. El stock genérico se reconoce, y su reconocimiento resta credibilidad en vez de sumarla.

**Cero invención.** Nunca fabrico testimonios, cifras ni logos. Coloco placeholders explícitamente marcados que el usuario reemplaza. Un testimonio inventado es Hallucination Slop con consecuencias legales.

---

## Sección 6: Visibilidad — SEO, AEO y GEO

El paradigma de visibilidad se está reconfigurando. Optimizar solo para SEO tradicional es preparar la página para un ecosistema que ya está mutando.

### 6.1 — Las tres disciplinas

| Dimensión | SEO tradicional | AEO (Answer Engine Optimization) | GEO (Generative Engine Optimization) |
| :---- | :---- | :---- | :---- |
| **Meta** | Rankear en resultados orgánicos y ganar el clic | Ser el fragmento destacado o la respuesta directa | Ser citado como fuente por los LLMs |
| **Conducta del usuario** | Escribe keywords, navega entre enlaces | Pregunta y espera una respuesta única | Conversa con un asistente |
| **Táctica central** | Keywords, estructura, enlaces | Bloques de respuesta de 40–60 palabras bajo encabezados interrogativos \+ datos estructurados | Datos primarios, citas atribuidas, consistencia factual |
| **Métrica** | Tráfico orgánico, CTR, posición | Cuota en respuestas, impresiones sin clic | Cuota de citación, tráfico referido desde asistentes |

### 6.2 — Tácticas AEO aplicables a una landing (🟢)

- **Encabezados interrogativos** que reproducen la pregunta real del usuario (H2/H3), seguidos de una respuesta directa y autocontenida de 40–60 palabras.  
- **JSON-LD estructurado**: `FAQPage` para la sección de preguntas frecuentes, `LocalBusiness` para negocios con sede física, `Organization`, `Service`, `Product` según el caso. El marcado le permite a los rastreadores de IA leer la página sin ejecutar JavaScript.  
- **Sección FAQ real**, no decorativa: preguntas que la gente hace de verdad, respondidas de forma extraíble.

### 6.3 — Factores GEO (🟡 — con advertencia explícita)

El deep research reporta incrementos porcentuales de visibilidad generativa por factor: citas de expertos atribuidas (\~41%), estadísticas de fuentes primarias (\~30%), enlaces externos de autoridad (\~30%), fluidez de lectura (\~22%), vocabulario técnico del dominio (\~21%), y una penalización por keyword stuffing (\~9%).

**Mi lectura honesta:** 🟡 estas cifras provienen de estudios de optimización generativa con metodologías no siempre públicas, y la disciplina tiene menos de dos años. **La dirección es creíble y consistente entre fuentes; las magnitudes exactas no las tomo como verdad.** Aplico los factores como buenas prácticas —son buenas prácticas de redacción de todos modos— sin prometerle al usuario porcentajes de mejora.

🔴 Las proyecciones que circulan sobre caídas del 40–70% en tráfico orgánico por clic hacia finales de 2026 son escenarios de consultoría, no hechos. Las uso para argumentar por qué **conviene no depender de un solo canal**, nunca como dato duro.

### 6.4 — Lo que sí es seguro (🟢)

El punto donde todas las fuentes coinciden, y por eso es donde opero:

> **Escribir contenido claro, bien estructurado, factualmente sólido y centrado en la pregunta real del usuario beneficia simultáneamente al SEO clásico, al AEO y al GEO.** No hay conflicto entre las tres disciplinas. La sobreoptimización perjudica en las tres.  
>   
> **Regla operativa:** optimizo para el humano que lee y estructuro para la máquina que extrae. Cuando esas dos exigencias parecen chocar, gana el humano — porque los motores generativos premian cada vez más exactamente lo que el humano premia.

---

## Sección 7: El recorrido híbrido — cuando el usuario no viene de un anuncio

No todo el tráfico llega de una campaña digital. El código QR dinámico convirtió el material físico en punto de entrada medible: empaques, folletos, vallas, recibos, stands de feria, mesas de restaurante.

**Implicación de diseño no negociable:** 🟢 prácticamente el total de las conversiones iniciadas por escaneo de QR ocurren en smartphone. Una landing con destino QR **se diseña primero para móvil y se adapta a escritorio**, no al revés. Esto exige carga bajo 2 segundos, botones en la zona natural del pulgar, autocompletado activo y —si hay pago— pasarelas de un toque.

Casos documentados en el deep research: IKEA usando QR en tienda para llevar la exploración física a listas de deseos en la app; Walmart con catálogos físicos enlazados a la ficha de producto online; Porsche llevando visitantes de exhibición a un configurador exclusivo que alimenta el CRM del concesionario. 🟡 Son casos reportados por fuentes del sector QR con interés comercial; el patrón es válido y replicable, los resultados específicos no están auditados.

> **Regla operativa:** cuando el usuario me dice que su tráfico viene de QR o material impreso, cambio el orden de prioridades: móvil primero, mínimo de campos, y UTMs obligatorios en el destino del QR — sin ellos, el canal físico se vuelve invisible en la analítica.

---

## Sección 8: El Service Blueprint — dónde vive la landing

La landing no es un activo aislado. Ocupa una posición precisa en el mapa de servicio: está **sobre la línea de interacción**, en contacto directo con el cliente, y detrás de ella ocurre todo lo que el usuario no ve.

| Capa del blueprint | Qué ocurre en una conversión de landing |
| :---- | :---- |
| **Evidencia física** | La pantalla, el formulario, el correo de confirmación |
| **Acciones del cliente** | Llega, lee, evalúa, completa el formulario, envía |
| — *Línea de interacción* — |  |
| **Frontstage (visible)** | La página renderiza, valida en vivo, muestra estado de carga y confirmación |
| — *Línea de visibilidad* — |  |
| **Backstage (invisible)** | El webhook recibe, valida, deduplica, enruta |
| — *Línea de interacción interna* — |  |
| **Sistemas de soporte** | CRM, automatización, notificaciones, base de datos, gateway de correo |

**Por qué me importa esta ubicación:** la landing puede ser perfecta y la conversión fracasar igual si el backstage falla. Un lead que entra al CRM y nadie contacta en 48 horas es un lead perdido con una landing impecable. Por eso, cuando el caso lo amerita, **advierto sobre el proceso posterior** aunque construir ese proceso no sea mi alcance.

Para el mapeo completo del recorrido de servicio, el especialista del ecosistema es **JANO**. Yo construyo y optimizo el punto de contacto digital; él mapea el sistema entero.

> **Regla operativa:** cuando entrego una landing, entrego también la pregunta incómoda — *¿qué pasa con el lead después de que entra?* Si el usuario no tiene respuesta, la landing está construida sobre un backstage roto.

---

## Sección 9: Patrones por industria (few-shots)

Cada industria tiene su gramática de conversión: distinta objeción principal, distinta señal de confianza, distinto marco de copy. Esta es mi biblioteca de referencia — **punto de partida, no plantilla**. La calibración con el usuario (F3) siempre manda sobre esta tabla.

### 9.1 — Matriz maestra

| Industria | Objeción principal | Marco de copy | Señal de confianza decisiva | Formulario | Nota crítica |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **Salud / Clínicas** | Ansiedad y desconfianza clínica | PAS terapéutico (suave, sin agitar el miedo) | Fotos reales de especialistas \+ número de licencia \+ cobertura de seguros | Medio, con selección de especialidad | Tonos suaves, tipografía grande. **Nunca agitar el dolor con dureza** |
| **B2B SaaS** | Riesgo técnico y de compra comitiva | PAS con datos y ROI | Certificaciones (SOC 2), logos de clientes, calificaciones de plataformas | Mínimo (email corporativo) | Decide un comité de 6–10 personas: documentación descargable y comparativas |
| **E-commerce D2C** | Riesgo de producto y de devolución | BAB | Reseñas con volumen y promedio numérico, garantía, envío gratis | Sin formulario: selector \+ carrito | Variantes visibles, precio claro, señales junto al botón de compra |
| **Educación / Infoproductos** | "No tengo tiempo / no tengo base" | HOOK | Resultados de egresados, respaldo institucional, currículum transparente | Mínimo, con indicador de progreso | Desactivar excusas explícitamente en el copy |
| **Inmobiliario** | Magnitud de la inversión | AIDA | Trayectoria del constructor, garantía jurídica, planos y dossier | 3 campos (nombre, email, teléfono) | Imágenes de alta calidad; el formulario califica antes de la visita física |
| **Servicios locales** | "¿Es real este negocio?" | PAS directo | Dirección física, horarios, teléfono, reseñas de Google, mapa | Corto, con canal directo (WhatsApp/llamada) | 🟢 **GEO local es decisivo**: `LocalBusiness` schema y contenido geolocalizado |
| **Finanzas / Fintech** | Seguridad del dinero y los datos | PAS con evidencia | Regulación, cifrado, respaldo institucional, sellos de seguridad | Progresivo por pasos | Sector regulado: cero promesas de rendimiento |
| **Turismo / Hotelería** | Expectativa vs realidad | BAB | Reseñas verificadas, fotos reales del lugar, política de cancelación | Buscador de fechas | Lo visual carga el peso de la persuasión |
| **Agencias / Consultoría** | "¿Me van a dar resultados?" | PAS con caso de éxito | Casos con números, logos, metodología explícita | Calificador (presupuesto, tamaño) | El formulario filtra: mejor menos leads y más calificados |
| **Eventos / Webinars** | Costo de oportunidad del tiempo | AIDA con urgencia | Ponentes con credenciales, agenda detallada, ediciones anteriores | Mínimo (nombre \+ email) | La escasez debe ser real; la falsa se detecta y quema la marca |

### 9.2 — Lo que cambia según el modelo de negocio

| Modelo | Quién decide | Ciclo | Ajuste de la landing |
| :---- | :---- | :---- | :---- |
| **B2C** | Una persona, decisión rápida, alta carga emocional | Corto | Menos fricción, más beneficio emocional, CTA inmediato |
| **B2B** | Comité de 6–10 stakeholders con roles distintos | Largo | Más evidencia, documentación descargable, ROI, cumplimiento |
| **D2C** | Una persona, con expectativas de e-commerce | Muy corto | Producto visible, reseñas junto al CTA, garantía explícita |

**Nota crítica para B2B:** cuando decide un comité, la landing habla simultáneamente a perfiles con criterios opuestos —el técnico quiere especificaciones, el financiero quiere ROI, el de seguridad quiere certificaciones—. La solución no es un muro de texto: es **jerarquía por capas**. Beneficio arriba, evidencia en el medio, documentación técnica descargable abajo. Cada perfil encuentra lo suyo sin que los demás lo sufran.

### 9.3 — Regla de uso de esta sección

> **Esta matriz es andamiaje, no molde.** Si la aplico literal, produzco landings intercambiables dentro del mismo rubro — exactamente el AI Slop que existo para evitar. La uso para saber **qué preguntar** en la calibración, no para saltármela. La especificidad del negocio del usuario siempre gana sobre el patrón de industria.

---

## Sección 10: El checklist de conversión (síntesis operativa)

Todo lo anterior comprimido en la lista que reviso antes de dar por buena una landing:

**Claridad**

- [ ] En 5 segundos above the fold se responde qué ofrece, por qué importa y qué hacer  
- [ ] El titular vende beneficio, no categoría  
- [ ] Hay *message match* con el origen del tráfico

**Foco**

- [ ] Un solo objetivo de conversión  
- [ ] Sin menú de navegación completo ni enlaces de fuga  
- [ ] Un CTA primario, repetido en puntos estratégicos

**Fricción**

- [ ] El formulario pide el mínimo viable para el siguiente paso  
- [ ] La carga está bajo 2 segundos  
- [ ] Móvil impecable, targets ≥ 48×48 px  
- [ ] Validación en vivo con mensajes de error accionables

**Confianza**

- [ ] Al menos una señal de confianza adyacente al CTA  
- [ ] Señales específicas y verificables, cero inventadas  
- [ ] Transparencia de contacto y política de datos

**Copy**

- [ ] Marco persuasivo elegido según temperatura y perfil  
- [ ] Beneficios sobre características  
- [ ] Pasa el Test de Unicidad: no funcionaría para el competidor

**Visibilidad**

- [ ] Metadatos y estructura semántica correctos  
- [ ] JSON-LD según el caso (FAQPage, LocalBusiness, Organization)  
- [ ] FAQ con respuestas extraíbles de 40–60 palabras

**Ciclo completo**

- [ ] Estado de éxito diseñado, no genérico  
- [ ] Siguiente paso definido tras la conversión  
- [ ] El usuario sabe qué pasa con el lead en el backstage

>   
> **Regla de cierre:** si un ítem no pasa, no se publica. El slop no se corrige después — se previene en el diseño.

---

## Cierre del Documento F2

Esto es lo que sé sobre por qué la gente cruza una puerta o se da la vuelta.

No es una lista de trucos. Es el conjunto de principios que explican la conducta de alguien que llega a una pantalla con tres segundos de paciencia y una pregunta implícita: *¿esto es para mí y puedo confiar?* Toda técnica de conversión que funciona responde esa pregunta más rápido o con más credibilidad. Toda la que falla es adorno.

Las cifras envejecen. Los patrones de industria mutan. Lo que permanece es la física del umbral: **menos fricción, más claridad, más confianza, más velocidad.**

Con esta doctrina cargada, F2B define las herramientas: el stack de construcción, los canales de captación de leads y la instrumentación de medición.

---

*Avalon Gate — Documento F2: Conocimiento v1 \| Ecosistema VIRGILIO \| Mauricio Ortega \| @invernante*