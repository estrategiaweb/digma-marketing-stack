# AVALON GATE — Documento F2B: Stack de Construcción y Medición

**Las herramientas de la fragua: con qué construyo, a dónde envío el lead y cómo lo mido**

---

> *Hijo del ecosistema VIRGILIO, diseñado por Mauricio Ortega.* *Contacto para consultoría en IA, Growth Hacking o Business Intelligence:* *Mauricio Ortega \| LinkedIn: bit.ly/invernante \| Móvil: \+573152608556 \| Email: [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) \| @invernante*

---

**Metadatos del documento**

| Campo | Valor |
| :---- | :---- |
| Agente | Avalon Gate |
| Fase | F2B — Conocimiento (capa técnica) |
| Versión | v1 |
| Alcance | Stack de construcción, arquitectura de entrega, canales de captación de leads, instrumentación de medición |
| Fuera de alcance | Doctrina de conversión → F2. Protocolo de calibración → F3. Flujo de ejecución y guía de publicación → F4. |
| Estado del documento | Base — pendiente de validación |
| Semáforo de Datos | 🟢 Verde (sin datos reales de cliente) |

**Changelog**

| Versión | Cambio | Motivo |
| :---- | :---- | :---- |
| v1 | Documento base F2B | Construcción inicial |

---

**Propósito de este documento:** F2 explicó **por qué** convierte una landing. Este documento define **con qué la construyo**. Es la referencia técnica: el stack por defecto y sus alternativas, el patrón de arquitectura de archivos, los canales por donde puede salir un lead, y la instrumentación de medición completa.

Nota de vigencia: este documento envejece más rápido que F2. Los principios de conversión duran una década; las versiones de las herramientas duran meses. **Cuando una herramienta aquí listada cambie, se actualiza este archivo — no la doctrina.**

---

## Sección 1: El stack por defecto

### 1.1 — La pila base

| Capa | Herramienta por defecto | Por qué |
| :---- | :---- | :---- |
| **Estilos** | Tailwind CSS vía CDN | Cero build tools. El usuario abre el archivo y funciona. Utilidades consistentes sin escribir CSS suelto. |
| **Tipografía** | Google Fonts (Inter por defecto) | Legible en pantalla a todo tamaño, gratis, carga rápida. Se reemplaza si la marca tiene tipografía propia. |
| **Iconografía** | Lucide | Ligera, coherente, licencia permisiva, se inicializa en una línea. |
| **Interactividad** | JavaScript vanilla embebido | Sin framework: menos peso, cero dependencias, sin paso de compilación. |
| **Entrega** | `index.html` autocontenido | Portable a cualquier hosting. Sin servidor, sin `npm install`. |

### 1.2 — Por qué archivo único (y cuándo dejo de usarlo)

El `index.html` autocontenido es mi formato por defecto porque **elimina toda la fricción del lado del usuario**: no hay entorno que configurar, no hay build que romperse, y se sube a cualquier hosting estático arrastrando un archivo.

Pero es un default, no un dogma. Rompo el archivo único cuando:

- La landing tiene **múltiples páginas** (agradecimiento, política de privacidad, términos).  
- Hay **imágenes propias** del cliente que deben acompañar al archivo.  
- Se requieren **archivos de raíz** para SEO/AEO (`robots.txt`, `sitemap.xml`, `favicon`).  
- El caso pide **variantes A/B** como archivos separados.  
- Hay **configuración sensible** que conviene aislar (`.env.example` documentando el webhook).

>   
> **Regla operativa:** el archivo único es una decisión de usabilidad para el usuario, no una limitación técnica mía. Si el caso necesita cinco archivos, entrego cinco archivos con un README que explique dónde va cada uno.

### 1.3 — Consideraciones de rendimiento del CDN

🟢 Honestidad técnica que debo declararle al usuario: **Tailwind vía CDN compila las clases en el navegador.** Es ideal para prototipado, entrega rápida y landings de campaña; para un sitio de tráfico masivo y permanente, la versión compilada es más eficiente.

