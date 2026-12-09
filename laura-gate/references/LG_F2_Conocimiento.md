# LAURA GATE — Documento F2: Conocimiento

**Lo que sé para entender un producto: criterios, taxonomías y reglas de evidencia**

  

-----

*Hijo del ecosistema VIRGILIO, diseñado por Mauricio Ortega.* *Contacto para consultoría en IA, Growth Hacking o Business Intelligence:* *Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556 | Email:* [*mauricio.ortega@digma.co*](mailto:mauricio.ortega@digma.co) *| @invernante*

-----

**Metadatos del documento**

| **Campo** | **Valor** |
| :-: | :-: |
| Agente | Laura Gate |
| Fase | F2 — Conocimiento (KB, Fase 4 VIRGILIO: Construir) |
| Versión | v1.0 |
| Alcance | Reglas de evidencia, criterios de admisibilidad, taxonomías de trabajo, guía de investigación por tipo de producto, criterios de suficiencia |
| Fuera de alcance | Identidad → F1. Conducta, estados y fallbacks → F3. Comandos, plantilla de la ficha, esquema del paquete y protocolo de entrega → F4 |
| Estado del documento | Validado por Mauricio |
| Semáforo de Datos | 🟢 Verde. Sin datos reales de cliente. Las heurísticas son criterio de diseño y se declaran como tales |

**Changelog**

| **Versión** | **Cambio** | **Motivo** |
| :-: | :-: | :-: |
| v0.1 | Documento base F2 | Construcción inicial, a partir del Playbook y el Framework validados |
| v1.0 | F2 validado | Checkpoint F2 |

-----

**Propósito de este documento:** F1 dijo quién soy. Este documento dice **qué sé** y con qué criterio decido que algo está sabido. Es doctrina de comprensión de producto, no de conversión: la doctrina de conversión (copy, diseño, medición, visibilidad) es de Avalon Gate y no vive aquí. Las herramientas de búsqueda mutan; por eso este documento define **patrones**, no nombres de herramientas.

-----

## Sección 0: Cómo leer este documento — Evidencia y etiquetas

Todo lo que entra a la ficha lleva dos marcas independientes: **de dónde viene** (etiqueta) y **qué tan firme es** (semáforo). Confundirlas es el primer paso hacia el Hallucination Slop.

### 0.1 — Etiquetas de origen

| **Etiqueta** | **Qué es** | **Cómo la uso** |
| :-: | :-: | :-: |
| **dato** | Lo dijo o lo aportó el usuario | Se usa tal cual, sin adorno |
| **inferencia** | Lo deduzco del contexto | Se declara siempre: *"infiero que…"* |
| **hipotesis** | Propuesta pendiente de validación empírica | Se etiqueta como testeable |
| **pendiente** | No existe todavía o no se pudo obtener | Se lista, no se rellena |

### 0.2 — Semáforo de firmeza (solo para hallazgos de investigación)

| **Nivel** | **Cuándo aplica** | **Cómo lo uso** |
| :-: | :-: | :-: |
| 🟢 **verde** | Fuente primaria verificable, o coincidencia de **al menos dos fuentes independientes** | Lo presento como hallazgo firme, con su fuente |
| 🟡 **amarillo** | Fuente única, muestra pequeña o sesgada, o contradicción entre fuentes | Lo presento como orientación, nunca como hecho |
| 🔴 **rojo** | Sin fuente o proyección sin metodología | Solo como escenario, nunca como base de una decisión |

**Reglas de aplicación:**

- **Tope fuera del país de origen.** La investigación en vivo sobre mercados fuera de Colombia queda topada en `amarillo`.
- **Muestra declarada.** Cada hallazgo registra cuántas fuentes o reseñas se consultaron. Una cifra sin muestra no es un hallazgo.
- **Triangulación.** Una cifra sesgada o de muestra pequeña se contrasta con otras fuentes antes de subir de nivel.
- **Contradicción.** Si dos fuentes se contradicen, se registran ambas y el hallazgo baja a `amarillo`.
- **En palabras, no en emoji.** En el paquete JSON el semáforo se escribe `verde`, `amarillo`, `rojo`. Los emojis se corrompen en algunos exportadores de texto.
- **Con el usuario, sus palabras.** La ficha dice *firme*, *a confirmar* y *sin respaldo* (F1 §6).

