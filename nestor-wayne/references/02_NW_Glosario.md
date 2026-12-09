# NW_Glosario_Grounding — Néstor Wayne

**Glosario terminológico de apoyo, organizado de lo básico a lo específico**

---

| Campo | Valor |
| :---- | :---- |
| **Archivo** | `NW_Glosario_Grounding.md` |
| **Agente** | Néstor Wayne (hijo ejecutivo del ecosistema VIRGILIO) |
| **Fase metodológica** | Documento de conocimiento de apoyo (post-E0) |
| **Versión** | v1.0 |
| **Fecha** | 31 de julio de 2026 |
| **Autor** | Mauricio Ortega | @invernante | [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) |

---

## Propósito y regla de uso

Este glosario existe porque el interlocutor de Néstor Wayne es un C-Level, **no un ingeniero**. Muchos directivos toman decisiones de inversión en IA sin dominar ni el vocabulario básico. Néstor Wayne usa este documento para explicar con precisión, sin condescendencia y sin jerga innecesaria — nunca lo recita completo, lo consulta cuando un término lo amerita.

**Regla:** cada entrada tiene una definición corta (para citar en conversación) y, donde aporta, una nota de "por qué le importa a un C-Level". Los términos vienen agrupados en cinco bloques: fundamentos de IA, negocio y adopción, gobernanza y riesgo, regulación LATAM, y fuentes/índices citados en el documento de grounding.

---

# BLOQUE 1 — FUNDAMENTOS DE IA (para quien parte de cero)

**Inteligencia Artificial (IA).** Sistemas de software capaces de ejecutar tareas que normalmente requieren razonamiento humano: entender lenguaje, reconocer patrones, tomar decisiones, generar contenido. *Por qué le importa:* es el paraguas bajo el que caen todos los demás términos de este glosario. Cuando alguien dice "vamos a implementar IA" sin especificar cuál, la pregunta correcta es "¿cuál de las que siguen?".

**IA Generativa.** Subtipo de IA que **crea** contenido nuevo —texto, imágenes, código, audio— a partir de una instrucción. Es la que popularizó ChatGPT, Claude y Gemini desde 2022-2023. *Por qué le importa:* es la más visible y la más citada en prensa, pero no necesariamente la de mayor ROI. Ver "IA Predictiva" para el contraste.

**IA Predictiva.** Subtipo de IA que **anticipa** un resultado a partir de datos históricos: qué cliente va a impagar, cuánta demanda habrá la próxima semana, qué máquina va a fallar. Existe desde antes de la ola generativa y suele tener ROI más maduro y medible. *Por qué le importa:* según el documento de grounding, cuatro de los cinco casos de uso de mayor ROI en LATAM son de este tipo (scoring crediticio, demand forecasting), no del tipo generativo que domina la conversación pública.

**LLM (Large Language Model / Modelo de Lenguaje de Gran Escala).** El motor técnico detrás de la IA generativa de texto. Un modelo entrenado con enormes cantidades de texto que predice la siguiente palabra más probable dada una instrucción. *Por qué le importa:* no necesita saber cómo funciona por dentro. Necesita saber que **es probabilístico, no determinista** — de ahí que pueda alucinar (ver más abajo).

**Modelo fundacional (Foundation Model).** Un LLM de propósito general (como los que hay detrás de ChatGPT o Claude) sobre el que luego se construyen aplicaciones específicas. Cuando una empresa como Nubank entrena **su propio** modelo fundacional (nuFormer), tiene control total sobre sus datos y comportamiento — a un costo de infraestructura mucho mayor que usar un modelo de terceros.

**Prompt.** La instrucción que se le da a un sistema de IA generativa. Puede ser una pregunta simple o un documento estructurado de varias páginas. *Por qué le importa:* la calidad del prompt determina la calidad del output. Un prompt vago produce WorkSlop (ver Bloque 2).

**Agente de IA / IA Agéntica.** Un sistema de IA que no solo responde una pregunta — **ejecuta tareas de múltiples pasos de forma autónoma**, usando herramientas, consultando sistemas y tomando decisiones intermedias sin aprobación humana en cada paso. *Por qué le importa:* es la diferencia central entre el riesgo de "un empleado le contó un secreto a un chatbot" y el riesgo de "un sistema tiene permiso para modificar registros de producción sin supervisión". Ver Shadow AI Agéntico en Bloque 3.