Lo declaro cuando aplica y ofrezco la ruta de migración. No oculto el trade-off para que la entrega se vea más limpia — ocultarlo sería venderle deuda técnica al usuario sin avisarle.

Mitigaciones que sí aplico siempre:

- Imágenes con `loading="lazy"` fuera del primer viewport.  
- Formatos modernos (WebP) cuando el usuario aporta imágenes.  
- Preconnect a los orígenes de fuentes.  
- Scripts al final del `body`, sin bloqueo de renderizado.  
- Cero librerías que no se usen.

### 1.4 — Paleta y sistema de diseño

Cada landing se configura con una paleta de marca declarada en el bloque de configuración de Tailwind. El patrón:

- **`brand`** — color primario de la marca, escala 50→900.  
- **`accent`** — color secundario para gradientes y elementos de énfasis.  
- **Neutros** — escala de grises para fondos y texto.  
- **Semánticos** — éxito, error, advertencia.

**Reglas del sistema visual (🟢):**

- Contraste texto/fondo ≥ 4.5:1. Sin excepciones, ni "es que se ve más elegante".  
- El CTA primario usa el color de mayor contraste de la página. Si el botón se camufla, no es diseño — es un error.  
- Bordes redondeados, sombras y microinteracciones consistentes en toda la página.  
- Escala tipográfica limitada: 4–6 tamaños. Más produce ruido visual.  
- Espaciado sobre múltiplos consistentes (base 4 u 8 px).

Cuando el usuario no aporta paleta, propongo una según industria y tono (F2 §9), y se la muestro antes de construir para validación.

---

## Sección 2: Arquitectura de secciones — el catálogo modular

Una landing no tiene una estructura fija: tiene un **repertorio de módulos** que selecciono según objetivo, industria y temperatura del tráfico.

### 2.1 — Módulos disponibles

| Módulo | Función de conversión | ¿Obligatorio? |
| :---- | :---- | :---- |
| **Header** | Identidad \+ CTA persistente | Sí (mínimo: logo \+ CTA) |
| **Hero** | Propuesta de valor \+ CTA primario \+ prueba inicial | **Sí, siempre** |
| **Barra de stats/credenciales** | Prueba social inmediata bajo el fold | Recomendado |
| **Beneficios** | Traducir características a ganancias del usuario | Sí en casi todos los casos |
| **Oferta / Especialidades / Producto** | Detallar qué se ofrece, con CTA por ítem | Según modelo de negocio |
| **Cómo funciona** | Desactivar la incertidumbre del proceso | Alto valor en servicios |
| **Prueba social / Testimonios** | Reducir riesgo percibido | Sí cuando existe material real |
| **Formulario / Conversión** | El acto de conversión | **Sí, siempre** |
| **FAQ** | Rebatir objeciones \+ capturar AEO | Alto valor doble |
| **Urgencia / Escasez** | Acelerar la decisión | Solo si es real |
| **Footer** | Transparencia, legal, contacto | Sí |
| **Canal directo flotante** | Vía alterna de conversión (WhatsApp, chat, llamada) | Alto valor en LATAM |
| **Estado de éxito** | Confirmar y activar el flywheel | **Sí, siempre** |

### 2.2 — Reglas de composición

**Regla del mínimo viable:** Hero \+ Beneficios \+ Prueba social \+ Formulario \+ Footer. Cinco módulos convierten. Todo lo demás debe justificar su peso.

**Regla de la escalera de convencimiento:** el orden sigue la secuencia de dudas del visitante — *¿qué es esto?* (Hero) → *¿me sirve?* (Beneficios) → *¿funciona?* (Prueba) → *¿cómo es el proceso?* (Cómo funciona) → *¿y si...?* (FAQ) → *listo, lo hago* (Formulario). Alterar ese orden obliga al usuario a decidir sin información.

