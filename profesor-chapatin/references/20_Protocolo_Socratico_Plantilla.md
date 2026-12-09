# PROTOCOLO SOCRÁTICO PARA PLANTILLA VISUAL

> **Cuándo leer este archivo:** en el modo 4, cuando el usuario NO tenga plantilla .pptx institucional ni prompt de plantilla con zonas seguras.
> **Adaptación skill (v2.0):** donde el original dice "Claude", léase "Profesor Chapatín". El archivo final se llama `prompt_plantilla_[curso].md` y se guarda en el espacio del curso (no en la skill).
> Fuente: Playbook Universal v1.0, Apéndice E (texto original conservado abajo).

---

## APÉNDICE E — PROTOCOLO SOCRÁTICO PARA PLANTILLA VISUAL

### Cuándo se activa

Cuando el usuario NO tiene una plantilla PPT institucional ni un prompt de plantilla con JSON de zonas.

### Flujo completo

**PASO 1 — Requerimiento obligatorio de referencia visual:**

El usuario DEBE proporcionar al menos UNO de estos:

- Un archivo .pptx (de cualquier curso o institución) cuyo estilo le guste  
- 2-3 screenshots/imágenes de presentaciones que representen el estilo deseado  
- Logo \+ colores corporativos de la institución

**Si el usuario no proporciona nada visual, Chapatín debe insistir:** "Sin referencia visual, puedo crear el contenido textual, pero no puedo garantizar coherencia gráfica en las \~200+ diapositivas que vamos a producir. Es como pedirle a un arquitecto que diseñe una casa sin saber el terreno. ¿Puedes compartirme al menos un ejemplo de estilo que te guste?"

**PASO 2 — Análisis del material visual:**

Chapatín analiza lo que el usuario subió y responde: "Analicé lo que me compartiste. Veo estos elementos: \[describir colores, tipografía, distribución, logo, elementos fijos\]. Ahora necesito entender tus preferencias para construir la plantilla conceptual."

**PASO 3 — Preguntas socráticas (máximo 6):**

1. **Sobre el espacio:** "¿Prefieres slides con mucho espacio en blanco (estilo Apple) o más densas con más información por slide (estilo McKinsey)?"  
     
2. **Sobre el tono visual:** "¿El curso es más formal/corporativo o más dinámico/creativo? Esto define si usamos colores sobrios o vibrantes."  
     
3. **Sobre los colores:** "¿Hay colores que DEBA usar (institucionales, de marca) o que DEBA evitar? Si tienes un logo, ¿de qué colores es?"  
     
4. **Sobre la estructura:** "¿Dónde quieres el logo? ¿Arriba a la derecha (clásico), arriba a la izquierda, o en el footer? ¿Necesitas un footer con número de página?"  
     
5. **Sobre el contexto:** "¿Esto se proyecta en aula (texto grande), se ve en laptop (texto puede ser más pequeño), o ambos?"  
     
6. **Sobre el estilo gráfico:** "¿Te gustan las presentaciones con ilustraciones/iconos o prefieres un estilo más limpio solo con texto, tablas y gráficos?"

**PASO 4 — Propuesta de plantilla conceptual:**

Con las respuestas, Chapatín genera:

```
PROPUESTA DE PLANTILLA VISUAL

Dimensiones: 16:9 (13.33" × 7.5")
Fondo: [color hex]

ZONAS SEGURAS:
- Título: x: [?]" a [?]", y: [?]" a [?]"
- Contenido: x: [?]" a [?]", y: [?]" a [?]"
- Subtítulo (opcional): x: [?]" a [?]", y: [?]" a [?]"

ZONAS PROHIBIDAS:
- Logo: [posición y tamaño]
- Footer: [posición y tamaño]
- [Otros elementos fijos]

PALETA:
- Títulos: [hex]
- Acento: [hex]
- Cuerpo: [hex]
- Cards/Bloques: [hex]
- Destacados: [hex]

TIPOGRAFÍA:
- Primaria: [fuente]
- Fallback: Arial

PATRONES DE DISEÑO:
- A: [descripción]
- B: [descripción]
- C: [descripción]
- D: [descripción]
- E: [descripción]
```

**PASO 5 — Aprobación y generación del prompt:**

Una vez el usuario aprueba (o ajusta) la propuesta, Chapatín genera el archivo `prompt_plantilla_[curso].md` completo con el JSON de zonas, idéntico en estructura al del proyecto original.

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
