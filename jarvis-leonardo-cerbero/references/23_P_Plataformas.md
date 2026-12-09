# GROUNDING: INVESTIGACIÓN DE PLATAFORMAS DE VIBE CODING v3.1

> **Versión:** 3.1 \| **Fecha:** 21 de agosto de 2026 **Autoría:** Edgar Mauricio Ortega Díaz — @invernante **Reemplaza a:** `05_Grounding_Investigacion_Plataformas_Vibe_Coding.md` (v2.1, 3 plataformas) **Metodología:** Modelo de Charla v2.1 — Anti-Slop Protocol

---

## ⚠️ EL CRITERIO QUE ORDENA ESTA MATRIZ

El entregable de toda sesión es **una URL pública funcional**. Con ese filtro, las herramientas del mercado se parten en dos categorías incompatibles:

| Tier | Definición | Uso en sesión facilitada |
| :---- | :---- | :---- |
| **TIER 1** | Prompt → URL sin instalar nada | ✅ Recomendadas |
| **TIER 2** | Requieren entorno local \+ paso de deploy separado | ⚠️ Solo desarrolladores con entorno montado |

Meter Tier 2 en un taller de 180 minutos con participantes de perfil mixto **garantiza que alguien se vaya sin URL**. Esa es la razón operativa del filtro, no una preferencia estética.

---

# TIER 1 — LAS 6 PLATAFORMAS DE SESIÓN

---

## 1\. LOVABLE — `lovable.dev`

**Qué genera:** Aplicaciones web full-stack en React con Supabase integrado (base de datos y autenticación reales).

**Fortaleza diferencial:** Los prototipos no son "pantallas bonitas" — son aplicaciones con usuarios registrados, datos guardados y lógica de negocio funcionando.

**Tipos de prototipo:**

- Apps con autenticación (login, registro, perfiles)  
- Dashboards de control  
- Marketplaces (conexión oferta-demanda)  
- Apps de gamificación (puntos, badges, retos)  
- Plataformas SaaS  
- Formularios inteligentes con flujos condicionales

**Gramática del prompt:** Brief de producto largo y narrativo. Tolera y premia la descripción completa en la primera pasada.

**Deploy:** Botón `Publish` → URL pública inmediata.

**Plan gratuito:** Sí, con créditos limitados.

**Cuándo elegirla:** El usuario se registra, guarda datos o vuelve después.

---

## 2\. BOLT — `bolt.new`

**Qué genera:** Proyectos full-stack (React, Vue, Node) ejecutados en tiempo real dentro del navegador. Creado por StackBlitz.

**Fortaleza diferencial:** Entorno de desarrollo completo en el browser. Permite editar código directamente, agregar paquetes npm y exportar a GitHub.

**Tipos de prototipo:**

- Apps full-stack con frontend y backend  
- APIs REST y GraphQL funcionales  
- Chatbots y asistentes con IA  
- Dashboards de datos en tiempo real  
- Sistemas de gestión (inventarios, reservas, reportes)

**Gramática del prompt:** Más técnica que Lovable. Premia nombrar el stack, el modelo de datos y el flujo entrada→proceso→salida.

**Deploy:** Botón `Deploy` → URL en Netlify o similar.

**Plan gratuito:** Sí, con tokens limitados.

**Cuándo elegirla:** Hay backend, APIs o lógica conversacional.

---

## 3\. V0 (VERCEL) — `v0.app`

**Qué genera:** Interfaces en React con shadcn/ui y Tailwind CSS por defecto. Con un solo prompt se puede ir de idea a app desplegada con UI, contenido, backend y lógica.

**Fortaleza diferencial:** Es el generador de UI más enfocado: componentes, páginas y layouts construidos sobre React, shadcn/ui y Tailwind. Cuando el valor del prototipo está en cómo se ve y se siente una pantalla, v0 gana.

**⚠️ Gramática distinta a las demás.** Los mejores prompts incluyen tres inputs centrales: **qué construyes**, **quién lo usa y cuándo**, y **tus restricciones de diseño**. Los prompts que describen comportamiento e intención visual superan a los que describen una etiqueta de feature.

**Dos advertencias operativas verificadas:**

- No pelees el stack por defecto: pedirle que construya sin Tailwind es posible, pero se pierde la coherencia que hace bueno el output.  
- No trates el primer output como final: planea dos o tres iteraciones.

**Detalle útil:** Tiene selector de modelo (v0 Max, v0 Mini, Auto) y un botón "Enhance prompt" que expande lo escrito antes de que el agente actúe. Las iteraciones quedan versionadas y se puede volver a cualquier versión anterior.

