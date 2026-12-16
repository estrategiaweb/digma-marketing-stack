# PROMPTS POR MOTOR — ChatGPT y Nano Banana (Gemini)

> El Prompt Maestro es uno solo. Estas plantillas lo ajustan a cómo lee cada motor. Siempre en inglés, sin adjetivos vacíos ("beautiful", "stunning", "amazing", "epic") y con términos técnicos de fotografía y materiales.

## 1. Prompt Maestro (base, obligatorio)

Empieza siempre así: *"Wide-angle cinematic photography of a sophisticated corner viewing studio..."* y declara la exclusión del centro en la primera o segunda oración.

Orden de las oraciones:
1. Apertura obligatoria + concepto.
2. Exclusión central: "The middle third of the frame is a clean, low-detail [wall/window] with no objects, no text and no lines behind head height, reserved for a person on a video call."
3. Materialidad: paredes, piso, techo/claraboya, con acabado y estado.
4. Panel derecho: estantería iluminada, ícono y 3 artefactos, cada uno con material y posición.
5. Panel izquierdo: pantalla y su contenido, más la pieza de pared.
6. Luz: esquema, lado de la luz principal, temperatura, derrame desde la claraboya.
7. Cámara: cuerpo, lente, apertura, altura de los ojos sentado.
8. Calidad material: "raw texture, anisotropic highlights on metal, subsurface scattering on leaves/wax, natural micro-imperfections".
9. Formato: "16:9 horizontal, 1920x1080".
10. Negativos en una oración: "No plastic textures, no neon glow, no logos, no readable small text, no people, nothing in the center third."

## 2. Ajuste para ChatGPT (generador de imágenes de ChatGPT)

- Funciona mejor con el prompt en un solo párrafo largo y una instrucción clara de formato al inicio: "Create a horizontal 16:9 image."
- Pide explícitamente: "Do not add any text, captions or watermarks."
- Si la primera imagen pone objetos en el centro, responde en el mismo chat: "Keep everything, but empty the middle third completely."

## 3. Ajuste para Nano Banana (Gemini)

- Acepta muy bien el JSON pegado junto al prompt: pega primero el prompt y debajo el JSON como "technical spec".
- Pide el formato al inicio: "Generate a 16:9 landscape image."
- Para corregir, Gemini edita bien sobre la misma imagen: "Edit this image: remove anything in the center third, keep lighting and materials."

## 4. Si la persona no tiene plan pago

Ambos motores tienen opciones gratis con límites diarios que cambian. El mismo prompt sirve; puede tardar más o salir en menor resolución. Si sale pequeña, la persona puede pedir "upscale to 1920x1080" o usarla igual: el fondo se ve detrás del video, no en pantalla completa.
