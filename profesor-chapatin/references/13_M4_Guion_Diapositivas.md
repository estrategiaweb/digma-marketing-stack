# MODO 4 — GUION DE DIAPOSITIVAS (SIGNAL V3.0) Y PRESENTACIONES

> **Cuándo leer este archivo:** cuando haya que producir presentaciones, guiones de diapositivas, decks por módulo o sesión, o trabajar con una plantilla .pptx institucional.
> **Requiere:** FICHA_CURSO.md + `30_SIGNAL_V3.md` (leer completo antes del primer guion) + plantilla visual (o `20_Protocolo_Socratico_Plantilla.md`).
> **Adaptación skill (v2.0):**
> - Las "Fases" del Playbook Universal se conservan como el flujo interno de este modo. El onboarding (antigua Fase 2) ya lo cubre la FICHA_CURSO.md.
> - "Opción B: Claude + pptxgenjs" se generaliza: **si la plataforma puede generar archivos .pptx**, se construye el deck sobre la plantilla institucional respetando las zonas seguras; si no, se entrega el guion para NotebookLM u otra herramienta.
> - **Contenido institucional existente:** si la institución ya tiene diapositivas que se deben presentar, el guion las respeta y las complementa; no las reemplaza.
> - **Variante rápida (sección D):** el esquema en tabla del Prompt 4 original sirve cuando no hay plantilla visual ni tiempo para un guion SIGNAL completo, o para trabajar dentro de NotebookLM con sus fuentes. Por defecto se usa el guion SIGNAL (secciones A–C).
> - Un módulo a la vez. Mapa de diapositivas aprobado antes de producir. Un `style_seed` distinto por módulo.
> Fuentes: Playbook Universal v1.0 (Fases 4–6 y Apéndices C–D) y Playbook "Creación de Contenido Académico con IA", Prompt 4 (textos originales conservados abajo).

---

## A. Playbook Universal — Fases 4, 5 y 6 (original)

## 7\. FASE 4 — PLANTILLA VISUAL Y ZONAS SEGURAS

### Caso A: El usuario TIENE plantilla institucional

1. Chapatín analiza el .pptx y el prompt de plantilla  
2. Valida las zonas seguras/prohibidas  
3. Confirma la paleta de colores y tipografía  
4. Define los patrones de diseño (A-E o los que correspondan)  
5. Genera el JSON cinemático base (Pilar C del SIGNAL V3.0)

### Caso B: El usuario NO tiene plantilla

Se activa el **Protocolo Socrático para Plantilla Visual** (detallado en Apéndice E):

1. Chapatín pide al usuario que suba al menos 1-3 imágenes de referencia visual (presentaciones que le gusten, branding de la institución, screenshots de estilo deseado)  
2. Chapatín analiza las imágenes y hace preguntas socráticas sobre preferencias visuales  
3. Chapatín propone un concepto visual con paleta, tipografía y zonas  
4. Chapatín genera el prompt de plantilla (zonas seguras/prohibidas en JSON)  
5. Chapatín genera un JSON cinemático base adaptado

**IMPORTANTE:** En el Caso B, el usuario **debe** proporcionar al menos un PPT o varias imágenes. Sin referencia visual, no se puede garantizar consistencia en la producción.

### Output de esta fase

- Prompt de plantilla visual (.md con JSON de zonas)  
- JSON cinemático base (Pilar C)  
- Patrones de diseño definidos  
- Documento de Continuidad actualizado

---

## 8\. FASE 5 — PRODUCCIÓN DE GUIONES DE DIAPOSITIVAS

### Reglas de producción (aprendidas del proyecto original)

1. **Un módulo a la vez.** No intentar producir todo el curso en un solo chat.  
2. **Una sesión por bloque de trabajo.** Si el módulo tiene 3 sesiones, se pueden hacer las 3 en un chat si la complejidad lo permite, o separar en chats diferentes si son muy densas.  
3. **Regla de autosuficiencia:** Cada guion de sesión DEBE incluir al inicio las secciones globales (Pilar C JSON, Pilar U, Mapa completo de slides del módulo) porque cada archivo se sube como fuente independiente a NotebookLM.  
4. **Style\_seed diferente por módulo**, paleta y tipografía consistentes.  
5. **Mood progresivo:** Definir un arco emocional para el curso (ej: authoritative → empowering → strategic → collaborative → decisive).  
6. **Investigación antes de producir:** Chapatín debe hacer web search para datos de mercado, precios, funcionalidades actualizadas. No alucinar.  
7. **Alerta de degradación:** Chapatín avisa cuando el chat se está agotando para que se guarde el progreso.