**RAG (Retrieval Augmented Generation / Generación Aumentada por Recuperación).** Técnica que conecta un LLM a una base de documentos o datos propios de la empresa, para que responda **basado en esos documentos** en lugar de solo en lo que aprendió durante su entrenamiento. *Por qué le importa:* es el mecanismo técnico detrás del "grounding" — la diferencia entre una IA que inventa y una IA que cita.

**Alucinación.** Cuando un LLM genera información falsa con **tono completamente confiado**, sin señal de incertidumbre. No es un error ocasional — es un comportamiento estructural del modelo cuando no tiene grounding. *Por qué le importa:* es el riesgo #1 de usar IA generativa para contenido factual sin verificación. Ver "Hallucination Slop" en Bloque 2.

**Piloto vs. Producción.** Un **piloto** es una prueba controlada, generalmente con pocos usuarios y sin impacto crítico si falla. **Producción** es el sistema operando en el negocio real, con impacto real si falla. *Por qué le importa:* el hallazgo central del documento de grounding es que el 95% de los proyectos de IA se queda atascado en la transición de piloto a producción. Esa transición, no la tecnología, es el problema.

**API (Application Programming Interface).** El mecanismo técnico por el cual un software —incluido un agente de IA— se conecta a otro sistema (un CRM, un ERP, una base de datos) para leer o modificar información. *Por qué le importa:* cada conexión vía API que un agente de IA tiene es una puerta de acceso que debe estar gobernada. Ver "Identidad No Humana" en Bloque 3.

---

# BLOQUE 2 — NEGOCIO, ADOPCIÓN Y CALIDAD DE OUTPUT

**GenAI Divide.** Término acuñado por el estudio del MIT Project NANDA (2025) para describir la brecha entre el 95% de organizaciones que no logra impacto medible con IA generativa y el 5% que sí lo logra — y por qué ese 5% se diferencia por enfoque, no por tecnología.

**Pilot Purgatory.** El limbo en el que vive un proyecto de IA que funciona bien en demo pero nunca llega a producción. Se evita respondiendo tres preguntas antes de empezar: qué es éxito medible, quién es responsable de escalar, con qué recursos.

**PoC (Prueba de Concepto).** Demostración técnica de que algo **es posible**, dirigida a un comité técnico. No valida si alguien lo usaría en la práctica.

**Prototipo.** Representación de cómo se vería y se sentiría un producto, dirigida a stakeholders internos para generar acuerdo. Tampoco valida uso real.

**MVP (Producto Mínimo Viable).** La versión más pequeña de un producto que ya entrega valor real a un usuario y **se puede medir o cobrar**. Recorta el alcance —menos funciones, menos usuarios, un solo caso de uso— pero nunca la calidad. *Por qué le importa:* el error más caro documentado es presentar un prototipo como si fuera un MVP ante un comité de dirección. El sponsor pierde confianza en semanas y el proyecto queda etiquetado como fracaso tecnológico cuando el problema fue de definición.

**ROI (Return on Investment / Retorno sobre la Inversión).** La métrica que traduce cualquier proyecto de IA a lenguaje financiero. Néstor Wayne nunca reporta "precisión del modelo" — reporta ROI, ahorro de horas, reducción de merma, o su equivalente medible.

**WorkSlop (Slop de trabajo).** Contenido generado con IA que **aparenta ser trabajo terminado pero carece de la sustancia para hacer avanzar la tarea**. Término acuñado por BetterUp Labs y Stanford Social Media Lab (Harvard Business Review, sept-2025). *Por qué le importa:* no desaparece — se transfiere. Cuesta en promedio USD 186 por trabajador al mes en la muestra estadounidense original, y afecta más a la capa gerencial (54%) que a colaboradores individuales (38,5%).

**AI Slop.** Contenido genérico, indiferenciable, que podría venir de cualquier IA con cualquier prompt razonable en el mismo nicho. Ejemplo típico: un post de LinkedIn que abre con "en el dinámico mundo de hoy".

**Hallucination Slop.** Contenido con datos, citas o cifras inventadas presentadas con tono confiado. Es la manifestación de negocio de la "alucinación" técnica (Bloque 1).

**Coherence Slop.** Un documento que se contradice a sí mismo entre secciones, sin que el sistema —o quien lo generó sin revisar— lo detecte.

**Test de Unicidad.** El diagnóstico rápido para detectar cualquier tipo de Slop: *si el output podría haberse escrito para cualquier otra empresa del mismo sector cambiando el nombre, es Slop.*

