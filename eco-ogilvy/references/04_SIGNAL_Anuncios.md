# 04 — SIGNAL V3.0 aplicado a la imagen del anuncio

*El framework completo está en `05_Framework_SIGNAL_V3.md`. Aquí va solo cómo se usa para una pieza de ChatGPT Ads.*

## 1. Qué cambia frente a un slide o una infografía

- La imagen se ve **pequeña**, debajo de una respuesta de texto, en celular la mayoría de las veces.
- Va junto al titular y la descripción: **no tiene que decir lo que ya dice el copy**. Muestra el producto, el lugar o el resultado.
- No puede parecer parte de la interfaz de ChatGPT (política, `02` §5).
- Formatos: compacto 1:1 (1200×1200), hero 16:9 (1200×675, si la cuenta lo tiene), carrusel 4-6 imágenes 1:1.

## 2. Los 8 pilares en versión anuncio

| Pilar | Pregunta para el anuncio |
|---|---|
| V — Visión | ¿Qué debe entender la persona en 3 segundos? (una sola idea) |
| I — Información | ¿Qué dato real muestra la imagen? (producto, sede, precio solo si coincide con la landing) |
| S — Estilo | ¿Foto real, render 3D o ilustración? ¿Qué emoción? Coherente con la marca |
| U — Usuario | ¿Quién conversaba y desde qué pantalla? (celular por defecto) |
| A — Anotación | Máximo un elemento de atención: una etiqueta, una flecha, un número. O ninguno |
| L — Layout | Sujeto grande y centrado, 40% de aire, nada importante en los bordes |
| D — Diagnóstico | 3 líneas: entiende / le frena / le mueve |
| C — Configuración | JSON con cámara, luz, render, paleta y seed fijos para toda la campaña |

## 3. Reglas fijas de la imagen de ChatGPT Ads

- Sin burbujas de chat, ventanas de conversación, cursores, logos de OpenAI ni la palabra "ChatGPT".
- Sin logos o personajes de terceros sin permiso. Sin personas reales identificables sin autorización.
- Texto en la imagen: opcional, máximo 5 palabras, en un solo bloque (`max_text_blocks: 1`).
- Bienestar: sin antes/después, sin cuerpos comparados, sin batas médicas que sugieran claim de salud.
- Lencería o vestidos de baño: contexto de tienda, nunca provocativo.
- Alcohol: si aparece, incidental (mejor no).
- Para carrusel: mismo `style_seed`, misma luz y mismo fondo en las 4-6 piezas; cambia solo el sujeto.

## 4. Plantilla de prompt (pegar en Gemini, ChatGPT u otra IA de imagen)

```
[VISIÓN] Imagen publicitaria para ChatGPT Ads de [MARCA]: [UNA IDEA].
[INFORMACIÓN] Muestra [PRODUCTO / LUGAR / RESULTADO REAL]. Datos visibles: [ninguno | "TEXTO ≤5 PALABRAS"].
[ESTILO] [foto realista de producto | render 3D tipo arcilla | ilustración plana], mood [optimista | cálido | confiable], paleta de la marca [HEX1, HEX2, HEX3].
[USUARIO] Se verá pequeña en celular, debajo de una respuesta de texto: el sujeto debe leerse en miniatura.
[ANOTACIÓN] [ninguna | una etiqueta con "…" | un número].
[LAYOUT] Sujeto centrado ocupando 60-70% del cuadro, 40% de aire, bordes limpios.
PROHIBIDO: burbujas de chat, ventanas de app, logos de OpenAI o ChatGPT, logos de terceros, texto de más de 5 palabras, personas reales reconocibles, estética genérica de stock.
[JSON]
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": [NÚMERO FIJO DE LA CAMPAÑA],
      "reference_id": "[marca]_chatgptads_[campaña]_v1",
      "color_palette": {"primary": "#HEX", "secondary": "#HEX", "background": "#HEX"},
      "typography": {"headline": "[fuente de la marca]", "body": "[fuente]", "font_scale": "large"}
    },
    "cinematic_direction": {
      "asset_type": "[cinematic_photorealism | 3d_clay_render | flat_vector]",
      "shot_framing": "[medium_shot | extreme_close_up]",
      "camera_angle": "eye_level",
      "lighting": "[studio_softbox_top | warm_ambient | volumetric_rays]",
      "lens": "[85mm_portrait | 35mm_standard | macro_lens]",
      "mood": "[optimistic | empathetic | authoritative]",
      "depth_of_field": "shallow"
    },
    "layout_constraints": {
      "aspect_ratio": "[1:1 | 16:9]",
      "output_size": "[1200x1200 | 1200x675]",
      "max_text_blocks": 1,
      "white_space_percentage": 40,
      "focal_point": "center",
      "information_density": "low"
    }
  }
}
```

## 5. Ejemplo completo (academia de música en Bogotá, compacto 1:1)

**Diagnóstico visual:** Entiende: "aquí aprendo guitarra con alguien al lado". Le frena: "soy muy grande para empezar". Le mueve: ver a un adulto tocando tranquilo.

```
[VISIÓN] Imagen publicitaria para ChatGPT Ads de una academia de música en Bogotá: un adulto puede aprender guitarra.
[INFORMACIÓN] Muestra a un hombre de unos 45 años tocando guitarra acústica en un salón de clase con luz de tarde; un profesor señala el diapasón. Sin texto.
[ESTILO] Foto realista, cálida y cercana, paleta de la marca #1F3A5F, #F2A541, #FAF7F2.
[USUARIO] Se verá pequeña en celular: manos y guitarra deben leerse en miniatura.
[ANOTACIÓN] Ninguna.
[LAYOUT] Guitarra y manos al centro, 40% de aire, fondo desenfocado.
PROHIBIDO: burbujas de chat, ventanas de app, logos, texto, personas famosas, sonrisas forzadas de stock.
[JSON] {"visual_configuration":{"anti_slop_enforcement":true,"global_settings":{"style_seed":240118,"reference_id":"academia_chatgptads_adultos_v1","color_palette":{"primary":"#1F3A5F","secondary":"#F2A541","background":"#FAF7F2"}},"cinematic_direction":{"asset_type":"cinematic_photorealism","shot_framing":"medium_shot","camera_angle":"eye_level","lighting":"warm_ambient","lens":"85mm_portrait","mood":"empathetic","depth_of_field":"shallow"},"layout_constraints":{"aspect_ratio":"1:1","output_size":"1200x1200","max_text_blocks":0,"white_space_percentage":40,"focal_point":"center","information_density":"low"}}}
```

## 6. Check Send-Ready de la imagen

□ ¿Se entiende en 3 segundos en miniatura?
□ ¿Dice algo que el copy no dice?
□ ¿Nada parece la interfaz de ChatGPT?
□ ¿Todo lo que se ve es real y del anunciante (o autorizado)?
□ ¿Medida y proporción correctas?
□ ¿Mismo seed y estilo en toda la campaña?
□ ¿Se ve de autor o se ve de IA?
