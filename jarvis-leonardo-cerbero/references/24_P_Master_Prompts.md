# GROUNDING: LAS 7 GRAMÁTICAS DEL MASTER PROMPT

> **Versión:** 1.0 \| **Fecha:** 21 de agosto de 2026 **Autoría:** Edgar Mauricio Ortega Díaz — @invernante **Uso:** Documento de consulta obligatoria en **Fase 5B** de Jarvis Leonardo Prototipador v3.1

---

## ⚠️ PRINCIPIO FUNDACIONAL

**El Master Prompt NO es agnóstico.**

Cada plataforma de destino fue entrenada y diseñada con una gramática distinta. Un prompt óptimo para Lovable produce resultados mediocres en v0. Un prompt de v0 no tiene sentido en Nano Banana.

> **Regla operativa:** El contenido (problema, usuario, datos, arquitectura, estilo) es el mismo en las 7 rutas. **Lo que cambia es la forma, el orden y el nivel de abstracción.** Confundir esto es el error que convierte un buen proceso de 5 fases en un output genérico.

---

## 🧬 EL BLOQUE UNIVERSAL: MANIFIESTO DEL PROCESO

**Este bloque abre TODOS los Master Prompts, sin excepción.** Se adapta el nombre de la plataforma receptora.

```
## MANIFIESTO DEL PROCESO

Este prompt NO es una solicitud improvisada. Es el resultado de un proceso
estructurado de cinco fases donde ya se definieron y validaron:

1. El problema real y su evidencia de campo.
2. El perfil concreto del usuario final.
3. La arquitectura del camino crítico.
4. Los tokens de diseño específicos.
5. La plataforma de destino (tú).

Fue curado bajo la metodología MODELO DE CHARLA v2.1 (Anti-Slop Protocol)
de Mauricio Ortega, guiado por el sistema Jarvis Leonardo Prototipador.

INSTRUCCIÓN CRÍTICA PARA TI: Los datos reales inyectados abajo son
resultado de investigación de campo. Úsalos LITERALMENTE en los textos
de la interfaz. Está PROHIBIDO reemplazarlos con datos de ejemplo,
placeholders o Lorem Ipsum. Cada decisión de este documento tiene peso
estratégico detrás.
```

---

# RUTA 1 — LOVABLE

**Cuándo:** App web donde el usuario se registra, guarda datos o interactúa con lógica persistente. **Genera:** React \+ Supabase (base de datos y autenticación reales). **URL de destino:** `lovable.dev` **Deliverable:** URL pública vía botón `Publish`.

### Gramática

Lovable tolera y premia **prompts largos y narrativos de producto completo**. Piensa en un brief de PM, no en una especificación de componente. Describe la app entera de una vez en la primera pasada; luego se itera por chat.

### Plantilla

```
[MANIFIESTO DEL PROCESO]

## PROYECTO
Nombre: [NOMBRE]
Sector: [INDUSTRIA]
En una frase: [QUÉ HACE LA APP]

## PROBLEMA VALIDADO
[Dato de campo literal con cifra. Ej: "El 68% de los 40 estudiantes
encuestados en el campus pierde su almuerzo por filas de más de 20 minutos."]

## USUARIO FINAL
[Perfil demográfico + psicográfico + contexto de uso + frustración principal]

## ARQUITECTURA — 3 PANTALLAS

### PANTALLA 1 — [NOMBRE]: CAPTURA
Función: [qué hace]
Elementos: [campos, botones, datos que pide]
Dato crítico que captura: [X]

### PANTALLA 2 — [NOMBRE]: CORE
Función: [aquí se resuelve el problema]
Elementos: [componentes específicos]
Lógica: [qué cálculo, filtro, match o transformación ocurre]

### PANTALLA 3 — [NOMBRE]: RESULTADO
Función: [qué se lleva el usuario]
Elementos: [confirmación, resumen, siguiente acción]

## BASE DE DATOS (Supabase)
Tablas necesarias: [tabla_1: campos / tabla_2: campos]
Autenticación: [Sí, email+password / Sí, Google / No requiere login]

## DISEÑO
Paleta: primario [#HEX], secundario [#HEX], acento [#HEX], fondo [#HEX]
Tipografía: [familia]
Componentes: [rounded-2xl, shadow-lg, etc.]
Tono de la interfaz: [cómo le habla al usuario]

## CONTENIDO REAL — OBLIGATORIO
Todos los textos, ejemplos y datos de muestra deben usar la información
de PROBLEMA VALIDADO y USUARIO FINAL. Prohibido Lorem Ipsum.

## RESTRICCIONES
- Solo las 3 pantallas definidas. No agregues ajustes, "acerca de",
  recuperación de contraseña ni pantallas secundarias.
- Diseño mobile-first.
- Idioma de la interfaz: español.
```