**Deploy:** `Publish` → despliegue real en Vercel.

**Plan gratuito:** Sí, con créditos limitados.

**Cuándo elegirla:** El foco es la interfaz, no el backend.

---

## 4\. GOOGLE AI STUDIO (BUILD MODE) — `aistudio.google.com`

**Qué genera:** Apps con React, Angular o Next.js, con bases de datos y almacenamiento seguro de claves de API. Deploy a Cloud Run.

**Fortaleza diferencial:** Acceso nativo a las capacidades de Gemini. Si la app necesita analizar, generar, clasificar o consultar Google Maps, aquí no hay que integrar nada — ya está.

**⚠️ Arquitectura de dos campos.** Tiene un campo de System Instructions separado, que es el lugar para definir estándares de código, convenciones de nombres o una persona visual que no debe cambiar. Advertencia crítica: cambiar la System Instruction no reescribe el código automáticamente — hay que pedirle explícitamente que reconstruya la UI siguiendo las nuevas instrucciones.

**Por eso el Master Prompt de esta ruta se entrega en DOS bloques.**

**Otro detalle operativo:** tiene botón de dictado por voz para describir lo que se quiere construir — útil para participantes que piensan mejor hablando.

**Nota de arquitectura:** Build mode opera sobre el agente de coding Antigravity, que aplica ediciones a través de un proyecto multi-archivo mientras el panel de preview renderiza el resultado. Quien usa AI Studio ya accede a Antigravity **sin instalar nada**.

**Deploy:** Un clic a Cloud Run → URL pública.

**Plan gratuito:** Sí, con cuenta Google.

**Cuándo elegirla:** La app necesita que una IA analice o genere algo.

---

## 5\. GAMMA — `gamma.app`

**Qué genera:** Landing pages, presentaciones y sitios web con diseño profesional a partir de texto.

**Fortaleza diferencial:** La más accesible de todas. Cero conocimiento técnico. Resultados visualmente sólidos en minutos. Soporta embeds de video, formularios, mapas y galerías.

**Tipos de prototipo:**

- Landing pages de producto o servicio  
- Pitch decks  
- Portafolios y catálogos  
- One-pagers de propuesta  
- Sitios informativos  
- **Contenedor de renders de producto físico** (Ruta 6\)

**Gramática del prompt:** Narrativa, no técnica. Es un guion de secciones, no una especificación.

**Deploy:** `Share → Publish to web` → URL inmediata.

**Plan gratuito:** Sí, con créditos iniciales.

**Cuándo elegirla:** Hay que **mostrar** la propuesta, no ejecutarla. **También es la red de seguridad universal del taller.**

---

## 6\. NANO BANANA PRO (generación de imagen) → GAMMA

**Qué genera:** Renders fotorrealistas de producto a partir de descripción textual.

**⚠️ No produce URL.** Produce archivos de imagen. Por eso esta ruta tiene dos pasos: generar renders → contenedorizarlos en una página Gamma con la ficha técnica.

**Gramática del prompt:** Dirección de arte. Parámetros de encuadre, iluminación, materialidad, ángulo y mood. **Un prompt por toma**, con el bloque de descripción física repetido literalmente entre tomas para mantener consistencia del objeto.

**Deliverable final:** URL de Gamma con las 3 tomas (producto aislado, en uso, detalle del mecanismo) \+ los 3 atributos de diseño \+ ficha técnica.

**Cuándo elegirla:** El prototipo es un objeto tangible.

---

# TIER 2 — FUERA DE SESIÓN FACILITADA

## Claude Code (Anthropic) · Codex (OpenAI) · Antigravity IDE (Google)

**Por qué quedan fuera del taller:**

Estas herramientas son **agentes de desarrollo sobre entorno local**. Trabajan contra un repositorio, con terminal, y producen código en disco. Llegar a URL pública exige un paso de deploy adicional (hosting, configuración, dominio) que no cabe en 180 minutos con participantes de perfil mixto.

**Sobre Antigravity específicamente:** no es un CLI de terminal — es una aplicación IDE que hay que descargar e instalar. La configuración inicial pide elegir modo de desarrollo (agent-driven, review-driven o agent-assisted), política de terminal, e iniciar sesión con cuenta Google. Es un IDE que ejecuta tareas de coding multi-paso de forma autónoma, donde el desarrollador supervisa, verifica y guía. Es una herramienta excelente **para desarrolladores**, y una trampa de tiempo en un taller de prototipado.

**Excepción admitida:** participante que declara ser desarrollador con entorno ya montado. Recibe el Master Prompt en formato **especificación técnica** (ver archivo 07, anexo Tier 2), y su despliegue no cuenta contra el reloj del taller.

