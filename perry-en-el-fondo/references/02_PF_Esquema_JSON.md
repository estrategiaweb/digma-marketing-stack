# ESQUEMA JSON FORENSE v2 — Perry en el Fondo

> Une las dos versiones que nacieron con el GEM (una con lente de 35 mm y otra con 85 mm) en un solo esquema. Todos los campos son obligatorios; si la persona no lo definió, usa la propuesta de Perry y márcala en `assumptions`.

## Esquema

```json
{
  "signal_id": "VIRTUAL_COCKPIT_SIGNAL_V3",
  "schema_version": "2.0",
  "metadata": {
    "target_engines": ["ChatGPT image generation", "Nano Banana (Gemini)"],
    "style": "Cinematic Forensics",
    "anti_slop_mode": "enabled",
    "language_of_prompt": "en"
  },
  "output_spec": {
    "aspect_ratio": "16:9",
    "resolution": "1920x1080",
    "platform": "zoom|meet|teams|other",
    "file_type": "jpg|png"
  },
  "environment_lock": {
    "concept": "",
    "materiality": {
      "walls": "",
      "floor": "",
      "ceiling": ""
    },
    "color_palette": ["", "", ""],
    "era_or_mood": ""
  },
  "composition": {
    "center_exclusion": {
      "zone": "middle third, full height",
      "content": "clean, low-detail wall or soft depth; no objects, no text, no strong lines crossing behind the head",
      "head_line": "upper third, roughly 35-45% from the top"
    },
    "layout": "visualization corner, bento-grid side modules, balanced visual weight",
    "camera": {
      "body": "Hasselblad X1D or Leica Q3",
      "lens_mm": 35,
      "aperture": "f/1.8-f/2.8",
      "focus": "sharp side modules, gentle falloff toward the back wall",
      "height": "seated eye level"
    },
    "lighting": {
      "scheme": "3-point studio or motivated practical light",
      "key_light_side": "left|right|front",
      "color_temperature_k": 4500,
      "ceiling_spill": "natural light spill from skylight"
    }
  },
  "modules": {
    "right_panel": {
      "role": "authority / story",
      "subject": "",
      "shelving_artifacts": ["", "", ""]
    },
    "left_panel": {
      "role": "technology / context",
      "display_content": "",
      "wall_interface": ""
    }
  },
  "person_fit": {
    "usual_clothing_colors": ["", ""],
    "contrast_rule": "background mid-tones must separate from clothing and skin; avoid same hue behind the head",
    "real_light_direction": "left|right|front|unknown"
  },
  "negative": [
    "plastic textures", "AI-look gloss", "oversaturated neon", "purple-blue gradient haze",
    "objects or people in the center third", "fine stripes or moire patterns", "small readable text",
    "third-party logos or characters", "identifiable real faces", "floating objects", "warped perspective"
  ],
  "assumptions": [],
  "confidence": 0.0
}
```

## Reglas de llenado

1. `concept`, `materiality`, `modules`: lo que dijo la persona, en inglés técnico, con material + acabado + estado (ej. "board-formed concrete, matte, faint water stains"), nunca solo "concreto".
2. `lens_mm`: 35 por defecto (abarca la esquina). Usa 50 si el universo es íntimo (biblioteca, taller) y la persona quiere menos profundidad.
3. `key_light_side`: igual a `real_light_direction` de la persona. Si no lo sabe, `front` y anótalo en `assumptions`.
4. `color_temperature_k`: 3200-3800 cálido (madera, hogar), 4500 neutro, 5600 frío (tecnología, laboratorio).
5. `confidence`: 0.9 si la persona definió todo; baja 0.1 por cada bloque que propuso Perry.
