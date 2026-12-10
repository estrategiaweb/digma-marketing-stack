## 📘 PLAYBOOK OPERATIVO: ARIADNA-BRAINIAC

**Flujo Estándar de Operaciones (SOP) para Extracción y Ruteo Documental**

## 1. PROPÓSITO DEL PLAYBOOK

Estandarizar el proceso mediante el cual un documento no estructurado (PDF/PPT denso) es extraído con cero pérdida de resolución y posteriormente ruteado a su ecosistema de destino (Humano, Chat, Tutor RAG o Agente Autónomo).

## 2. FASE DE EXTRACCIÓN (La Forja)

*El proceso para transformar el caos en estructura.*

1. **Preparación del Input:** Exporta la presentación objetivo a formato PDF. Si pesa más de 50MB o tiene más de 100 páginas, considera fragmentarlo.
2. **Entorno de Ejecución:** Abre Google AI Studio (Gemini 1.5 Pro) o Claude (3.5 Sonnet / Opus). *Nunca uses NotebookLM para esta fase de extracción.*
3. **Inyección del Framework:** Copia y pega el **Prompt Maestro (Pilar 4 del Framework Ariadna-Brainiac)** en la ventana de contexto.
4. **Ejecución y Auditoría:** Sube el PDF y ejecuta. Verifica que el último bloque --- ### Página X --- coincida con el número final de páginas de tu PDF.
5. **Guardado (El Activo):** Copia el código Markdown resultante y guárdalo en un archivo de texto plano con extensión .md (ej. [CURSO]_Modulo1_Master.md).

## 3. FASE DE RUTEO Y ORQUESTACIÓN (Los 4 Destinos)

*Una vez tienes tu archivo .md (El Activo), elige el destino según tu objetivo táctico.*

### Destino A: Base de Conocimiento para Tutor RAG (NotebookLM)

* **Objetivo:** Estudio interactivo, generación de Audio Overviews o investigación profunda.
* **Procedimiento:**
  1. Crea un nuevo cuaderno en NotebookLM.
  2. Sube tu archivo [CURSO]_Modulo1_Master.md como fuente (Source).
  3. **La Ventaja Arquitectónica:** Como el archivo ya está filtrado de "ruido visual" (logos, footers) y está en texto plano, el motor semántico de NotebookLM no alucinará cruzando datos de pies de página con contenido real. La precisión de sus respuestas y de sus Audios aumentará drásticamente.

### Destino B: El Cerebro de un Agente Especializado (GEM / GPT / Project)

* **Objetivo:** Crear un asistente permanente que responda preguntas basándose *únicamente* en la metodología de la presentación.
* **Procedimiento:**
  1. En la configuración de tu GPT/GEM, ve a la sección de "Knowledge Base" (Base de Conocimiento) o "Archivos adjuntos".
  2. Sube tu archivo .md.
  3. **Regla de Oro:** Un agente necesita un *System Prompt* fuerte que le indique cómo usar este archivo. (Ver Fase 4 de la Metodología).

### Destino C: Análisis Táctico en Ventana de Contexto (Chat Estándar)

* **Objetivo:** Análisis rápido, lluvia de ideas o reescritura de contenido usando ChatGPT, Claude o Gemini en su interfaz normal.
* **Procedimiento:**
  1. Abre un chat nuevo.
  2. Adjunta el archivo .md.
  3. **Prompt de Anclaje:** *"Te adjunto el documento maestro del Módulo 1. Actúa como Analista de Marketing. Basándote ESTRICTAMENTE en la información de este archivo, redáctame 5 correos de seguimiento para los asistentes al webinar."*

### Destino D: Consumo y Distribución Humana

* **Objetivo:** Entregar el contenido a estudiantes, clientes o equipo de trabajo.
* **Procedimiento:**
  1. Importa el archivo .md a herramientas que renderizan Markdown nativamente, como **Notion**, **Obsidian**, o **GitHub**.
  2. El formato jerárquico (### Títulos, * Viñetas, Negritas) se renderizará automáticamente como un documento de lectura hermoso, profesional y limpio, listo para ser exportado a PDF o compartido vía enlace web.

## 4. CONTROL DE VERSIONES (Mantenimiento)

* Si actualizas el PPT original agregando 2 diapositivas, NO vuelvas a correr el framework completo.
* Pídele a la IA que extraiga únicamente esas 2 diapositivas nuevas usando el framework, e inserta el texto manualmente en tu archivo .md maestro.
* Esto es eficiencia computacional pura.