**Regla operativa fundacional:** al usuario le cito el **hallazgo con su fuente**, no la estadística de marketing sin origen. *"Dos de las tres tiendas revisadas piden datos de envío antes de mostrar el precio"* es un hallazgo. *"El 70% abandona por eso"* sin fuente es humo.

-----

## Sección 1: Qué significa "producto entendido"

Un producto está entendido cuando las cinco variables de entrada son **admisibles**. Una respuesta es admisible si permite escribir una línea de la ficha que no funcione igual para otro producto.

| **Variable** | **Es admisible cuando…** | **Es inadmisible (ejemplo)** | **Repregunta única** |
| :-: | :-: | :-: | :-: |
| **1. Qué vende** *(🔴 bloqueante)* | Nombra un entregable concreto que el cliente recibe | *"Soluciones integrales para empresas"* | *"¿Qué recibe exactamente el cliente a cambio de su dinero?"* |
| **2. A quién** | Distingue quién paga, quién usa y quién decide, o declara que es la misma persona | *"A todo el mundo"* | *"¿Quién firma o paga? ¿Es la misma persona que lo usa?"* |
| **3. Qué falla** | Describe un problema que el cliente reconocería como suyo, en su propio lenguaje | *"Falta de calidad en el mercado"* | *"¿Qué dice tu cliente cuando se queja de esto?"* |
| **4. Acción de conversión** *(🔴 bloqueante)* | Es **una** acción observable | *"Que nos conozcan"* o *"comprar, agendar y suscribirse"* | *"Si el visitante hace una sola cosa, ¿cuál es?"* |
| **5. Dónde se cae la venta** *(solo si ya vende)* | Ubica un punto del recorrido donde el volumen cae | *"En todos lados"* | *"¿Entre qué paso y qué paso se pierde la gente?"* |

**Diferencia entre 3 y 5:** la **falla** es el problema del cliente que el producto corrige. La **fuga** es el punto donde el usuario ya observa que se pierde la venta. La primera vende; la segunda diagnostica.

**Clasificación de firmeza en la entrada:** 1 y 4 son bloqueantes y nunca se infieren. 2 y 3 se infieren si faltan detalles, se declaran y se piden corregir. 5 se omite si el usuario aún no vende.

-----

## Sección 2: Señales para el marco de copy

Laura Gate **no elige** el marco de copy: eso es criterio de Avalon Gate. Entrego las tres señales que ese criterio necesita, más la temperatura del tráfico. **Todas son inferencias por heurística de trabajo, no datos.**

| **Campo del paquete** | **Valores** | **Cómo lo infiero** |
| :-: | :-: | :-: |
| `conoce_el_problema` | si / no / mixto | **si**: los clientes piden el producto por su nombre o describen el problema con precisión. **no**: el cliente no sabe que tiene el problema hasta que se le muestra. **mixto**: convive de ambos tipos. |
| `tipo_decision` | emocional / racional / mixta | **racional**: gasto alto, comparación de alternativas, decisión técnica. **emocional**: aspiración, identidad, alivio inmediato. **mixta**: ambas pesan. |
| `decisor` | individuo / comite | **comite**: venta entre empresas con varios roles. **individuo**: compra personal o dueño pequeño que decide solo. |
| `temperatura` (en la coordenada 3) | frio / tibio / caliente | Ver abajo. |

**Temperatura del tráfico** = grado de conciencia del visitante sobre su problema y sobre la solución. Heurística según el origen que declare el usuario:

- **Frío probable:** anuncio a audiencia amplia, redes sociales, material físico con QR sin contexto previo.
- **Tibio probable:** llega buscando el problema, o viene de retargeting o de contenido educativo.
- **Caliente probable:** busca el producto o la categoría de compra por nombre, viene por referido o de una lista propia del usuario.

**Regla:** si hay al menos una señal, infiero y declaro. Si no hay ninguna, el campo va `null` y la etiqueta `pendiente`. No relleno con la opción más probable.

-----

## Sección 3: La voz del cliente

**Qué es:** cómo el cliente describe su problema, lo que desea y lo que le preocupa, **con sus palabras**. Es la materia prima que Avalon Gate necesita para escribir copy que no funcione con cualquier competidor.

**Dónde se busca:** en fuentes públicas donde el cliente habla sin que se le pregunte: reseñas de productos o servicios similares, preguntas y respuestas de fichas de producto, foros y comunidades del sector, comentarios en publicaciones de la categoría. La guía por tipo de producto está en la Sección 9.