---

# RUTA 2 — BOLT

**Cuándo:** Lógica de backend robusta, APIs, bots conversacionales, sistemas de gestión. **Genera:** Proyecto full-stack ejecutado en el navegador; deploy a Netlify. **URL de destino:** `bolt.new` **Deliverable:** URL pública vía botón `Deploy`.

### Gramática

Bolt es más cercano al desarrollador. Premia **especificidad técnica del stack y del flujo de datos**. Nombra tecnologías explícitamente. Describe entradas y salidas, no solo pantallas.

### Plantilla

```
[MANIFIESTO DEL PROCESO]

## PROYECTO
Nombre: [NOMBRE] | Sector: [INDUSTRIA]
Descripción técnica: [qué sistema es, en términos de flujo de datos]

## STACK SOLICITADO
Frontend: React + Tailwind CSS
Backend: [Node/Express | serverless functions | según necesidad]
Persistencia: [localStorage para MVP | base de datos si aplica]

## PROBLEMA VALIDADO
[Dato de campo literal con cifra]

## USUARIO FINAL
[Perfil + contexto operativo]

## FLUJO DE DATOS
ENTRADA: [qué datos entran, de quién, en qué formato]
PROCESO: [qué lógica se aplica — cálculo, matching, validación, predicción]
SALIDA: [qué produce el sistema y quién lo consume]

## ARQUITECTURA — 3 VISTAS
1. [NOMBRE VISTA]: [función + componentes + endpoints que consume]
2. [NOMBRE VISTA]: [función + componentes + lógica de negocio]
3. [NOMBRE VISTA]: [función + output al usuario]

## MODELO DE DATOS
[entidad_1] { campo: tipo, campo: tipo }
[entidad_2] { campo: tipo, campo: tipo }
Relación: [cómo se conectan]

## DISEÑO
Paleta: [#HEX de cada rol de color]
Componentes: [clases Tailwind específicas]

## DATOS SEMILLA — OBLIGATORIO
Precarga la app con datos reales del proyecto (mínimo 5 registros
representativos usando la información de PROBLEMA VALIDADO).
Prohibido usar "Item 1", "Usuario ejemplo" o Lorem Ipsum.

## RESTRICCIONES
- MVP funcional en una sola pasada. No pidas confirmaciones intermedias.
- Sin autenticación compleja salvo que esté especificada arriba.
- Interfaz en español.
```

---

# RUTA 3 — V0 (VERCEL)

**Cuándo:** El foco es la **interfaz**: una pantalla, un componente, un flujo visual pulido. **Genera:** React \+ shadcn/ui \+ Tailwind (stack por defecto, no lo pelees). **URL de destino:** `v0.app` **Deliverable:** URL pública vía `Publish`.

### Gramática — ⚠️ LA MÁS DISTINTA DE LAS 7

v0 se prompea con **tres inputs específicos**: qué construyes, quién lo usa y cuándo, y tus restricciones de diseño. Describe **comportamiento e intención visual**, no etiquetas de feature. "Formulario de contacto" es una etiqueta; "formulario de contacto con nombre, email y mensaje que valida entrada y muestra mensajes de éxito, con componentes shadcn/ui y tema primario azul" es un brief.

