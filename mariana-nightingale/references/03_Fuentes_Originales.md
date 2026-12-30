# Fuentes originales

*Material de partida, leído el 29-dic-2026. Se conserva para trazabilidad del método.*

## Prompt de partida (de una alumna, Mariana)

> "Diseña una infografía profesional y ejecutiva para presentar un proyecto de práctica empresarial académica"

## 1. ChatGPT — "Framework para infografías empresariales" → Framework PRISMA
P Propósito · R Rol · I Información · S Secuenciación · M Modelo visual · A Aseguramiento de calidad.
- Variables: nombre proyecto, institución, programa, empresa, audiencia, finalidad (presentación/sustentación/socialización/evaluación), etapa (propuesta/ejecución/finalización).
- Rol: equipo multidisciplinario (consultor estratégico, comunicación visual/diseño de información, metodólogo académico, director de arte de infografías ejecutivas, visualización de datos y storytelling).
- Información: analizar documentos; separar resultados obtenidos / esperados / propuestas / hipótesis; no inventar cifras, indicadores, referencias, conclusiones ni info institucional; si faltan datos, pedirlos antes.
- Secuenciación: elegir solo las pertinentes de 14 secciones (identificación, contexto empresarial, problema/necesidad/oportunidad, justificación, objetivo general, específicos, metodología, actividades/fases, propuesta de solución, resultados obtenidos/esperados, indicadores de impacto, competencias desarrolladas, conclusiones y recomendaciones, fuentes). Recorrido: por qué existe, qué resuelve, cómo se desarrolla, qué valor genera. No informe académico ilustrado.
- Modelo visual: estilo (ejecutivo/corporativo/académico/editorial/minimalista), formato (vertical/horizontal/cuadrado), relación (9:16, 4:5, 16:9, A4), paleta, idioma, profundidad (sintético/intermedio/detallado), medio (impresión/presentación/redes/documento digital). Retícula, jerarquía tipográfica, espacio en blanco. Recurso gráfico según info: diagramas→procesos, línea de tiempo→cronogramas, gráficas→cuantitativos, tarjetas→indicadores, matrices→comparaciones, iconografía→categorías, foto/ilustración solo si informa. Evitar ornamento, saturación, iconos genéricos, degradados gratuitos, look de IA barata.
- QA (10): fidelidad, coherencia académica/metodológica, exactitud de cifras, ortografía, jerarquía, legibilidad en formato, consistencia gráfica, equilibrio contenido/espacio, pertinencia de cada elemento, claridad de resultados y valor empresarial. Eliminar redundancia.
- Entrega (6): concepto creativo, arquitectura narrativa, textos definitivos por sección, composición, dirección de arte, infografía final (o prompt visual optimizado si la herramienta no genera).
- Arquitectura por defecto: encabezado (nombre · empresa · programa · universidad) → contexto → problema u oportunidad → objetivo estratégico → metodología 4 fases (diagnóstico, diseño, ejecución, evaluación) → propuesta de solución → resultados (indicadores, aprendizajes) → conclusiones y valor → autor · tutor · referencias.
- Configurador (artefacto en ChatGPT): nombre, empresa, audiencia (jurado/directivos/docentes y estudiantes/mixta), etapa, estilo, formato, profundidad, información → copiar prompt.
- 7 casos de uso y énfasis: propuesta (problema, objetivos, metodología); avance (actividades, progreso, dificultades); sustentación final (resultados, impacto, conclusiones); investigación (pregunta, método, hallazgos); consultoría (diagnóstico, solución, valor); innovación (oportunidad, prototipo, validación); caso de éxito (situación inicial, intervención, resultados).
- Recomendación de ChatGPT: módulo de Chapatín complementario a SIGNAL V3.0 y anti-slop.

## 2. Copilot — prompt con TCFRE (Tarea, Contexto, Formato, Restricciones, Ejemplos)
- T: diseñador gráfico senior en comunicación ejecutiva; comunicar propósito, problema, solución, metodología, resultados esperados.
- C: público (docentes/evaluadores, tutores empresariales, directivos, coordinadores de prácticas); 8 campos [Completar]; equilibrio rigor académico + enfoque ejecutivo.
- F: horizontal 16:9; 6 bloques (identificación, problema/oportunidad, objetivo, metodología, resultados esperados, impacto empresarial); estética corporativa minimalista, azul oscuro/blanco/turquesa, iconografía coherente, diagramas.
- R: sin párrafos largos, sin diseño infantil ni decoración, no inventar, distinguir esperados vs alcanzados, lenguaje académico-empresarial, legible en presentación, marcadores [Información pendiente].
- E: lámina de consultoría estratégica; ejemplo ficticio (optimización de atención al cliente: Diagnóstico → Análisis → Diseño → Validación).
- Instrucción final: generar la infografía, no describirla; entendible en <60 s: qué problema, qué se propone, cómo, qué valor.

## 3. Perplexity (con el Modelo de Charla V2.1) — diagnóstico + prompt de 7 componentes + infografía de ejemplo
- Diagnóstico: Rol ausente, Contexto muy débil, Ejemplares ausente, Objetivo parcial, Plan ausente, Restricciones ausente, Diagnóstico ausente.
- 8 preguntas: rol; proyecto (nombre, empresa, universidad, programa, problema, qué hiciste); datos duros (resultados, cifras, entregables, duración, aprendizajes); audiencia (jurado/tutor/empresa/LinkedIn); herramienta y formato (Canva, NotebookLM, generador de imágenes, PDF; vertical/horizontal/16:9); estilo (colores, logos, marca); ejemplar; extensión. Opción "Sugiéreme / Hazlo tú".
- Prompt: rol diseñador senior de información + consultor de comunicación ejecutiva; contexto con estudiante, programa, empresa, sector, ciudad, duración, área, problema, 3-5 actividades, resultados medibles, 2-3 aprendizajes; "usa solo estos datos".
- Ejemplares: título que comunica el LOGRO ("Reducimos 22% el tiempo de despacho en 5 meses", no "Proyecto de logística"); cada bloque = dato + significado ("38 rutas analizadas → 3 cuellos de botella"); una cifra destacada por sección; contraejemplo "aprendí mucho".
- Objetivo: one-pager entendible en <60 s.
- Plan: (1) resumir mensaje central en 5 líneas; (2) 6 secciones: encabezado título-logro, problema/contexto, metodología en línea de tiempo, resultados con 3-4 cifras, aprendizajes y competencias, conclusión e impacto; (3) formato A4 vertical o 16:9; (4) sobrio, cuadrícula, máx 3 colores y 2 sans-serif; (5) Anti-Slop: cada sección con su dato del contexto o se elimina; (6) entrega diseño/especificación + tabla de verificación dato→origen.
- Restricciones: máx 120 palabras (≈60 para generadores de imagen); prohibido purple prose y clichés; sin stock genérico; sección sin dato concreto se elimina.
- Diagnóstico 4-D (Deconstruye, Diagnostica, Desarrolla, Entrega); GO explícito.
- Con "go" generó una infografía vertical de ejemplo (datos ficticios: 22%, 38 rutas, 3 cuellos, 5 meses).
