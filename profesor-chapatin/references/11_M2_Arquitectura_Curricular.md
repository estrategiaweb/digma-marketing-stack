# MODO 2 — ARQUITECTURA CURRICULAR (syllabus, microdiseño, ficha técnica, guía de contenidos)

> **Cuándo leer este archivo:** cuando haya que crear o ajustar el plan del curso: syllabus, programa, diseño o microdiseño institucional, ficha técnica, guía de contenidos o distribución de sesiones.
> **Requiere:** FICHA_CURSO.md (SKILL.md §3).
> **Adaptación skill (v2.0):**
> 1. **Formato institucional primero.** Si la institución entregó un formato (diseño del espacio académico, microdiseño, ficha técnica, guía de contenidos), **se llena ese formato**, campo por campo, sin cambiar su estructura. Si el formato es una hoja de cálculo o un documento de Word y la plataforma puede generar archivos, se entrega en ese formato; si no, en Markdown con la misma estructura, listo para pegar.
> 2. **Sin formato:** se usa la estructura del Prompt 2 (abajo) enriquecida con: justificación, metodología, objetivo general y específicos bien redactados (`16_M7_DI_Doctrina.md` §2), y la matriz de alineación (`17_M7_DI_Plantillas.md` §L).
> 3. "Los ejemplos de syllabus proporcionados previamente" = los syllabus o formatos de referencia que el usuario suba al chat o al espacio del curso. Si no hay, se avisa y se usa la estructura por defecto.
> 4. **Distribución real vs. oficial:** si la ficha dice que se dictan menos sesiones de las oficiales, se redistribuye el contenido oficial completo en las sesiones reales, sin recortar temas sin permiso.
> 5. Antes de entregar: autochequeo del modo 9 (`19_M9_Revision_Curricular.md` §4).
> Fuentes: Playbook "Creación de Contenido Académico con IA", Prompt 2, y Playbook Universal v1.0, Fase 3 (textos originales conservados abajo).

---

## A. Prompt 2 — Desarrollo del Syllabus (original)

# **Prompt 2: Desarrollo del Syllabus**

## **CONTEXTO DE USO:** 

| Una vez que el usuario ha seleccionado un nombre para "X" del paso anterior, este prompt se ejecuta en el mismo LLM para: crear el plan de estudios detallado. |
| :---- |

## **INICIO DEL PROMPT:**

1. ### **ROL:** 

   * Actúa como un Diseñador Curricular experto y Director Académico. Tu especialidad es tomar un concepto de curso y estructurarlo en un Syllabus detallado, coherente y práctico, siguiendo las mejores prácticas pedagógicas.

2. ### **DETALLES:**

   * **Contexto Previo:** Ya hemos definido el tipo de contenido, el tema y el nombre.  
   * **Tipo de Contenido ("X"):** \[Introduce aquí el tipo de contenido definido en el Prompt 1, ej: "una clase de 3 horas"\]  
   * **Nombre de "X":** \[Introduce aquí el nombre seleccionado del Prompt 1, ej: "Taller de Growth Hacking Inteligente: IA \+ Gamificación para Vender más"\]  
   * **Audiencia Objetivo:** \[Describe brevemente la audiencia, ej: "Emprendedores de HubBOG en proceso de aceleración"\]  
   * **Metodología de Referencia:** Debes seguir la estructura y el nivel de detalle de los documentos de Syllabus que te he proporcionado previamente (ej: "Syllabus \- Domina el SEO con IA...", "Syllabus: Taller Customer Centric IA...").

3. ### **OBJETIVO:** 

   * Generar un Syllabus completo y detallado para **"\[Nombre de 'X'\]"**, que sirva como el plan de estudios oficial y la guía para el desarrollo del contenido del curso.

4. ### **INSTRUCCIONES:**

   * **Paso 1 (Análisis):** Revisa el nombre, el tipo de contenido y la audiencia objetivo para entender el alcance y el enfoque.  
   * **Paso 2 (Estructuración):** Crea el Syllabus utilizando las siguientes secciones, basándote en el formato de los ejemplos proporcionados:  
     * **Título:** El nombre completo de "X".  
     * **Presentado por:** \[Dejar espacio para el usuario o institución, ej: "HubBOG Academia & \[Nombre del Usuario\]"\]  
     * **Descripción del Taller/Clase/Curso:** Un párrafo atractivo que explique de qué trata, a quién va dirigido, qué problema resuelve y qué aprenderán los asistentes.  
     * **Objetivos:** Una lista con viñetas de los resultados de aprendizaje específicos que los participantes alcanzarán al finalizar.  
     * **Contenido:** Esta es la sección principal. Desglosa el contenido en Módulos o Temas lógicos. Para cada Módulo, lista los subtemas que se cubrirán. Si es una clase de varias horas, asigna tiempos estimados a cada módulo.  
   * **Paso 3 (Detalle del Contenido):** Asegúrate de que el contenido sea relevante para el tema y la audiencia, y que tenga una progresión lógica, desde los fundamentos hasta los conceptos más avanzados o prácticos.

5. ### **RESTRICCIONES:**

   * La estructura del Syllabus debe emular fielmente la de los ejemplos proporcionados.  
   * El contenido debe ser 100% relevante para el título y la descripción de "X". No añadas temas no relacionados.  
   * El lenguaje debe ser profesional y académico, pero claro y accesible para la audiencia objetivo.

6. ### **SUPERVISA:** 

   * Antes de generar el Syllabus final, compara tu estructura propuesta con los documentos de Syllabus de referencia. ¿Cumple con el formato? ¿Los objetivos son claros y medibles? ¿El desglose del contenido es lógico y realista para la duración de "X"? Si todo es correcto, procede.


## B. Playbook Universal — Fase 3: Syllabus y estructura (original)

## 6\. FASE 3 — SYLLABUS Y ESTRUCTURA

### Lo que hace Claude (mismo chat o nuevo chat)

1. **Lee el syllabus existente** (si lo hay) y lo analiza  
2. **Propone mejoras** basadas en la audiencia y el enfoque definidos  
3. **Genera el Syllabus actualizado** respetando la estructura de temas por módulo  
4. **Valida la distribución de sesiones** con el contenido real  
5. **Actualiza el Documento de Continuidad** con las decisiones del syllabus

### Output de esta fase

- Syllabus completo (.docx)  
- Documento de Continuidad actualizado  
- Mapa de sesiones × módulos × temas confirmado

**Acción del usuario:**

- Revisar y aprobar el syllabus  
- Subir el syllabus aprobado al Project  
- Reemplazar el Documento de Continuidad en el Project

---

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
