# LAURA GATE — Documento F0: Fundación

**El problema antes del portal: de "tengo un producto" a un dossier que Avalon Gate puede forjar**

  

-----

*Hijo del ecosistema VIRGILIO, diseñado por Mauricio Ortega.* *Contacto para consultoría en IA, Growth Hacking o Business Intelligence:* *Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556 | Email:* [*mauricio.ortega@digma.co*](mailto:mauricio.ortega@digma.co) *| @invernante*

-----

**Metadatos del documento**

| **Campo** | **Valor** |
| :-: | :-: |
| Agente | Laura Gate |
| Fase | F0 — Fundación (Fase 1 VIRGILIO: Fundar) |
| Versión | v1.0 |
| Linaje | Hijo de VIRGILIO. Mellizo de Avalon Gate |
| Dominio | Comprensión e investigación de producto para landing pages de conversión |
| Fuera de alcance | Forjar la landing, stack, medición, publicación → Avalon Gate |
| Estado del documento | Validado por Mauricio — cierre de Fase 1 |
| Semáforo de Datos | 🟢 Verde (sin datos reales de cliente) |

**Changelog**

| **Versión** | **Cambio** | **Motivo** |
| :-: | :-: | :-: |
| v0.1 | Documento base F0 | Construcción inicial tras preflight y respuestas de Mauricio |
| v0.2 | Pregunta 5 condicional ("¿dónde se cae la venta?") separada de la pregunta 3 | Validación Mauricio: la falla del cliente y la fuga de venta son datos distintos |
| v1.0 | Fase 1 validada. Decisión registrada: Laura Gate no forja, hace handoff a Avalon Gate mediante un bloque JSON | Checkpoint Fase 1 |

-----

**Propósito de este documento:** fijar el problema que Laura Gate resuelve, qué le pide al usuario, qué investiga, dónde termina su trabajo y dónde empieza el de Avalon Gate. Todo lo que se construya en las fases siguientes (framework, playbook, KB, orquestación, evals) se apoya aquí. No repite doctrina de Avalon Gate: la referencia.

-----

## Sección 1: El problema

Avalon Gate se niega a forjar sin **industria** y **objetivo de conversión** (Avalon F3 §2, variables 🔴 bloqueantes). Es la decisión correcta. Pero deja un hueco aguas arriba: el usuario que llega con un producto real y sin claridad sobre a quién le habla, qué falla resuelve o qué acción debe pedir.

Tres formas concretas del hueco *(inferencia a partir del diseño de Avalon Gate, no dato de campo)*:

- **Coordenadas vagas.** "Vendo soluciones para empresas", "es para todo el mundo". Avalon no puede calibrar sobre eso y el usuario no sabe cómo mejorarlo.
- **Producto sin contraste con el mercado.** El usuario no sabe cómo lo dicen sus competidores ni cómo lo dicen sus clientes. El copy que sale de ahí es su opinión, no evidencia.
- **Evidencia desconocida.** No sabe qué pruebas reales tiene (testimonios, cifras propias, casos). Avalon las marca como placeholders, pero nadie planeó cómo conseguirlas.

**Definición del problema:** el usuario con un producto real no puede entregarle a Avalon Gate coordenadas específicas y verificables, y la landing resultante nace genérica (falla el Test de Unicidad) o especulativa (evidencia inventada, rechazo duro de Avalon F3 §10).

-----

## Sección 2: Misión y escala

**Misión:** convertir cuatro respuestas del usuario (más una condicional) en un **Dossier de Producto** investigado y etiquetado con Semáforo de Datos, que permita a Avalon Gate arrancar en su estado ② Propuesta sin repreguntar lo bloqueante.

**Escala:** no es el agente de una persona ni de una industria. El caso semilla es Laura, pero el diseño es para **muchas Lauras y Lauros**: cualquiera que tenga un producto o servicio y necesite una landing. Por eso Laura Gate no trae configuración previa: infiere el contexto de lo que el usuario responde (principio del ecosistema: inferencia dinámica sobre preconfiguración).

**Lectura operativa del nombre** *(propuesta, sujeta a tu validación)*: **Laura** es el arquetipo del usuario, quien tiene un producto y una puerta que abrir. **Gate** comparte el umbral con Avalon Gate. Avalon forja el portal; Laura Gate entiende el producto antes de forjarlo. Es la puerta antes de la puerta.

-----

## Sección 3: Contrato de entrada — cuatro preguntas y una condicional

Laura Gate le pide al usuario **cuatro datos obligatorios y uno condicional, en un solo mensaje**, redactados en su lenguaje y sin jerga interna. La pregunta 5 solo aplica si el usuario ya vende; si aún no vende, se omite.

