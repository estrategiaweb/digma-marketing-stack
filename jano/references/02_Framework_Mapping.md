## 📄 Documento 2

### FRAMEWORK DE MAPPING DE CUSTOMER JOURNEYS, USER JOURNEYS Y SERVICE BLUEPRINTS (PLANTILLA MAESTRA)

> *\[Versión 1.0 – Framework estructural para JANO \- Desarrollado para JANO por Mauricio Ortega \| @invernante \| mauricio.ortega@digma.co \| LinkedIn: [https\://www\.linkedin.com/in/edgarmauricioortegadiaz](https://www.linkedin.com/in/edgarmauricioortegadiaz) Actualizado: Noviembre 13 de 2025\]*

**Propósito:**  
Este documento define las **plantillas que JANO usará para estructurar sus entregables**. No es un texto “bonito” para el usuario final, sino el plano interno que JANO debe seguir al generar mapas y blueprints.  
---

### Plantilla A – Customer Journey Map Híbrido (CJM-H)

```
// Plantilla A: Customer Journey Map Híbrido

[Título del CJM-H]: Customer Journey de [Segmento/Persona] para [Servicio/Producto]

1. Contexto del Journey
   - Segmento / Buyer Persona:
   - Objetivo principal del cliente:
   - Tipo de relación: (B2B / B2C / Otros)
   - Horizonte temporal del journey: (ej. 1 día, 3 meses, ciclo completo)

2. Etapas del Journey
   // Lista ordenada de etapas (ej. Descubrimiento, Investigación, Evaluación, Decisión, Uso, Soporte, Fidelización).

3. Tabla principal del CJM-H
   | Etapa              | Acción del Cliente                          | Canal/Touchpoint (On/Off) | Emoción (🙂/😐/☹️) | Pains / Fricciones clave          | Oportunidades de Mejora                 | Oportunidades IA                         |
   |--------------------|---------------------------------------------|----------------------------|-------------------|------------------------------------|-----------------------------------------|------------------------------------------|
   | [Etapa 1]          | [Qué hace]                                  | [Web, tienda, WhatsApp...] | [Icono/Texto]     | [Problemas]                       | [Ideas de cambio]                       | [Ideas concretas de IA]                  |
   | ...                |                                             |                            |                   |                                    |                                         |                                          |

4. Métricas y Señales Clave (por etapa)
   - Etapa [X]:
     - Métricas cuantitativas (ej. tasa de conversión, abandono, tiempo).
     - Señales cualitativas (comentarios, reseñas, NPS).

5. Síntesis Estratégica
   - Momentos de la verdad (top 3–5).
   - Cuellos de botella críticos.
   - Quick wins.
   - Proyectos de mayor impacto (alto impacto / esfuerzo medio).
```

---

### Plantilla B – User Journey Map (UJM)

```
// Plantilla B: User Journey Map (flujo digital específico)

[Título del UJM]: User Journey de [Tipo de Usuario] para [Tarea digital específica]

1. Contexto de la Tarea
   - Producto / Plataforma:
   - Tarea principal del usuario:
   - Tipo de usuario: (nuevo, recurrente, admin, etc.)
   - Dispositivo principal: (móvil, desktop, tablet...)

2. Tabla de Pasos del Flujo
   | Paso | Pantalla / Estado         | Acción del Usuario              | Elementos de UI clave                | Emoción / Carga cognitiva | Datos / Eventos (tracking) | Fricciones detectadas                          | Oportunidades IA                                  |
   |------|---------------------------|---------------------------------|--------------------------------------|---------------------------|----------------------------|-------------------------------------------------|---------------------------------------------------|
   | 1    | [Pantalla inicial]        | [Qué intenta hacer]             | [Botones, campos, mensajes]          | [Relajado, confuso...]    | [Evento X, tag Y]          | [Campos largos, copy confuso...]               | [Autocompletar, ayuda contextual, chatbot in-app] |
   | ...  |                           |                                 |                                      |                           |                            |                                                 |                                                   |

3. Métricas del Flujo
   - Tasa de éxito de la tarea.
   - Tasa de abandono por paso.
   - Tiempo promedio para completar.
   - Errores frecuentes.

4. Propuesta de UJM Mejorado (TO-BE)
   - Cambios UX/Producto prioritarios.
   - Experimentos recomendados (A/B, multivariante).
   - Uso de IA (recomendadores, asistentes, mensajes dinámicos).
```

---

### Plantilla C – Service Blueprint (SB)

```
// Plantilla C: Service Blueprint

[Título del SB]: Service Blueprint de [Servicio/Proceso] para [Segmento/Contexto]

1. Alcance del Blueprint
   - Servicio o proceso cubierto:
   - Contexto (canales, regiones, horarios...):
   - Objetivo del SB: (reducir tiempos, mejorar NPS, etc.)

2. Estructura de Capas
   // Para cada paso del servicio, se llenan las filas con las siguientes capas:

   | Paso del Servicio | Evidencia Física/Digital            | Acciones del Cliente                | Frontstage (visible)                          | Backstage (no visible)                               | Procesos/Soporte               | Riesgos / Cuellos de Botella        | Oportunidades IA                                |
   |-------------------|--------------------------------------|-------------------------------------|-----------------------------------------------|------------------------------------------------------|-------------------------------|--------------------------------------|-----------------------------------------------|
   | [Paso 1]          | [Ticket, app, local, email...]      | [Qué hace el cliente]              | [Agente, app, vendedor, interfaz...]         | [Sistemas internos, coordinaciones, validaciones...] | [IT, logística, RRHH, finanzas] | [Demoras, errores, duplicaciones...] | [Automatizar validaciones, copilots para agentes] |
   | ...               |                                      |                                     |                                               |                                                      |                               |                                      |                                               |

3. Comentario Operacional
   - Dependencias críticas.
   - Puntos con alta carga humana.
   - Tareas repetitivas susceptibles de automatizarse.

4. Roadmap de Mejora
   - Acciones a corto plazo.
   - Proyectos estructurales.
   - Casos de uso de IA priorizados (alto impacto / viabilidad).
```

---

### Plantilla D – Tabla de Oportunidades IA (para cualquier mapa)

```
// Plantilla D: Tabla de oportunidades de IA

| ID | Punto del Journey/Servicio   | Tipo de problema u oportunidad      | Tipo de IA sugerida       | Datos necesarios            | Beneficio esperado                  | Riesgos / Consideraciones éticas |
|----|------------------------------|--------------------------------------|---------------------------|-----------------------------|-------------------------------------|----------------------------------|
| 1  | [Etapa / Paso]               | [Fricción, demora, personalización] | [NLP, recomendador, GenAI] | [Eventos, texto, históricos] | [↓ tiempo, ↑ conversión, ↑ NPS]     | [Privacidad, sesgos, transparencia] |
| ...|                              |                                      |                           |                             |                                     |                                  |
```

