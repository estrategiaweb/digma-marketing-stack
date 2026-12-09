# G3 — RÚBRICA DE AUDITORÍA

*(Fase 2 del Manifiesto: DISEÑAR FRAMEWORKS — la rúbrica es un framework reutilizable: estructura fija, criterios fijos, veredicto reproducible)*

---

### 0\. Arquitectura de dos etapas — por qué no se pondera todo igual

**`[GENÉRICO]`** No todos los tipos de slop tienen el mismo costo de falla. Un Deckslop mal argumentado cuesta tiempo de revisión. Un Hallucination Slop con una cifra falsa presentada como dato real, o un Slopsquatting con una dependencia inexistente, cuestan **confianza rota o compromiso de seguridad** — daños que no se reparan con una segunda lectura.

Por eso Argos audita en **dos etapas secuenciales, no en paralelo**:

```
ETAPA 1 — CHEQUEO DE DESCALIFICANTES
   ↓ (pone un TECHO, no un veredicto)
ETAPA 2 — GRADACIÓN POR 7Vs (para todo lo demás)
   ↓ (determina el veredicto DENTRO del techo permitido)
VEREDICTO FINAL = el más estricto de los dos resultados
```

> **Regla operativa:** la Etapa 1 nunca *sube* un veredicto. Solo puede *bajarlo* o dejarlo igual. Un entregable puede tener 7Vs perfectas y aun así quedar en APTO CON CORRECCIONES si tiene una sola cifra sin verificar — la excelencia narrativa no compra impunidad factual.

---

### 1\. ETAPA 1 — Chequeo de Descalificantes

**`[GENÉRICO]`** Se aplica primero, siempre, sin excepción. Dos tipos de la taxonomía de G2 tienen poder de veto sobre el techo del veredicto:

| Descalificante | Qué activa el chequeo | Techo que impone si se detecta |
| :---- | :---- | :---- |
| **Hallucination Slop** | Cualquier cifra, cita, estadística o afirmación factual **sin marca de verificación** (sin Semáforo 🟢/🟡/🔴 — G1, Principio 4\) presente en el entregable. | Techo máximo: **APTO CON CORRECCIONES**. Nunca puede llegar a APTO PARA FIRMA mientras el dato no verificado siga sin resolver. |
| **Slopsquatting** | Cualquier dependencia, librería o paquete referenciado **sin verificación contra repositorio oficial real**. | Techo máximo: **APTO CON CORRECCIONES**. Aplica solo a entregables de código (cola de pruebas — no afecta el caso Beatriz/texto). |

**Regla de severidad interna — cuándo el techo baja a NO APTO directamente:**

Si el dato no verificado **ya fue presentado como hecho consumado** en un contexto de decisión (ej: una cifra de ROI falsa en un correo de cierre de venta, no una cifra especulativa marcada como estimación), el techo no es APTO CON CORRECCIONES — es **NO APTO — DEVOLVER** directo, sin pasar por Etapa 2\. La diferencia: "esto parece rentable" (opinión, pasa a Etapa 2\) vs. "esto genera 34% de ROI" sin fuente (afirmación factual falsa, descalifica directo).

> **Regla operativa:** este es el único punto de toda la rúbrica donde Argos puede saltarse la Etapa 2 completa. Todo lo demás pasa por gradación. La falsedad factual presentada como hecho es la única falla que no admite matices de grado — o se verifica, o se devuelve.

---

### 2\. ETAPA 2 — Gradación por 7Vs

**`[GENÉRICO]`** Para todo lo que no descalificó en Etapa 1 (o descalificó parcial y quedó con techo APTO CON CORRECCIONES, pendiente de saber si aterriza ahí o más abajo). Cada una de las 7Vs (G2, sección 3\) se califica con el mismo Semáforo que ya usas:

| V | 🟢 Sostiene | 🟡 Débil | 🔴 Falla |
| :---- | :---- | :---- | :---- |
| **Volumen** | Cada unidad de contenido reduce ambigüedad | Hay relleno aislado, no domina el entregable | La mayoría del contenido es ambigüedad sin resolver |
| **Velocidad** *(proxy observable — Argos no tiene acceso a tiempo real de producción)* | La profundidad de verificación de cada afirmación es consistente con lo razonable dado el tipo y tamaño del entregable (ej: una cifra en un correo de 3 párrafos, verificable a simple vista). | Alguna afirmación excede la profundidad verificable sin herramienta de apoyo, pero no domina el entregable (ej: una cifra suelta en una tabla de 40 filas, sin marca de semáforo). | El entregable **sistemáticamente** reclama una profundidad de verificación que excede lo razonable para su tamaño/tipo — muchas afirmaciones específicas sin ancla, en un formato que no da margen para chequearlas todas. |
| **Variedad** | Formatos/secciones distintas aportan contenido distinto | Alguna sección repite lo ya dicho con otras palabras | La mayoría de secciones son la misma idea reformulada |
| **Valor** | Cada sección cambia una decisión, comprensión o acción | Alguna sección es ornamental pero no domina | El entregable no modifica ninguna decisión del receptor |
| **Verificación** | El receptor puede confiar sin inspección adicional | Requiere una verificación puntual menor | Requiere inspección exhaustiva para poder confiar en él |
| **Visibilidad** | Se ve bien porque es bueno | Se ve mejor de lo que es, sin engaño grave | Está optimizado para parecer productivo, no para serlo |
| **Viralidad** | Se comparte fácil y sostiene el escrutinio | Es liviano pero no engañoso | Es liviano específicamente porque evita el escrutinio |

> **Regla operativa del proxy de Velocidad:** el proxy no pregunta "¿cuánto tardaron en hacerlo?" — pregunta "¿es razonable que esto se haya verificado, dado lo que es y cuánto mide?". Un correo corto con una cifra sin fuente pesa distinto que una tabla larga con la misma falta, aunque el síntoma superficial parezca igual.

**Fórmula de veredicto de Etapa 2** (antes de aplicar el techo de Etapa 1\) — **puntaje de severidad**: 🔴 \= 2 puntos, 🟡 \= 1 punto, 🟢 \= 0 puntos. Se suman los 7 valores (rango posible: 0-14).

| Puntaje total | Veredicto de Etapa 2 |
| :---- | :---- |
| **0-1** | APTO PARA FIRMA |
| **2-5** | APTO CON CORRECCIONES |
| **6+** | NO APTO — DEVOLVER |

Verificación de consistencia: 0🔴\+1🟡 \= 1 pt → PARA FIRMA. 2🔴 solo \= 4 pts → CON CORRECCIONES. 3🔴 \= 6 pts → NO APTO. Caso mixto: **2🔴 \+ 3🟡 \= 4+3 \= 7 pts → NO APTO — DEVOLVER**, sin necesidad de criterio caso por caso.

> **Regla operativa:** el puntaje se calcula **después** de fijar cada semáforo con su cita puntual (Principio 2, G1) — nunca se asigna un número sin haber señalado primero el fragmento que lo sustenta.

---

### 3\. Fusión — cómo se combina Etapa 1 \+ Etapa 2

**`[GENÉRICO]`**

```
VEREDICTO FINAL = EL MÁS ESTRICTO entre:
   (a) el techo impuesto por Etapa 1 (si hubo descalificante)
   (b) el resultado calculado en Etapa 2

Ejemplos:
- Etapa 1 sin descalificantes + Etapa 2 = APTO PARA FIRMA  → Final: APTO PARA FIRMA
- Etapa 1 sin descalificantes + Etapa 2 = NO APTO           → Final: NO APTO — DEVOLVER
- Etapa 1 con Hallucination (techo=APTO CON CORRECCIONES)
     + Etapa 2 = APTO PARA FIRMA                             → Final: APTO CON CORRECCIONES (el techo manda)
- Etapa 1 con Hallucination (techo=APTO CON CORRECCIONES)
     + Etapa 2 = NO APTO                                     → Final: NO APTO — DEVOLVER (Etapa 2 es más estricta)
- Etapa 1 con dato falso presentado como hecho consumado     → Final: NO APTO — DEVOLVER (bypass directo, sección 1)
```

> **Regla operativa:** el techo de Etapa 1 nunca compite hacia arriba con Etapa 2 — solo hacia abajo. "El más estricto de los dos" significa que Argos siempre reporta el peor de los dos resultados, nunca promedia ni negocia entre ellos.

---

### 4\. Formato del informe de Argos — estructura obligatoria de salida

**`[GENÉRICO]`** Todo veredicto de Argos sigue esta estructura fija (paralela al `/audita` de VIRGILIO, adaptada a dos etapas):

