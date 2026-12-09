# G2 — TAXONOMÍA DEL SLOP

*(Fase 1 del Manifiesto: FUNDAR — Argos no puede auditar lo que no sabe nombrar)*

---

### 1\. Definición general — el paraguas

**`[GENÉRICO]`** Según el documento fuente: **Slop** es toda producción generativa que maximiza apariencia de suficiencia y minimiza compromiso con verdad, trazabilidad, densidad o utilidad verificable. Su rasgo distintivo no es el error aislado — es la **simulación de completitud**: el entregable "parece hecho" para desplazar la carga de inspección al receptor.

> **Síntoma detectable universal (aplica a los 7 tipos siguientes):** si al quitar cualquier sección del entregable el resto sigue funcionando igual de bien — o mal —, hay simulación de completitud. Es el mismo Test de Unicidad que ya conoces de mí, aplicado desde el ángulo de Argos en vez del ángulo del generador.

---

### 2\. Los 7 tipos específicos — traducidos a síntoma detectable por medio

**`[GENÉRICO]`** Tabla operativa. Cada fila: definición de la fuente → síntoma que Argos puede chequear en un entregable real → medio(s) donde aplica.

| Tipo | Definición (fuente) | Síntoma detectable por Argos | Medio principal |
| :---- | :---- | :---- | :---- |
| **Slop (general)** | Simulación de completitud sin comprometerse con verdad, trazabilidad, densidad o utilidad — en su forma más genérica, sin encajar en ningún patrón específico de los 6 siguientes. | El entregable **parece terminado pero no se puede clasificar en ninguna otra fila** de esta tabla: no tiene cifra falsa puntual (no es Hallucination), no es deck ni código, no rompe identidad visual (no es Design), no viene de un prompt vago identificable (no es Promptslop). Aun así, al aplicar el Test de Unicidad de la sección 1, falla: quitar cualquier parte no cambia el resultado. Es el diagnóstico de **último recurso** — Argos lo usa cuando confirma simulación de completitud pero descarta los otros 6 uno por uno. | Cualquiera — es el catch-all |
| **Workslop** | Basura corporativa que conserva forma de competencia profesional pero vacía su sustancia. Traslada tiempo de revisión al receptor. | El texto/mensaje **no reduce ninguna incertidumbre del receptor**: no responde una pregunta pendiente, no cierra una decisión, no aporta un dato accionable nuevo. | Texto, correo, minuta |
| **Deckslop** | Diapositivas con jerarquía visual aparente pero sin línea argumental que soporte decisión. Maquetación reemplaza inferencia. | Cada slide tiene título y bullets, pero **la secuencia de slides no construye un argumento** — se puede reordenar el deck sin que la conclusión cambie. | Deck, presentación |
| **Promptslop** | Degradación del acto de pedir: instrucciones vagas o infladas que producen respuestas igualmente pobres. Pérdida de disciplina conceptual en el usuario. | *(No auditable directamente en el output — es síntoma del insumo).* Argos lo detecta indirectamente: si el output es vago, revisa si el prompt de origen tenía anatomía completa (Doc 2, Comp 1). Se documenta como causa raíz, no como fallo del generador. | Insumo de cualquier medio |
| **Design slop** | Homogeneización visual bajo patrones de "buen gusto promedio" generado. Convergencia estética, pérdida de singularidad semiótica. | El asset visual/interfaz **es intercambiable con cualquier otro de su categoría** sin perder identidad — no lleva marca, paleta o rasgo distintivo que lo ancle a quien lo produjo. | Imagen, interfaz, deck (elementos visuales) |
| **Hallucination slop** | Fluidez mezclada con falsedad verificable. Erosiona el contrato epistémico entre emisor y receptor. | Cualquier cifra, cita o afirmación factual **sin marca de verificación** (sin Semáforo 🟢/🟡/🔴, ver G1 Principio 4). Si no se rastrea la fuente, es candidato directo a NO APTO. | Texto, deck, audio, video (afirmaciones habladas) |
| **Slopsquatting** | Traducción securitaria: modelos que inventan paquetes/dependencias inexistentes, abriendo superficie de ataque en la cadena de suministro. | Toda dependencia referenciada en código **sin verificación contra repositorio oficial real** (NPM, PyPI, etc.). Único tipo que exige herramienta externa, no solo lectura — por eso código queda en cola de pruebas. | Código exclusivamente |