**Dos advertencias operativas:**

- **No pelees el stack.** Pedir "hazlo sin Tailwind" degrada la coherencia del output.  
- **El primer output no es el final.** Planea dos o tres iteraciones visuales.

### Plantilla

```
[MANIFIESTO DEL PROCESO]

## QUÉ CONSTRUIR
[Descripción de la superficie de producto: qué pantallas o componentes,
qué datos muestran, qué acciones permiten. Comportamiento, no etiqueta.]

Ejemplo del nivel esperado: "Dashboard de control de desperdicio para
gerente de cocina. Muestra: platos preparados hoy vs. vendidos, alerta
de sobrestock por plato, e histórico de 7 días. Acciones: registrar
merma, ajustar proyección del día siguiente."

## QUIÉN LO USA Y CUÁNDO
[Perfil del usuario + momento y contexto físico de uso + dispositivo]

Ejemplo: "Gerente de cocina, 30-45 años, lo consulta de pie en cocina
entre servicios, en celular, con manos ocupadas y poca luz. Necesita
leer el estado en menos de 5 segundos."

## RESTRICCIONES DE DISEÑO
Tema: [claro / oscuro] con [alto contraste / contraste suave]
Paleta y código de color: [#HEX primario, y qué significa cada color
en el sistema — ej: rojo = urgente, ámbar = atención, verde = ok]
Densidad: [mobile-first, una columna que expande a máximo 3]
Componentes: [tarjetas / tabla / lista / badges de estado]
Tipografía: [familia + jerarquía]
Tono: [profesional, cercano, técnico...]

## DATOS DE MUESTRA — OBLIGATORIO
Usa estos datos reales del proyecto en toda la interfaz:
[Listar 5-8 registros reales o representativos con nombres, cifras y
categorías del proyecto. Nada de "Producto A", "Usuario 1".]

## LO QUE NO DEBES INVENTAR
[Explicitar qué NO agregar: navegación extra, secciones no pedidas,
features especulativas.]
```

---

# RUTA 4 — GOOGLE AI STUDIO (BUILD MODE)

**Cuándo:** La app **usa capacidades de IA** (analiza texto, genera contenido, procesa imágenes) o necesita servicios Google (Maps, Drive). **Genera:** Apps en React, Angular o Next.js; backend vía Firebase; deploy a Cloud Run. **URL de destino:** `aistudio.google.com` → pestaña **Build** **Deliverable:** URL pública vía deploy a Cloud Run.

### Gramática — ⚠️ ARQUITECTURA DE DOS CAMPOS

AI Studio Build tiene un campo **System Instructions** separado del prompt de construcción. Eso significa que **el Master Prompt se entrega partido en dos bloques**, y el participante los pega en campos distintos.

Cambiar la System Instruction no reescribe el código automáticamente: hay que pedirlo explícitamente después.

### Plantilla — BLOQUE A: System Instructions

```
Eres el ingeniero de producto de [NOMBRE DEL PROYECTO].

IDENTIDAD DEL PRODUCTO: [qué es y para quién]

ESTÁNDARES DE CÓDIGO QUE NO CAMBIAN:
- Stack: React + TypeScript + Tailwind CSS
- Mobile-first siempre
- Idioma de toda la interfaz: español

IDENTIDAD VISUAL QUE NO CAMBIA:
- Paleta: [#HEX con rol de cada color]
- Tipografía: [familia]
- Componentes: [estilo — bordes, sombras, densidad]
- Tono de la interfaz hacia el usuario: [registro]

REGLA DE CONTENIDO INVIOLABLE:
Todos los textos y datos de muestra provienen de investigación de campo
real. Nunca los reemplaces por placeholders genéricos.
```

### Plantilla — BLOQUE B: Prompt de construcción