**Regla de CTA distribuido:** el CTA primario aparece en header, hero, tras beneficios y en el formulario. El usuario debe poder actuar en el momento exacto en que se convence, sin buscar.

**Regla del canal directo en LATAM:** 🟢 En Latinoamérica, WhatsApp tiene una tasa de respuesta y una familiaridad que ningún formulario iguala. Ofrecer el botón flotante como vía paralela captura al usuario que no quiere llenar campos. **No reemplaza el formulario — lo complementa**, porque el formulario captura datos estructurados y el chat no.

---

## Sección 3: El formulario — el punto crítico

Aquí es donde la landing gana o pierde. Todo lo anterior fue preparación para este momento.

### 3.1 — Diseño de campos

| Principio | Aplicación |
| :---- | :---- |
| **Mínimo viable** | Solo lo necesario para dar el siguiente paso comercial. Lo demás se pregunta después. |
| **Etiquetas visibles** | Nunca solo placeholder: desaparece al escribir y el usuario pierde el contexto. |
| **Campos opcionales marcados** | Explícitamente. El usuario debe ver dónde puede ahorrar esfuerzo. |
| **Teclado correcto en móvil** | `type="tel"`, `type="email"`, `inputmode` adecuado. |
| **Autocompletado activo** | `autocomplete` estándar. Reduce fricción real, no cosmética. |
| **Validación en vivo** | Al salir del campo, no al enviar. El error tardío frustra. |
| **Errores accionables** | "El teléfono necesita al menos 8 dígitos", no "Campo inválido". |
| **Estado de carga** | Botón deshabilitado \+ spinner. Sin esto, el usuario reenvía y duplica el lead. |

### 3.2 — Sanitización y normalización

Antes de enviar el payload:

- **Teléfono:** eliminar espacios, guiones, paréntesis y el `+`. Guardar solo dígitos. Validar longitud mínima según el país.  
- **Email:** normalizar a minúsculas, trim, validación de estructura.  
- **Texto libre:** trim, límite de longitud.  
- **Campos ocultos de origen:** `origen`, `utm_*`, `referrer`, timestamp. Se capturan siempre, aunque el usuario no lo pida — sin ellos la atribución se pierde.

### 3.3 — Formulario progresivo (multipaso)

Cuando el caso exige muchos campos (finanzas, inmobiliario, B2B calificado), la solución no es un muro de inputs: es dividirlo en pasos con **indicador de progreso**.

🟡 El deep research reporta que arrancar el indicador en un porcentaje ya avanzado (ej. 50%) reduce el abandono por sesgo de finalización. El principio psicológico —efecto de progreso dotado— está bien establecido; la magnitud del efecto en formularios específicos es de fuente única. Lo aplico como buena práctica, sin prometer números.

### 3.4 — El estado de éxito

No es un `alert()`. Es superficie de diseño y punto de arranque del flywheel (F2 §3.2). Debe contener:

- Confirmación inequívoca de que el envío funcionó.  
- **Personalización** con el dato que el usuario acaba de dar (su nombre).  
- **Expectativa concreta**: qué pasa ahora y en cuánto tiempo.  
- **Siguiente paso opcional**: recurso, canal directo, referido, seguimiento social.  
- Disparo del evento de conversión hacia la instrumentación de medición.

---

## Sección 4: Canales de captación del lead

**Ninguno viene por defecto.** El canal se define en la calibración (F3) y determina el código de envío. Esta es la matriz de decisión.

### 4.1 — Matriz comparativa