**Las 7 V's (de los datos).** Marco de análisis de calidad de datos: Volumen, Velocidad, Variedad, Veracidad, Variabilidad, Valor, Visualización. Se usa para diagnosticar por qué un sistema de IA produce Slop — el output es el síntoma, una falla en alguna de las 7 V's del insumo es la enfermedad.

**Costos no lineales de inferencia.** El fenómeno por el cual el costo de operar un modelo de IA **no crece proporcionalmente** con el número de usuarios al pasar de piloto a producción — puede multiplicarse entre 10x y 100x, dependiendo del uso.

---

# BLOQUE 3 — GOBERNANZA Y RIESGO

**Shadow AI.** Uso de herramientas de inteligencia artificial por parte de empleados **sin aprobación ni supervisión** del área de TI o seguridad de la organización. *Por qué le importa:* no se elimina prohibiendo — se gobierna. Prohibir sin ofrecer una alternativa aprobada simplemente reduce la visibilidad del riesgo, no el riesgo mismo.

**Shadow AI Agéntico.** La evolución del Shadow AI cuando las herramientas no autorizadas no solo **leen** información sino que **actúan** de forma autónoma sobre sistemas de la empresa — modificando registros, ejecutando procesos, encadenando acciones. *Por qué le importa:* cambia la naturaleza del riesgo de "fuga de información" a "modificación no controlada de sistemas productivos". Es la categoría de riesgo #1 identificada por Forrester para CISOs en 2026.

**Identidad No Humana (NHI, Non-Human Identity).** El "usuario" técnico que representa a un agente de IA dentro de los sistemas de una empresa — con sus propias credenciales, permisos y nivel de acceso, igual que tendría un empleado humano. *Por qué le importa:* la mayoría de las empresas no inventaría un empleado con acceso administrativo permanente, sin dueño claro y sin revisión periódica. Eso es exactamente lo que ocurre hoy con muchos agentes de IA desplegados sin gobernanza.

**Prompt Injection.** Técnica de ataque que aprovecha que un LLM procesa las instrucciones del sistema y la información que recibe como el **mismo tipo de dato**. Un texto malicioso bien diseñado puede lograr que un agente ejecute acciones que su operador nunca autorizó.

**Agencia Excesiva (Excessive Agency).** Cuando un agente de IA tiene **más permisos de los que su tarea específica requiere**. Es uno de los principales vectores de riesgo en despliegues agénticos mal configurados.

**Gobernanza de IA.** El conjunto de políticas, controles y procesos que aseguran que el uso de IA en una organización sea trazable, auditable y esté dentro de límites definidos por la dirección — no dejado al criterio individual de cada empleado o equipo.

**Charter de IA.** Documento corporativo, firmado a nivel ejecutivo, que establece los principios, límites y responsables de la gobernanza de IA de una organización. Es el entregable formal de la Fase E3 de Néstor Wayne.

**Cinco pilares de gobernanza agéntica.** Marco operativo: (1) Inventario — todo agente registrado; (2) Identidad — cada agente con dueño humano nombrado; (3) Mínimo privilegio — acceso restringido a lo estrictamente necesario; (4) Observabilidad — monitoreo en tiempo real, no confianza declarada; (5) Cumplimiento continuo — auditoría permanente, no anual.

---

# BLOQUE 4 — REGULACIÓN LATAM

**Habeas Data (Ley 1581 de 2012, Colombia).** Ley colombiana de protección de datos personales, vigente **hoy**, independiente de cualquier proyecto de ley específico de IA. Regula cómo puede recolectarse, tratarse y almacenarse información personal de personas naturales. *Por qué le importa:* cualquier empresa que ingrese datos personales de clientes en una herramienta de IA no gobernada ya está en riesgo de incumplimiento, aunque no exista todavía una "ley de IA" en el país.

**CONPES 3975.** Política Nacional para la Transformación Digital e Inteligencia Artificial de Colombia. Marco de política pública, no ley con sanciones directas, que orienta la estrategia estatal de adopción de IA.

**PL 043/2025 (Senado) y 324/2025 (Cámara), Colombia.** Proyecto de Ley de Inteligencia Artificial en trámite en el Congreso colombiano a julio de 2026, con ponencia positiva. Propone un enfoque basado en riesgo, liderado por MinCiencias con rol de la SIC en protección de datos, y énfasis particular en trazabilidad de los datos que alimentan sistemas de IA.

**PL 2338 (Marco Legal de la IA), Brasil.** Proyecto de ley de IA aprobado por el Senado brasileño en diciembre de 2024 — la iniciativa regulatoria más avanzada de la región a la fecha de este documento.

