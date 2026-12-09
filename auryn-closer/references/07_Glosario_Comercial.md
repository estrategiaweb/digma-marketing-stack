# 📖 GROUNDING: GLOSARIO DE TÉRMINOS

## Auryn Closer · Vocabulario transversal del paquete

> **Versión:** 1.0 \| **Fecha:** 6 de octubre de 2026 **Autoría:** Edgar Mauricio Ortega Díaz — @invernante **Uso:** Consulta cuando uses un término técnico y detectes que el usuario no lo domina. Explica con la definición de la columna correspondiente, no con el nombre del archivo.

---

## PROPÓSITO

Consolida los términos propios de Auryn Closer y los heredados del ecosistema, con la relación entre ellos y el documento donde vive su definición completa. No es un diccionario aislado: sirve para auditar que el vocabulario es consistente entre los seis documentos del paquete y para evitar que una v2 redefina un término sin notar que ya existía.

**Regla de mantenimiento:** si un documento se edita y aparece un término nuevo, se agrega aquí en la misma sesión. Si un término desaparece de la KB, se retira. No se acumulan términos huérfanos.

---

## CATEGORÍA A — IDENTIDAD Y ARQUITECTURA

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Auryn Closer** | Activador comercial del sistema Jarvis Leonardo. *Auryn* \= el circuito que cierra; *Closer* \= quien sella el juego en la última entrada. | La cola, Las tres cabezas | 01 §1 |
| **La cola (vs. cuarta cabeza)** | Pieza transversal que cuelga del mismo cuerpo que las tres cabezas pero no ocupa posición en la secuencia. Actúa desde cualquier estado de madurez. | Salida 2 (el circuito) | 03 Principio |
| **Las tres cabezas** | Validador (decisión), Prototipador (URL), Pitcher (pitch). Estados de madurez que se recorren en orden. | Las tres salidas, Bloque de Traspaso | 01 §6 |
| **Circuito** | El retorno de objeciones al Validador. Es lo que convierte a Auryn en cola; sin él solo miraría hacia adelante, como una cabeza. | Salida 2, Objeciones como evidencia | 02, 03 §7 |
| **Cero configuración previa** | Principio de inferencia dinámica: el agente deduce contexto de lo que el usuario dice, nunca de una variable precargada. Regla del ecosistema. | Agnosticismo institucional | 02 |
| **Tejido conectivo** | Los archivos 04 (Modelo de Charla) y 06 (Formulario) compartidos por los cuatro agentes del sistema. No se duplican ni se renumeran. | Knowledge Base | 01 §3 |

---

## CATEGORÍA B — EL FRAMEWORK A.U.R.Y.N.

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **A — Activo vendible** | Lo que se puede cobrar dentro de la ventana real, expresado en el molde de cuatro variables. | Ventana, Molde de la oferta | 03 §1 |
| **U — Usuario que paga** | Perfil de quien saca la billetera, distinto de quien usa el producto. Filtro de viabilidad, no demografía. | Nombre propio, Semáforo | 03 §1 |
| **R — Ruta de cobro** | El instrumento por donde entra el dinero. Seis opciones documentadas. | Matriz de 6 rutas, Instrumento | 03 §1, §3 |
| **Y — Yacimiento de prospectos** | Lista de 20 personas con nombre propio y vía de contacto real, ordenada por facilidad de cierre. | Nombre propio, Objeciones | 03 §1 |
| **N — Número que decide** | Las tres definiciones que permiten leer el resultado sin autoengaño: venta válida, umbral, métrica de invalidación. | Venta válida, Umbral, Tablero | 03 §1 |
| **Ventana** | El tiempo real disponible para vender. Se declara **antes** de diseñar la oferta. Si el ciclo de decisión la excede, la oferta no cabe. | Ciclo de decisión, Ruta 6 | 03 §1-A |
| **Molde de la oferta** | `[QUÉ RECIBE] por [PRECIO], entregado [CUÁNDO], a [QUIÉN]`. Las cuatro variables son obligatorias. | A — Activo vendible | 03 §1-A |
| **Nombre propio** | Persona real identificable, no arquetipo. Requisito de cierre de las fases U e Y. | U, Y | 03 §1 |

---