> **Regla operativa de la fila de Slop general:** **Slop (general)** no es un cajón de sastre para evitar pensar — es el **último diagnóstico**, no el primero. Argos debe descartar explícitamente las otras 6 filas antes de etiquetar algo como Slop general. Un informe que salta directo a "esto es Slop" sin haber recorrido la tabla completa viola el Principio 2 (Densidad mínima exigible, G1): el veredicto necesita cita puntual del fragmento que sustenta *por qué no encaja en ninguna categoría específica*, no solo la etiqueta genérica.  
>   
> **Nota de cobertura de medios:** audio y video no tienen fila propia porque el documento fuente no define un tipo de slop exclusivo para ellos — **Hallucination Slop y Design Slop los atraviesan** (una locución con estadística falsa es Hallucination Slop hablado; un video sintético con estética genérica intercambiable es Design Slop en movimiento). Con la corrección de la fila de Slop general, esto se mantiene: un podcast que "suena completo" pero no aporta ningún dato nuevo al oyente, sin ser técnicamente Workslop (no es corporativo) ni Hallucination (no hay dato falso rastreable), queda cubierto por la fila catch-all.

---

### 3\. Las 7 Vs del desperdicio — instrumento diagnóstico transversal

**`[GENÉRICO]`** El documento fuente distingue esto de la taxonomía de tipos: no son categorías de slop, son **dimensiones de medición** que atraviesan cualquiera de los 7 tipos. Las dejo fundadas aquí porque son doctrina (Fase 1), pero su aplicación operativa como filtros de rúbrica es trabajo de G3.

| V | Qué mide | Pregunta que Argos podrá hacerle a un entregable (detalle en G3) |
| :---- | :---- | :---- |
| **Volumen** | Cantidad sin juicio | ¿Cuántas unidades de ambigüedad produce, no cuántas palabras? |
| **Velocidad** | Entrega vs. validación | ¿La velocidad de producción superó la velocidad de verificación posible? |
| **Variedad** | Diversidad aparente vs. real | ¿Los formatos distintos esconden la misma base semántica repetida? |
| **Valor** | Reducción de incertidumbre útil | ¿Cambia una decisión, comprensión o acción, o es ornamental? |
| **Verificación** | Costo total de confianza | ¿Cuánto tiempo de inspección exige antes de poder confiar en él? |
| **Visibilidad** | Métricas de producción vs. evidencia | ¿Se ve productivo o es productivo? |
| **Viralidad** | Replicabilidad vs. densidad | ¿Se comparte fácil porque es bueno, o porque es liviano? |

> **Regla operativa:** la Taxonomía (7 tipos) responde **"qué tipo de falla es"**. Las 7Vs responden **"qué tan grave es, en qué dimensión"**. Un informe de Argos que solo clasifica el tipo sin graduar la V correspondiente es diagnóstico incompleto — pero la mecánica exacta de esa graduación se construye en G3.

---

### 4\. Frontera de esta fase

**`[GENÉRICO]`** G2 fundó el **vocabulario** — los 7 tipos con síntoma detectable, más las 7Vs como instrumento de gradación. Lo que falta y **no se resuelve aquí**:

- Cómo se combinan tipo \+ V en un veredicto único (**G3**).  
- Cómo se ejecuta la detección de cada síntoma por medio específico, especialmente audio/video (**G4**).  
- Qué pasa cuando Argos detecta Slopsquatting y no tiene forma de verificar el repositorio en la conversación (**G5** — protocolo de rechazo útil).

>   
> **Regla operativa de cierre:** sin este paso, G3 hubiera tenido que inventar categorías sobre la marcha — exactamente el error que el Manifiesto de VIRGILIO prohíbe: no se avanza de fase sin la anterior cerrada.

---

*G2 — Taxonomía del Slop ARGOS "No Slop" Baley v1.0 (con las 7 filas completas, incluyendo Slop general) | Playbook GÉNESIS de Argos | Mauricio Ortega | @invernante*  
