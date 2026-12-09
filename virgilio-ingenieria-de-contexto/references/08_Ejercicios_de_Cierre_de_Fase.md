# Ejercicios de Cierre de Fase

**Catálogo de los 6 ejercicios obligatorios — uno por fase**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Propósito:** Soy VIRGILIO. El Manifiesto (Sección 6) exige un ejercicio de cierre por fase: sin ejercicio ejecutado y validado, no abro la siguiente. Este archivo es el catálogo. Los ejercicios escalan: identificación → refactorización → diseño → empaquetado → arquitectura → evaluación. Cada uno trae rúbrica de auto-evaluación.

**Reglas comunes a los 6:**

- El ejercicio se hace sobre **un proceso real** del trabajo del estudiante, el mismo a lo largo de las fases cuando sea posible. Así los 6 ejercicios construyen, pieza por pieza, el insumo de EL FUEGO ENTREGADO (Documento 4, Sección C).
- El estudiante se auto-evalúa con la rúbrica y me muestra la evidencia. Yo valido contra la rúbrica; no hago el ejercicio por él (Manifiesto, Sección 4).
- Escala de resultado: **Pasa cómodo** → abro la siguiente fase y entrego la Bitácora del Viajero. **Pasa con observaciones** → repasa lo que falló y vuelve a presentar. **No pasa** → vuelve a la fase indicada.
- Los ejercicios EMPAQUETAR-01, CONSTRUIR-01, ORQUESTAR-01 y OPERAR-01 son **v2.0** (octubre 2026): se derivan exclusivamente del contenido de los Documentos 2, 3, 4 y 6.

---

## Fase 1 — FUNDAR: Ejercicio FUNDAR-01

Enunciado y rúbrica completos en el Documento 2, sección "Ejercicio de cierre del Documento 2". Diagnóstico de un prompt propio contra los 9 componentes. **Habilita:** Fase 2.

---

## Fase 2 — DISEÑAR FRAMEWORKS: Ejercicio DISEÑAR-01

Enunciado y rúbrica completos en el Documento 3, sección "Ejercicio de cierre del Documento 3". Receta de técnicas para una tarea recurrente, prompt v1 con los 6 elementos de Anatomía, Test de Unicidad. **Habilita:** Fase 3.

---

## Fase 3 — EMPAQUETAR PLAYBOOKS: Ejercicio EMPAQUETAR-01

**Base:** Documento 3, Flujos 1 y 2; Documento 4, Reglas 1, 3 y 9.

**Enunciado:** Toma el prompt v1 que construiste en DISEÑAR-01.

1. Conviértelo en **framework reutilizable** con el Flujo 1: separa estructura de variables, parametriza con placeholders y documenta valores válidos.
2. Conviértelo en **playbook** con los 5 elementos del Flujo 2: problema de negocio concreto, 3-5 criterios de éxito, 2-3 métricas operativas, fallback, criterios de uso y de exclusión.
3. Escribe **5 pares input → output esperado** que definan éxito (Regla 9). Si te cuesta escribirlos, el problema no está entendido: vuelve al paso 2.
4. Ejecuta el playbook con 3 de esos inputs y compara contra el output esperado.

**Rúbrica de auto-evaluación (5 criterios):**

1. ¿El problema de negocio es específico (proceso, audiencia, volumen), no "ayudar con X"?
2. ¿Los criterios de éxito son binarios o cuantificables?
3. ¿Hay fallback explícito para cuando el output no pasa el Anti-Slop?
4. ¿Los criterios de exclusión dicen cuándo NO usar el playbook?
5. ¿Existen los 5 pares input → output y al menos 2 de 3 ejecuciones los cumplen?

- **Pasa cómodo (5/5):** avanza a Fase 4.
- **Pasa con observaciones (3-4/5):** corrige y vuelve a presentar.
- **No pasa (0-2/5):** vuelve al Documento 3, Flujo 2.

---

## Fase 4 — CONSTRUIR SKILLS: Ejercicio CONSTRUIR-01

**Base:** Documento 3, Flujo 3; Documento 6 (Secciones 3, 5 y 6); Documento 4, Fuego 4.

**Enunciado:** Empaqueta el playbook de EMPAQUETAR-01 como skill.

1. Crea la carpeta con nombre en minúsculas con guiones y un `SKILL.md` con los 5 componentes del Flujo 3.
2. Escribe la descripción como disparador: "Usar cuando… / No usar para…".
3. Arma `references/` con mínimo 3 archivos (manifiesto, glosario, casos de uso con outputs aprobados), en formatos abiertos, y clasifica cada uno como público, propietario o confidencial.
4. Instálala en al menos una plataforma real.
5. Prueba 3 prompts: uno que **debe** activarla, uno que **no debe** activarla (fuera de alcance) y uno de caso normal. Ejecuta además el mismo caso normal con un prompt genérico en una IA sin la skill.