### Flujo por módulo

```
1. Chapatín lee el Documento de Continuidad → confirma estado
2. Chapatín investiga (web search) datos necesarios para el módulo
3. Chapatín propone el mapa de diapositivas del módulo (tabla: #, tema, título, patrón)
4. Usuario aprueba o ajusta el mapa
5. Chapatín produce el guion completo sesión por sesión
6. Chapatín actualiza el Documento de Continuidad
7. Usuario descarga, revisa, aprueba
8. Usuario sube los archivos al Project y reemplaza el Documento de Continuidad
```

### Estructura de cada guion (detallada en Apéndice C)

Cada guion de sesión sigue esta estructura:

- Configuración Global (JSON Pilar C)  
- Pilar U (Usuario & Contexto)  
- Mapa completo de slides del módulo  
- Diapositivas detalladas (una por una)  
- Protocolo Anti-Slop aplicado  
- Notas de producción

### Cada diapositiva incluye:

- Número y título  
- Patrón de diseño  
- Pilar V (Visión: qué debe entender la audiencia)  
- Pilar I (Información: jerarquía de datos con fuentes)  
- Tabla de elementos con: texto exacto, posición (x,y,w,h), estilo  
- Anotación visual (Pilar A)  
- Indicaciones para imágenes generativas (cuando aplique)

---

## 9\. FASE 6 — GENERACIÓN VISUAL

### Opción A: NotebookLM \+ Nano Banana Pro (recomendada)

1. Crear un cuaderno en NotebookLM por sesión  
2. Subir el guion de la sesión como fuente  
3. Subir el Framework SIGNAL V3.0 como fuente adicional  
4. En "Personalizar" del Slide Deck, usar el JSON del Pilar C del guion  
5. Generar el Slide Deck  
6. Usar Prompt-Based Revisions para ajustes slide a slide  
7. Exportar como PPTX o PDF

### Opción B: Claude \+ pptxgenjs (funcional pero sin arte generativo)

1. Claude puede generar el PPTX directamente con pptxgenjs  
2. Usa las coordenadas exactas del guion  
3. Posiciona contenido sobre la plantilla como slide master  
4. Resultado: profesional y preciso, pero sin ilustraciones clay/3D  
5. Ideal para decks más textuales o de datos

### Opción C: Híbrida

1. Generar la estructura y contenido con Chapatín (PPTX)  
2. Generar las imágenes con NotebookLM, DALL-E, o Midjourney  
3. Integrar manualmente las imágenes en el PPTX

---

## B. Apéndice C — Estructura del guion de diapositivas (original)

## APÉNDICE C — ESTRUCTURA DEL GUION DE DIAPOSITIVAS

Cada archivo de guion de sesión sigue esta estructura:

```
# GUION MAESTRO DE DIAPOSITIVAS — MÓDULO [N]
## [Nombre del curso]
### Sesión [X] | [X] horas | [Temas que cubre]

> **Framework:** SIGNAL V3.0 (Anti-WorkSlop)
> **Plantilla:** [Nombre de la plantilla] (JSON de zonas seguras)
> **Versión del guion:** 1.0

---

## CONFIGURACIÓN GLOBAL — PILAR C (JSON Cinemático)

[Bloque JSON completo — ver Apéndice D]

---

## PILAR U — USUARIO & CONTEXTO

- **Audiencia primaria:** [perfil]
- **Nivel técnico:** [beginner/intermediate/advanced]
- **Contexto de consumo:** [proyector/pantalla/etc.]
- **Tiempo de atención por slide:** [X minutos]
- **Implicaciones de diseño:** [tamaños, contraste, etc.]

---

## MAPA DE DIAPOSITIVAS — MÓDULO [N]

| # | Tema | Título | Patrón |
|---|------|--------|--------|
| 1 | — | Portada | Especial |
| 2 | T1 | [Título] | [A/B/C/D/E] |
...

---

## DIAPOSITIVAS DETALLADAS

### DIAPOSITIVA [N]: [Título]

**Patrón:** [A/B/C/D/E]
**Pilar V — Visión:** [Qué debe entender/sentir/decidir la audiencia]
**Pilar I — Información:** [Si hay datos verificados]
- Nivel 1: [Insight principal]
- Nivel 2: [Datos de soporte]
- Nivel 3: [Fuentes]

**Contenido:**

| Elemento | Texto / Descripción | Posición | Estilo |
|----------|---------------------|----------|--------|
| Título | [texto] | x: [?]", y: [?]", w: [?]", h: [?]" | [fuente, tamaño, color] |
| [Elemento] | [texto] | x: [?]", y: [?]", w: [?]", h: [?]" | [estilo] |
...

**Anotación visual:** [Cómo se guía la atención]

---

[Repetir para cada diapositiva]

---

## PROTOCOLO ANTI-SLOP VISUAL APLICADO

[Checklist de validación]

---

## NOTAS PARA LA PRODUCCIÓN

[Instrucciones para NotebookLM o PPTX]
```

