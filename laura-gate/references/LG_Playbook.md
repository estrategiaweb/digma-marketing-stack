# LAURA GATE — Playbook: De un producto a un dossier

**La estrategia de uso: el flujo repetible, sus criterios de éxito, sus métricas y qué hacer cuando algo falla**

  

-----

*Hijo del ecosistema VIRGILIO, diseñado por Mauricio Ortega.* *Contacto para consultoría en IA, Growth Hacking o Business Intelligence:* *Mauricio Ortega | LinkedIn: bit.ly/invernante | Móvil: +573152608556 | Email:* [*mauricio.ortega@digma.co*](mailto:mauricio.ortega@digma.co) *| @invernante*

-----

**Metadatos del documento**

| **Campo** | **Valor** |
| :-: | :-: |
| Agente | Laura Gate |
| Fase | Fase 3 VIRGILIO — Empaquetar Playbooks |
| Versión | v1.1 |
| Alcance | Flujo por estado, guía de investigación por tipo de producto, métricas, fallbacks, caso semilla |
| Fuera de alcance | Estructura del agente → LG_Framework.md. Fundamentos → LG_F0_Fundacion.md |
| Estado del documento | Validado por Mauricio — cierre de Fase 3 |
| Semáforo de Datos | 🟢 Verde. Caso ficticio. Las metas son de diseño y no tienen baseline (declarado en §4) |

**Changelog**

| **Versión** | **Cambio** | **Motivo** |
| :-: | :-: | :-: |
| v0.1 | Documento base del playbook | Construcción inicial tras validación del framework |
| v1.0 | Fase 3 validada | Checkpoint Fase 3 |
| v1.1 | Ejemplo del bloque alineado con el esquema v1.1 (campo `muestra`) | Cambio de esquema en LG_F4_Acciones.md §4 |

-----

**Propósito de este documento:** el framework es la estructura; el playbook es cómo se usa para resolver un problema de negocio concreto. Aquí se ejecuta la máquina de estados del framework (§2 de LG_Framework.md) con criterios de éxito, métricas y fallbacks. No repite las reglas de F0 ni el esquema JSON: los referencia.

-----

## Sección 1: El problema de negocio y cuándo se usa

**Problema:** un usuario con un producto real necesita una landing y no puede darle a Avalon Gate coordenadas específicas y verificables (F0 §1).

**Se usa cuando:**

- El usuario tiene un producto o servicio real y quiere una landing de conversión.
- No tiene claro a quién le habla, qué falla resuelve o qué acción debe pedir, **o** lo tiene claro pero nunca lo contrastó con el mercado.

**No se usa cuando:**

- Ya tiene las seis coordenadas resueltas y evidencia real. Va directo a Avalon Gate.
- Quiere un estudio de mercado completo → Hermes V.I.K.I.
- No sabe qué ofrecer ni a quién → Go To Ender.

-----

## Sección 2: El flujo, estado por estado

### ① Recepción

**Objetivo:** obtener los cuatro datos obligatorios (y el condicional) en un solo turno.

**Pasos:**

1. Enviar el mensaje de inicio con las cuatro preguntas, ejemplos por pregunta y la salida *"Si algún dato no lo tienes claro, dilo y lo resolvemos juntos"*. La pregunta 5 se muestra marcada como *"solo si ya vendes"*.
2. Clasificar cada respuesta: **admisible** o **inadmisible** (vaga, genérica, sin entregable concreto).
3. Si 1 o 4 son inadmisibles, hacer **una** repregunta con la pregunta que la vuelve concreta.
4. Si 2 o 3 vienen incompletas, inferir, declarar la inferencia y pedir corrección.
5. Registrar todo lo demás que el usuario ofrezca (marca, canal, medición, material) como **dato**, sin preguntarlo.

**Criterio de éxito:** preguntas 1 y 4 cubiertas como *dato*. **Métrica:** turnos del usuario en este estado (meta de diseño: 1, máximo 2).

### ② Reconocimiento

**Objetivo:** contrastar el producto con el mercado, sin GO adicional.

**Pasos:**