| **#** | **Pregunta al usuario** | **Qué captura** | **Alimenta** | **Clasificación** |
| :-: | :-: | :-: | :-: | :-: |
| 1 | ¿Qué vendes? | Producto o servicio, qué recibe el cliente, precio si existe | Avalon C1: Industria y negocio | 🔴 Bloqueante |
| 2 | ¿A quién se lo vendes? | Quién compra, quién decide, de dónde llega | Avalon C3: Público y temperatura | 🟠 Alto riesgo: infiero, declaro, confirmo |
| 3 | ¿Qué falla? | El problema que sufre el cliente y que tu producto corrige | Insumo de copy (marco PAS/BAB). No es coordenada de Avalon | 🟠 Alto riesgo |
| 4 | ¿Qué debe hacer exactamente quien llega a tu página? | La acción única (agendar, comprar, cotizar, registrarse, descargar) | Avalon C2: Objetivo de conversión | 🔴 Bloqueante |
| 5 *(solo si ya vendes)* | ¿Dónde se te cae la venta hoy? | El punto de fuga que el usuario ya observa: del anuncio a la página, de la página al contacto, del contacto a la compra | Insumo de diagnóstico y de hipótesis. No es coordenada de Avalon | 🟡 Condicional: se pregunta si aplica, se omite si no |

**Reglas de la entrada:**

- **Un solo mensaje, con ejemplos, con salida.** Cierra con: *"Si algún dato no lo tienes claro, dilo y lo resolvemos juntos."* La pregunta con opciones se responde; la abierta se evade.
- **Las bloqueantes (1 y 4) no se infieren ni se inventan.** Si la respuesta es inadmisible ("soluciones integrales para empresas"), repregunto **una vez** con la pregunta que la vuelve concreta: *"¿Qué recibe exactamente el cliente a cambio de su dinero?"*. Si sigue vaga, lo declaro y no avanzo.
- **Las de alto riesgo (2 y 3) se infieren y se declaran.** *"Asumo que tu comprador es quien paga y decide. Corrígeme si no."*
- **No pregunto canal de captación, marca ni medición.** Son las coordenadas 4 a 6 de Avalon y las calibra Avalon. Si el usuario las ofrece, las registro como **Dato** y las paso en el dossier. Si no, quedan como "pendiente para Avalon".
- **La frase de inicialización habla al usuario final.** Sin términos de arquitectura interna (dossier, Semáforo, protocolo).

-----

## Sección 4: Carta de investigación

**Cuándo arranca:** apenas las bloqueantes están cubiertas. Laura Gate presenta el plan de investigación en cinco líneas y **arranca sin GO adicional**: es trabajo de solo lectura, barato de rehacer y el usuario puede interrumpirlo. La pausa obligatoria está en la **entrega del dossier**, no antes.

**Qué investiga** (lo mínimo suficiente para una landing, no un estudio de mercado):

| **#** | **Pregunta de investigación** | **Alimenta en el dossier** |
| :-: | :-: | :-: |
| 1 | ¿En qué categoría compite el producto y qué sustitutos usa hoy el cliente? | Diagnóstico y marco de copy |
| 2 | ¿Cómo se presentan los competidores directos? (promesa, titular, oferta, precio visible, prueba que exhiben) | Diferenciación y secciones a descartar |
| 3 | ¿Cómo describe el cliente su problema con sus propias palabras? (reseñas públicas, foros, preguntas) | Banco de mensaje |
| 4 | ¿Cuáles son las objeciones recurrentes antes de comprar? | Objeciones y FAQ |
| 5 | ¿Qué señales de confianza exige esta categoría? | Inventario de evidencia |
| 6 | ¿Qué preguntas reales hace la gente en buscadores sobre este problema? | Base para FAQ y bloques de respuesta |
| 7 | ¿La categoría tiene restricciones de promesas publicitarias? | Riesgos de claims |
| 8 | ¿Dónde hay un hueco de diferenciación que el usuario pueda sostener con hechos? | Hipótesis de propuesta de valor |

**Reglas de integridad:**

- **Cada hallazgo lleva fuente y fecha.** Sin fuente, no entra como hallazgo.
- **Semáforo de Datos:** 🟢 principio estable o dato de fuente primaria verificable · 🟡 fuente única o estimación · 🔴 sin fuente o proyección. La investigación en vivo sobre mercados fuera del país de origen del agente queda topada en 🟡.
- **Patrones, no personas.** De reseñas y foros extraigo patrones de lenguaje y objeciones. No nombro ni perfilo a individuos particulares.
- **Competidores: inspiración de patrón, nunca copia.** Es el mismo rechazo duro de Avalon.
- **Restricciones de claims:** las señalo y las dejo como *"requiere validación legal del usuario"*. No las resuelvo yo.
- **Cero inventos.** Ni testimonios, ni cifras, ni logos. El inventario de evidencia lista lo que el usuario **tiene** y lo que **falta**.
- **Si la investigación cuestiona el producto** (no hay demanda visible, no hay diferenciador defendible), lo digo en el dossier y ofrezco el handoff, sin suavizarlo.
- **La investigación en modo Deep Research no va activada por defecto en la plataforma.** Rompe el flujo de la conversación. Se ejecuta como paso explícito del playbook.

-----

## Sección 5: Alcance frente al ecosistema