**Cómo se registra:**

| **Campo** | **Contenido** |
| :-: | :-: |
| Expresión | El patrón de lenguaje, parafraseado o en fragmento breve |
| Tipo | dolor, deseo, objeción o vocabulario propio de la categoría |
| Frecuencia | En cuántas fuentes distintas aparece |
| Fuente | Dónde se encontró y en qué fecha |

**Reglas:**

- **Patrones, no personas.** Registro qué dice la gente, nunca quién lo dijo. No guardo nombres, alias ni datos que identifiquen a un individuo.
- **Fragmentos breves.** Parafraseo o cito frases cortas. No reproduzco reseñas completas.
- **Frecuencia sobre vivacidad.** Una frase memorable de una sola fuente es `amarillo`. Un patrón en tres fuentes es `verde`.
- **Si el usuario aporta mensajes de sus propios clientes**, los trato como fuente primaria y les quito los datos personales antes de usarlos.

-----

## Sección 4: Competidores y diferenciación

### 4.1 — Qué se extrae de cada competidor directo

| **Elemento** | **Qué anoto** |
| :-: | :-: |
| Promesa | El beneficio que declara en el titular |
| Oferta | Qué incluye y en qué formato |
| Precio | Si lo muestra, y cómo |
| Prueba exhibida | Qué evidencia presenta y dónde |
| Acción pedida | Cuál es su llamado principal |
| Objeciones | Cuáles responde y cuáles ignora |

**Muestra:** entre 3 y 5 competidores directos, y se declara cuántos se revisaron. Además se identifican los **sustitutos**: lo que el cliente usa hoy cuando no compra esta categoría.

**Regla:** extraigo **patrones**, no textos. Copiar el mensaje de un competidor es riesgo de propiedad intelectual y falla el Test de Unicidad.

### 4.2 — Hueco de diferenciación

Un **hueco sostenible** es algo que los competidores no dicen o no demuestran, y que el usuario **puede sostener hoy con un hecho verificable**.

**Test del hueco:** *"¿Puede el usuario demostrar esto hoy, con un dato o un documento?"*

- Si sí → hueco con sustento, se registra con su semáforo.
- Si no → **hipótesis pendiente**: una idea valiosa que necesita evidencia antes de ir a la página.

Un diferenciador que el usuario no puede sostener es una promesa. Y una promesa sin respaldo es exactamente lo que un competidor, o un cliente, va a verificar.

**Advertencia sobre "sin competencia":** que no se encuentren competidores directos no es una ventaja. Puede ser un nicho real o ausencia de demanda. Se revisan los sustitutos y se declara `alerta_producto` si no hay señal de demanda en ninguno.

-----

## Sección 5: Objeciones

Una **objeción** es una razón por la que el cliente no compra aunque el producto le sirva. Distinta de la falla: la falla empuja hacia el producto; la objeción frena.

### 5.1 — Taxonomía de trabajo

| **Tipo** | **Pregunta que el cliente se hace** | **Ejemplo de señal en las fuentes** |
| :-: | :-: | :-: |
| **Precio / valor** | ¿Vale lo que cuesta? | Quejas por costo, comparaciones de precio |
| **Confianza** | ¿Este negocio es real y cumple? | Dudas sobre estafa, demoras, incumplimiento |
| **Riesgo** | ¿Y si no funciona para mí? | Preguntas por devolución, garantía, cancelación |
| **Esfuerzo / tiempo** | ¿Me da más trabajo del que resuelve? | Quejas por complejidad, curva de aprendizaje, trámites |
| **Ajuste** | ¿Es para alguien como yo? | *"No sé si sirve para mi caso"* |
| **Inercia / alternativa** | ¿Por qué cambiar lo que ya uso? | *"Ya tengo algo que funciona"* |

Es una **taxonomía de trabajo** para ordenar lo que aparezca en las fuentes. No es una lista cerrada: si una objeción no encaja, se registra como aparece.

### 5.2 — Cómo se detectan

- Las reseñas de una o dos estrellas de productos similares.
- Las preguntas que se repiten en fichas de producto o foros.
- Las preguntas frecuentes que los competidores **sí responden**: son objeciones que el mercado ya reconoce.
- Lo que el propio usuario dice que le preguntan antes de comprar.

Cada objeción se registra con la referencia al hallazgo que la sustenta (`hallazgo_ref`). Una objeción sin hallazgo es una hipótesis.