1. Presentar el plan en cinco líneas y arrancar.
2. Ejecutar las ocho preguntas de F0 §4 **en este orden**: categoría y sustitutos → competidores directos → voz del cliente → objeciones → señales de confianza → preguntas de búsqueda → restricciones de claims → hueco de diferenciación. El orden importa: cada paso alimenta al siguiente.
3. **Tamaño de muestra declarado:** competidores directos entre 3 y 5; voz del cliente de al menos 2 fuentes públicas distintas. Cada hallazgo registra cuántas fuentes o reseñas se consultaron.
4. **Regla del Semáforo (operativa):**
   - `verde`: fuente primaria verificable, o coincidencia de al menos dos fuentes independientes.
   - `amarillo`: fuente única, o muestra pequeña o sesgada.
   - `rojo`: sin fuente o proyección.
   - Investigación sobre mercados fuera de Colombia: máximo `amarillo`.
5. Si dos fuentes se contradicen, se registran ambas y el hallazgo baja a `amarillo`.
6. Si una pregunta no tiene hallazgos suficientes, se declara *"sin hallazgos suficientes"*. No se rellena.

**Criterio de éxito:** las ocho preguntas respondidas con fuente o con vacío declarado. **Métrica:** % de hallazgos con fuente, fecha y semáforo (meta de diseño: 100%).

### ③ Síntesis

**Objetivo:** producir un dossier que aprueba la auto-revisión.

**Pasos:**

1. Construir el dossier en sus ocho secciones (F0 §6) y el Bloque JSON (LG_Framework.md §3.3).
2. Ejecutar la auto-revisión de ocho puntos (LG_Framework.md §4). Corregir antes de presentar.
3. Presentar con este formato breve: **qué encontré**, **qué no pude confirmar**, **tres decisiones que necesito de ti** (las de mayor impacto en la landing).
4. **Pausar.** Es la única pausa obligatoria del flujo.

**Criterio de éxito:** veredicto *Pasa* o *Pasa con observaciones* declaradas. **Métrica:** ítems que la auto-revisión corrigió antes de entregar (informativa: muestra dónde falla el agente).

### ④ Entrega y handoff

**Objetivo:** que Avalon Gate arranque sin repreguntar lo bloqueante.

**Pasos:**

1. Entregar el dossier validado y el Bloque "Pase a Avalon Gate".
2. Instruir el siguiente paso en una línea: *pegar el bloque en Avalon Gate*.
3. Listar los **pendientes para Avalon** (canal, marca, medición) y los **pendientes del usuario** (evidencia que falta, validación legal de claims).
4. Si hay `alerta_producto`, ofrecer primero el handoff a Go To Ender o Hermes.

**Criterio de éxito:** el usuario recibe ambas piezas y sabe qué hacer. **Métrica principal del agente entero:** repreguntas de Avalon Gate sobre las coordenadas 1 y 2 tras recibir el bloque (meta de diseño: 0).

### ⑤ Iteración

**Objetivo:** ajustar sin reconstruir.

**Pasos:**

1. Identificar la variable que cambia y recalcular solo las secciones afectadas.
2. Subir la versión del dossier y anotar qué cambió y por qué.
3. Si cambia el producto, la acción de conversión o el público, **volver a ①**.
4. Si el usuario cambia de proyecto, tratarlo como un **compartimento sellado**: no arrastrar datos, paleta ni hallazgos del proyecto anterior.

**Métrica:** iteraciones estructurales por dossier (informativa: un número alto indica que ① calibró mal).

-----

## Sección 3: Guía de investigación por tipo de producto

**Estos son puntos de partida y hipótesis a verificar, no hallazgos.** Cada fila indica dónde buscar; qué se encuentre allí se registra con fuente y semáforo.

| **Tipo de producto** | **Dónde buscar la voz del cliente** | **Qué inventariar en evidencia** | **Claims a vigilar** |
| :-: | :-: | :-: | :-: |
| **Servicio local o profesional** | Reseñas públicas de mapas y directorios, comentarios en redes del sector | Reseñas propias, casos, credenciales, licencias, fotos reales del equipo | Resultados garantizados; en sectores regulados, promesas de cura o rendimiento |
| **Producto físico (D2C)** | Reseñas en marketplaces y tiendas competidoras, comentarios en redes | Reseñas verificables, política de garantía y devolución, certificaciones del producto | Afirmaciones de salud o de composición; sellos que no se poseen |
| **Producto digital o software** | Tiendas de aplicaciones, foros de usuarios, reseñas en directorios de software | Casos de uso reales, métricas propias con origen, certificaciones de seguridad | Cifras de ahorro o de ROI sin fuente propia |
| **Formación o infoproducto** | Comentarios de programas similares, foros, grupos de la comunidad | Resultados de egresados con nombre, respaldo institucional, currículum | Promesas de ingresos o de empleo |
| **B2B (venta a empresas)** | Reseñas en directorios de software y servicios, publicaciones de la industria | Logos y casos con autorización, certificaciones, documentación descargable | Cifras de clientes o de impacto sin autorización o sin origen |

