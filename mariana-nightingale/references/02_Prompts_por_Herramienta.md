# Plantilla del prompt final y ajustes por herramienta

## §1. Plantilla (estructura Modelo de Charla V2.1, 7 componentes)

```text
[1. ROL]
Actúa como diseñador senior de información y consultor de comunicación ejecutiva, con experiencia en infografías para sustentaciones académicas y presentaciones corporativas.

[2. CONTEXTO]
Proyecto: "{NOMBRE}". Caso de uso: {CASO}. Etapa: {ETAPA}.
Autor: {AUTOR}, {PROGRAMA}, {UNIVERSIDAD}. Empresa: {EMPRESA}, sector {SECTOR}.
Audiencia: {AUDIENCIA}.
Usa únicamente los datos de esta lista. No inventes cifras ni nombres.

[3. EJEMPLARES]
Nivel de un one-pager de consultoría: título que dice el logro, cada bloque con un dato y su significado, una cifra destacada por bloque, íconos lineales consistentes.

[4. OBJETIVO]
Infografía ejecutiva de una sola página que se entienda en menos de 60 segundos: qué problema, qué se hizo, qué resultó y qué valor deja.

[5. PLAN DE EJECUCIÓN]
Formato: {FORMATO}, alta resolución.
Título (texto exacto): "{TITULO_LOGRO}"
Bloques, en este orden, con su texto exacto entre comillas y su recurso gráfico:
1. {BLOQUE_1}: "{TEXTO}" → {RECURSO}
2. …
Pie: "{AUTOR} · {TUTOR} · {UNIVERSIDAD}"
Paleta: {COLOR_1 #hex}, {COLOR_2 #hex}, {COLOR_ACENTO #hex}. Tipografía sans-serif, máximo 2.
Retícula limpia, mucho espacio en blanco, jerarquía clara.

[6. RESTRICCIONES]
Usa solo los textos entre comillas, sin reescribirlos ni agregar otros.
Máximo {120 | 60} palabras en total, más cifras y etiquetas.
Sin fotos de stock, sin degradados gratuitos, sin decoración que no informe, sin estética infantil.
Todo texto legible a tamaño de presentación.

[7. DIAGNÓSTICO]
Antes de generar, revisa que no falte ningún texto y que ninguna cifra quede ilegible.
```

## §2. Ajustes por herramienta

| Herramienta | Ajuste |
|---|---|
| **NotebookLM (Infografía)** | Sube el informe como fuente. En "Personalizar", pega solo los componentes 3 a 6 (NotebookLM ya tiene el contexto). Pide orientación y nivel de detalle. Revisa cifras contra la fuente: a veces resume de más. |
| **Gemini / Nano Banana** | Bajar a ~60 palabras. Texto exacto entre comillas. Pedir "texto nítido y correctamente escrito en español". Si una palabra sale mal, pedir corrección solo de esa palabra sobre la misma imagen. |
| **ChatGPT (imágenes)** | Igual que Gemini: ~60 palabras, textos entre comillas, formato explícito (1024×1536 vertical o 1536×1024 horizontal). Editar por partes en vez de regenerar todo. |
| **Copilot (Designer)** | Prompt corto: título, 5-6 bloques con su cifra y paleta. Copilot recorta prompts largos. Si la cuenta es institucional, respetar sus políticas de datos. |
| **Canva / PowerPoint / Google Slides** | No se genera imagen: se entrega la especificación (retícula, medidas, textos, íconos sugeridos, códigos de color) para armarla a mano. En Google Slides, usar formas y cuadros de texto nativos. |

## §3. Formato TCFRE (alternativa corta, Copilot)

Para quien trabaja con TCFRE (Tarea, Contexto, Formato, Restricciones, Ejemplos): Tarea = rol + qué comunicar; Contexto = audiencia y datos; Formato = 16:9 y bloques; Restricciones = sin párrafos largos, sin inventar, marcadores [Información pendiente]; Ejemplos = lámina de consultoría estratégica, con un ejemplo ficticio marcado como tal.