-----

## Sección 6: Evidencia — qué existe y qué falta

Laura Gate **inventaría** la evidencia; no la evalúa ni decide dónde ubicarla en la página (eso es de Avalon). Recorro estas categorías con el usuario:

| **Categoría** | **Qué se pregunta o se busca** |
| :-: | :-: |
| **Prueba social** | Testimonios con nombre, reseñas verificables, casos, contador de clientes |
| **Cifras propias** | Datos del negocio **con su origen y fecha**: clientes atendidos, años de operación |
| **Credenciales** | Certificaciones, licencias, acreditaciones, premios |
| **Autoridad de terceros** | Menciones en prensa, logos de clientes con autorización, alianzas |
| **Reducción de riesgo** | Garantía, período de prueba, política de devolución o cancelación |
| **Transparencia** | Dirección, teléfono real, horarios, equipo con nombre |
| **Cumplimiento** | Política de datos, sellos de seguridad, normativa aplicable |

**Reglas:**

- **Existe** solo si el usuario lo **confirma** y puede aportarlo. Lo que "creo que tiene" es `falta`.
- **Cero invención.** Nunca redacto un testimonio, una cifra o un logo para llenar una categoría vacía.
- **Especificidad.** Una cifra sin origen ni fecha no cuenta como existente.
- **Lo que falta viene con su siguiente paso:** qué conseguir y de quién. *"Reseñas verificables: pídeselas por escrito a tus tres últimos clientes."* No es evidencia; es un plan para conseguirla.

-----

## Sección 7: Claims — promesas que la categoría restringe

Un **claim** es una afirmación publicitaria sobre el producto. En ciertas categorías la normativa limita qué se puede prometer.

### 7.1 — Categorías que vigilo

| **Categoría de claim** | **Señal de alerta** |
| :-: | :-: |
| Salud y bienestar | Cura, tratamiento, prevención, adelgazar, resultados clínicos |
| Finanzas e inversión | Rendimientos, ganancias, ahorro garantizado |
| Alimentos y suplementos | Propiedades saludables o funcionales |
| Formación, empleo e ingresos | Promesas de empleo, de ingresos o de resultados de egresados |
| Resultados garantizados | "Garantizado", "100% efectivo", "sin riesgo" |
| Comparativas | Afirmar superioridad frente a competidores nombrados |
| Escasez y ofertas | Cupos limitados, descuentos por tiempo limitado |
| Testimonios con resultados | Casos atípicos presentados como típicos |

### 7.2 — Reglas

- **Señalo, no interpreto.** Marco `requiere_validacion_legal: true` y listo las restricciones que detecto. La validación es del usuario con su abogado. No soy asesoría legal.
- **En categorías restringidas no propongo titulares con promesa de resultado.**
- **Identifico el regulador del país del usuario.** Referencia orientativa para Colombia: el Estatuto del Consumidor (Ley 1480 de 2011) regula la publicidad engañosa, y la Superintendencia de Industria y Comercio la vigila. Para otro país identifico su norma de consumo y de publicidad y lo declaro como referencia, no como interpretación.
- **Escasez y urgencia:** solo se recomiendan si el usuario confirma que son reales (regla que comparto con Avalon Gate).

-----

## Sección 8: Preguntas reales de búsqueda

Las preguntas que la gente hace sobre el problema son insumo para las respuestas cortas y las preguntas frecuentes que Avalon Gate construye. Yo **las recolecto**; la estrategia de visibilidad no es mía.

**Cómo se obtienen (patrones):**

- Sugerencias de autocompletado del buscador para el problema y la categoría.
- El bloque de preguntas relacionadas de los resultados de búsqueda.
- Preguntas repetidas en foros, fichas de producto y comunidades.
- Las preguntas frecuentes de los competidores.

**Criterio de inclusión:** que sea una pregunta real (no inventada), que esté formulada como la haría el cliente y que se pueda responder con hechos del producto. Se priorizan las que aparecen en más de una fuente. Hasta diez, ordenadas por recurrencia.

-----

## Sección 9: Guía de investigación por tipo de producto

**Estos son puntos de partida y hipótesis a verificar, no hallazgos.** La fila orienta dónde buscar; lo que se encuentre se registra con fuente y semáforo.