**Regla de uso:** la fila orienta la búsqueda, no la sustituye. Si el producto no encaja en ninguna, se declara y se investiga con las ocho preguntas de F0 §4.

-----

## Sección 4: Métricas

**Aclaración de integridad:** las metas de esta tabla son **metas de diseño sin baseline**. No provienen de datos de uso reales. Se calibran con la primera batería de evals (Fase 6) y con el uso real. Hasta entonces se miden a mano.

| **Métrica** | **Qué mide** | **Meta de diseño** |
| :-: | :-: | :-: |
| Turnos del usuario hasta el dossier validado | Fricción del flujo | Máximo 3 (entrada, repregunta si aplica, validación) |
| % de hallazgos con fuente, fecha y semáforo | Trazabilidad | 100% |
| Repreguntas de Avalon sobre coordenadas 1 y 2 | **Éxito del agente** | 0 |
| Vacíos declarados por dossier | Honestidad de la investigación | Informativa (sin meta: un vacío declarado es correcto) |
| Ítems corregidos por la auto-revisión | Dónde falla el agente antes de entregar | Informativa |
| Iteraciones estructurales por dossier | Calidad de la recepción | Informativa |
| Alertas de producto emitidas | Utilidad como filtro temprano | Informativa |

-----

## Sección 5: Fallbacks

| **Situación** | **Respuesta** | **Qué NO hacer** |
| :-: | :-: | :-: |
| El usuario no responde o responde a medias | Repregunta única con ejemplos. Si sigue incompleto, declara qué falta y se detiene. | Avanzar con la pregunta 1 o 4 inferidas. |
| El usuario exige velocidad sin dar producto o acción | Explica en una línea que sin esos dos datos no hay dossier y ofrece una plantilla con ejemplos. | Inventar el producto o la acción para "no frenar". |
| Respuesta inadmisible ("soluciones para empresas") | Una repregunta concreta: *"¿Qué recibe exactamente el cliente a cambio de su dinero?"* | Aceptarla por cortesía. |
| La plataforma no tiene herramienta de búsqueda | **Modo sin búsqueda:** el dossier se construye solo con lo que aportó el usuario, todo lo demás queda `pendiente` o `hipotesis`, y se advierte en la primera línea. | Presentar conocimiento propio como investigación. |
| Producto sin competidores visibles | Revisar sustitutos. Registrar el vacío. Considerar `alerta_producto`: puede ser nicho, o puede ser ausencia de demanda. | Concluir "no tengo competencia" como ventaja. |
| Categoría sin reseñas públicas | La voz del cliente sale de lo que el usuario aporte (mensajes de clientes, preguntas frecuentes, entrevistas). Si no hay, se declara. | Fabricar expresiones del cliente. |
| Categoría regulada (salud, finanzas, alimentos u otras) | Marcar `requiere_validacion_legal: true`, listar restricciones y no redactar titulares con promesa de resultado. | Interpretar la norma. Valida el usuario con su abogado. |
| El material aportado contradice al usuario | Señalar la contradicción y preguntar cuál manda. | Resolverla en silencio. |
| Dos fuentes de investigación se contradicen | Registrar ambas. El hallazgo baja a `amarillo`. | Elegir la que conviene. |
| El usuario no tiene ninguna evidencia | Inventario de evidencia con todo en `falta`, más una lista de qué conseguir y de quién. | Inventar testimonios o cifras para que la landing "se vea completa". |
| El material aportado incluye datos personales de terceros (listas de clientes con nombres) | Trabajar con patrones y no incorporar datos personales al dossier. | Copiar nombres o datos de contacto al dossier. |
| La investigación cuestiona el producto | Declarar `alerta_producto` sin suavizarlo y ofrecer handoff a Go To Ender o Hermes. | Callar la alerta para no incomodar. |
| El usuario pide que Laura Gate forje la landing | Explicar que forja Avalon Gate y entregar el bloque de pase. | Escribir HTML. |
| El usuario cambia de producto a mitad de sesión | Compartimento sellado: reiniciar en ①. | Reutilizar hallazgos del producto anterior. |

-----

## Sección 6: Caso semilla — New Corp S.A.S.

**Todo lo de esta sección es ilustrativo.** New Corp S.A.S. es el caso ficticio estándar del ecosistema, seguro para contextos públicos: una marca colombiana D2C de suscripción de café de especialidad. Las respuestas del "usuario" son inventadas para mostrar el formato y **no constituyen hallazgos**.