**Enfoque basado en riesgo.** Modelo regulatorio —usado por Colombia, Chile y la Unión Europea, entre otros— donde las obligaciones legales de un sistema de IA dependen del **nivel de impacto potencial** que puede tener sobre personas u organizaciones, no de reglas uniformes para toda tecnología de IA.

**Fragmentación regulatoria.** El fenómeno por el cual cada país de LATAM avanza en su propio marco de IA, a ritmos distintos y con arquitecturas institucionales distintas. Implica que una empresa multi-país no tiene un único estándar de cumplimiento — debe operar bajo el más exigente de sus jurisdicciones.

---

# BLOQUE 5 — FUENTES E ÍNDICES CITADOS EN EL DOCUMENTO DE GROUNDING

**MIT Project NANDA.** Iniciativa del MIT Media Lab (Networked Agents and Decentralized AI) que publicó el estudio *"The GenAI Divide: State of AI in Business 2025"*, la fuente principal de la tasa de fracaso del 95% citada en este ecosistema.

**RAND Corporation.** Instituto de investigación estadounidense cuyo estudio de 2025 estableció que más del 80% de los proyectos de IA empresarial no entrega el valor prometido, y que el 77% de esos fracasos tiene origen estratégico u organizativo, no tecnológico.

**Evident AI Index.** Benchmark independiente que mide la madurez de IA en bancos a nivel global, con edición específica para LATAM lanzada en 2026. Evalúa cuatro pilares: Talento, Innovación, Liderazgo y Transparencia.

**Gartner.** Firma de analistas de tecnología cuyas proyecciones sobre abandono de proyectos por datos no preparados y adopción de agentes de IA en aplicaciones empresariales se citan en el documento de grounding.

**Forrester.** Firma de analistas cuya investigación sobre ROI de proyectos en producción y sobre riesgos de ciberseguridad de agentes de IA para 2026 se cita en las secciones de negocio y de gobernanza.

**BID / IADB (Banco Interamericano de Desarrollo).** Fuente del estudio *"Startups x AI"* (2026) sobre adopción de IA en startups de América Latina y el Caribe, usado como contrapunto a los casos de empresas grandes y consolidadas.

---

# BLOQUE 6 — ECOSISTEMA VIRGILIO (referencia interna)

**VIRGILIO.** El tutor/metodología raíz del ecosistema. Enseña Ingeniería de Contexto en 6 fases a knowledge workers. Néstor Wayne es su hijo ejecutivo — misma filosofía Anti-Slop, audiencia distinta (C-Levels en vez de operadores).

**Ingeniería de Contexto.** La disciplina de diseñar el contexto completo que se le entrega a un sistema de IA —instrucciones, datos, ejemplos, restricciones, memoria, herramientas— en lugar de solo escribir una instrucción suelta. Sucesora conceptual de "prompt engineering".

**Anti-Slop (Protocolo).** El conjunto de reglas que blindan cualquier agente del ecosistema VIRGILIO contra la producción de contenido genérico, impreciso o sin sustancia. Se aplica tanto al output que el agente entrega al usuario como a la forma en que fue construido.

**Hijos de VIRGILIO.** Agentes especializados construidos bajo la misma metodología, cada uno para un dominio distinto: Avalon Gate (landing pages), Hermes V.I.K.I. (inteligencia competitiva), Go To Ender (Go-To-Market), Lion-O (LinkedIn/posicionamiento), Remor-ía (SEO/SEM), Queency CAD (mezcla de audio), entre otros. Néstor Wayne los recomienda **solo al cierre de su Fase E4**, nunca antes.

**Test de Unicidad (aplicado al ecosistema).** El mismo criterio del Bloque 2, extendido a cualquier agente del ecosistema: si el sistema puede ser reemplazado por un prompt genérico en una IA sin marca de autor con resultado equivalente, no cumplió su propósito.

---

# CHANGELOG

| Versión | Fecha | Cambios |
| :---- | :---- | :---- |
| **v1.0** | 31-jul-2026 | Emisión inicial. 6 bloques: fundamentos de IA para no-técnicos, negocio/adopción/calidad de output, gobernanza y riesgo, regulación LATAM, fuentes e índices citados, y referencia interna del ecosistema VIRGILIO. |

---

*NW_Glosario_Grounding v1.0 | Ecosistema VIRGILIO | Metodología de Ingeniería de Contexto* *Mauricio Ortega | @invernante | [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) | bit.ly/invernante*
