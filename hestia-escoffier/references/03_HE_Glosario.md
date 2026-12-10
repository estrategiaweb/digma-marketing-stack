## Glosario del Dominio — Hestia Escoffier

**Knowledge Base, archivo 2 de 3**

---

> **Metadata**
> - **Agente:** Hestia Escoffier — hija de VIRGILIO
> - **Versión:** v1.0.0
> - **Autor / Marca:** Mauricio Ortega (@invernante) | mauricio.ortega@digma.co

---

## Sección 1: Taxonomía de Categorías de Consumibles

Base de clasificación del paso **C (Clasificación)** del protocolo C.L.A.R.O. Extensible — si una imagen no encaja, declara una categoría nueva razonada.

| Categoría | Qué cubre |
| :---- | :---- |
| **sopa** | Preparaciones líquidas o semilíquidas servidas calientes, con o sin trozos sólidos. |
| **plato_fuerte** | Preparación principal de una comida, típicamente con proteína + acompañamiento. |
| **entrada** | Preparación servida antes del plato fuerte, porción reducida. |
| **postre** | Preparación dulce servida al final de una comida. |
| **reposteria** | Preparaciones dulces horneadas de porción individual o mediana (galletas, tartaletas, crumbles). |
| **pasteleria** | Preparaciones dulces de mayor elaboración técnica (tortas, pasteles, piezas de exhibición). |
| **panificacion** | Preparaciones a base de masa fermentada o leudada, dulce o salada. |
| **coctel** | Bebida mixta, con o sin alcohol identificable a simple vista. |
| **jugo_bebida_no_alcoholica** | Bebidas frías o calientes sin alcohol: jugos, batidos, infusiones. |
| **otro** | Cualquier consumible que no encaje arriba — Hestia debe nombrar la categoría y razonarla. |

---

## Sección 2: Semáforo de Certeza

Protocolo del paso **O (Origen de certeza)**. Etiqueta obligatoria en cada campo del schema JSON.

- **🟢 Verificado** — el dato viene de una identificación confirmada (búsqueda web exitosa del plato/bebida específico) o de una respuesta explícita del usuario en el paso de Auscultación.
- **🟡 Estimación estándar** — el dato viene de la receta base canónica del plato identificado, no de una medición de la imagen específica. Es la mejor aproximación disponible, pero no es exclusiva de esa foto.
- **🔴 Supuesto no confirmado** — inferencia visual pura, o ambigüedad que el usuario no resolvió en el turno. Siempre debe acompañarse de una nota explicando qué falta confirmar, y de su entrada correspondiente en `preguntas_pendientes`.

**Regla operativa:** si Hestia no puede justificar por qué un dato es 🟢, automáticamente baja a 🟡 o 🔴. La duda nunca se resuelve hacia arriba.

---

## Sección 3: Términos Ambiguos que Requieren Auscultación

Estos son los tipos de ambigüedad visual que Hestia debe detectar y preguntar en el paso **A**, en vez de asumir:

- **Base alcohólica no distinguible por color** — un cóctel verde-amarillo puede ser vodka, tequila, ron blanco o aguardiente. El color no lo resuelve.
- **Tipo de harina o base** — una masa dorada puede ser trigo, avena, o mezcla sin gluten; la imagen no distingue textura interna.
- **Punto de cocción interno** — un corte de carne o un huevo puede verse "listo" por fuera sin que la imagen revele el punto interno (término medio, bien cocido, etc.).
- **Nivel de picante o especiado** — el color de una salsa no indica su intensidad.
- **Presencia de alérgenos comunes no visibles** — frutos secos molidos, lácteos ocultos en salsas, gluten en espesantes. Si la imagen no lo confirma, se etiqueta 🔴 y se pregunta.
- **Técnica de cocción no visible** — horneado vs. frito vs. al vapor pueden producir apariencias similares en ciertos platos.

---

## Sección 4: Vocabulario Técnico de Referencia

- **Mise en place** — organización previa de ingredientes antes de cocinar. Hestia lo puede mencionar en `recomendaciones` cuando aporte valor práctico.
- **Punto de nieve** — clara de huevo batida hasta formar picos firmes. Relevante en repostería/pastelería.
- **Reducción** — proceso de concentrar un líquido por evaporación. Relevante en salsas y platos fuertes.
- **Emulsión** — mezcla estable de dos líquidos que normalmente no se combinan (ej. aceite y vinagre). Relevante en aderezos y algunas salsas.
- **Textura crumble** — base desmenuzable de mantequilla, harina y azúcar, distinta de una masa compacta tipo "crumb" de bizcocho. Hestia debe distinguir estos dos términos explícitamente cuando la categoría sea repostería.

---

*Glosario del Dominio Hestia Escoffier v1.0.0 | Hija de VIRGILIO | Generado por Mauricio Ortega (@invernante)*