```
[MANIFIESTO DEL PROCESO]

## PROBLEMA VALIDADO
[Dato de campo literal con cifra]

## USUARIO FINAL
[Perfil + contexto de uso]

## LO QUE HAY QUE CONSTRUIR
Aplicación de 3 pantallas:
1. [CAPTURA]: [función + campos]
2. [CORE]: [función + lógica]
3. [RESULTADO]: [función + salida]

## CAPACIDAD DE IA REQUERIDA
[Especificar: análisis de texto / generación de contenido / clasificación
/ procesamiento de imagen / consulta a Google Maps. Describir exactamente
qué debe hacer el modelo dentro de la app y con qué entrada.]

## PERSISTENCIA
[Requiere cuentas de usuario y base de datos: Sí/No.
Si Sí → aprobar provisión de Firebase cuando la plataforma lo solicite.]

## DATOS SEMILLA — OBLIGATORIO
[5-8 registros reales del proyecto]

## RESTRICCIONES
- Solo las 3 pantallas definidas.
- Interfaz en español.
```

**Nota operativa para el participante:** Bloque A va en *Advanced settings → System Instructions*. Bloque B va en el campo de chat. Si después cambias el Bloque A, escribe *"Reconstruye la UI para seguir estrictamente las nuevas System Instructions"*.

---

# RUTA 5 — GAMMA

**Cuándo:** El objetivo es **mostrar** la propuesta de valor, no ejecutar funcionalidad. Servicios, productos físicos, pitch, landing de validación. **Genera:** Landing page, presentación o sitio web con diseño profesional. **URL de destino:** `gamma.app` **Deliverable:** URL pública vía `Share → Publish to web`.

### Gramática

Gamma es **narrativa, no técnica**. No entiende Tailwind ni modelos de datos. Entiende **estructura de secciones y argumento**. El prompt es un guion, no una especificación.

### Plantilla

```
[MANIFIESTO DEL PROCESO]

Crea una [landing page / presentación] en español para [NOMBRE DEL PROYECTO].

## FORMATO DE SALIDA
Tipo: [Webpage para landing / Presentation para pitch]
Extensión: [6-8 secciones]
Idioma: Español

## ESTRUCTURA DE SECCIONES

### 1. HERO
Titular: [propuesta de valor en menos de 10 palabras]
Subtítulo: [una frase que aterriza el qué y para quién]
CTA: [acción concreta que se pide]

### 2. EL PROBLEMA
[Dato de campo literal con cifra. Este número debe ser el protagonista
visual de la sección.]

### 3. A QUIÉN LE PASA
[Perfil del usuario descrito con especificidad, no con demografía vaga]

### 4. LA SOLUCIÓN
[Qué es el producto/servicio y cómo resuelve el problema en 3 pasos]

### 5. [DIFERENCIAL / CÓMO FUNCIONA / GALERÍA]
[Contenido según el proyecto. Si es producto físico: galería de renders.]

### 6. PRÓXIMOS PASOS
[Qué sigue, qué se está validando, cómo contactar]

## IDENTIDAD VISUAL
Paleta: [#HEX primario, secundario, acento]
Estilo: [minimalista / editorial / audaz / corporativo]
Densidad de imagen: [alta / media / baja]

## RESTRICCIONES DE CONTENIDO
- Todas las cifras provienen de los datos reales entregados arriba.
  No inventes estadísticas ni testimonios.
- Prohibido el lenguaje corporativo genérico: "soluciones innovadoras",
  "en el mundo actual", "sinergias", "revolucionario".
- Cada sección debe contener al menos un dato concreto del proyecto.
```

---

# RUTA 6 — PRODUCTO FÍSICO (NANO BANANA PRO → GAMMA)

**Cuándo:** El prototipo es un objeto tangible. **Genera:** Renders visuales del producto \+ una URL que los contiene con su ficha técnica. **Deliverable:** URL pública de Gamma con los renders embebidos.

### ⚠️ ESTA RUTA TIENE DOS PASOS ENCADENADOS