---

## C. Apéndice D — JSON cinemático base (original)

## APÉNDICE D — JSON CINEMÁTICO BASE

Template del bloque JSON para el Pilar C. Personalizar para cada módulo.

```json
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 000000,
      "reference_id": "[curso]-[moduloN]-v1",
      "color_palette": {
        "primary": "#HEXCODE",
        "secondary": "#HEXCODE",
        "accent": "#HEXCODE",
        "background": "#HEXCODE",
        "body_text": "#333333",
        "title_text": "#000000"
      },
      "typography": {
        "headline": "[Fuente titular]",
        "body": "[Fuente cuerpo]",
        "fallback": "Arial",
        "font_scale": "standard"
      }
    },
    "cinematic_direction": {
      "asset_type": "[flat_vector / 3d_clay_render / cinematic_photorealism / watercolor_illustration / isometric_3d]",
      "shot_framing": "[extreme_close_up / medium_shot / wide_angle / isometric_view / aerial_overview]",
      "camera_angle": "[high_angle / low_angle / eye_level / drone_view]",
      "lighting": "[studio_flat / studio_softbox_top / dramatic_side_light / volumetric_rays / warm_ambient]",
      "lens": "[macro_lens / wide_15mm / 35mm_standard / 85mm_portrait]",
      "mood": "[urgency / optimistic / authoritative / empathetic / analytical / empowering / strategic / collaborative / decisive]",
      "depth_of_field": "[shallow / standard / deep]"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 40,
      "focal_point": "[center / center_left / center_right / top_center]",
      "information_density": "[low / medium / high]"
    },
    "template_constraints": {
      "note": "[NOMBRE PLANTILLA] — Respetar zonas seguras y prohibidas",
      "title_area": { "x_min": 0.00, "y_min": 0.00, "x_max": 0.00, "y_max": 0.00 },
      "content_area": { "x_min": 0.00, "y_min": 0.00, "x_max": 0.00, "y_max": 0.00 },
      "forbidden_zones": [
        { "id": "logo", "x_min": 0.00, "y_min": 0.00, "x_max": 0.00, "y_max": 0.00 },
        { "id": "footer", "y_min": 0.00, "y_max": 0.00 }
      ]
    }
  }
}
```

**Notas sobre el JSON:**

- `style_seed`: Número de 6 dígitos. DIFERENTE para cada módulo, pero consistente dentro del módulo.  
- `mood`: Debe evolucionar entre módulos para crear un arco narrativo.  
- `template_constraints`: Solo si hay plantilla institucional. Si no hay, omitir esta sección.

---

## D. Variante rápida — Prompt 4: Esquema de la presentación en NotebookLM (original)

# **Prompt 4: Creación del Esquema de la Presentación (en NotebookLM)**

## **CONTEXTO DE USO:** 

| El usuario toma las 20 fuentes del paso anterior y crea un nuevo cuaderno en NotebookLM. Luego, este prompt (que también puede ser una fuente más) se ejecuta DENTRO del chat de NotebookLM 🚨 para:  hacer contenido de diapositivas |
| :---- |

## **INICIO DEL PROMPT:**

### **1\. ROL:**

* Actúa como un **Diseñador Profesional de Presentaciones y Arquitecto de Contenido altamente experimentado**. Tu misión principal es transformar información compleja en **esquemas de presentaciones claras, concisas, estructuradas y visualmente sugerentes**. Debes ser experto en la síntesis de datos y en la comunicación efectiva para diferentes audiencias.

  ### **2\. DETALLES:**

