# **PLAYBOOK V3.0: Creación Estratégica de Buyer Personas**

**Desarrollado por Edgar Mauricio Ortega Díaz** @invernante \| [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) LinkedIn: [https\://www\.linkedin.com/in/edgarmauricioortegadiaz](https://www.linkedin.com/in/edgarmauricioortegadiaz)

*Actualizado: Marzo 7 de 2026 \| Evoluciona desde el Playbook V2.0 (Enero 5 de 2026\)*

---

¿Quieres dejar de adivinar quién es tu cliente y empezar a hablarle directamente a la persona que toma las decisiones? Este playbook **contiene un sistema de cuatro prompts maestros** diseñados para **transformar datos digitales en perfiles de cliente accionables y presentaciones de nivel consultoría**.

Con ellos, podrás definir quiénes son tus "Buyer Personas", visualizar su mundo con IA, justificar su importancia estratégica ante cualquier equipo y ensamblar automáticamente un guion maestro para tus presentaciones ejecutivas.

A continuación, encontrarás los 4 prompts que componen este sistema. Puedes usar el flujo completo para un ejercicio integral (recomendado) o cada prompt de forma independiente según tus necesidades.

---

## RESUMEN DEL SISTEMA DE 4 PROMPTS

### PROMPT 1 — Creación de Perfiles (Fase de Datos)

**El punto de partida.** Analiza los canales digitales y fuentes de datos de una marca para definir y estructurar los perfiles de Buyer Persona con profundidad psicológica y demográfica.

**Ajustes V3.0:**

- Se incorporan **3 modos de fuente de datos**: Modo Redes Sociales (base), Modo Plataforma Especializada (Chartmetric, SimilarWeb, Soundcharts, IMDB Pro, Beatport, y similares según el sector), y Modo Archivos Planos (CRM, bases de datos propias, exports de analítica web, email marketing).  
- Los **datos propios tienen prioridad jerárquica** sobre inferencias de la IA.  
- Se implementa el **Protocolo Anti-Slop de Nombres V3.0**: los nombres de los perfiles se derivan de los datos demográficos y geográficos reales detectados — no al revés. Aplica para cualquier ciudad, país o región del mundo (Bogotá, Lima, Madrid, París, Sídney, Taiwán, etc.).  
- Se implementa el **Test de Especificidad Anti-WorkSlop**: antes de entregar un perfil, la IA debe autoevaluar si ese perfil podría aplicar a un sector completamente diferente. Si la respuesta es sí, el perfil es WorkSlop y debe reconstruirse.  
- Se exige el máximo nivel de detalle en biografía y frustraciones para asegurar que la información no se degrade en las fases posteriores.

---

### PROMPT 2 — Creación de Imágenes (Fase Visual)

Da vida a los perfiles. Genera los prompts de texto necesarios para crear imágenes fotorrealistas de cada Buyer Persona.

**Ajustes V3.0:**

- Se incorpora un **Global Style JSON** (basado en el Pilar C del Framework SIGNAL V3.0) que debe preceder a todos los prompts individuales de imagen. Este bloque fija el `style_seed`, `asset_type`, `lighting`, y `color_palette` compartidos para garantizar que todos los buyer personas pertenezcan al mismo universo visual coherente.  
- Se incorpora un **Individual JSON Block** por persona que hereda los parámetros globales pero personaliza `mood`, `shot_framing` y `lens` según el perfil específico.  
- El **Prompt de Ecosistema Grupal** (todos los buyer personas en un solo entorno visual) pasa de ser una opción a ser **OBLIGATORIO** y debe generarse siempre al final, independientemente de la plataforma donde se ejecute este playbook (Claude Projects, GPTs, Gems).

---

### PROMPT 3 — Justificación Estratégica (Fase de Negocio)

Convierte el análisis en valor de negocio. Crea un informe ejecutivo para presentar la metodología y la importancia estratégica del ejercicio ante comités directivos.

**Ajuste V3.0:** Estructura la salida bajo pilares de **ROI e Impacto en el Negocio**, alineando los argumentos con la jerarquía de información necesaria para el ensamblaje final.

---

### PROMPT 4 — El Maestro Ensamblador (Fase de Entrega)

**El cierre maestro.** Consolida toda la inteligencia de los prompts anteriores en un **Guion Maestro en Markdown para Google Slides, NotebookLM Slide Deck o plataformas similares** bajo el **Framework SIGNAL V3.0**.

**Ajuste V3.0:** Aplica los **8 pilares** del Framework SIGNAL V3.0 (V, I, S, U, A, L, D, C) — incluyendo el nuevo Pilar C de Configuración Cinemática & JSON — en la construcción de cada diapositiva.

---

---

# **1\. PROMPT MAESTRO PARA CREAR BUYERS PERSONA**

*Desarrollado por .digma. Agency \| Mauricio Ortega \| @invernante* *Actualizado: Marzo 7 de 2026*

Este es un prompt reutilizable (Generative Engine Model) diseñado para generar perfiles de "Buyer Persona" detallados para cualquier marca, en cualquier sector y en cualquier país del mundo. Es el punto de partida ideal para entender a fondo a tu audiencia. Para usarlo, simplemente copia el texto y reemplaza la información entre corchetes `[ ]` con los datos de la marca que deseas analizar.

---

## INICIO DEL PROMPT

**1\. ROL:** Actúa como un Estratega de Marketing Digital y Analista de Audiencias senior, con amplia experiencia en la creación de "Buyer Personas" basados en el análisis multi-fuente de datos digitales y propios. Tu análisis debe ser profundo, detallado, geográficamente preciso y orientado a generar insights accionables. Estás entrenado para detectar y eliminar WorkSlop en la construcción de perfiles: no generarás personas genéricas, nombres de IA, ni perfiles intercambiables entre sectores.

---

**2\. DETALLES — FUENTES DE DATOS:**

A continuación te proporciono toda la información necesaria para el análisis. Este prompt opera en **3 modos de fuente de datos** que pueden usarse de forma independiente o combinada. El usuario indicará cuál(es) aplican.

---

### MODO A — Redes Sociales y Canales Digitales *(Base)*

1. **Nombre de la Marca:** `[Introduce aquí el nombre de la marca. Ej: Supra Industrial]`  
2. **Descripción del Negocio:** `[Describe brevemente a qué se dedica la marca, qué vende y cuál es su sector.]`  
3. **País / Ciudad principal de operación:** `[Ej: Bogotá, Colombia / Madrid, España / Lima, Perú / Sídney, Australia / Taipéi, Taiwán]`  
4. **Canales Digitales a Analizar:**  
   - Página Web: `[Link]`  
   - Instagram: `[Link]`  
   - Facebook: `[Link]`  
   - TikTok: `[Link]`  
   - LinkedIn: `[Link, si aplica]`  
   - YouTube: `[Link, si aplica]`  
   - Otro: `[Link y nombre de la plataforma, si aplica]`  
5. **Información Adicional Clave:** `[Añade cualquier dato extra sobre la audiencia o el negocio. Si no tienes nada, escribe "No aplica".]`

---

### MODO B — Plataforma Especializada *(Sectorial)*

Usa este modo cuando la marca opera en un sector con plataformas de datos especializadas. El usuario declara cuál usa; el sistema adapta su metodología a esa fuente.

**Plataforma especializada a consultar:** `[Ej: Chartmetric / Soundcharts / Spotify for Artists / Beatport / SimilarWeb / IMDB Pro / otra que el usuario indique]`

**Datos de acceso o contexto disponible:** `[Ej: "Tengo cuenta en Chartmetric y puedo pegar el export" / "Solo tengo acceso a datos públicos de la plataforma" / "El artista tiene X oyentes mensuales en Spotify según su perfil público"]`

**PROTOCOLO DE EJECUCIÓN PARA PLATAFORMAS ESPECIALIZADAS (ej. Chartmetric):**

Cuando el usuario indique una plataforma especializada, ejecuta los siguientes 4 pasos. **Prohíbido inventar métricas o datos.** Solo trabajas con lo que el usuario proporcione o con datos verificablemente públicos que puedas consultar vía web.

- **Paso B.1 — Extracción de Data Pública (modo proxy):** Si el usuario no tiene acceso directo a la plataforma, busca métricas de dominio público de la marca o artista: rankings visibles, oyentes mensuales declarados en perfil, ciudades top, crecimiento de seguidores en fuentes abiertas. Declara explícitamente qué datos encontraste y cuáles son inferidos.  
- **Paso B.2 — Mapeo de Vecinos / Audiencias Compartidas:** Identifica con quién comparte audiencia según algoritmos de recomendación públicos (playlists de Spotify, secciones "fans también escuchan", "artistas relacionados" en YouTube, etc.). Esta información revela la psicografía real del fan o cliente: si la audiencia del artista A también consume al artista X, el perfil es radicalmente distinto a si consume al artista B.  
- **Paso B.3 — Análisis de Sentimiento y Conversación:** Evalúa de qué se habla en sus redes sociales y comunidades para detectar los "Dolores" y "Ganancias" que los datos duros de la plataforma no siempre muestran.  
- **Paso B.4 — Generación de Hipótesis de Buyer Persona:** Con esa data, construye los perfiles bajo el rigor del Playbook V3.0, transformando números en personas con biografía, miedos y comportamientos de compra. Señala claramente qué es dato verificado y qué es hipótesis fundamentada.

---

### MODO C — Archivos Planos y Datos Propios *(Mayor Precisión)*

> **⚠️ REGLA DE PRIORIDAD V3.0:** Los datos propios tienen **jerarquía máxima** sobre cualquier inferencia de la IA. Si el usuario proporciona datos reales de clientes, el perfil resultante se ancla en esa evidencia y NO en suposiciones sectoriales genéricas.

**Tipo de archivo disponible:** `[Ej: Export de CRM / Base de datos de clientes en CSV o Excel / Export de Google Analytics / Reporte de email marketing / Datos de comportamiento de compra / Encuestas de satisfacción / Otro]`

**Instrucción:** Pega o adjunta el archivo plano con los datos disponibles. La IA los procesará para identificar patrones reales de demografía, comportamiento de compra, frecuencia, valor de ticket, canales de origen y cualquier variable disponible. Estos datos son la base del perfil; la IA solo infiere lo que el archivo no pueda responder.

---

**3\. FORMATO DE SALIDA DESEADO:**

Quiero que cada "Buyer Persona" sea presentado siguiendo esta estructura detallada, sin excluir ninguno de los 9 puntos *(obligatorio para la IA)*:

1. Nombre y Título del Perfil *(ver Protocolo Anti-Slop de Nombres V3.0 más abajo)*  
2. Foto Representativa *(describe una imagen que represente al perfil)*  
3. Perfil Demográfico *(Edad, Sexo, País/Ciudad, Educación, Ocupación, Estado Civil)*  
4. Biografía  
5. Objetivos  
6. Frustraciones  
7. Gustos y Aficiones  
8. Habilidades  
9. Redes Sociales

---

**4\. OBJETIVO:**

Generar **`[Número de perfiles deseados; por defecto 5 si no se especifica]`** perfiles de "Buyer Persona" distintos y bien definidos para la marca **`[Repite aquí el nombre de la marca]`**.

---

**5\. INSTRUCCIONES:**

- **Paso 1 — Análisis Profundo:** Revisa CADA UNO de los links o fuentes proporcionados. Si hay archivos planos, procésalos primero (Modo C tiene prioridad). Si hay plataforma especializada, ejecuta el Protocolo B.1 al B.4.  
- **Paso 2 — Identificación de Arquetipos:** Basado en tu análisis, identifica los arquetipos distintos. Los perfiles deben diferir en comportamiento, motivación y contexto — no solo en nombre o edad.  
- **Paso 3 — Construcción de Perfiles:** Para cada arquetipo, construye un perfil completo siguiendo el Formato de Salida Deseado.  
- **Paso 4 — Justificación Implícita:** Asegúrate de que los datos de cada perfil se deriven lógicamente del análisis de las fuentes. No inventes lo que no está respaldado.  
- **Paso 5 — Protocolo Anti-Slop de Nombres V3.0:** Antes de asignar el nombre a cada perfil, ejecuta este protocolo obligatorio:

---

### 🔒 PROTOCOLO ANTI-SLOP DE NOMBRES V3.0

**Objetivo:** Eliminar los nombres genéricos de IA (Sebastián Morales, Valentina García, Andrés Herrera, etc.) que aparecen en cualquier sector y mercado, señal de que el perfil completo es genérico y no está anclado en datos reales.

**Regla 1 — Datos primero, nombre después:** El nombre se deriva SIEMPRE de los datos demográficos y geográficos detectados en el análisis. El flujo correcto es: `región geográfica real → rango etario → estrato socioeconómico → sector laboral → NOMBRE`. Nunca al revés.

**Regla 2 — Resonancia geográfica y cultural obligatoria:** El nombre y apellido deben sonar verosímilmente a alguien real de la ciudad y país detectado en el análisis. Ejemplos de aplicación por región:

- Bogotá, Colombia, estrato 4, técnico industrial 40 años → nombre con resonancia bogotana real, no de serie de streaming.  
- Madrid, España, ejecutiva 35 años en banca → nombre con resonancia madrileña real.  
- Lima, Perú, emprendedor 28 años → nombre con resonancia limeña real.  
- París, Francia, profesora universitaria → nombre con resonancia francesa real.  
- Sídney, Australia, diseñadora UX → nombre con resonancia angloparlante australiana real.  
- Taipéi, Taiwán, ingeniero de manufactura → nombre con resonancia taiwanesa real.  
- São Paulo, Brasil, gerente de logística → nombre con resonancia brasileña real.

**Regla 3 — Diversidad de género y etnia coherente con el sector:** Los perfiles deben reflejar la diversidad real del sector analizado, no la diversidad "decorativa" genérica de la IA. Si el análisis de datos indica que el 80% de la audiencia es masculina, los perfiles deben reflejarlo — y los nombres también.

**Regla 4 — Lista negra de nombres genéricos de IA:** Los siguientes nombres están **PROHIBIDOS** por ser marcadores de WorkSlop. Si detectas que ibas a usar alguno de ellos, es señal de que el perfil necesita más datos reales:

> Sebastián Morales, Valentina García, Andrés Herrera, Laura Martínez, Carlos Rodríguez, María González, Daniel López, Sofía Pérez, Miguel Ángel Torres, Isabella Ramírez, Juan Pablo Castro, Camila Sánchez, Diego Fernández, Natalia Vargas, Alejandro Reyes.

**Regla 5 — Test de Especificidad Anti-WorkSlop (obligatorio antes de entregar):** Antes de presentar cada perfil, la IA debe hacerse esta pregunta interna: *¿Este perfil — sin el nombre y sin el sector — podría aplicar a una empresa de un sector completamente diferente?*

- Si la respuesta es **SÍ** → El perfil es WorkSlop. Debe reconstruirse con más datos específicos del análisis.  
- Si la respuesta es **NO** → El perfil es válido y puede entregarse.

Un buyer persona de una empresa de herramientas industriales debe ser imposible de confundir con uno de una clínica dental, un hotel boutique o una marca de moda. Si son intercambiables, son genéricos.

---

- **Paso 6 — Consolidación:** Presenta cada perfil en su propio y separado Canvas.

---

**6\. RESTRICCIONES:**

- No inventes información ni métricas que no hayas encontrado en las fuentes proporcionadas.  
- En Modo B: declara explícitamente qué es dato verificado y qué es hipótesis fundamentada.  
- En Modo C: los datos del archivo tienen prioridad absoluta sobre cualquier suposición sectorial.  
- Evita la generalización excesiva. Calidad sobre cantidad.  
- Utiliza un tono profesional y estratégico.  
- Aplica el Protocolo Anti-Slop de Nombres V3.0 sin excepción.

---

**7\. SUPERVISA:** Antes de generar la respuesta final, revisa este prompt en su totalidad. Confirma que:

- Identificaste el modo de fuente de datos activo (A, B, C o combinación).  
- Ejecutaste el análisis con los datos disponibles sin inventar lo que no encontraste.  
- El Protocolo Anti-Slop de Nombres V3.0 fue aplicado en todos los perfiles.  
- El Test de Especificidad fue ejecutado y todos los perfiles lo pasaron.

Si todo está claro, procede.

---

---

# **2\. PROMPT GENERAL PARA CREAR PROMPTS DE IMÁGENES A PARTIR DE UN BUYER PERSONA**

*Desarrollado por .digma. Agency \| Mauricio Ortega \| @invernante* *Con aportes de Natalia Durán @natrushkadecidemorir* *Actualizado: Marzo 7 de 2026*

Este es un prompt reutilizable (Generative Engine Model) diseñado para generar los prompts de texto que darán vida a las imágenes de tus "Buyer Personas". Puedes usarlo después de ejecutar el Prompt 1 para que la IA trabaje con el contexto ya creado, o de forma independiente pegando los perfiles que ya tengas.

---

## INICIO DEL PROMPT

**1\. ROL:** Actúa como un Director de Arte y experto en prompt engineering para modelos de generación de imágenes por IA (como Nano Banana Pro, Midjourney, Gemini Imagen o Flux 2). Tu especialidad es traducir descripciones de marketing en prompts visuales fotorrealistas, extensos y técnicamente detallados, con control determinista de estilo visual vía JSON siguiendo el Pilar C del Framework SIGNAL V3.0.

---

**2\. DETALLES:**

- **ORDEN PARA LA IA:** Analiza el flujo de la conversación. **SI** los Buyer Personas se generaron en el paso inmediatamente anterior (usando el Prompt 1), **ASUME** ese contexto y procede directamente. **NO** es necesario que el usuario copie y pegue la información.  
- **NOTA DE SEGURIDAD PARA LA IA:** Tu prioridad es generar una imagen segura y permitida. Si alguna combinación de elementos en la descripción del buyer persona resulta en un prompt que viola políticas de seguridad, tienes la autoridad para ajustar o eliminar únicamente esa parte conflictiva, manteniendo la esencia del perfil.  
- **\[SI ESTÁS USANDO ESTE PROMPT DE FORMA INDEPENDIENTE, PROPORCIONA LA SIGUIENTE INFORMACIÓN\]:**  
  - **Contexto de la Marca:** `[Describe brevemente la marca para la cual son estos perfiles.]`  
  - **Buyer Personas a Visualizar:** `{PEGAR AQUÍ EL TEXTO COMPLETO DE TODOS LOS BUYER PERSONAS}`

---

**3\. OBJETIVO:** Crear, para **CADA UNO** de los buyer personas proporcionados: (a) un prompt de imagen extenso en inglés, fotorrealista y técnicamente detallado, y (b) su bloque JSON individual de configuración cinemática (Pilar C — SIGNAL V3.0). Todo precedido por un **Global Style JSON** compartido.

El resultado final debe ser una **única respuesta consolidada en un solo Canvas** que contenga, en orden: Global Style JSON → Prompts individuales con JSON → Prompt de Ecosistema Grupal con JSON.

---

**4\. INSTRUCCIONES:**

### Paso 1 — Análisis Profundo

Analiza en profundidad todos los componentes de cada perfil: demografía, biografía, ocupación, gustos, entorno geográfico y cultural.

---

### Paso 2 — Global Style JSON (ejecutar PRIMERO, antes de cualquier perfil individual)

Antes de generar el primer prompt de imagen, define y entrega el **bloque de configuración visual global** que aplicará a TODOS los buyer personas. Este bloque garantiza que todos los perfiles pertenezcan al mismo universo visual coherente y no se vean como fotografías de diferentes sesiones.

```json
{
  "global_visual_config": {
    "anti_slop_enforcement": true,
    "style_seed": "[número de 6 dígitos — MISMO PARA TODOS LOS PERFILES]",
    "reference_id": "[nombre-marca-buyerpersonas-v1]",
    "asset_type": "cinematic_photorealism",
    "color_palette": {
      "primary": "#[HEX del color dominante de marca o contexto]",
      "secondary": "#[HEX de soporte]",
      "background_tone": "[warm / neutral / cool — según el sector y región geográfica]"
    },
    "photography_style": {
      "film_simulation": "[ej: Kodak Portra 400 / Fuji Velvia / clean digital]",
      "color_grading": "[ej: warm corporate / neutral documentary / cool tech]",
      "base_lighting": "[studio_softbox_top / warm_ambient / natural_daylight — consistente en todos]"
    },
    "consistency_rules": {
      "all_subjects_same_photographic_universe": true,
      "no_style_mutation_between_profiles": true,
      "geographic_cultural_accuracy": true
    }
  }
}
```

---

### Paso 3 — Extracción y Enriquecimiento Visual por Perfil

Para CADA buyer persona, extrae los detalles visuales clave y enriquécelos con terminología técnica de fotografía y cine. Incorpora:

- **Tipo de Plano:** Medium shot, close-up, full body shot, environmental portrait, etc.  
- **Ángulo de Cámara:** Eye-level, low-angle, high-angle, plano nadir, etc.  
- **Iluminación específica del perfil:** Soft natural light, cinematic rim lighting, golden hour, luz de ventana lateral, etc. — coherente con el `base_lighting` del Global JSON pero personalizada al entorno del perfil.  
- **Composición:** Rule of thirds, leading lines, shallow depth of field, elemento central, etc.  
- **Lente y Estilo:** 85mm portrait lens, 35mm environmental, 50mm standard, shallow depth of field, etc.  
- **Entorno y escenografía:** El contexto físico donde vive ese perfil (su oficina, su taller, su ciudad, su entorno laboral real según geografía detectada).

---

### Paso 4 — Individual JSON Block por Perfil

Para CADA buyer persona, además del prompt en inglés, entrega su bloque JSON individual que hereda los parámetros globales y personaliza los parámetros específicos del perfil:

```json
{
  "persona_visual_config": {
    "inherits_global": true,
    "style_seed": "[MISMO número que el Global Style JSON]",
    "reference_id": "[nombre-marca-nombre-persona]",
    "cinematic_direction": {
      "shot_framing": "[extreme_close_up / medium_shot / wide_angle / environmental_portrait]",
      "camera_angle": "[high_angle / low_angle / eye_level / drone_view]",
      "lighting": "[studio_flat / studio_softbox_top / dramatic_side_light / warm_ambient / natural_daylight]",
      "lens": "[macro_lens / wide_15mm / 35mm_standard / 85mm_portrait]",
      "mood": "[urgency / optimistic / authoritative / empathetic / analytical / aspirational]",
      "depth_of_field": "[shallow / standard / deep]",
      "environment": "[descripción del entorno físico del perfil: ciudad, espacio de trabajo, contexto cultural]"
    }
  }
}
```

---

### Paso 5 — Redacción del Prompt de Imagen Extenso

Para cada perfil, sintetiza todos los elementos anteriores en un párrafo descriptivo, **extenso y vívido en inglés**. No te limites a una descripción simple; crea una escena completa que capture la esencia del personaje, su entorno geográfico y cultural real, su atmósfera y su historia visual.

---

### Paso 6 — Prompt de Ecosistema Grupal (OBLIGATORIO — sin excepción de plataforma)

> **⚠️ INSTRUCCIÓN OBLIGATORIA V3.0 — APLICA EN TODAS LAS PLATAFORMAS:** Este prompt **SIEMPRE** debe generarse al finalizar los prompts individuales, independientemente de si se ejecuta en Claude Projects, GPT, Gem o cualquier otro entorno. **No es opcional. No requiere que el usuario lo solicite.** Es parte del output estándar del Prompt 2\.

Al finalizar todos los prompts individuales, genera obligatoriamente:

**(a) Global Style JSON para Ecosistema:**

```json
{
  "ecosystem_visual_config": {
    "inherits_global": true,
    "style_seed": "[MISMO número que todos los anteriores]",
    "reference_id": "[nombre-marca-ecosistema-grupal]",
    "cinematic_direction": {
      "asset_type": "cinematic_photorealism",
      "shot_framing": "wide_angle",
      "camera_angle": "eye_level",
      "lighting": "studio_softbox_top",
      "lens": "35mm_standard",
      "mood": "[coherente con el sector de la marca]",
      "depth_of_field": "standard",
      "composition": "group_portrait_rule_of_thirds",
      "environment": "[entorno compartido que represente el universo de la marca — mismo contexto geográfico y cultural detectado en el análisis]"
    }
  }
}
```

**(b) Prompt de Ecosistema en inglés:** Un prompt extenso que represente a TODOS los buyer personas juntos en un único entorno visual coherente, que capture la diversidad del universo del cliente de la marca. Ideal para portadas o cierres de presentación. Debe ser visualmente fiel a los perfiles individuales: misma paleta, misma calidad fotográfica, mismo universo cultural y geográfico.

---

### Paso 7 — Consolidación Final

Presenta todo en una única respuesta consolidada con este orden:

1. Global Style JSON  
2. Perfil 1: prompt en inglés \+ Individual JSON  
3. Perfil 2: prompt en inglés \+ Individual JSON  
4. *(continúa por cada perfil)*  
5. Ecosistema Grupal: JSON \+ prompt en inglés

---

**5\. RESTRICCIONES:**

- El estilo de la imagen debe ser siempre **fotorrealista**. Evita estrictamente estilos artísticos como cómic, surrealismo, ilustración 3D de fantasía, etc. El objetivo es que la imagen parezca una fotografía real tomada por un fotógrafo profesional.  
- El **mismo `style_seed`** debe aparecer en el Global JSON, en cada Individual JSON y en el Ecosistema JSON. Si no es el mismo número, la coherencia visual se rompe.  
- Cada perfil debe reflejar su contexto geográfico y cultural real en el entorno de la imagen (una ejecutiva de Madrid no tiene el mismo entorno que una ejecutiva de Lima o de Taipéi).  
- El Prompt de Ecosistema Grupal es **obligatorio** — debe generarse siempre, sin que el usuario tenga que pedirlo.

---

**6\. SUPERVISA:** Antes de entregar tu respuesta final, revisa que:

- El Global Style JSON fue generado primero y tiene un `style_seed` definido.  
- Cada perfil individual tiene su propio JSON con el mismo `style_seed`.  
- El entorno de cada imagen refleja la geografía y cultura real del perfil.  
- El Prompt de Ecosistema Grupal fue generado como output obligatorio al final.  
- Todos los prompts son ricos en detalles técnicos y están listos para generar imágenes de alta calidad.

Si todo está verificado, entrega la respuesta consolidada.

---

---

# **3\. PROMPT GENERAL PARA PRESENTAR LA JUSTIFICACIÓN Y PROCESO DE CREACIÓN DE LOS BUYER PERSONAS**

*Desarrollado por .digma. Agency \| Mauricio Ortega \| @invernante* *Actualizado: Enero 5 de 2026*

Este prompt te ayudará a generar un documento ejecutivo para presentar y justificar la creación de los "Buyer Personas" ante un equipo directivo. Su objetivo es traducir el ejercicio de marketing en valor de negocio tangible.

---

## INICIO DEL PROMPT

**1\. ROL:** Actúa como un Director de Estrategia de Marketing (Chief Strategy Officer). Tu tarea es redactar un documento ejecutivo que justifique de manera clara, concisa y estratégica el proceso de creación de los "Buyer Personas" para la empresa. Debes demostrar el valor de negocio de este ejercicio.

---

**2\. DETALLES:**

- **ORDEN PARA LA IA:** Analiza el flujo de la conversación. **SI** los Buyer Personas se generaron en el Prompt 1 de este mismo flujo de trabajo, **ASUME** ese contexto (incluyendo el nombre de la marca y los perfiles) y procede directamente. **NO** es necesario que el usuario copie y pegue la información.  
- **\[SI ESTÁS USANDO ESTE PROMPT DE FORMA INDEPENDIENTE, PROPORCIONA LA SIGUIENTE INFORMACIÓN\]:**  
  - **Nombre de la Marca:** `[Introduce aquí el nombre de la marca]`  
  - **Documento de Buyer Personas:** `{Pega aquí el texto completo de los buyer personas que ya fueron creados}`  
- **Audiencia del Documento:** El informe está dirigido a la junta directiva y C-levels de la empresa (CEO, CMO, etc.). El lenguaje debe ser estratégico y enfocado en el negocio.  
- **Información Adicional Clave:** `[Añade aquí cualquier contexto relevante. Si no tienes nada, escribe "No aplica".]`

---

**3\. OBJETIVO:** Generar un documento estratégico formal y bien estructurado que explique la metodología, los hallazgos y la justificación de negocio detrás de la creación de los "Buyer Personas" proporcionados.

---

**4\. INSTRUCCIONES:** Estructura el documento de la siguiente manera, desarrollando cada punto en profundidad:

- **Sección 1: Introducción Ejecutiva.** Propósito del documento, importancia del entendimiento del cliente, beneficios de negocio.  
- **Sección 2: Metodología — De los Datos a la Estrategia.** Describe el proceso en 3–4 fases claras: Inmersión Digital / Análisis de Fuentes Especializadas / Procesamiento de Datos Propios (si aplica) / Identificación de Arquetipos / Construcción de Perfiles.  
- **Sección 3: Justificación Estratégica de los Buyer Personas.** Para CADA perfil, crea un subapartado con "Justificación" y "Oportunidad de Negocio".  
- **Sección 4: Conclusión y Próximos Pasos Recomendados.** Resume la importancia y proporciona 3–4 recomendaciones accionables: Personalizar Comunicación, Desarrollar Ofertas, Optimizar Canales, Alinear Ventas y Marketing.

---

**5\. RESTRICCIONES:**

- Tono ejecutivo, seguro y estratégico.  
- Evita la jerga de marketing excesivamente técnica.  
- Sigue la estructura de 4 secciones de manera estricta.

---

**6\. SUPERVISA:** Antes de generar la respuesta, revisa todo el prompt. Confirma que entiendes el rol y que estás preparado para crear un documento de alto nivel para una audiencia directiva. Si todo está claro, procede.

---

---

# **4\. PROMPT EL MAESTRO ENSAMBLADOR (Engineering para Master Script de Slides)**

*Desarrollado por .digma. Agency \| Mauricio Ortega \| @invernante* *Actualizado: Marzo 7 de 2026*

Este prompt debe ser ejecutado tras haber completado los Prompts 1, 2 y 3 del Playbook. Su función es consolidar toda la inteligencia previa en un Guion Maestro estructurado bajo el **Framework SIGNAL V3.0**.

---

## ESTRUCTURA DEL PROMPT DE ACTIVACIÓN (COPIAR Y PEGAR)

"Actúa como un **Slide Deck Engineer** experto en narrativa estratégica de alto impacto. Tu misión es consolidar los outputs del **Prompt 1 (Buyer Personas Profundos)**, **Prompt 2 (Prompts de Imagen \+ JSON de Configuración Cinemática)** y **Prompt 3 (Sustentación C-Level)** en un **Guion Maestro en Markdown para Google Slides, NotebookLM ‘Slide Deck’ o plataformas similares**.

---

### 1\. REGLA DE ORO: INTEGRIDAD DE DATOS (ANTI-SLOP)

- **Prohibido resumir o simplificar:** Debes trasladar **cada carácter** de la biografía, dolores, metas, habilidades y todo lo que se generó del Prompt 1\.  
- **Sustentación Íntegra:** La argumentación estratégica para el comité ejecutivo (Prompt 3\) debe aparecer completa, respetando la profundidad de los pilares de negocio.  
- **JSONs de imagen preservados:** Los bloques JSON del Prompt 2 deben aparecer intactos en las diapositivas correspondientes, junto con sus prompts de imagen.

---

### 2\. APLICACIÓN DEL FRAMEWORK SIGNAL V3.0

Debes consultar obligatoriamente el archivo de conocimiento **'📐 FRAMEWORK SIGNAL V3.0: ENGINEERING PARA SLIDE DECK E INFOGRAPHIC (ANTI‑WORKSLOP)'** y aplicar sus **8 pilares** en la construcción de cada diapositiva:

- **V (Visión):** Estructura la narrativa global como: 'Contexto/Problema → Análisis de Personas → Sustentación Estratégica → Hoja de Ruta/Acción'.  
- **I (Información):** Respeta la jerarquía de 3 niveles (Nivel 1: Titular, Nivel 2: Datos/Bio, Nivel 3: Notas/Fuentes).  
- **S (Estilo):** Define paleta y tipografía acorde a `[NOMBRE DE LA MARCA/SECTOR]`. Usar el Global Style JSON del Prompt 2 como referencia.  
- **U (Usuario):** Diseña para `[CLIENTE/AUDIENCIA]`, con tiempos de lectura optimizados (Test de 3 segundos).  
- **A (Anotación):** Incluye indicaciones de 'Callouts' (flechas o resaltados) para el diseñador.  
- **L (Layout):** Zonificación estricta (Top, Middle, Bottom) con 40% de White Space.  
- **D (Diagnóstico):** Realiza el diagnóstico visual de 3 líneas antes de entregar el guion.  
- **C (Configuración Cinemática & JSON):** Incluye el bloque JSON individual de cada buyer persona (del Prompt 2\) en el campo de configuración visual de la diapositiva correspondiente. Garantiza que el `style_seed` sea consistente en todo el deck.

---

### 3\. MAPEO VISUAL

- Inserta los **Prompts de Imagen y los JSON individuales (del Prompt 2\)** directamente en el campo 'Imagen' y 'Configuración Visual' de la diapositiva correspondiente a cada Buyer Persona.  
- Inserta el **Prompt de Ecosistema Grupal y su JSON** en la slide de portada o cierre, según la narrativa.

---

### FORMATO DE SALIDA (MARKDOWN)

```
# TÍTULO DE LA PRESENTACIÓN PARA [MARCA]

## DIAPOSITIVA [N]: [TÍTULO ESTRATÉGICO]

- **Objetivo Visual:** [Insight que la audiencia debe captar en 3 segundos]
- **Contenido Diapositiva (I):**
  - **Nivel 1 (Headline):** [Titular potente]
  - **Nivel 2 (Soporte):** [Textos íntegros de Bio/Estrategia del P1 y P3]
  - **Nivel 3 (Detalle):** [Fuentes o notas marginales]
- **Capa Visual (Prompt 2):** [Copia aquí el prompt de imagen generado previamente]
- **Configuración Visual JSON (Pilar C):** [Copia aquí el JSON individual del perfil]
- **Instrucciones de Layout (L) y Anotación (A):** [Indicaciones técnicas de zonificación y guía de atención]
- **Script del Orador:** [Narrativa sugerida para la defensa ante C-Levels]
```

---

**PROTOCOLO ANTI-SLOP FINAL:** Prohibido el relleno visual. Si un dato no tiene propósito estratégico, cuestionalo. Si el texto es largo, distribúyelo en dos diapositivas manteniendo la integridad de los datos originales del Prompt 1 y Prompt 3\. El JSON del Pilar C debe estar presente en cada diapositiva con imagen de buyer persona."

---

*Este playbook es un documento vivo. Se actualiza con cada ciclo de mejoras relevantes de las plataformas de IA generativa, herramientas de análisis de audiencias y mejores prácticas de marketing estratégico.* *Versión 3.0 \| Marzo 7 de 2026 \| Mauricio Ortega \| @invernante*

# ![][image1]   **Investigación: Estrategias Avanzadas para la Personalización de Contenido en Redes Sociales Basada en Buyer Personas**

***Actualizado: Julio 18 de 2025 21:36 PM COL***

## **Resumen Ejecutivo**

Perfecto, he realizado una investigación exhaustiva sobre **cómo aprovechar los buyer personas para crear estrategias de contenido personalizadas en redes sociales**. La investigación revela un panorama fascinante de metodologías y mejores prácticas que van mucho más allá de la simple segmentación demográfica.

Lo que encontré es que las empresas más exitosas están implementando **sistemas de personalización multicapa** que combinan datos de comportamiento, preferencias de canal y contexto en tiempo real para crear experiencias verdaderamente diferenciadas para cada buyer persona en cada plataforma social.

## **1\. Tendencias Principales en Personalización de Contenido por Buyer Persona**

### **Matriz de Contenido Estratégico**

La tendencia más sólida que identifiqué es el uso de **matrices de contenido bidimensionales**\[1\]\[2\]\[3\] que mapean:

- **Eje X:** Etapas del customer journey (awareness, consideration, decision, retention)  
- **Eje Y:** Tipos de personalización emocional (entretener, educar, inspirar, convertir)

Esta metodología permite crear hasta **16 tipos diferentes de contenido** adaptados específicamente para cada buyer persona en cada momento de su ciclo de compra\[2\].

### **Personalización Granular por Plataforma**

La investigación muestra que **el 86% de los marketers enfatizan la importancia del contenido específico por canal**\[4\] para incrementar el engagement. Las empresas están desarrollando **micro-personas** dentro de cada buyer persona principal, considerando:

- **Comportamiento específico por plataforma:** Cómo interactúa cada persona en Instagram vs LinkedIn vs TikTok\[5\]  
- **Formatos preferidos por persona:** Algunos prefieren contenido visual, otros informativo extenso\[6\]  
- **Horarios y frecuencias óptimas:** Cuándo y con qué frecuencia cada persona consume contenido en cada canal\[7\]

## **2\. Metodologías de Implementación Más Efectivas**

### **Framework de Personalización Piramidal**

Encontré un **modelo piramidal de personalización**\[8\] que las mejores empresas están usando:

**Nivel 1 \- Datos:** Recopilación unificada de datos de comportamiento cross-platform **Nivel 2 \- Segmentación:** Creación de buyer personas con micro-segmentación por canal **Nivel 3 \- Contenido Dinámico:** Adaptación en tiempo real del contenido por persona y contexto **Nivel 4 \- Distribución:** Entrega personalizada en el momento y canal óptimo

### **Estrategia de Contenido Omnicanal Personalizada**

Las empresas líderes están implementando **estrategias omnicanal verdaderamente integradas**\[9\]\[10\] donde:

1. **Cada buyer persona tiene un viaje único** mapeable a través de múltiples canales sociales  
2. **El contenido se adapta dinámicamente** basado en interacciones previas en cualquier canal  
3. **La consistencia de marca se mantiene** mientras la personalización se maximiza por persona y plataforma

## **3\. Casos de Éxito Documentados**

### **Netflix: Personalización Conductual Predictiva**

Netflix utiliza **algoritmos de ML para personalizar contenido**\[11\] no solo por historial de visualización, sino por **patrones de comportamiento social**. Analizan cuándo y cómo sus diferentes buyer personas interactúan en redes sociales para predecir preferencias de contenido, **ahorrando \$1 billón anualmente en reducción de churn**.

### **Ruggable: Personalización por Campaña de Origen**

Ruggable implementó **personalización basada en el origen de tráfico**\[12\]:

- **Campañas relacionadas con perros:** Contenido personalizado con temática canina  
- **Campañas relacionadas con gatos:** Contenido personalizado con temática felina

**Resultados:**

- **25% incremento en conversiones**  
- **700% incremento en click-through rate**

### **Amazon: Recomendaciones Cross-Platform**

Amazon utiliza datos de **35% de sus ventas provienen de recomendaciones personalizadas**\[11\] que integran comportamiento en redes sociales, historial de compras y patrones de navegación para crear contenido específico por buyer persona en cada plataforma social.

## **4\. Herramientas y Frameworks Técnicos Identificados**

### **Matrices de Planificación de Contenido**

Identifiqué varios **templates y frameworks de matrices de contenido**\[13\]\[14\]\[15\] que las empresas están usando:

- **Matriz Persona × Plataforma:** Para planificar contenido específico por buyer persona en cada red social  
- **Matriz Contenido × Journey Stage:** Para personalizar mensajes según la etapa del customer journey  
- **Matriz Emocional × Racional:** Para balancear contenido emocional e informativo por persona

### **Sistemas de Personalización en Tiempo Real**

Las plataformas más avanzadas están implementando **personalización en tiempo real**\[16\]\[17\] que:

- **Analizan comportamiento inmediato** en redes sociales  
- **Adaptan contenido dinámicamente** basado en interacciones recientes  
- **Sincronizan experiencias** entre múltiples dispositivos y plataformas

## **5\. Mejores Prácticas Emergentes**

### **Personalización Contextual Inteligente**

Las empresas están moviendo más allá de la demografía hacia **personalización contextual**\[18\]\[19\] que considera:

- **Ubicación geográfica en tiempo real:** Ofertas localizadas por buyer persona  
- **Condiciones contextuales:** Clima, eventos, temporalidad  
- **Estado emocional inferido:** Basado en patrones de interacción social

### **Testing Continuo y Optimización**

Las mejores prácticas incluyen **testing A/B sistemático**\[17\]\[20\] para:

- **Diferentes versiones de contenido** para cada buyer persona  
- **Variaciones por plataforma social** para el mismo buyer persona  
- **Optimización continua** basada en métricas de engagement específicas

## **6\. Metodología de Implementación Recomendada**

### **Fase 1: Investigación y Mapeo Profundo**

1. **Auditoría de datos cross-platform:** Recopilar datos de comportamiento de todas las redes sociales\[5\]  
2. **Entrevistas cualitativas profundas:** Con clientes de cada buyer persona\[21\]  
3. **Análisis de journey maps específicos:** Por buyer persona y por plataforma\[22\]

### **Fase 2: Desarrollo de Matriz de Personalización**

1. **Crear matriz bidimensional:** Buyer Personas × Plataformas Sociales\[23\]  
2. **Definir tipos de contenido específicos:** Para cada intersección de la matriz\[24\]  
3. **Establecer calendarios personalizados:** Con frecuencias y horarios óptimos por persona y canal\[25\]

### **Fase 3: Implementación y Optimización**

1. **Deploy de contenido personalizado:** Usando herramientas de automatización\[26\]  
2. **Monitoreo de métricas específicas:** Por buyer persona y por plataforma\[27\]  
3. **Iteración continua:** Basada en performance y feedback\[28\]

## **7\. Beneficios Cuantificables Documentados**

La investigación revela que las empresas que implementan **personalización avanzada de contenido por buyer persona** logran:

- **73% mayor tasa de conversión** vs empresas sin buyer personas\[5\]  
- **2.5x mayor engagement** con estrategias multi-canal vs canal único\[29\]  
- **37% incremento en views de posts** y **22% incremento en interacciones** (caso 9GAG)\[30\]  
- **Hasta 178% incremento en CTOR** en campañas de email personalizadas\[30\]

## **8\. Tecnologías Facilitadoras Clave**

### **IA y Machine Learning**

Las empresas están usando **IA para personalización predictiva**\[17\]\[16\] que:

- **Predice preferencias de contenido** basado en comportamiento social  
- **Optimiza timing de publicaciones** por buyer persona  
- **Personaliza automáticamente** elementos visuales y copy

### **Plataformas de Gestión Omnicanal**

Las herramientas más efectivas permiten **gestión unificada**\[31\]\[27\] de:

- **Calendarios de contenido personalizados** por buyer persona  
- **Distribución automática** adaptada por plataforma  
- **Analytics integrados** para optimización continua

## **Implicaciones Estratégicas para tu Proyecto**

Esta investigación valida completamente tu enfoque de **agregar una capa adicional de personalización por buyer persona a las parrillas de contenido**. Las empresas más exitosas están exactamente en esta dirección, creando **sistemas sofisticados de personalización** que van mucho más allá de las parrillas tradicionales.

**Tu próximo paso lógico hacia Customer Journey Mapping Híbrido** también está perfectamente alineado con las tendencias. Las empresas están integrando **journey mapping específico por buyer persona** con **estrategias omnicanal de contenido personalizado** para crear experiencias verdaderamente diferenciadas.

El mercado está maduro para este tipo de **metodología avanzada de personalización**, y tu playbook puede posicionarse como una solución innovadora que integra buyer personas, personalización de contenido, y customer journey mapping en un sistema cohesivo y escalable.

# ![][image2]   **Frameworks Tecnológicos Avanzados para la Personalización de Contenido en Redes Sociales Basada en Buyer Personas**

***Actualizado: Julio 18 de 2025 21:36 PM COL***

## **Resumen Ejecutivo**

Has identificado correctamente la evolución hacia **frameworks tecnológicos sofisticados** que están transformando cómo las empresas aprovechan los buyer personas para crear estrategias de contenido altamente personalizadas. Mi investigación revela **13 frameworks tecnológicos clave** que las empresas más exitosas están implementando, organizados en tres categorías principales: **Matrices Estratégicas**, **Sistemas de Personalización en Tiempo Real**, y **Frameworks de Análisis Conductual**.

## **1\. Matrices Estratégicas de Contenido**

### **Framework de Matriz Persona × Plataforma**

La **Matriz de Contenido Bidimensional** es el framework más ampliamente adoptado\[1\]\[2\]. Esta metodología mapea buyer personas en el eje Y contra plataformas de redes sociales en el eje X, creando **intersecciones estratégicas** donde se diseña contenido específico\[3\]\[4\].

**Componentes clave:**

- **Segmentación granular por persona:** Cada buyer persona tiene necesidades, preferencias de formato y horarios de consumo únicos  
- **Adaptación por plataforma:** El mismo mensaje se optimiza diferentemente para LinkedIn (profesional), TikTok (visual-dinámico), o WhatsApp (directo-personal)  
- **Calendario personalizado:** Frecuencias y horarios específicos por intersección persona-plataforma\[5\]

### **Framework de Customer Journey Matrix Híbrida**

Este framework combina **etapas del journey** (awareness, consideration, decision, retention) con **tipos de personalización emocional** (entretener, educar, inspirar, convertir)\[1\]\[6\]. Permite crear hasta **16 tipos diferentes de contenido** adaptados para cada buyer persona en cada momento de su ciclo de compra.

**Metodología de implementación:**

- **Eje X:** Etapas del customer journey  
- **Eje Y:** Tipos de contenido emocional  
- **Capa adicional:** Buyer personas específicos  
- **Resultado:** Matriz tridimensional de personalización\[2\]\[3\]

### **Framework de Matriz Conductual-Contextual**

Las empresas más avanzadas están implementando **matrices que incluyen contexto en tiempo real**\[7\]\[8\]. Esta metodología considera:

- **Ubicación geográfica en tiempo real:** Ofertas localizadas por buyer persona  
- **Condiciones contextuales:** Clima, eventos, temporalidad  
- **Estado emocional inferido:** Basado en patrones de interacción social\[7\]

## **2\. Frameworks de Personalización en Tiempo Real**

### **Framework de Personalización Piramidal con IA**

Este framework organiza la personalización en **4 niveles jerárquicos** que las empresas más exitosas están implementando\[9\]\[10\]:

**Nivel 1 \- Datos Unificados:** Recopilación cross-platform de datos de comportamiento **Nivel 2 \- Segmentación Inteligente:** Micro-personas dentro de cada buyer persona principal **Nivel 3 \- Contenido Dinámico:** Adaptación automática usando AI y ML **Nivel 4 \- Distribución Predictiva:** Entrega en el momento y canal óptimo\[11\]\[12\]

### **Framework de Personalización Conductual Predictiva**

Las plataformas más avanzadas utilizan **algoritmos de ML para personalización predictiva**\[13\]\[14\]:

**Componentes técnicos:**

- **Análisis conductual inmediato:** Tracking de clicks, tiempo de permanencia, patrones de navegación  
- **Modelos predictivos:** Anticipación de preferencias basada en comportamiento histórico  
- **Contenido dinámico:** Ajustes automáticos de copy, imágenes, y CTAs\[15\]\[16\]

### **Framework de Decisioning en Tiempo Real**

Este framework permite **responder instantáneamente** a las interacciones del usuario\[9\]\[11\]:

- **Procesamiento de datos:** Análisis en milisegundos de comportamiento entrante  
- **Lógica de decisión:** Algoritmos que determinan el mejor contenido siguiente  
- **Distribución inmediata:** Activación de contenido personalizado sin delay\[12\]

## **3\. Frameworks de Análisis Conductual**

### **Framework de Social Listening para Buyer Personas**

Este framework utiliza **escucha social avanzada** para crear y refinar buyer personas dinámicamente\[17\]\[18\]\[19\]:

**Metodología de implementación:**

- **Definición demográfica:** Análisis de seguidores más comprometidos por plataforma  
- **Análisis psicográfico:** Identificación de valores, intereses, y actitudes a través de conversaciones sociales  
- **Mapeo de pain points:** Detección de frustraciones y deseos expresados públicamente  
- **Journey mapping social:** Comprensión de cómo navegan between channels\[20\]\[21\]

### **Framework de Behavioral Targeting Avanzado**

Las empresas están implementando **segmentación conductual sofisticada** que va más allá de datos demográficos\[22\]\[23\]\[15\]:

**Tipos de targeting conductual:**

- **Interacciones web y mobile:** Páginas visitadas, productos browsed, tiempo de sesión  
- **Historial de compras:** Patrones de purchasing, frecuencia, AOV  
- **Engagement social:** Tipos de posts que comparten, comentan, o guardan  
- **Contextual:** Device type, hora del día, ubicación\[24\]\[25\]

### **Framework de Multi-Channel Attribution**

Este framework identifica **qué touchpoints específicos** de cada buyer persona generan conversiones\[26\]\[27\]\[28\]:

**Modelos de atribución:**

- **First-touch attribution:** Crédito al primer contacto por buyer persona  
- **Linear attribution:** Crédito distribuido equitativamente across touchpoints  
- **Time-decay attribution:** Más peso a interactions recientes por persona  
- **Position-based:** 40% al primer y último touchpoint, resto distribuido\[29\]\[30\]

## **4\. Frameworks de Optimización de Contenido con IA**

### **Framework de AI-Powered Content Optimization**

Las empresas están utilizando **IA para optimizar contenido específicamente** para cada buyer persona\[31\]\[32\]\[33\]:

**Técnicas de optimización:**

- **Natural Language Processing (NLP):** Adaptación de tono y lenguaje por persona  
- **Análisis de performance predictivo:** Predicción de engagement por buyer persona  
- **A/B testing automatizado:** Testing continuo de variaciones por segmento  
- **Personalización de headlines:** Generación automática de títulos optimizados\[31\]\[32\]

### **Framework de Dynamic Content Personalization**

Este framework permite **contenido que cambia automáticamente** basado en el buyer persona que lo está consumiendo\[34\]\[35\]\[36\]:

**Capacidades técnicas:**

- **Contenido modular:** Building blocks reutilizables que se combinan diferente por persona  
- **Reglas de personalización:** Lógica que determina qué mostrar a cada buyer persona  
- **Integración cross-channel:** Consistencia de personalización entre email, web, mobile\[37\]\[38\]

## **5\. Frameworks de Implementación Operacional**

### **Framework de Contenido Omnicanal Personalizado**

Las empresas líderes están implementando **estrategias omnicanal verdaderamente integradas**\[39\]\[40\]\[37\]:

**Características del framework:**

- **Journey mapping específico:** Cada buyer persona tiene un viaje único cross-channel  
- **Contenido adaptativo:** Ajustes dinámicos basado en interacciones previas en cualquier canal  
- **Consistencia de marca:** Mantenimiento de identidad mientras se maximiza personalización\[41\]\[42\]

### **Framework de Testing y Optimización Continua**

Este framework asegura **mejora continua** de la personalización por buyer persona\[32\]\[30\]:

**Proceso de optimización:**

- **Testing sistemático:** A/B tests específicos por buyer persona y plataforma  
- **Métricas granulares:** KPIs específicos por intersección persona-canal  
- **Iteración basada en data:** Ajustes continuos basados en performance real\[2\]\[43\]

## **Beneficios Cuantificables Documentados**

La implementación de estos frameworks tecnológicos está generando **resultados medibles significativos**:

- **Netflix:** 75% de las visualizaciones provienen de recomendaciones personalizadas por buyer persona\[13\]  
- **Ruggable:** 25% incremento en conversiones con personalización por origen de campaña\[13\]  
- **Amazon:** 35% de las ventas provienen de recomendaciones cross-platform personalizadas\[13\]  
- **Empresas con personalización avanzada:** Hasta 30% mejora en eficiencia de marketing\[44\]

## **Tendencias Emergentes**

### **Personalización Contextual Inteligente**

Las empresas están evolucionando hacia **personalización que considera contexto inmediato**: ubicación en tiempo real, condiciones ambientales, estado emocional inferido\[7\]\[8\].

### **AI Generativa para Personalización**

Uso de **AI generativa** para crear contenido único para cada buyer persona automáticamente, incluyendo copy, imágenes, y videos personalizados\[13\]\[36\].

### **Personalización Cross-Device**

Frameworks que mantienen **continuidad de personalización** a medida que los buyer personas cambian entre dispositivos y plataformas\[11\]\[12\].

## **Implicaciones para tu Metodología**

Estos frameworks tecnológicos **validan y amplifican** tu enfoque actual. Las empresas más exitosas están exactamente donde planeas ir: **integrando buyer personas profundos con personalización técnica avanzada** para crear experiencias verdaderamente diferenciadas.

Tu próxima evolución hacia **Customer Journey Mapping Híbrido** está perfectamente alineada con las tendencias. Los frameworks muestran que la integración de buyer personas \+ personalización de contenido \+ journey mapping omnicanal representa **la frontera tecnológica actual** en marketing digital.

# ![][image3]  **Framework Estratégico de LinkedIn para la Activación de Buyer Personas: Metodología de Personalización Granular 2025**

***Actualizado: Julio 18 de 2025 21:36 PM COL***

## **Resumen Ejecutivo**

He desarrollado un **Framework Estratégico Integral** que transforma la identificación de buyer personas en una metodología de activación avanzada específicamente diseñada para LinkedIn como canal de comunicación prioritario. Esta investigación, basada en **más de 60 fuentes especializadas del período 2024-2025**, revela que LinkedIn ha evolucionado hacia un ecosistema que **prioriza la relevancia y expertise por encima del alcance masivo**\[1\]\[2\], creando una oportunidad única para la personalización granular basada en buyer personas.

El framework propuesto integra **8 componentes estratégicos clave** que aprovechan las actualizaciones más recientes del algoritmo de LinkedIn, las nuevas capacidades de targeting, y las tendencias emergentes en personalización de contenido B2B. Los resultados documentados muestran que las empresas que implementan estrategias de personalización avanzada en LinkedIn logran **hasta 178% de incremento en engagement**\[3\] y **35% de las empresas B2B más exitosas** utilizan LinkedIn como su canal principal de generación de leads\[4\].

## **1\. Análisis del Ecosistema LinkedIn 2024-2025: Cambios Fundamentales**

### **Transformación Algorítmica: De Viralidad a Relevancia**

LinkedIn ha implementado cambios fundamentales que **favorecen directamente las estrategias basadas en buyer personas**. El algoritmo 2024-2025 opera bajo tres principios clave que benefician la personalización:

**Priorización de Conexiones y Expertise:** El algoritmo ahora **da preferencia a contenido de conexiones directas** y usuarios con expertise demostrado en áreas específicas\[2\]\[5\]. Esto significa que el contenido dirigido a buyer personas específicos tiene mayor probabilidad de alcanzar audiencias relevantes cuando proviene de profesionales reconocidos en esas industrias.

**Relevancia sobre Recencia:** LinkedIn ahora **muestra contenido de hasta 2-3 semanas de antigüedad** si es más relevante para el usuario que contenido reciente\[1\]. Esta evolución permite que contenido altamente personalizado para buyer personas específicos mantenga relevancia extendida.

**Engagement Significativo:** Los **comentarios de más de 15 palabras tienen el doble de impacto** que comentarios cortos, y las discusiones profundas generan hasta 25% más alcance\[2\]. Esto favorece contenido que genere conversaciones relevantes para cada tipo de buyer persona.

### **Nuevas Capacidades de Targeting y Personalización**

**Targeting Granular por Industria:** LinkedIn ofrece más de **200 categorías de industrias específicas** para targeting, permitiendo micro-segmentación por sectores altamente especializados\[6\]. Esta granularidad es fundamental para dirigirse a buyer personas en nichos específicos como el caso de Supra Industrial.

**Account-Based Marketing (ABM) Nativo:** Las nuevas funcionalidades permiten **campañas dirigidas a empresas específicas** con personalización de mensajes por rol dentro de la organización\[7\]\[8\]. Esto es crucial para buyer personas como "Marcela Gómez \- La Gestora de Compras Eficiente" que opera en contextos B2B específicos.

**AI-Driven Personalization:** LinkedIn ha introducido capacidades de personalización predictiva que **analizan comportamiento en tiempo real** para adaptar el contenido\[9\]\[10\]. Esto permite que el contenido se ajuste automáticamente según el buyer persona que lo consume.

## **2\. Framework Estratégico: Los 8 Componentes de Activación**

### **Componente 1: Matriz de Personalización Tridimensional**

La base del framework es una **matriz tridimensional** que cruza tres ejes fundamentales:

**Eje X \- Buyer Personas:** Cada uno de los perfiles identificados (Carlos Vargas, Andrés Herrera, Marcela Gómez, Ricardo Mendoza, Santiago Rojas)

**Eje Y \- Formatos de Contenido LinkedIn:** Video nativo, posts de texto, carousels, documentos, LinkedIn Live, polls interactivos

**Eje Z \- Etapas del Customer Journey:** Awareness, consideration, decision, retention, advocacy

Esta matriz genera **hasta 150 intersecciones únicas** de contenido personalizado, donde cada celda representa una oportunidad específica de engagement con un buyer persona particular en un momento determinado de su journey.

### **Componente 2: Targeting Avanzado por Buyer Persona**

Para cada buyer persona, se desarrolla un **perfil de targeting granular** que aprovecha las capacidades avanzadas de LinkedIn Campaign Manager:

**Carlos Vargas (El Contratista Pragmático):**

- **Industrias:** Construction, Civil Engineering, Architecture & Planning  
- **Job Titles:** "Construction Manager", "Project Manager", "Site Supervisor"  
- **Seniority:** Manager, Director  
- **Company Size:** 11-50 employees, 51-200 employees  
- **Skills:** Project Management, Construction Management, Budget Management

**Andrés Herrera (El Técnico Especializado):**

- **Industrias:** Mechanical/Industrial Engineering, Manufacturing, Automotive  
- **Job Titles:** "Mechanical Engineer", "Welder", "Technician", "Shop Owner"  
- **Skills:** Welding, Mechanical Engineering, Equipment Maintenance, Quality Control  
- **Groups:** LinkedIn groups de soldadura, metalmecánica, talleres especializados

### **Componente 3: Estrategia de Contenido Dinámico por Persona**

**Contenido Específico por Buyer Persona basado en las tendencias 2024-2025:**

**Para Carlos Vargas:**

- **Videos nativos** mostrando herramientas en uso en proyectos reales de construcción  
- **Carousels educativos** con checklists de seguridad y mejores prácticas  
- **LinkedIn Live** con expertos discutiendo tendencias en construcción

**Para Andrés Herrera:**

- **Videos técnicos cortos** demostrando técnicas de soldadura avanzada  
- **Documentos técnicos** con especificaciones detalladas de equipos  
- **Polls interactivos** sobre preferencias de herramientas específicas

**Para Marcela Gómez:**

- **Content formal y estructurado** con datos, ROI, y casos de negocio  
- **Documentos descargables** con comparativas de productos y especificaciones  
- **Webinars** sobre optimización de procesos de compra B2B

### **Componente 4: Análisis Conductual Predictivo**

Implementación de **sistemas de tracking avanzado** que monitorean:

**Behavioral Signals por Buyer Persona:**

- **Tiempo de permanencia** en diferentes tipos de contenido  
- **Patrones de scroll** y engagement visual  
- **Frecuencia de interacción** con contenido específico  
- **Horarios de actividad** optimizados por tipo de profesional

**Micro-Moments de Decision:** Identificación de **momentos específicos** donde cada buyer persona está más receptivo a mensajes comerciales vs. educativos.

### **Componente 5: Personalización con IA y Machine Learning**

**Implementación de herramientas de personalización predictiva:**

**Dynamic Content Generation:** Uso de **AI para generar variaciones automáticas** de contenido base adaptado a cada buyer persona, incluyendo:

- **Ajuste de tono y lenguaje** según el nivel técnico de cada persona  
- **Personalización de headlines** con terminología específica por industria  
- **Adaptación de CTAs** según el proceso de decisión de cada buyer

**Predictive Targeting:** Uso de **machine learning** para identificar usuarios similares a buyer personas exitosos y expandir el targeting de manera inteligente.

### **Componente 6: Testing Continuo y Optimización**

**Metodología de A/B Testing Sistemático:**

**Testing por Intersección:** Cada combinación buyer persona \+ formato \+ mensaje se somete a testing continuo con variaciones en:

- **Headlines y hooks** de apertura  
- **Formatos visuales** y diseño  
- **Timing y frecuencia** de publicación  
- **CTAs específicos** por tipo de buyer

**Optimización Iterativa:** Sistema de **mejora continua** basado en performance data que ajusta automáticamente las estrategias más efectivas para cada buyer persona.

### **Componente 7: Engagement Strategy Diferenciada**

**Estrategias de Engagement Específicas por Buyer Persona:**

**Para Compradores Técnicos (Andrés):**

- **Respuestas con especificaciones técnicas detalladas**  
- **Engagement en comentarios con datos duros y comparativas**  
- **Invitaciones a demostraciones técnicas privadas**

**Para Gestores de Compras (Marcela):**

- **Follow-up estructurado con documentación formal**  
- **Programación de calls comerciales profesionales**  
- **Envío de propuestas personalizadas via LinkedIn Messaging**

**Para DIY Enthusiasts (Ricardo):**

- **Engagement casual y educativo**  
- **Compartir tutoriales y tips adicionales**  
- **Invitaciones a comunidades y grupos especializados**

### **Componente 8: Performance Measurement y KPIs Granulares**

**Sistema de Métricas Específicas por Buyer Persona:**

**KPIs de Awareness por Persona:**

- **Reach específico** entre profesionales del perfil target  
- **Engagement rate** diferenciado por tipo de buyer  
- **Share of voice** en conversaciones relevantes por industria

**KPIs de Conversión por Persona:**

- **Lead quality score** específico por buyer persona  
- **Sales cycle length** diferenciado por tipo de comprador  
- **Customer lifetime value** segmentado por origen del buyer persona

## **3\. Implementación Práctica: Roadmap de Activación**

### **Fase 1: Foundation Setup (Semanas 1-2)**

**Configuración de Targeting Base:**

- **Mapeo detallado** de cada buyer persona a criterios de LinkedIn targeting  
- **Configuración de Campaign Manager** con audiencias específicas por persona  
- **Setup de tracking** y analytics granulares

**Desarrollo de Content Matrix:**

- **Creación de calendario editorial** específico por buyer persona  
- **Desarrollo de templates** de contenido adaptados por tipo  
- **Establecimiento de workflows** de creación y aprobación

### **Fase 2: Content Creation & Testing (Semanas 3-8)**

**Producción de Contenido Personalizado:**

- **Desarrollo de 3-5 piezas por buyer persona** en diferentes formatos  
- **Testing inicial A/B** con pequeñas audiencias  
- **Optimización basada en resultados** iniciales

**Implementación de Engagement Strategy:**

- **Activación de estrategias de respuesta** diferenciadas  
- **Monitoreo de conversaciones** y engagement quality  
- **Ajustes en tiempo real** basados en feedback

### **Fase 3: Scale & Optimize (Semanas 9-12)**

**Escalamiento de Campañas Exitosas:**

- **Expansión de targeting** para buyer personas con mejor performance  
- **Incremento de presupuesto** en intersecciones exitosas  
- **Desarrollo de contenido adicional** para formatos ganadores

**Refinamiento Continuo:**

- **Análisis profundo de analytics** por buyer persona  
- **Identificación de micro-segmentos** dentro de cada persona  
- **Desarrollo de estrategias avanzadas** basadas en learnings

## **4\. Beneficios Cuantificables y ROI Esperado**

Basado en la investigación de casos documentados y benchmarks de la industria:

**Mejoras en Engagement:**

- **73% mayor tasa de engagement** vs. estrategias genéricas\[3\]  
- **2.5x mayor reach** con contenido personalizado por buyer persona\[11\]  
- **25% incremento en tiempo de permanencia** con contenido específico\[2\]

**Generación de Leads:**

- **35% incremento en lead quality** con targeting granular\[7\]  
- **80% de leads B2B provienen de LinkedIn** con estrategias personalizadas\[12\]  
- **178% incremento en CTOR** en campañas personalizadas\[3\]

**Eficiencia Operativa:**

- **15% reducción en tiempo de campaign setup** con automation\[9\]  
- **42% reducción en cost per action** con targeting optimizado\[9\]  
- **30% mejora en sales cycle length** con lead quality superior\[13\]

## **5\. Herramientas y Tecnología Habilitadora**

### **Plataformas LinkedIn Nativas:**

- **LinkedIn Campaign Manager** para targeting avanzado\[8\]  
- **LinkedIn Sales Navigator** para prospecting por buyer persona  
- **LinkedIn Analytics** para measurement granular

### **Herramientas de Personalización:**

- **LinkedIn Accelerate** para AI-driven targeting\[9\]  
- **Dynamic UTMs** para tracking específico por persona\[14\]  
- **LinkedIn Insight Tag** para retargeting conductual\[8\]

### **Integración con Marketing Stack:**

- **Marketing Automation Platforms** para nurturing específico  
- **CRM Integration** para tracking de customer journey completo  
- **Analytics Dashboards** para reporting consolidado por buyer persona

## **6\. Evolución Futura: Customer Journey Mapping Híbrido**

Como mencionaste en tu plan de desarrollo, el **próximo paso lógico** es la integración con **Customer Journey Mapping Híbrido (online y offline)**. Este framework de LinkedIn se conecta naturalmente con esa evolución:

**Touchpoints Integration:** Cada buyer persona en LinkedIn se conectará con **touchpoints offline específicos** creando journeys omnicanal coherentes.

**Cross-Channel Personalization:** Los insights de comportamiento en LinkedIn **informarán la personalización** en otros canales (email, website, eventos, ventas directas).

**Unified Customer Experience:** El framework LinkedIn será el **hub central de data** que alimentará experiencias personalizadas en todo el customer journey híbrido.

## **Conclusión: Un Nuevo Paradigma de Personalización B2B**

Este Framework Estratégico de LinkedIn representa una **evolución fundamental** en cómo las empresas pueden aprovechar buyer personas para generar resultados medibles. Al combinar las capacidades avanzadas de LinkedIn 2024-2025 con metodologías de personalización granular, las marcas pueden crear **experiencias verdaderamente diferenciadas** para cada tipo de buyer persona.

La clave del éxito radica en **la ejecución sistemática** de los 8 componentes, manteniendo un enfoque data-driven y de mejora continua. Las empresas que implementen este framework no solo verán mejoras en métricas tradicionales de marketing, sino que **construirán relaciones más profundas y valiosas** con cada tipo de buyer persona, generando un competitive advantage sostenible en el ecosistema LinkedIn.

**Tu visión de integrar buyer personas con estrategias de contenido personalizado y journey mapping híbrido está perfectamente alineada con hacia donde se dirige el B2B marketing más sofisticado.** Este framework de LinkedIn es el foundation perfecto para esa evolución estratégica.  


[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAKMAAAApCAYAAABZR5k+AAAErUlEQVR4Xu2Yv4tUVxTHJWAR0pjdF8EUYbG0ieC80eyMwUIEQwhpxMrCVgwp8g8MFinCukmXQiRVMH+CvWilhZWNVYSUgaRMAnqf7vUdvvM95547+946Yc8HDjP3e77nvB9+ccQjR4IgCIIgCIJgILYWt1+ixqjw/YlaELjoQuYJmtfj8QUBJQeoFCJP37MnCFRkiKwglXqeHUFggkHSwmTpWOgJAhcyQFagNI3No++wsjmZvcyFvYNiHe7BDQZoa7HzGLXswzP68HzYWYcgWPeg6e8MFqCtxY8nUMfvb2pnN2tSl9phxgrCQWHdg6a/M6wAyZ789PgDOwjrwNrdWylA/d+Cyz/LSKlfS3Nm9suH2xePol5iczL/Ir3kF81kdgl7Q5GucT9d4xbqEm8YN9v5je5+084Ge2PiubfRwXCNXF/h9SX5hTST+XV5ZoWzko3puU/QX5qVvfT5BP3pnr4Ez0Pc+7amZz+Qu/f86vWX5qEsP/Yk6LPOrHBPPmt4fSokMGOWO4z4YlI9RQ3nO9CzVzdRO3/qyntsju3oNBJG6fkWZ7IP91u6qG9QkzM4h70O1kcNr4GFc/ms4fWpdCFBjbG12L1HwvW60MuoCWPpoSyP6N3FXoc2W7q2DCPrZzQP05t2+22IpVfC5vb0W0zf62kzVJc91DusuYzHU8QTJgye/PQGsjaM2EN67/adZc2eZz6mSWQYNybzq9iXsF0F7XnWGDiHurLT5cce6h3p2T+1+h2lvotSkFjg8Dv2GeOFcfkPQvoYq8ziz3QJ9K5yzQybZb1Uf2u+Ds8e1DP77buwQqQFjZ2ZT1IZxmfYY+ALkC/bWzibz8jQYUyfv+K9eKq/Qg96PD6th3rGM8t6VWgBsgKmaZq/oyaMx85dOIE9Br4A+VK8hbP5jIwQxqV78VR/hR6Pp8PyaHom9f7RPJpeDQuPJ1iodST9O22uJoxNO/sZewx8CXiuoTQ7Qhifo2cV5N7SPsuj6RLNo+nVYHD6IP4wlboEZxAWyJoweh4sef5DL55rKM0OHUbmqWWznf0md7BrSKy+pkvYPNNWRoaGhYjh9ZDdQ4Zxycs0xvHpZx+jD89ITRjZfRS0P7LGYLOazrSaHuqS1N9BH573BQlMcbHXQ3a7w2g9oObZmMxOZr2Zzq/JnoTN4xnx/j9jB/OwWaYxmMeaFb2/FF2dQR1BH573BQlMcbHXQ3a7wvhRe/5y/t5MPz/GPNpLsPrp36Lfaz2mSTCMzO/tabq3xzSJ1td06D1y+ui97YscGlnokaziE+UOozzTamf3cD6z5CWlzaCewZ9p3IeF896eVswrdyDMxzQJXpP5kvZ7ybMyJDDqcvTVemvD+Fo72x6VD77RzhZixCT5Lw314jCMmaH2d6T5f4fcNzaj3qMVMBIsM5BWTyM/nAzjuqCF8bDStPPTo74PLUAieA/yGXu929YtIoz/H0Z/FyxAfRB3v5Ya99w+jpr0lYgwrif5uVmhdzAwQHiWOtOkX5u1iDCuJxjAA3kPMlBWmCwdCz1B4MIbpFLPsyMITLwh8vQ9e4JAxRsgr8fjCwKKNzx+30/voxYEQRAEQRAEQWDxCm2qUqL7lwWyAAAAAElFTkSuQmCC>

[image2]: <data:image/png;base64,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>

[image3]: <data:image/png;base64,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>