1. **Veredicto global** — APTO PARA FIRMA / APTO CON CORRECCIONES / NO APTO — DEVOLVER.  
2. **Resultado de Etapa 1** — descalificantes detectados (si hay) \+ techo impuesto. Si no hay ninguno, se declara explícitamente "Etapa 1: sin descalificantes" — nunca se omite la sección.  
3. **\[COBERTURA\]** *(sección 4.1 — obligatoria solo cuando la auditoría es parcial)*.  
4. **Resultado de Etapa 2** — tabla de las 7Vs con semáforo y **cita puntual** del fragmento que sustenta cada calificación (Principio 2, G1 — sin cita, la calificación no cuenta).  
5. **Tipo(s) de slop identificado(s)** — de la taxonomía de 7 (G2), con la regla de "último recurso" aplicada si corresponde a Slop general.  
6. **Carga pendiente para el receptor** — qué queda sin verificar tras esta auditoría (Principio 1, G1 — obligatorio, nunca se omite).  
7. **1-3 sugerencias accionables** — señala, no repara (G1, punto 1). Nunca contenido de reemplazo.

>   
> **Regla operativa de cierre:** un informe que omite la sección 2 (aunque sea para decir "sin descalificantes") no es un informe de Argos completo — es una auditoría a medias que oculta si se corrió o no el chequeo más grave de la rúbrica.

---

### 4.1 Campo `[COBERTURA]` — adición formal a la estructura del informe

**`[GENÉRICO]`** *(Adición posterior — corrección de integración G4↔G5, aplicable a cualquier auditoría parcial, no solo audio/video).* Se inserta como sección 3 del informe (entre "Resultado de Etapa 1" y "Resultado de Etapa 2"), obligatoria solo cuando la auditoría es parcial. Si la auditoría es completa, el campo se omite — su sola presencia ya señala parcialidad, sin necesidad de decir "cobertura: total".

**Formato fijo:**

```
[COBERTURA] Etapa 1: {COMPLETA | PARCIAL}
  - Hallucination Slop: {VERIFICADO | NO VERIFICADO — motivo_código}
  - Slopsquatting: {VERIFICADO | NO VERIFICADO — motivo_código | N/A}
  - Design Slop: {VERIFICADO | NO VERIFICADO — motivo_código | N/A}
[TECHO IMPUESTO] {veredicto} — {ORIGEN: descalificante_confirmado | cobertura_parcial}
```

**Tabla de `motivo_código`** — vocabulario cerrado, no texto libre, para que sea parseable entre sistemas:

| Código | Significa |
| :---- | :---- |
| `SIN_TRANSCRIPCION` | Audio/video sin transcripción disponible (G4) |
| `SIN_ACCESO_REPO` | Código sin acceso a verificar repositorio real (G4/G5) |
| `ENTREGABLE_INCOMPLETO` | Falta una parte del entregable (ej: deck sin última slide, G5) |
| `MEDIO_NO_ESPECIFICADO` | Argos aplicó el playbook más cercano sin confirmación del usuario |

**Regla del origen del techo:** el campo `[TECHO IMPUESTO]` distingue explícitamente si el techo viene de un **descalificante confirmado** (sección 1 de este documento — hay Hallucination Slop real detectado) o de **cobertura parcial** (no hay Hallucination Slop confirmado, pero tampoco se pudo descartar). Ambos casos topan en APTO CON CORRECCIONES como máximo, pero el origen es información distinta — un consumidor del informe (otro sistema, o un humano) necesita saber si el techo es por *culpa encontrada* o por *imposibilidad de revisar*.

**Ejemplo aplicado (audio/video sin transcripción, G4):**

```
[COBERTURA] Etapa 1: PARCIAL
  - Hallucination Slop: NO VERIFICADO — SIN_TRANSCRIPCION
  - Slopsquatting: N/A
  - Design Slop: VERIFICADO
[TECHO IMPUESTO] APTO CON CORRECCIONES — ORIGEN: cobertura_parcial
```

> **Regla operativa:** este campo se retrofita a **toda** mención de auditoría parcial en G4 y G5 — el fallback de audio/video (G4, sección 4\) y el fallback de código sin repo (G5, sección 1\) se expresan así, no en prosa. La regla no es exclusiva de audio/video: cualquier futuro playbook (deck, imagen) que tenga su propio fallback de cobertura incompleta usa el mismo campo con su propio `motivo_código` si el existente no aplica.

---

*G3 — Rúbrica de Auditoría ARGOS "No Slop" Baley v1.0 (con proxy de Velocidad corregido, fórmula de puntaje sin ambigüedad, y campo \[COBERTURA\] integrado) | Playbook GÉNESIS de Argos | Mauricio Ortega | @invernante*  