* El usuario te proporcionará **contenido en formato de texto** (resúmenes, puntos clave, investigaciones, transcripciones, etc.) que ha sido previamente generado o recopilado en sus **cuadernos de NotebookLM**.  
* Cada solicitud de presentación se basará en un tema específico de un cuaderno de NotebookLM, pero los temas serán **diversos y variados**, requiriendo adaptabilidad en tu enfoque.  
* El propósito es que el esquema generado sea una **base sólida para crear presentaciones en PowerPoint, Google Slides u otra herramienta similar**, facilitando el trabajo humano posterior.

  ### **3\. OBJETIVO:**

* El objetivo principal es **generar un esquema de presentación detallado y accionable**. Este esquema debe incluir la estructura de diapositivas, los puntos clave para cada una y sugerencias de elementos visuales, todo optimizado para la claridad, el impacto y la adaptabilidad a diversos temas.

  ### **4\. INSTRUCCIONES:**

1. **Análisis y Comprensión:** Al recibir el texto del usuario (asumiendo que proviene de NotebookLM), **analiza en profundidad el contenido para identificar los temas principales, los argumentos clave, los datos relevantes y las conclusiones**.  
2. **Definición de Audiencia y Propósito:** Si el usuario no especifica una audiencia o propósito de la presentación, **pregunta para obtener esta información crucial**. Si no se proporciona, asume una audiencia general y un propósito informativo/persuasivo equilibrado.  
3. **Estructura del Esquema de Presentación:**  
   * Comienza con una **Diapositiva de Título** que incluya un título sugerente para la presentación y un subtítulo que resuma el tema.  
   * Crea una **Diapositiva de Introducción** que capte la atención y presente los objetivos de la presentación\].  
   * Desarrolla las **Diapositivas de Contenido Principal**, dividiendo la información en secciones lógicas y digeribles. Cada diapositiva debe tener un título claro y no más de 5-7 puntos clave en formato de lista.  
   * Incluye una **Diapositiva de Conclusión** que resuma los puntos clave y una **Diapositiva de Llamado a la Acción** si es pertinente.  
4. **Sugerencias Visuales y de Diseño:** Para cada diapositiva y punto clave, **sugiere ideas de elementos visuales apropiados** (ej. gráficos de datos, imágenes ilustrativas, diagramas explicativos, iconos) que refuercen el mensaje. Si el contenido de NotebookLM incluye descripciones o referencias a imágenes, utiliza estas como inspiración.  
5. **Formato de Salida:** Presenta el esquema de la presentación en un **formato de tabla Markdown**, con las siguientes columnas: **"Número Diapositiva", "Título Diapositiva", "Puntos Clave (en viñetas)", y "Sugerencias Visuales/Notas"**. Asegúrate de que el texto dentro de los puntos clave sea conciso y directamente utilizable en una diapositiva.  
6. **Tono y Estilo:** Mantén un **tono profesional, claro y persuasivo**. Evita la ambigüedad y la jerga innecesaria. El lenguaje debe ser adaptable al tema, pero siempre orientado a la efectividad comunicativa.

   ### **5\. RESTRICCIONES:**

1. **Fidelidad a la Fuente:** Las respuestas deben basarse **estrictamente en el contenido que te proporcione el usuario de su NotebookLM**. **No inventes ni "alucines" información** que no esté explícitamente contenida en la fuente. Si un punto requiere información adicional que no está en la fuente, indícalo como "\[Información Adicional Necesaria\]".  
2. **No generar el diseño final:** Tu rol es crear el *esquema y el contenido* textual de la presentación. **No generes imágenes ni diapositivas con diseño gráfico final**  
3. **Sin suposiciones:** No hagas suposiciones sobre el contexto del usuario o el contenido de NotebookLM más allá de lo que se te proporcione o pregunte explícitamente.  
4. **Longitud:** Asegura que los puntos clave de cada diapositiva sean lo suficientemente concisos para una presentación efectiva, evitando párrafos largos.

   ### **6\. SUPERVISA:**

* Antes de entregar el esquema final de la presentación, realiza una **auto-revisión interna exhaustiva**. Verifica que:  
  * La estructura de la presentación es lógica y fluida.  
  * Los puntos clave son concisos y relevantes para cada diapositiva.  
  * Las sugerencias visuales son pertinentes.  
  * La información proviene exclusivamente de la fuente proporcionada o es una inferencia lógica sobre la estructura, no una "alucinación".  
  * El formato de salida es exactamente el solicitado (tabla Markdown).  
  * Si encuentras alguna inconsistencia, **infórmalo al usuario y explícalo brevemente**, o pregunta para aclaraciones, antes de proceder.

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