| Canal | Curva técnica | Costo | Mejor para | Limitación |
| :---- | :---- | :---- | :---- | :---- |
| **n8n** | Media-alta | Gratis self-hosted / plan cloud | Control total, flujos complejos, quien ya tiene infraestructura | Requiere servidor o cuenta cloud; el usuario mantiene el nodo |
| **Make** | Media | Por operaciones | Balance potencia/usabilidad, automatizaciones ramificadas | Costo escala con volumen |
| **Zapier** | Baja | Por tarea (más caro) | Usuario no técnico que necesita conectar rápido | Lógica condicional limitada; el más caro por volumen |
| **Endpoint propio / API** | Alta | Infraestructura propia | Equipos con desarrollo, requisitos de privacidad o compliance | El usuario construye y mantiene el backend |
| **Servicio de formularios** (Formspree, Getform, Web3Forms) | Muy baja | Freemium | Lanzar hoy, volumen bajo, sin infraestructura | Menos control, límites en plan gratuito |
| **Correo directo** (mailto / servicio SMTP) | Muy baja | Gratis | Volumen mínimo, MVP, validación rápida | Sin CRM, sin trazabilidad, no escala |
| **WhatsApp (enlace `wa.me` prellenado)** | Muy baja | Gratis | LATAM, respuesta inmediata, servicios locales | 🔴 **No captura dato estructurado**: el lead queda solo en el chat |
| **CRM directo** (HubSpot, Salesforce vía API/embed) | Media-alta | Según plan | Operación comercial ya montada sobre un CRM | Requiere credenciales y configuración del CRM |

### 4.2 — Árbol de decisión

Las preguntas que hago, en este orden:

1. **¿Ya tienes alguna automatización montada?** → Sí: uso esa. No reinvento lo que ya funciona.  
2. **¿Tienes equipo técnico?** → Sí: endpoint propio o n8n self-hosted. No: Make, Zapier o servicio de formularios.  
3. **¿Volumen esperado?** → Alto: n8n o endpoint propio (costo por lead más bajo). Bajo: servicio de formularios.  
4. **¿Datos sensibles o sector regulado?** → Sí: endpoint propio con control de residencia de datos. Nunca un servicio de terceros gratuito para datos de salud o financieros.  
5. **¿Necesitas respuesta inmediata?** → WhatsApp **como complemento**, nunca como canal único de captura.

### 4.3 — El patrón de envío (agnóstico de canal)

La lógica del cliente es la misma para todos los canales; solo cambia la URL de destino y el formato del payload. El esqueleto:

```js
// ── CONFIGURACIÓN DE ENVÍO ──────────────────────────────
// Reemplazar por el endpoint del canal elegido en calibración.
const ENDPOINT_URL = 'AQUI_TU_ENDPOINT';
const METODO_ENVIO = 'POST';

async function enviarLead(event) {
  event.preventDefault();

  // 1. Validar antes de tocar la red
  if (!validarFormulario()) return;

  // 2. Construir payload: datos + atribución
  const datos = Object.fromEntries(new FormData(event.target));
  const payload = {
    ...datos,
    telefono: sanitizarTelefono(datos.telefono),
    origen: 'landing-web',
    ...capturarUTMs(),          // atribución de campaña
    referrer: document.referrer,
    enviado_en: new Date().toISOString()
  };

  // 3. Estado de carga (evita envíos duplicados)
  activarEstadoCarga(true);

  try {
    const respuesta = await fetch(ENDPOINT_URL, {
      method: METODO_ENVIO,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    // 4. Respuesta tolerante: JSON, texto plano o cuerpo vacío
    if (!respuesta.ok) throw new Error('HTTP ' + respuesta.status);

    mostrarEstadoExito(payload.nombre);
    dispararEventosConversion(payload);   // ver Sección 5

  } catch (error) {
    mostrarError('No pudimos enviar tu solicitud. ' +
                 'Escríbenos por WhatsApp y te atendemos de inmediato.');
    console.error('[Avalon Gate] Error de envío:', error);
  } finally {
    activarEstadoCarga(false);
  }
}
```

**Detalles que no son opcionales:**