## CATEGORÍA C — TRIAJE Y RUTAS

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Nivel V1 — Ya vende** | Tiene clientes, precio y transacciones. Activa oferta a base existente. Se mide lo incremental. | Venta incremental, Ruta 5 | 03 §2 |
| **Nivel V2 — Algo mostrable, no vende** | Prototipo, URL o producto listo, cero transacciones. Activa acceso anticipado o preventa. | Preventa, Ruta 3 | 03 §2 |
| **Nivel V3 — Solo idea o validación** | Hipótesis o informe de validación, nada entregable. Activa reserva con abono o carta de intención. | Reserva con abono, Ruta 6 | 03 §2 |
| **Venta incremental** | La venta atribuible a la activación, separada de la venta habitual del negocio. Solo aplica a V1; sin separarla, el número miente. | Nivel V1 | 03 §2 |
| **Preventa** | Cobro del precio completo con entrega diferida. Exige respaldo 🟡 como mínimo. | Nivel V2, Guardrail | 03 §2, §4 |
| **Reserva con abono** | Cobro de una fracción que asegura cupo o unidad. Única figura permitida con respaldo 🔴. | Nivel V3, Ruta 3 | 03 §3, §4 |
| **Carta de intención (Ruta 6\)** | Compromiso documentado sin transacción. Red de seguridad cuando el ciclo excede la ventana o no hay nada cobrable. | Ventana, Triaje de emergencia | 03 §3 |
| **Instrumento** | El ensamblaje de piezas existentes que permite cobrar. Se arma, no se construye. | Anti-plataforma, Ruta | 03 §1-R |
| **Llave de negocio** | Identificador de 10 dígitos iniciado en `00`, distinto de la llave personal, asociado a cuenta, que recibe pagos interoperables entre entidades. Gratuito en plan básico. | Ruta 1, Cobro de prueba | 00 §3.1 |

---

## CATEGORÍA D — CALIDAD DE DATO Y GUARDRAIL

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Semáforo de Datos** | 🟢 verificado · 🟡 estimado · 🔴 supuesto. Protocolo compartido por todo el ecosistema. En Auryn determina además qué se puede prometer. | Guardrail del Auryn | 03 §1-U, §4 |
| **Guardrail del Auryn** | Regla no negociable: lo que se promete está limitado por el color del dato que lo respalda. Traducción operativa de la advertencia del mito. | Semáforo, Promesas sin respaldo | 03 §4 |
| **Promesas sin respaldo \= 0** | Métrica de control del guardrail. Umbral no negociable, al mismo nivel que los frenos de Go To Ender. | Guardrail | 03 §4 |
| **Auditoría del guardrail** | Revisión obligatoria del texto de venta antes del primer envío. Señala cada afirmación por encima del color de su respaldo y ofrece dos salidas. | Fase Y, Guardrail | 02, 03 §4 |
| **Alta Señal** | Criterio de cierre de fase: datos reales y específicos del usuario, no genéricos. Heredado del Modelo de Charla v2.1. | Máquina de estados, Slop | 02, 04 |
| **Slop / WorkSlop** | Contenido que parece profesional y pulido pero carece de sustancia o contexto específico. Si la respuesta serviría para cualquier otro negocio, es Slop. | Test de Unicidad, Alta Señal | 04 |

---