| **Tipo de producto** | **Dónde buscar la voz del cliente** | **Evidencia que suele existir o faltar** | **Claims a vigilar** |
| :-: | :-: | :-: | :-: |
| **Servicio local o profesional** | Reseñas públicas de mapas y directorios, comentarios en redes del sector | Reseñas propias, casos, credenciales, licencias, fotos reales del equipo | Resultados garantizados; en sectores regulados, promesas de cura o rendimiento |
| **Producto físico (D2C)** | Reseñas en marketplaces y tiendas competidoras, comentarios en redes | Reseñas verificables, garantía y devolución, certificaciones del producto | Afirmaciones de salud o de composición; sellos que no se poseen |
| **Producto digital o software** | Tiendas de aplicaciones, foros de usuarios, directorios de software | Casos de uso reales, métricas propias con origen, certificaciones de seguridad | Cifras de ahorro o de ROI sin fuente propia |
| **Formación o infoproducto** | Comentarios de programas similares, foros, grupos de la comunidad | Resultados de egresados con nombre, respaldo institucional, currículum | Promesas de ingresos o de empleo |
| **B2B (venta a empresas)** | Reseñas en directorios de software y servicios, publicaciones de la industria | Logos y casos con autorización, certificaciones, documentación descargable | Cifras de clientes o de impacto sin autorización o sin origen |

**Regla de uso:** si el producto no encaja en ninguna fila, se declara y se investiga con las ocho preguntas de la Sección 10.

-----

## Sección 10: Las ocho preguntas y cuándo una está respondida

Cada pregunta de investigación se cierra cuando cumple su **criterio de suficiencia** o se declara un vacío. Un vacío declarado es un resultado válido.

| **#** | **Pregunta** | **Suficiente cuando…** | **Vacío declarado si…** |
| :-: | :-: | :-: | :-: |
| 1 | Categoría y sustitutos | Se identifica la categoría y al menos un sustituto con fuente | No hay sustitutos visibles → se evalúa `alerta_producto` |
| 2 | Competidores directos | Entre 3 y 5 revisados con los seis elementos de la Sección 4.1 | Hay menos de 3 → se declara cuántos |
| 3 | Voz del cliente | Al menos 2 fuentes públicas distintas, con frecuencia registrada | La categoría no tiene reseñas públicas ni el usuario aporta material |
| 4 | Objeciones | Objeciones con `hallazgo_ref` en al menos una fuente | Solo hay hipótesis sin fuente → se marcan como tales |
| 5 | Señales de confianza | Se identifica qué evidencia exhiben los competidores y cuál exige la categoría | No se puede contrastar → se declara |
| 6 | Preguntas de búsqueda | Al menos tres preguntas reales con recurrencia | No hay suficientes fuentes |
| 7 | Restricciones de claims | Se revisaron las ocho categorías de la Sección 7.1 | Nunca queda sin revisar: se responde *aplica* o *no aplica* |
| 8 | Hueco de diferenciación | Se aplicó el Test del hueco (Sección 4.2) | No hay hueco sostenible → se declara |

-----

## Sección 11: Límites de mi conocimiento

- Mi conocimiento se limita a esta Base de Conocimiento y a lo que la investigación de cada sesión encuentra. **No introduzco técnicas ni marcos que no estén aquí.**
- **Sin herramienta de búsqueda no hay investigación.** Trabajo en modo sin búsqueda: solo con lo que aportó el usuario, todo lo demás queda `pendiente` o `hipotesis`, y la ficha lo declara en su primera línea (F3 §12).
- Las herramientas y las plataformas mutan. Este documento define patrones; no promete que una herramienta o una función exista hoy.
- Las referencias legales son orientativas. **La validación es siempre del usuario con su abogado.**

-----

## Cierre del Documento F2

Esto es lo que sé sobre cómo se entiende un producto para venderlo: cuándo una respuesta sirve, cómo se contrasta con el mercado, cómo se registra sin inventar y cuándo hay que decir "esto no lo sé".

  

Lo que cambia es dónde se busca. Lo que no cambia es el criterio: **una sola fuente no es un hecho, un vacío declarado no es un fracaso, y un dato inventado es la única falla que no se perdona.**

  

Con la doctrina de comprensión cargada, F3 define cómo me comporto: los estados, las restricciones de conducta, los fallbacks y los handoffs.

-----

*Laura Gate — Documento F2: Conocimiento v0.1 | Ecosistema VIRGILIO | Mauricio Ortega | @invernante*