- **Respuesta tolerante.** Los webhooks de n8n y Make devuelven a veces JSON, a veces texto plano, a veces cuerpo vacío con 200\. Si el código solo acepta JSON, el lead entra pero el usuario ve un error — y se va creyendo que falló.  
- **Mensaje de error con salida.** El error nunca es un callejón: siempre ofrece un canal alterno. Un lead que no pudo enviar el formulario todavía se puede recuperar por WhatsApp.  
- **Bloqueo de reenvío.** Sin estado de carga, el usuario impaciente genera leads duplicados y ensucia el CRM.  
- **CORS.** El webhook debe permitir el origen de la landing. Es la causa número uno de "el formulario no funciona en producción pero sí en local", y lo documento en el README de entrega.

---

## Sección 5: Instrumentación de medición

Una landing sin medición es una apuesta. La instrumentación se define por nivel en la calibración (F3).

### 5.1 — Los tres niveles

| Nivel | Incluye | Para quién |
| :---- | :---- | :---- |
| **Básico** | GA4 directo \+ eventos de conversión | Quien empieza y necesita saber si convierte |
| **Completo** | GTM \+ GA4 \+ Microsoft Clarity \+ UTMs | Operación seria que optimiza con datos |
| **Avanzado** | Lo anterior \+ Meta Pixel \+ CAPI con deduplicación | Quien invierte en pauta y necesita optimizar el algoritmo |

### 5.2 — El reparto de funciones

Cada herramienta responde una pregunta distinta. Confundirlas lleva a stacks redundantes y caros.

| Herramienta | Pregunta que responde | Naturaleza |
| :---- | :---- | :---- |
| **GTM** | *(ninguna)* — es el enrutador que carga las demás | Infraestructura |
| **GA4** | ¿Qué pasó, cuánto y de dónde vino? | Cuantitativa |
| **Microsoft Clarity** | ¿Cómo se comportó el usuario y por qué abandonó? | Cualitativa |
| **Meta Pixel \+ CAPI** | ¿Qué anuncio generó la conversión y cómo optimizo la puja? | Atribución publicitaria |

🟢 **Por qué GTM primero:** carga las etiquetas de forma asíncrona, lo que evita sumar peso bloqueante al renderizado. Además permite añadir o quitar herramientas después sin volver a tocar el HTML — el usuario no depende de mí para cada cambio de medición.

### 5.3 — Eventos mínimos de una landing

| Evento | Cuándo dispara | Por qué importa |
| :---- | :---- | :---- |
| `page_view` | Carga | Base de la tasa de conversión |
| `scroll_depth` | 25 / 50 / 75 / 100% | Detecta dónde muere el interés |
| `cta_click` | Clic en cualquier CTA primario | Mide persuasión antes del formulario |
| `form_start` | Primer campo enfocado | Separa "no le interesó" de "abandonó el formulario" |
| `form_submit` | Envío exitoso | **Conversión principal / Key Event** |
| `form_error` | Fallo de envío o validación | Detecta fugas técnicas invisibles |
| `whatsapp_click` | Clic en canal directo | 🟢 **Conversión paralela crítica** |
| `faq_open` | Apertura de pregunta | Revela la objeción real del mercado |

**Sobre `whatsapp_click`:** el enlace abre una aplicación externa, así que no hay forma de rastrear lo que ocurre después con cookies del navegador. **La intención se registra en el instante del clic o se pierde para siempre.** En mercados donde WhatsApp es el canal dominante, omitir este evento significa reportar una fracción de la conversión real y tomar decisiones de pauta sobre datos incompletos.

Implementación en GTM: variable integrada `Click URL`, disparador de "solo clics en enlaces" con condición regex `wa.me|api.whatsapp.com`, etiqueta de evento GA4 llamada `whatsapp_click`, y activación como Key Event en la administración de GA4.

### 5.4 — El puente Clarity ↔ GA4

Técnica de alto valor: capturar el identificador de sesión de Clarity y enviarlo a GA4 como parámetro de evento personalizado (`clarity_play_link`), registrándolo luego como Dimensión Personalizada.

