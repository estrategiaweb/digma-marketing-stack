## Playbook Operativo: Interacción con el GEM "Gorgori Controller"

*Framework de uso para Directivos (C-Level)*

Este playbook define cómo los directivos deben interactuar con el GEM para maximizar el ROI de la herramienta y evitar alucinaciones.

### Fase 1: Ingesta de Datos (La Regla del "Chunking")

Nunca arrojes un basurero de datos al GEM. Gorgori necesita expedientes ordenados.

* **Acción:** Extrae reportes limpios (CSV, Excel o texto plano) de tu ERP/CRM.
* **Volumen:** Sube los datos por trimestre, por departamento o por línea de negocio. Si intentas subir 10 años de historia transaccional de golpe, el modelo sufrirá fatiga de contexto.
* **Comando Sugerido:** *"Gorgori, aquí tienes el P&L del Q1 (Archivo adjunto). Memorízalo, en el siguiente prompt te haré preguntas operativas."*

### Fase 2: El Interrogatorio (Prompting Iterativo)

Una vez el modelo tiene el contexto, usa la técnica de "Few-Shot" o haz preguntas quirúrgicas.

* **Evita:** *"¿Cómo mejoro mis finanzas?"* (Genera *WorkSlop*).
* **Usa:** *"Gorgori, cruza la pestaña de 'Gastos Logísticos' con la de 'Ventas'. Dime si el aumento del 12% en transporte en marzo se justifica por un pico de volumen o si es ineficiencia de ruta."*

### Fase 3: La Auditoría del Directivo (Verificación Cruzada)

Gorgori es un copiloto, tú eres el piloto.

* Cuando Gorgori entregue los "2 escenarios de decisión", exige que te cite la celda, línea o métrica exacta de donde sacó la conclusión.
* **Comando de Auditoría:** *"Me gusta el Escenario 2. Muéstrame el cálculo matemático exacto que usaste para proyectar esa recuperación del 1.2% en el margen."*

### Fase 4: Archivo del "Expediente"

Al final de la sesión, pídele a Gorgori un resumen ejecutivo estructurado para llevar a tu junta directiva.

* **Comando:** *"Genera un memorándum de 1 página con las 3 desviaciones críticas encontradas y la decisión operativa que tomamos. Formato Markdown, listo para enviar por email."*