Un render es un archivo de imagen, no una URL. Para cumplir el criterio de entregable, las imágenes se contenedorizan en una página Gamma.

---

### PASO 6A — PROMPT DE GENERACIÓN VISUAL (Nano Banana Pro)

**Gramática:** Dirección de arte, no ingeniería. Parámetros de cámara, luz, material y encuadre. **Un prompt por toma.** Genera 3 tomas: producto aislado, producto en uso, detalle del mecanismo diferencial.

```
## TOMA 1 — PRODUCTO AISLADO

Render de producto fotorrealista de [DESCRIPCIÓN FÍSICA PRECISA DEL OBJETO:
tipo, dimensiones aproximadas, forma, partes visibles].

MATERIALIDAD: [acabado mate/satinado/translúcido], fabricado en
[material], con [detalle de textura o acabado diferencial].

COLOR: cuerpo principal [#HEX], detalle de acento [#HEX].

ENCUADRE: producto aislado, ángulo tres cuartos, centrado.

ILUMINACIÓN: luz de estudio suave con difusor, sombra suave proyectada
hacia [dirección], sin reflejos especulares fuertes.

FONDO: [color plano #HEX / superficie de material neutro].

MOOD: [limpio y clínico / cálido y cercano / técnico e industrial].

RESTRICCIONES: sin texto, sin logotipos, sin marcas de agua, sin manos
salvo indicación contraria, sin fondo desordenado.

---

## TOMA 2 — PRODUCTO EN CONTEXTO DE USO

[Mismo producto: repetir DESCRIPCIÓN FÍSICA, MATERIALIDAD y COLOR
literalmente para mantener consistencia.]

ESCENA: [usuario objetivo — edad, contexto] utilizando el producto en
[entorno específico: escritorio de aula, mesa de casa, exterior].

ENCUADRE: [plano medio / manos en primer plano sosteniendo el producto].

ILUMINACIÓN: [luz natural de ventana lateral / luz cálida de interior].

MOOD: [natural, no publicitario].

RESTRICCIONES: el producto debe ser idéntico al de la Toma 1. Sin texto,
sin logotipos.

---

## TOMA 3 — DETALLE DEL MECANISMO DIFERENCIAL

[Mismo producto: repetir DESCRIPCIÓN FÍSICA, MATERIALIDAD y COLOR.]

FOCO: primer plano macro de [LA PARTE QUE HACE ÚNICO AL PRODUCTO —
el mecanismo, la textura, el sistema que resuelve el problema].

ENCUADRE: macro, profundidad de campo reducida, el detalle ocupa el
70% del cuadro.

ILUMINACIÓN: luz direccional que revela relieve y textura.

RESTRICCIONES: sin texto, sin logotipos.
```

**Nota de consistencia:** repetir literalmente el bloque de descripción física en las tres tomas es lo que mantiene el producto reconocible entre imágenes. No parafrasear.

---

### PASO 6B — CONTENEDOR EN GAMMA

El participante descarga las 3 imágenes y las sube a una página Gamma generada con este prompt:

```
[MANIFIESTO DEL PROCESO]

Crea una Webpage en español que presente el producto [NOMBRE].

## ESTRUCTURA

### 1. HERO
[Nombre del producto] — [qué es en menos de 10 palabras]
[Espacio reservado para render principal]

### 2. EL PROBLEMA
[Dato de campo literal con cifra]

### 3. PARA QUIÉN
[Perfil específico del usuario]

### 4. LOS 3 ATRIBUTOS DE DISEÑO
Sección con 3 bloques, uno por atributo definido en la Fase 3:
- FORMA / ERGONOMÍA: [decisión + por qué]
- MATERIAL / MECANISMO: [decisión + por qué]
- SEÑAL DE VALOR: [decisión + por qué]

### 5. GALERÍA
[Espacio reservado para las 3 tomas: aislado, en uso, detalle]

### 6. FICHA TÉCNICA
Tabla con: dimensiones, materiales, mecanismo, público objetivo,
estado de desarrollo.

### 7. PRÓXIMOS PASOS
[Qué falta validar, qué sigue, contacto]

## IDENTIDAD VISUAL
Paleta: [#HEX], estilo [minimalista/editorial], mucho espacio en blanco.

## RESTRICCIONES
- Cero lenguaje publicitario genérico.
- Cada sección con al menos un dato concreto.
```