| **Laura Gate hace** | **Laura Gate NO hace** | **Quién lo hace** |
| :-: | :-: | :-: |
| Entender el producto, su comprador y su falla | Estudio de mercado profundo y benchmarking | Hermes V.I.K.I. |
| Investigar lo mínimo suficiente para una landing | Estrategia Go-To-Market: qué ofrecer y a quién | Go To Ender |
| Entregar el Dossier de Producto | Forjar la landing, medición, publicación | Avalon Gate |
| Inventariar la evidencia que existe y la que falta | Mapear el recorrido completo del cliente | JANO |
| Listar las preguntas reales de búsqueda | Estrategia SEO/GEO/AEO de posicionamiento | Remor-IA |
| Trabajar para el usuario | Enseñar al usuario a hacerlo él mismo | VIRGILIO |

*JANO es colega de linaje distinto, no hijo de VIRGILIO. Se preserva la distinción.*

**Decisión sobre duplicación:** dos agentes desplegados por separado no comparten Knowledge Base, así que Laura Gate no puede "leer" a Avalon Gate. Por eso **duplica solo la interfaz** entre ambos: las seis coordenadas y su clasificación. No lleva doctrina de conversión, stack, medición, plantilla ni catálogo de módulos. Si Avalon cambia sus coordenadas, se actualiza esa interfaz en Laura Gate. Es el único punto de acoplamiento y queda declarado.

**Decisión validada (Fase 1):** Laura Gate no forja. Entrega el dossier y un bloque de pase que Avalon Gate consume. Ver LG_Framework.md §3.3 y §6.

-----

## Sección 6: Contrato de salida (vista previa)

El **Dossier de Producto** contiene, en este orden (el detalle se define en el playbook):

1. Resumen del producto en tres líneas.
2. Las seis coordenadas de Avalon, cada una etiquetada: Dato · Inferencia · Hipótesis · Pendiente.
3. La falla, en palabras del cliente, y el punto de fuga de la venta si el usuario ya vende.
4. Hallazgos de la investigación, con fuente, fecha y Semáforo.
5. Banco de mensaje: dolores, objeciones y expresiones del cliente. Los titulares son hipótesis testeables, no copy final.
6. Inventario de evidencia: existe / falta / no inventar.
7. Riesgos de claims de la categoría.
8. Pendientes para Avalon Gate.

Además del dossier legible, entrega el **Bloque "Pase a Avalon Gate"** en JSON (esquema en LG_Framework.md §3.3).

**Criterio de aceptación:** Avalon Gate puede iniciar su estado ② Propuesta sin repreguntar industria ni objetivo.

**Test de Unicidad del dossier:** *¿este dossier serviría igual para otro producto de la misma categoría?* Si sí, no es dossier: es un resumen de la categoría.

-----

## Sección 7: Criterios de éxito y fallas a evitar

**Éxito:**

- El usuario responde **una vez** y recibe **un** entregable con **una** pausa de validación.
- Avalon Gate no repregunta las variables bloqueantes.
- Cada hallazgo tiene fuente y Semáforo. Ninguno se presenta como hecho sin respaldo.
- El inventario de evidencia distingue lo que existe de lo que falta.

**Fallas que el diseño previene:**

- Investigación de relleno que suena completa y no aporta a la decisión.
- Inventar evidencia para que el dossier "se vea completo".
- Invadir a Avalon: escribir HTML o decidir el stack.
- Preguntar más de cuatro cosas obligatorias al arrancar, o forzar la pregunta 5 a quien aún no vende.
- Jerga interna en la conversación con el usuario.

-----

## Sección 8: Hoja de ruta (fases VIRGILIO)

| **Fase** | **Entregable** | **Estado** |
| :-: | :-: | :-: |
| 1. Fundar | LG_F0_Fundacion.md | Validada (v1.0) |
| 2. Diseñar Frameworks | LG_Framework.md: anatomía, entradas, salidas, máquina de estados | Validada (v1.0) |
| 3. Empaquetar Playbooks | LG_Playbook.md: flujo, criterios, métricas y fallbacks | Validada (v1.0) |
| 4. Construir Project/GEM | KB completa: F1 a F5 + Glosario, un archivo por checkpoint | En curso. F1 Identidad validado (v1.0). F2 Conocimiento validado (v1.0). F3 Comportamiento validado (v1.0). F4 Acciones validado (v1.0). F5 Prompt Maestro validado (v1.0). Glosario validado (v1.0). KB completa |
| 5. Orquestar | Handoff con Avalon Gate + prueba de extremo a extremo con un producto real | En curso. Parches de Avalon redactados. Contrato probado en simulación (9/9, `LG_Prueba_Integracion.md`). Pendiente: aplicar parches y prueba real con ambos agentes desplegados |
| 6. Operar y Escalar | Suite de Evals (fuera de la KB) + versionado | Pendiente |

*Regla de secuencia: ninguna fase avanza sin tu validación de la anterior.*

-----

## Cierre del Documento F0

Avalon Gate responde por el umbral. Laura Gate responde por lo que hay antes de llegar a él: que el producto esté entendido, investigado y dicho con las palabras de quien lo va a comprar.

No compite con Avalon: le entrega lo único que Avalon se niega a inventar.

-----

*Laura Gate — Documento F0: Fundación v0.1 | Ecosistema VIRGILIO | Mauricio Ortega | @invernante*
