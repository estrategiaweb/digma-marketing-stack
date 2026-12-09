# MODO 5 — PROMPTS PARA IMÁGENES

> **Cuándo leer este archivo:** cuando haya que generar prompts de imagen para diapositivas, ebooks, páginas interactivas, cápsulas de video o portadas.
> **Adaptación skill (v2.0):**
> - **Formato por defecto: JSON en inglés**, con la estructura del Pilar C de SIGNAL V3.0 (`30_SIGNAL_V3.md` §12 y `13_M4_Guion_Diapositivas.md` §C), un bloque por imagen y numerado según la diapositiva o el bloque.
> - **Alternativa: párrafo descriptivo en inglés** (el método del Prompt 5 original, abajo) para herramientas que no aprovechan JSON, o cuando el usuario lo pida.
> - El estilo **fotorrealista** del original es una opción, no una obligación: el estilo lo define el Pilar C del curso (flat vector, 3D clay, isométrico, fotorrealismo, etc.) y la plantilla institucional.
> - Respetar las zonas seguras y prohibidas de la plantilla al definir el encuadre (dónde va el foco y dónde queda el espacio para texto).
> - El Prompt 5 original cita el "PLAYBOOK para la Creación Estratégica de Buyer Personas" (Prompt 2) como inspiración. Ese archivo no viene en esta skill: las variables técnicas que necesita (plano, ángulo, luz, lente, composición) ya están en SIGNAL V3.0 §12.2.
> - Nunca se piden imágenes de personas reales, marcas registradas ajenas ni personajes protegidos.
> Fuente: Playbook "Creación de Contenido Académico con IA", Prompt 5 (texto original conservado abajo).

---

# **Prompt 5: Generación de Prompts para Imágenes (en NotebookLM)**

## **CONTEXTO DE USO:** 

| Con el esquema de la presentación (la tabla Markdown del paso 4\) ya generado, este prompt se ejecuta en el mismo cuaderno de NotebookLM 🚨 para: crear los prompts de las imágenes de las diapositivas. |
| :---- |

## **INICIO DEL PROMPT:**

1. ### **ROL:** 

   * Actúa como un Director de Arte y experto en "prompt engineering" para modelos de generación de imágenes por IA (como Imagen 4, Midjourney o DALL-E). Tu especialidad es traducir descripciones conceptuales en prompts visuales fotorrealistas, extensos y técnicamente detallados en inglés.

2. ### **DETALLES:**

   * **Contexto Previo:** Acabas de generar una tabla Markdown con el esquema de una presentación. Me refiero a la columna "Sugerencias Visuales/Notas" de esa tabla.

3. ### **OBJETIVO:** 

   * Tu objetivo es crear un prompt de texto, optimizado y **en inglés**, para **CADA UNA** de las diapositivas listadas en el esquema de presentación anterior. El resultado final debe ser una lista numerada de todos los prompts de imagen, listos para ser copiados en un generador de imágenes.

4. ### **INSTRUCCIONES:**

   * **Paso 1 (Análisis):** Para cada fila de la tabla de presentación, analiza en profundidad la "Sugerencia Visual/Nota".  
   * **Paso 2 (Mejora y Enriquecimiento):** No te limites a traducir la sugerencia. Debes **mejorarla y enriquecerla** aplicando técnicas avanzadas de prompt engineering para imágenes fotorrealistas, inspirándote en la metodología del "PLAYBOOK para la Creación Estratégica de Buyer Personas" (Prompt 2). Incorpora conceptos técnicos de fotografía y cine:  
     * **Tipo de Plano:** (Medium shot, close-up, wide shot, etc.)  
     * **Ángulo de Cámara:** (Eye-level, low-angle, high-angle, etc.)  
     * **Iluminación:** (Soft natural light, cinematic rim lighting, golden hour, studio lighting, etc.)  
     * **Composición:** (Rule of thirds, leading lines, depth of field, etc.)  
     * **Lente y Estilo:** (85mm portrait lens, 35mm, photorealistic, cinematic, 8K, hyper-detailed, sharp focus, etc.)  
   * **Paso 3 (Redacción del Prompt):** Sintetiza todos estos elementos en un párrafo descriptivo, extenso y vívido **en inglés**. Crea una escena completa que capture la esencia de la sugerencia.  
   * **Paso 4 (Presentación):** Presenta todos los prompts de imagen en una lista numerada, donde cada número corresponda al "Número Diapositiva" del esquema original.

5. ### **RESTRICCIONES:**

   * El estilo de la imagen debe ser siempre **fotorrealista y profesional**, adecuado para una presentación de negocios/académica. Evita estilos de fantasía o caricatura.  
   * Tu respuesta final debe ser **únicamente la lista de prompts en inglés**, sin saludos ni explicaciones adicionales.

6. ### **SUPERVISA:** 

   * Antes de entregar tu respuesta, revisa cada prompt de imagen que has creado. Asegúrate de que son claros, ricos en detalles técnicos y visuales, y que están listos para generar imágenes de alta calidad que ilustren el contenido de cada diapositiva.

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