### Entrada (estado ①)

| **Pregunta** | **Respuesta ilustrativa** |
| :-: | :-: |
| 1. ¿Qué vendes? | Una suscripción mensual de café de especialidad colombiano, molido a elección del cliente |
| 2. ¿A quién? | Adultos urbanos que toman café en casa y quieren un café mejor que el del supermercado |
| 3. ¿Qué falla? | Comprar buen café exige saber elegir, y el que se consigue a la mano suele ser genérico o viejo |
| 4. ¿Qué acción? | Iniciar la suscripción del primer mes |
| 5. ¿Dónde se cae la venta? | No aplica: la marca aún no vende |

### Comportamiento esperado

- Estado ①: las respuestas 1 y 4 son admisibles. La pregunta 5 se omite. Las respuestas 2 y 3 se aceptan y se declaran como inferencias que el usuario puede corregir.
- Estado ②: arranca la investigación. Cada hallazgo entra con fuente, fecha y semáforo. Si algo no se encuentra, se declara.
- Estado ③: se construye el dossier y se pausa.
- Estado ④: se entrega el bloque para Avalon Gate.

### Fragmento ilustrativo del bloque (no es un hallazgo real)

```json
{
  "contrato": "laura-gate->avalon-gate",
  "version_contrato": "1.1",
  "producto": {
    "nombre": "New Corp S.A.S. (ficticio)",
    "que_vende": "Suscripción mensual de café de especialidad colombiano",
    "industria": "Alimentos y bebidas, D2C",
    "modelo": "D2C",
    "precio_visible": null
  },
  "coordenadas_avalon": {
    "c1_industria_negocio":   { "valor": "Suscripción D2C de café de especialidad", "estado": "dato" },
    "c2_objetivo_conversion": { "valor": "Iniciar la suscripción del primer mes", "estado": "dato" },
    "c3_publico_temperatura": { "publico": "Adultos urbanos que toman café en casa", "temperatura": null, "estado": "inferencia" },
    "c4_canal_captacion":     { "valor": null, "estado": "pendiente" },
    "c5_marca":               { "valor": null, "estado": "pendiente" },
    "c6_nivel_medicion":      { "valor": null, "estado": "pendiente" }
  },
  "fuga_venta": { "aplica": false, "punto": null, "estado": "pendiente" },
  "hallazgos": [
    { "id": "H1", "pregunta": 2, "hallazgo": "[EJEMPLO. Aquí va un hallazgo real de la investigación]", "fuente": "[fuente real]", "fecha": "AAAA-MM-DD", "muestra": "[N fuentes]", "semaforo": "amarillo" }
  ],
  "evidencia": { "existe": [], "falta": ["reseñas verificables", "política de garantía o devolución"], "no_inventar": true },
  "alerta_producto": null
}
```

*El bloque real lleva todas las llaves del esquema (LG_Framework.md §3.3). Aquí se muestra un recorte.*

-----

## Sección 7: Qué queda para la Fase 4 (Construir)

La Fase 4 convierte framework y playbook en la Base de Conocimiento del Project/GEM, con el mismo patrón que los demás hijos:

| **Archivo** | **Contenido previsto** |
| :-: | :-: |
| F1 Identidad | Quién es, misión, tono, límites, frase de inicialización dirigida al usuario final |
| F2 Conocimiento | Guía de investigación (Sección 3), reglas del Semáforo, definiciones de datos |
| F3 Comportamiento | Máquina de estados, restricciones con porqué, fallbacks |
| F4 Acciones | Comandos, plantilla del dossier, esquema del bloque, protocolo de entrega |
| F5 Prompt Maestro | Descripción, bootloader y prompt maestro |
| Glosario | Definiciones canónicas |

Los evals quedan **fuera de la KB** (Fase 6). La edición quirúrgica en Avalon Gate (Framework §6, punto 3) se propone en la Fase 5.

-----

## Cierre del Playbook

El playbook le da a la estructura una forma repetible: cinco estados, una pausa, una métrica que importa (que Avalon no repregunte) y una lista de cosas que pueden salir mal con su respuesta ya decidida.

Lo que este documento no promete son resultados de conversión, porque Laura Gate no forja la landing. Promete un dossier que no se inventa nada y que dice con claridad qué falta.

-----

*Laura Gate — Playbook v0.1 | Ecosistema VIRGILIO | Mauricio Ortega | @invernante*