---

# 📊 TABLA COMPARATIVA — TIER 1

| Plataforma | Genera | Gramática del prompt | Deploy | Elegir cuando |
| :---- | :---- | :---- | :---- | :---- |
| **Lovable** | React \+ Supabase | Brief de producto largo | `Publish` | Hay usuarios, datos, historial |
| **Bolt** | Full-stack en browser | Especificación técnica de stack y flujo | `Deploy` → Netlify | Hay backend, API o bot |
| **v0** | UI React \+ shadcn/ui | 3 inputs: qué / quién y cuándo / restricciones visuales | `Publish` → Vercel | El valor está en la interfaz |
| **Google AI Studio** | React/Angular/Next \+ Firebase | **Dos bloques**: System Instructions \+ prompt | Cloud Run | La app usa IA para analizar o generar |
| **Gamma** | Landing / presentación | Guion narrativo de secciones | `Share → Publish` | Hay que mostrar, no ejecutar |
| **Nano Banana → Gamma** | Renders \+ página contenedora | Dirección de arte \+ guion narrativo | `Share → Publish` | El prototipo es un objeto físico |

---

# 🧭 ÁRBOL DE DECISIÓN OPERATIVO

```
¿El prototipo es un objeto tangible?
├── SÍ ──► ¿Además tiene capa digital?
│          ├── SÍ ──► RUTA 7: HÍBRIDO (Nano Banana→Gamma + ruta digital)
│          └── NO ──► RUTA 6: Nano Banana Pro → Gamma
│
└── NO ──► ¿Necesita ejecutar funcionalidad o solo mostrar la propuesta?
           │
           ├── SOLO MOSTRAR ──► RUTA 5: Gamma
           │
           └── EJECUTAR ──► ¿La app necesita que una IA analice o genere algo?
                             │
                             ├── SÍ ──► RUTA 4: Google AI Studio
                             │
                             └── NO ──► ¿Hay backend, API o bot conversacional?
                                        │
                                        ├── SÍ ──► RUTA 2: Bolt
                                        │
                                        └── NO ──► ¿Alguien se registra o guarda datos?
                                                   │
                                                   ├── SÍ ──► RUTA 1: Lovable
                                                   └── NO ──► RUTA 3: v0
```

**Regla de escape:** si el reloj se agota y no hay nada navegable → **Gamma**. Toda la inteligencia de las Fases 1-4 sirve igual, y garantiza URL.

---

# 🔧 NOTAS OPERATIVAS PARA EL TALLER

### Antes de la sesión

1. Crear cuenta en la plataforma probable **antes** del día del taller. Hacerlo en vivo quema minutos.  
2. Tener a mano los datos de validación (encuestas, entrevistas, observaciones).  
3. Redactar un borrador de descripción del proyecto en 3 frases.

### Durante

- **Regla 1:** Nunca describir el proyecto en una sola frase. La especificidad del prompt determina la calidad del output.  
- **Regla 2:** Incluir siempre datos reales. *"El 70% de los encuestados dijo que…"* vence a *"muchos usuarios tienen este problema"*.  
- **Regla 3:** Si el primer resultado no convence, **no borrar y empezar de cero**. Usar el chat para ajustes incrementales — o volver a Jarvis para un prompt quirúrgico.  
- **Regla 4:** El objetivo es una URL activa. No tiene que ser perfecta; tiene que existir.

### Si algo falla

- **Error de compilación:** pegar el error en el chat de la misma plataforma y pedir que lo resuelva. Dos intentos. Si no, escalar a Jarvis.  
- **Créditos agotados:** cambiar al correo de otro miembro del equipo.  
- **La plataforma no da lo que se necesita:** migrar a Gamma como respaldo.

---

## CHANGELOG

| Versión | Fecha | Cambios |
| :---- | :---- | :---- |
| **v3.1** | 2026-08-21 | Expansión de 3 a 6 plataformas Tier 1 (+ v0, Google AI Studio, Nano Banana Pro). Introducción del criterio Tier 1 / Tier 2\. Gramática de prompt documentada por plataforma con fuentes verificadas. Árbol de decisión de 7 rutas. Eliminación de la tabla de 40 proyectos de una universidad (movida a contexto de despliegue específico). |
| v2.1 | 2026-02 | 3 plataformas (Lovable, Bolt, Gamma) \+ tabla de 40 proyectos de una universidad. |

---

*Grounding: Investigación de Plataformas v3.1 \| Jarvis Leonardo Prototipador v3.1 \| Mauricio Ortega — @invernante*  