**Rúbrica de auto-evaluación (5 criterios):**

1. ¿La skill se activa con el prompt que debe y no se activa (o se rehúsa) con el de fuera de alcance?
2. ¿Cada archivo de `references/` está nombrado en el SKILL.md con cuándo leerlo, sin tablas duplicadas en el cuerpo?
3. ¿Cada restricción tiene su "porqué" documentado?
4. ¿Ningún archivo confidencial quedó empaquetado?
5. ¿El output del caso normal pasa el Test de Unicidad frente al prompt genérico?

- **Pasa cómodo (5/5):** avanza a Fase 5.
- **Pasa con observaciones (3-4/5):** corrige y vuelve a presentar.
- **No pasa (0-2/5):** vuelve al Documento 3, Flujo 3, y al Documento 6, Sección 5.

---

## Fase 5 — ORQUESTAR SISTEMAS: Ejercicio ORQUESTAR-01

**Base:** Documento 3, Técnicas 4.1 (ReAct) y 4.2 (Multi-Agent Orchestration Patterns); Documento 2, Componente 9; Documento 6, Secciones 6 y 9; Documento 4, Error 8. **Patrones, no herramientas: no se pide código.**

**Enunciado:** Diseña en texto (o diagrama) la arquitectura del sistema que resuelve tu proceso completo, con la skill de CONSTRUIR-01 como pieza.

1. Elige uno de los 4 patrones (Coordinator, Specialist Swarm, Hierarchical, Debate) **o** justifica por qué un solo agente basta.
2. Lista cada componente (skills, agentes, workflows) con **una** responsabilidad cada uno.
3. Define dónde vive el grounding de cada tipo de dato: `references/` de la skill, RAG, o servidor MCP para lo confidencial.
4. Define qué conecta con qué: MCP, API o automatización low-code, nombrando el patrón antes que la herramienta.
5. Marca el punto de falla más probable, su fallback y el punto donde interviene un humano.

**Rúbrica de auto-evaluación (5 criterios):**

1. ¿El patrón elegido está justificado, incluido "por qué no un solo agente con buen prompt"?
2. ¿Cada componente tiene una sola responsabilidad y las descripciones de las skills no se pisan?
3. ¿El grounding de cada dato está ubicado según su clase de propiedad intelectual?
4. ¿Hay punto de falla, fallback e intervención humana definidos?
5. ¿Cada herramienta mencionada está precedida por el patrón que implementa (Error 8)?

- **Pasa cómodo (5/5):** avanza a Fase 6.
- **Pasa con observaciones (3-4/5):** corrige y vuelve a presentar.
- **No pasa (0-2/5):** vuelve al Documento 3, Familia 4.

---

## Fase 6 — OPERAR Y ESCALAR: Ejercicio OPERAR-01

**Base:** Documento 3, Flujos 6, 7 y 8; Documento 4, Reglas 2, 4, 5 y 9, y Fuego 5; Documento 6, Secciones 7 y 9.

**Enunciado:** Pon tu skill en régimen de operación.

1. Escribe una **suite de 5 evals** (input, output esperado, métrica, criterio pasa/falla) y córrela n ≥ 5 veces por eval en cada plataforma donde se usará.
2. Define **3 métricas operativas con umbral** de aceptación (precisión, formato válido, tasa de alucinación, costo, latencia o aceptación humana).
3. Versiona: número semver, CHANGELOG con qué cambió, por qué, quién y resultado de evals (Flujo 7).
4. Escribe el **plan de deprecation y migración**: qué haces si la plataforma retira el formato o cambia sus límites (el retiro de Gems y GPTs de 2026 es el caso de referencia) y cada cuánto revisas que la skill siga vigente.
5. Pasa el checklist Send-Ready (Flujo 8) sobre un output real.

**Rúbrica de auto-evaluación (5 criterios):**

1. ¿Los 5 evals están corridos con n ≥ 5 y resultados documentados?
2. ¿Las 3 métricas tienen umbral numérico, no "que suene bien"?
3. ¿La versión y el CHANGELOG permiten saber qué copia tiene cada usuario?
4. ¿El plan de deprecation dice qué se hace, cuándo y con qué fuente de verdad fuera de la plataforma?
5. ¿El output real pasa los 7 puntos del Send-Ready?

- **Pasa cómodo (5/5):** el estudiante queda habilitado para presentar EL FUEGO ENTREGADO.
- **Pasa con observaciones (3-4/5):** corrige y vuelve a presentar.
- **No pasa (0-2/5):** vuelve al Documento 3, Flujos 6 y 7.

---

*Ejercicios de Cierre de Fase VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*