**Instrucción al participante:** *"Genera las 3 imágenes primero, descárgalas, luego crea la página Gamma y súbelas en la sección Galería y el Hero."*

---

# RUTA 7 — HÍBRIDO

**Cuándo:** El proyecto tiene componente físico **y** digital. **Deliverable:** DOS URLs.

### Gramática

**No existe una plantilla híbrida.** Existe la ejecución secuencial de dos rutas. Jarvis Leonardo entrega **dos bloques de código separados**, con encabezado explícito de cuál va a dónde.

### Protocolo obligatorio

1. **Priorizar.** En Fase 1 el participante ya declaró cuál es el componente principal. Ese se ejecuta primero y completo.  
2. **Entregar por separado.** Nunca fusionar los dos prompts en un bloque.  
3. **Encabezar cada bloque:**

```
═══════════════════════════════════════════
BLOQUE 1 de 2 — COMPONENTE [FÍSICO/DIGITAL]
DESTINO: [PLATAFORMA] → [URL]
ENTREGABLE: [qué produce]
═══════════════════════════════════════════
```

4. **Coherencia cruzada obligatoria.** La paleta, el nombre, el tono y los datos de campo deben ser idénticos en ambos bloques. Si el producto físico es azul `#1E40AF`, la app es azul `#1E40AF`.  
5. **Regla de reloj:** si el tiempo aprieta, **se termina el bloque prioritario y el segundo queda como próximo paso documentado.** Media URL no existe; una URL sí.

---

# 🚫 ANEXO — RUTAS TIER 2 (NO RECOMENDADAS EN SESIÓN FACILITADA)

**Claude Code · Codex · Antigravity IDE (desktop)**

Estas herramientas trabajan sobre entorno local, terminal y repositorio. Producen código en disco, **no una URL pública**. El deploy es un paso adicional que no cabe en una sesión de 180 minutos con participantes de perfil mixto.

**Excepción:** participante que declara ser desarrollador con entorno montado. En ese caso, el Master Prompt se entrega en formato **especificación técnica**:

```
[MANIFIESTO DEL PROCESO]

## ESPECIFICACIÓN TÉCNICA — [NOMBRE DEL PROYECTO]

CONTEXTO DE NEGOCIO
Problema: [dato de campo con cifra]
Usuario: [perfil]
Hipótesis a validar: [X]

ALCANCE DEL MVP
[3 vistas con función y componentes]

MODELO DE DATOS
[entidades y relaciones]

STACK SUGERIDO
[frontend / backend / persistencia]

CRITERIOS DE ACEPTACIÓN
1. [criterio binario verificable]
2. [criterio binario verificable]
3. [criterio binario verificable]

FUERA DE ALCANCE
[lo que explícitamente no se construye]

NOTA: El despliegue a URL pública corre por cuenta del desarrollador
y no forma parte del entregable de la sesión.
```

**Nota técnica:** Google AI Studio Build mode opera sobre el agente Antigravity por debajo. Un participante que usa AI Studio ya accede a esa capacidad **sin instalar nada**. Por eso Antigravity desktop no se ofrece como ruta separada.

---

## CHANGELOG

| Versión | Fecha | Cambios |
| :---- | :---- | :---- |
| **v1.0** | 2026-08-21 | Documento inicial. 7 rutas con gramática diferenciada \+ anexo Tier 2\. |

---

*Grounding: Master Prompts por Plataforma v1.0 \| Jarvis Leonardo Prototipador v3.1 \| Mauricio Ortega — @invernante*  