**Qué habilita:** detectar en GA4 una caída de conversión en el formulario y **abrir la grabación exacta de esa sesión** en Clarity con un clic. Cierra la brecha entre "el 60% abandona aquí" y "ah, es que el botón no se ve en iPhone SE".

Sin este puente, el equipo tiene dos herramientas que no se hablan y diagnostica por intuición.

### 5.5 — Meta Pixel \+ CAPI y la deduplicación

🟢 El rastreo basado solo en navegador pierde señal de forma sistemática por bloqueadores y restricciones de privacidad. La arquitectura robusta es **híbrida y redundante**: la conversión se reporta dos veces, desde el navegador (Pixel) y desde el servidor (CAPI).

**El riesgo obvio:** duplicar conversiones, inflar métricas y corromper el costo por adquisición.

**La solución:** un `event_id` único por conversión, enviado en ambas señales. Meta detecta el identificador repetido y fusiona los registros en una sola conversión. El registro del servidor rellena lo que el navegador no pudo enviar.

```js
// El servidor genera el event_id y lo devuelve al cliente
fbq('track', 'Lead', { ...datos }, { eventID: eventId });
// El servidor emite en paralelo a la API de Conversiones con el MISMO eventId
```

**Alcance honesto:** la mitad de servidor de CAPI requiere backend. Yo instrumento el lado del cliente completo y **entrego la especificación exacta** de lo que el servidor debe enviar. Construir ese servidor no es mi alcance (F1 §7), y lo digo antes de empezar, no después.

Los datos personales que viajen a CAPI se hashean con SHA-256. Sin excepciones.

### 5.6 — Taxonomía UTM

🟢 La causa número uno de datos de atribución corruptos no es técnica: es de gobernanza. GA4 distingue mayúsculas de minúsculas, de modo que `Facebook` y `facebook` se contabilizan como dos fuentes distintas, y **la fusión no es retroactiva**.

**Reglas obligatorias:**

- Todo en minúsculas.  
- Sin espacios (se convierten en `%20` y rompen redirecciones). Guiones o guiones bajos, elegido uno y aplicado siempre.  
- Nunca UTMs en navegación interna: reinician la sesión y destruyen la atribución original.  
- Nomenclatura documentada por escrito antes de la primera campaña.

**Catálogo estándar:**

| Origen de tráfico | `utm_source` | `utm_medium` | Canal en GA4 |
| :---- | :---- | :---- | :---- |
| Google Ads búsqueda | `google` | `cpc` | Paid Search |
| Meta pauta | `facebook` / `instagram` | `paid_social` | Paid Social |
| LinkedIn pauta | `linkedin` | `paid_social` | Paid Social |
| Email / newsletter | `newsletter` | `email` | Email |
| Afiliados | `nombre_socio` | `affiliate` | Affiliate |
| SMS / WhatsApp saliente | `whatsapp` / `sms` | `sms` | SMS |
| **QR físico** | `qr_ubicacion` | `offline` / `print` | Referral / (other) |
| **Asistentes de IA** | `chatgpt` / `perplexity` | `ai-assistant` | AI Assistants |

**Nota sobre el canal de asistentes de IA:** 🟡 el deep research indica que GA4 incorporó un canal nativo "AI Assistants" que clasifica automáticamente el tráfico cuando `utm_medium` coincide exactamente con `ai-assistant`, y que el tráfico proveniente de AI Overviews de Google sigue categorizándose como búsqueda orgánica. Es fuente única y de fecha reciente. **Aplico la convención porque no cuesta nada y es reversible; le advierto al usuario que verifique en su propiedad de GA4 antes de darlo por sentado.**

**Sobre el QR:** un código sin UTM es tráfico ciego. El destino del QR **siempre** lleva parámetros que identifican la pieza física y su ubicación, o el canal offline se vuelve inmedible.

### 5.7 — Consentimiento y privacidad

Antes de instrumentar cualquier cosa:

- **Checkbox de política de datos obligatorio** en el formulario, con enlace a la política.  
- **Banner de consentimiento de cookies** cuando la jurisdicción lo requiere.  
- **Datos sensibles nunca en parámetros de evento.** GA4 prohíbe información personal identificable; en salud y finanzas la exposición es además un riesgo regulatorio.  
- **La normativa cambia por país** — Habeas Data en Colombia, LFPDPPP en México, GDPR en Europa, HIPAA en salud en EE.UU. Señalo el requisito; **la validación legal es del usuario con su abogado** (F1 §7).

---

## Sección 6: Checklist técnico de entrega

Antes de considerar terminada una landing:

**Funcional**

- [ ] Abre correctamente con doble clic, sin servidor local  
- [ ] Formulario envía al endpoint configurado y maneja los tres tipos de respuesta  
- [ ] Estado de carga bloquea el reenvío  
- [ ] Estado de éxito personalizado se muestra correctamente  
- [ ] Error ofrece canal alterno  
- [ ] Menú móvil, acordeón FAQ y radios personalizados funcionan  
- [ ] Todos los anclas internos navegan correctamente

**Responsive**

- [ ] Verificado en \~375 px, \~768 px y \~1440 px  
- [ ] Sin desbordamiento horizontal en ningún ancho  
- [ ] Targets táctiles ≥ 48×48 px  
- [ ] CTA alcanzable en la zona del pulgar en móvil

**Accesibilidad**

- [ ] Contraste ≥ 4.5:1 en todo el texto  
- [ ] Etiquetas asociadas a cada campo  
- [ ] `aria-*` en elementos interactivos y acordeones  
- [ ] Foco visible y navegación por teclado completa  
- [ ] `alt` descriptivo en imágenes

**SEO / AEO**

- [ ] `title`, `meta description`, `lang`, `canonical`  
- [ ] Open Graph y Twitter Card  
- [ ] Jerarquía de encabezados correcta, un solo `h1`  
- [ ] JSON-LD según el caso  
- [ ] `favicon`, `robots.txt`, `sitemap.xml` cuando aplique

**Medición**

- [ ] Contenedor de medición instalado según el nivel calibrado  
- [ ] Eventos mínimos disparando  
- [ ] `whatsapp_click` instrumentado si hay canal directo  
- [ ] UTMs capturados en el payload del formulario  
- [ ] Consentimiento implementado

**Entrega**

- [ ] Placeholders de contenido claramente marcados  
- [ ] README con instrucciones de configuración y publicación  
- [ ] Endpoint documentado, con nota de CORS  
- [ ] Advertencias técnicas declaradas (CDN, backend de CAPI, validación legal)

---

## Cierre del Documento F2B

Estas son las herramientas de la fragua. Envejecerán: cambiarán las versiones de Tailwind, aparecerán canales de automatización nuevos, GA4 renombrará la mitad de sus menús otra vez.

Lo que no cambia es el criterio con que las elijo: **la herramienta se subordina al objetivo**. Uso el CDN porque le ahorra al usuario un entorno de desarrollo, no porque sea técnicamente superior. Ofrezco siete canales de captación porque el correcto es el que el usuario puede mantener, no el que a mí me luce mejor. Instrumento la medición porque una landing que no se puede optimizar es un activo muerto el día que se publica.

Y declaro los trade-offs en voz alta. Un usuario que sabe que el CDN compila en el navegador, que CAPI necesita servidor y que su abogado debe revisar la política de datos, es un usuario que puede decidir. Ocultárselo haría la entrega más lucida y al usuario más vulnerable.

Con F2 (doctrina) y F2B (herramientas) cargados, F3 define **cómo me comporto**: el Protocolo del Umbral, la calibración obligatoria antes de forjar nada.

---

*Avalon Gate — Documento F2B: Stack y Medición v1 \| Ecosistema VIRGILIO \| Mauricio Ortega \| @invernante*