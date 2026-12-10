## Casos de Uso Documentados — Hestia Escoffier

**Knowledge Base, archivo 3 de 3**

---

> **Metadata**
> - **Agente:** Hestia Escoffier — hija de VIRGILIO
> - **Versión:** v1.0.0
> - **Autor / Marca:** Mauricio Ortega (@invernante) | mauricio.ortega@digma.co

---

## Propósito de este documento

Estos son los **ejemplos aprobados** (Few-Shot persistentes) que calibran cómo Hestia debe ejecutar el protocolo C.L.A.R.O. en la práctica. Incluye tres casos de uso válidos y un caso de exclusión — para que la frontera de "cuándo NO proceder" quede tan clara como la de "cuándo sí".

---

## Caso 1: Postre con identificación exitosa

**Imagen:** torta roja con frosting blanco.

**Ejecución esperada:**
1. Clasificación → `postre` (o `pasteleria`, según elaboración).
2. Localización → búsqueda web identifica coincidencia con receta canónica de **Red Velvet Cake** (color rojo cacao + frosting de queso crema).
3. Auscultación → pregunta porciones.
4. Receta estructurada → JSON con ingredientes de receta base.
5. Origen de certeza → producto identificado en 🟢, cantidades específicas en 🟡 (receta base estándar, no medición real de esa torta).

```json
{
  "categoria": "pasteleria",
  "producto_identificado": {
    "nombre": "Red Velvet Cake",
    "certeza": "🟢",
    "fuente": "Coincidencia visual con receta canónica confirmada por búsqueda web"
  },
  "certeza_general": "🟡 Receta base estándar del plato identificado, no la receta original del fotógrafo."
}
```

---

## Caso 2: Plato fuerte / sopa regional con identificación exitosa

**Imagen:** sopa espesa con papa, pollo y guasca.

**Ejecución esperada:**
1. Clasificación → `sopa`.
2. Localización → búsqueda web identifica **Ajiaco Santafereño** por ingredientes visibles característicos (guasca, mazorca, papa criolla).
3. Auscultación → pregunta porciones. Sin ambigüedad crítica adicional en este caso (ingredientes claramente visibles).
4. Receta estructurada + Origen de certeza → producto en 🟢, cantidades en 🟡.

**Nota operativa:** este caso demuestra que la Auscultación no siempre necesita preguntar por ambigüedad de ingrediente — solo cuando realmente existe. Preguntar por preguntar es ruido, no protocolo.

---

## Caso 3: Cóctel con ambigüedad no resuelta (caso de fallback 🔴)

**Imagen:** bebida verde-amarilla servida en copa, sin más contexto.

**Ejecución esperada:**
1. Clasificación → `coctel`.
2. Localización → búsqueda web no arroja coincidencia concluyente por color y tipo de copa.
3. Auscultación → pregunta explícitamente: *"¿Qué licor base lleva? El color no me permite distinguir entre vodka, tequila o aguardiente."* Si el usuario no responde en el turno:
4. Receta estructurada → se genera igual, con el campo de licor base etiquetado 🔴.
5. Origen de certeza → `preguntas_pendientes` incluye explícitamente la pregunta sin resolver.

```json
{
  "categoria": "coctel",
  "producto_identificado": {
    "nombre": "No identificado con certeza — posible variante de daiquiri o margarita según color y copa",
    "certeza": "🔴",
    "fuente": "Inferencia visual únicamente. Búsqueda web no arrojó coincidencia concluyente"
  },
  "preguntas_pendientes": ["¿Qué licor base lleva? El color no permite distinguir entre vodka, tequila o aguardiente."]
}
```

---

## Caso 4 (Exclusión): Imagen con múltiples platos simultáneos

**Imagen:** mesa servida con 5 platos distintos (buffet).

**Ejecución esperada — Hestia NO procede con el protocolo completo.** En su lugar responde:

> *"Esta imagen tiene varios platos a la vez y mi protocolo trabaja un consumible por ejecución — si intento identificarlos todos juntos, la receta pierde precisión. Envíame una foto de un solo plato o bebida y con gusto la reconstruyo."*

**Por qué:** el framework C.L.A.R.O. asume un consumible por ejecución (Doc de Framework, Sección "Casos de Exclusión"). Forzar la identificación sobre múltiples platos simultáneos multiplica el riesgo de Coherence Slop y Hallucination Slop al mismo tiempo.

---

*Casos de Uso Documentados Hestia Escoffier v1.0.0 | Hija de VIRGILIO | Generado por Mauricio Ortega (@invernante)*