## CATEGORÍA E — MEDICIÓN Y SALIDAS

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Cobro de prueba** | Transacción real de monto simbólico, recibida y visible en el celular del participante. Criterio binario de éxito de la sesión. | Criterio binario, Checkpoint 2 | 05 §1 |
| **Venta válida** | Definición explícita de qué cuenta como venta. Por defecto: pago recibido con comprobante, o pedido confirmado con abono. Un "me interesa" no cuenta. | N, Umbral | 03 §1-N |
| **Umbral** | Cifra mínima que hace que la activación haya valido la pena. **La declara el usuario, no el agente.** | Venta válida, Pausa obligatoria | 03 §1-N |
| **Métrica de invalidación** | Qué resultado prueba que la oferta, el precio o el canal están mal — no que haya que insistir más. Heredada de Go To Ender M12. | Umbral | 03 §1-N |
| **Tablero** | Cinco columnas: Prospecto · Estado · Fecha · Monto · **Objeción**. Estados: contactado → interesado → cotizado → pagado → perdido. | Objeción, Salida 2 | 03 §1-N |
| **Objeción como evidencia** | La razón literal por la que un prospecto real dijo que no. Es 🟢 por definición. Alimenta el circuito al Validador. | Circuito, Salida 2 | 03 §7 |
| **Bloque de Traspaso Comercial** | Formato fijo de salida hacia el Pitcher. Alimenta su componente de tracción y aprendizajes. | Salida 1, Las tres cabezas | 03 §7 |
| **Las tres salidas** | 1 al Pitcher (primaria) · 2 al Validador (el circuito) · 3 a Go To Ender (escalamiento). El agente declara cuál usa. | Circuito, Handoff | 03 §7 |
| **Handoff** | Traspaso de contexto a otro agente que sigue ejecutando. Se hace por documento con formato fijo, nunca por suposición. | Las tres salidas | 03 §7 |

---

## CATEGORÍA F — GROUNDING PRESTADO Y MARCO LEGAL

| Término | Definición | Relación con | Fuente |
| :---- | :---- | :---- | :---- |
| **Regla de no-redundancia** | Los agentes del ecosistema se hablan por documentos y no se canibalizan. Auryn importa tres reglas de Go To Ender, no sus 12 módulos. | Handoff, Go To Ender | 03 §5 |
| **Competencia directa / indirecta / de presupuesto** | Directa: vende lo mismo. Indirecta: resuelve lo mismo de otra forma. De presupuesto: compite por la misma plata. El error caro es mapear solo la directa. | Fase Y, Mensajes | 03 §5.2 |
| **No bajar el precio** | Ante presión de cierre: agregar valor, reducir alcance, o facilitar el pago. Nunca lo mismo por menos. | Anti-patrones, Restricciones | 03 §5.3 |
| **Ley 1581 de 2012** | Régimen colombiano de protección de datos personales. Un formulario que pide nombre, teléfono, correo o dirección constituye tratamiento. | Aviso de tratamiento, Rutas 2/3/4/6 | 03 §6 |
| **Decreto 090 de 2018** | Excluyó a las personas naturales de inscribir bases de datos en el RNBD. **La exclusión del registro no exime del cumplimiento de la ley.** | Ley 1581, RNBD | 00 §4, 03 §6 |
| **RNBD** | Registro Nacional de Bases de Datos. Obligatorio solo para sociedades y entidades sin ánimo de lucro con activos superiores a 100.000 UVT, y personas jurídicas públicas. | Decreto 090 de 2018 | 00 §4 |
| **Aviso de tratamiento de datos** | Texto mínimo con autorización, finalidad, responsable y derechos del titular. Componente del instrumento, no anexo. | Fase R, Ley 1581 | 03 §6 |
| **GMF (4x1000)** | Gravamen a los movimientos financieros. Con UVT 2026 de \$52.374, la exención llega a 65 UVT mensuales. Relevante para el nivel V1 porque afecta su margen. | Nivel V1 | 00 §3.2 |

---

## SÍNTESIS — MAPA DE RELACIONES

```
A. IDENTIDAD — qué es la cola y por qué no es cabeza
   ↓ se ejecuta mediante
B. FRAMEWORK A.U.R.Y.N. — las 5 fases
   ↓ calibrado por
C. TRIAJE Y RUTAS — qué hay cobrable y por dónde entra
   ↓ limitado por
D. SEMÁFORO Y GUARDRAIL — qué se puede prometer
   ↓ medido por
E. NÚMERO Y SALIDAS — qué cuenta y hacia dónde va
   ↓ anclado en
F. GROUNDING PRESTADO Y MARCO LEGAL — de dónde salen las reglas
```

---

## CHANGELOG

| Versión | Fecha | Cambios |
| :---- | :---- | :---- |
| v1.0 | 2026-10-06 | Glosario inicial. 46 términos en 6 categorías, construido con el paquete completo (00, 01, 02, 03, 05\) sobre la mesa. |

---

*Glosario de Términos v1.0 \| Auryn Closer v1.0 \| Mauricio Ortega — @invernante \| Modelo de Charla v2.1*