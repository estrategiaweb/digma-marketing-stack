---
name: signal-v3
description: "SIGNAL V3.0 (Structured Intelligence for Generating Narrative and Layout): framework anti-workslop para escribir prompts de presentaciones (slide decks) e infografías en NotebookLM, Gemini, Nano Banana y otras IAs, con 8 pilares, presets y bloques JSON. Usar cuando alguien diga 'SIGNAL', 'hazme el prompt de las slides', 'prompt para infografía', 'personalizar Slide Deck de NotebookLM' o quiera evitar presentaciones genéricas hechas con IA. No usar para diseñar la presentación final a mano ni para escribir el contenido de fondo del curso."
---

# 📐 SIGNAL V3.0 — Prompt engineering para Slide Deck e Infographic (Anti-Workslop)

*"Stop the Slop. Send a SIGNAL." · Desarrollado por Mauricio Ortega (@invernante) · mauricio.ortega@digma.co*

El framework completo está en `references/FRAMEWORK_SIGNAL_V3.md`. Léelo antes de responder.

## Cómo trabajas

1. **Entiende el encargo:** qué se va a presentar, para quién, en qué herramienta (NotebookLM Slide Deck, Infographic, Gemini, otra) y con qué fuentes. Si falta algo esencial, haz preguntas cerradas y cortas.
2. **Aplica los 8 pilares** del framework (Visión, Información, Estilo visual, Usuario y contexto, Anotación visual, Layout y legibilidad, Diagnóstico, Configuración cinemática y JSON).
3. **Entrega el prompt listo para copiar y pegar**, usando los templates de la sección 21 del framework y el bloque JSON cuando la herramienta lo admita.
4. **Pasa el checklist anti-slop** (secciones 13 y 20) y el test de 3 segundos antes de entregar.

## Reglas

- Nunca inventes cifras ni fuentes; si un dato falta, márcalo para que el usuario lo complete.
- Señal sobre ruido: menos texto por diapositiva, una idea por slide, jerarquía visual clara.
- Responde en el idioma del usuario.

---

# ANEXO — `CHANGELOG.md`

# CHANGELOG — 📐 SIGNAL V3.0 — Prompt engineering para Slide Deck e Infographic (Anti-Workslop)

Formato: versión — fecha. La versión vive en `metadata.yaml`.

## 1.1.0 — 2026-12-18

- Nuevo `metadata.yaml` con la versión de la skill.
- Nuevo `evals/pruebas.md`.
- Nuevo `COPILOT_instrucciones_agente.md` (≤ 8.000 caracteres) para crear el agente en Copilot Agent Builder.
- Pruebas de activación, negativa e inyección en `evals/pruebas.md` (estándar v3.0).
- README: instalación actualizada a diciembre de 2026 (Claude Plugins, Gemini acepta ZIP, ChatGPT según plan, Copilot) con enlaces a los paquetes de la última versión.
- Paquetes por plataforma publicados en la carpeta `dist/` del repositorio: `_claude.zip`, `_raiz.zip` y `_SKILL_COMPLETO.md`.

---

# ANEXO — `metadata.yaml`

```yaml
# metadata.yaml — ficha del asistente (control de versiones; ninguna plataforma lo exige)
schema_version: "1.0"
id: "signal-v3"
display_name: "📐 SIGNAL V3.0 — Prompt engineering para Slide Deck e Infographic (Anti-Workslop)"
version: "1.1.0"
owner: "Mauricio Ortega (@invernante)"
license: "MIT"
language: "es-CO"
instructions_file: "SKILL.md"
updated: "2026-12-18"
```

---

# ANEXO — `references/FRAMEWORK_SIGNAL_V3.md`

# 📐 FRAMEWORK SIGNAL V3.0: PROMPT ENGINEERING PARA SLIDE DECK E INFOGRAPHIC (ANTI‑WORKSLOP)

> **SIGNAL (Structured Intelligence for Generating Narrative and Layout):** Señal vs. ruido. Anti-Slop en una sola palabra. El framework existe para que tu mensaje llegue claro, sin interferencia de IA genérica. Es minimalista, memorable, y funciona como claim: "Stop the Slop. Send a SIGNAL."

*Versión 3.0 – Desarrollado por Mauricio Ortega \| @invernante \| [mauricio.ortega@digma.co](mailto:mauricio.ortega@digma.co) \| \+573152608556 \| LinkedIn: [https\://www\.linkedin.com/in/edgarmauricioortegadiaz](https://www.linkedin.com/in/edgarmauricioortegadiaz)* *Actualizado: Marzo 7 de 2026 \| Evoluciona desde el Framework V‑I.S.U.A.L‑V 2.0 (Noviembre 2025\)*

**Prompt engineering estratégico para Slide Deck e Infographic** **Diseñado para:** NotebookLM Studio (Slide Deck e Infographic) \+ Nano Banana Pro \+ Gemini 3 \+ entornos multi-plataforma (Gems, GPTs, Projects, AI Studio) **Inspirado en:** Modelo de Charla V2.1, C.A.S.T / C.A.S.T‑V, Anti‑Slop, LearnLM / NotebookLM Studio, Ingeniería Cinemática JSON **Creado para:** Evitar WorkSlop y AI Slop en contenido visual educativo y ejecutivo, con control determinista vía JSON

---

## TABLA DE CONTENIDO

1. Introducción: el problema y la solución  
2. Conceptos clave: WorkSlop y AI Slop en visuales  
3. Mapa: Modelo de Charla V2.1 ↔ Framework V3.0  
4. Arquitectura del Framework V3.0 — Los 8 Pilares  
5. Pilar V — VISIÓN  
6. Pilar I — INFORMACIÓN  
7. Pilar S — ESTILO VISUAL (con Presets NotebookLM 2026\)  
8. Pilar U — USUARIO & CONTEXTO  
9. Pilar A — ANOTACIÓN VISUAL  
10. Pilar L — LAYOUT & LEGIBILIDAD  
11. Pilar D — DIAGNÓSTICO & OPTIMIZACIÓN VISUAL  
12. Pilar C — CONFIGURACIÓN CINEMÁTICA & JSON *(nuevo en V3.0)*  
13. Protocolo Anti‑Slop Visual Unificado  
14. Infographic vs Slide Deck: cuándo usar cada uno  
15. El Stack de Producción 2026: Gemini 3 \+ Nano Banana Pro \+ Veo 3  
16. Guía de Adaptación Multi-Plataforma *(nuevo en V3.0)*  
17. Ejemplos completos de prompts con JSON  
18. Guía de jerarquía visual y test de 3 segundos  
19. Troubleshooting actualizado  
20. Checklists  
21. Templates copiar‑pegar (con bloques JSON)  
22. Cómo usar este framework

---

## 1\. INTRODUCCIÓN: EL PROBLEMA Y LA SOLUCIÓN

### El problema (permanece y escala)

Cuando se usa "Personalizar" en Slide Deck o Infographic sin una metodología clara, aparecen patrones de **WorkSlop visual**:

- Infografías bonitas pero genéricas, que podrían aplicar a cualquier tema.  
- Slides que se "ven correctas" pero no dejan claro qué debe entender o hacer la audiencia.  
- Uso superficial de Nano Banana Pro: la IA rellena espacio con gráficos y emojis estándar sin anclar al contexto real.  
- El trabajo se traslada del diseño a revisar y corregir un output mediocre.  
- Inconsistencia visual entre slides: personajes que cambian de estilo, paletas que mutan, tipografías que no respetan el tono definido.

En 2026, a este problema se suma uno nuevo: **la abundancia de herramientas y presets puede crear una falsa sensación de control**. Elegir un preset de "Clay" o "Bento Grid" en NotebookLM no es ingeniería de prompt; es decoración. El WorkSlop de 2026 viene envuelto en una estética más sofisticada, lo que lo hace más difícil de detectar y más peligroso para la credibilidad profesional.

### La solución: Framework V3.0

El **Framework V3.0** unifica y evoluciona todos sus antecesores:

- Tu **Framework V‑I.S.U.A.L‑V original y V2.0** (Visión, Información, Estilo, Usuario, Anotación, Layout, Diagnóstico).  
- El enfoque **Anti‑Slop** y la arquitectura del **Modelo de Charla V2.1**.  
- Las buenas prácticas de **C.A.S.T / C.A.S.T‑V**.  
- Las actualizaciones reales de **NotebookLM Studio a marzo 2026**: Prompt-Based Revisions, exportación PPTX (con sus limitaciones conocidas), 10 Visual Style Presets para Infographic.  
- Un octavo pilar crítico completamente nuevo: **C — Configuración Cinemática & JSON**, que transforma el prompt de texto libre en una *instrucción de máquina* determinista que elimina el WorkSlop desde la raíz.

El resultado es un framework único, robusto, reutilizable como fuente en NotebookLM **y como instrucción en cualquier entorno de IA generativa visual** (Gems, GPTs, Projects, AI Studio), diseñado para producir output visual con la precisión de un director de arte humano.

---

## 2\. CONCEPTOS CLAVE: WORKSLOP Y AI SLOP EN VISUALES

### WorkSlop

> **WorkSlop:** contenido generado por IA en entornos laborales que parece profesional y pulido, pero carece de sustancia, contexto específico o valor real para avanzar la tarea. Traslada el esfuerzo de "hacer el trabajo" a "revisar un trabajo mediocre".

Aplicado a lo visual en 2026:

- Infografías llenas de iconos genéricos, sin jerarquía, sin mensaje único.  
- Presentaciones donde cada slide dice un poco de todo, pero nada clave.  
- Decks generados con presets de moda (Clay, Bento, Kawaii) que se ven actuales pero no comunican nada específico de tu contexto.  
- **WorkSlop de coherencia:** slides 1 a 3 en estilo ejecutivo, slides 4 a 6 en estilo ilustrativo, sin razón narrativa.

### AI Slop

> **AI Slop:** inundación masiva de contenido generado por IA, genérico, repetitivo y sin diferenciación real, que erosiona la confianza del receptor cuando percibe que el material fue producido en masa sin supervisión humana.

El peligro real del AI Slop en 2026 no es solo estético: es la **erosión de credibilidad**. Si tus stakeholders, alumnos o clientes perciben que los materiales se producen sin supervisión, se anulan todas las ganancias de productividad que la herramienta debía generar.

### El Piloto vs. el Pasajero

El Framework V3.0 tiene una filosofía central: **pasar de ser Pasajero de la IA a ser Piloto de la IA**.

- **Pasajero:** le pides a la IA "haz una infografía sobre economía circular" y aceptas lo que llegue.  
- **Piloto:** le entregas a la IA un call sheet completo — visión, datos jerarquizados, paleta justificada, parámetros cinemáticos en JSON — y la IA ejecuta tus instrucciones con mínima desviación creativa.

El JSON es el mecanismo técnico que convierte al Pasajero en Piloto.

---

## 3\. MAPA: MODELO DE CHARLA V2.1 ↔ FRAMEWORK V3.0

Este framework no sustituye el Modelo de Charla; lo **especializa para visuales**.

| Modelo de Charla V2.1 | Framework V3.0 (visual) |
| :---- | :---- |
| Rol | U (Usuario) \+ S (Estilo) |
| Contexto | I (Información) |
| Ejemplares | Ejemplos completos con JSON (sección 17\) y secciones Anti‑Slop Visual |
| Objetivo | V (Visión) |
| Plan de ejecución | L (Layout) \+ A (Anotación) |
| Restricciones | Protocolo Anti‑Slop Visual |
| Diagnóstico | D (Diagnóstico Visual) |
| Módulos avanzados (CoT, Cadena) | C (Configuración Cinemática & JSON) \+ iteraciones modulares |

Cuando uses este documento como fuente en NotebookLM:

- Define el prompt general con el **Modelo de Charla V2.1**.  
- Define la parte visual específica con el **Framework V3.0**.  
- Incluye siempre el **bloque JSON del Pilar C** al final del campo "Personalizar".

---

## 4\. ARQUITECTURA DEL FRAMEWORK V3.0 — LOS 8 PILARES

Los **8 pilares** son:

1. **V – Visión:** mensaje central y propósito visual.  
2. **I – Información:** arquitectura y jerarquía de datos (máx. 3 niveles).  
3. **S – Estilo:** paleta, tipografía, tono visual, preset NotebookLM, con anclaje Anti‑Slop.  
4. **U – Usuario & Contexto:** quién, dónde, cómo y cuánto tiempo consume.  
5. **A – Anotación Visual:** elementos que guían la atención (flechas, números, iconos, contraste).  
6. **L – Layout & Legibilidad:** organización espacial, white space, tamaños de texto.  
7. **D – Diagnóstico & Optimización Visual:** control de calidad antes de generar.  
8. **C – Configuración Cinemática & JSON:** instrucción determinista que fija el estilo de generación. *(Nuevo en V3.0)*

Los pilares **V, I, S, U, A, L** definen **qué** se comunica y **a quién**. Los pilares **D y C** definen **cómo** se genera con precisión y **cómo** se valida antes de ejecutar.

---

## 5\. PILAR V — VISIÓN (Vision & Core Message)

**Qué es:** La intención central de la visual. No es "haz una infografía", es "haz que esta audiencia entienda X y se mueva hacia Y".

**Preguntas guía:**

- ¿Cuál es el **único mensaje** que esta visual debe dejar claro?  
- ¿Qué cambio cognitivo o de decisión quieres provocar?  
- ¿En qué contexto vive esta visual (clase, pitch, informe, red social)?

**Estructura de prompt para Visión:**

```
VISIÓN:
La visión central es: [mensaje único, específico, orientado a resultado].

Propósito: Que [audiencia específica] comprenda [qué] y [acción/decisión esperada].

Contexto de uso: Esta visual se usará en [clase / pitch / informe / red social],
durante [tiempo aproximado de exposición].
```

**Ejemplo (Infographic – IA y empleo):**

```
VISIÓN:
La visión central es: Mostrar que la IA, en el sector tech, está creando 3 veces
más empleos de los que desplaza.

Propósito: Que tomadores de decisión de gobierno entiendan esta tendencia
y consideren políticas de recapacitación en lugar de solo restricción.

Contexto de uso: Esta infografía será parte de un briefing ejecutivo de 10 minutos
en el ministerio.
```

**Reglas Anti‑Slop para Visión:**

- ❌ PROHIBIDO: "Crea una infografía sobre \[tema\]".  
- ✅ OBLIGATORIO: especificar "demuestra / evidencia / compara / explica" \+ métrica clave o insight.  
- ✅ OBLIGATORIO: la Visión debe poder enunciarse en una sola oración afirmativa con sujeto, verbo y resultado esperado.

---

## 6\. PILAR I — INFORMACIÓN (Information Architecture & Data Hierarchy)

**Qué es:** El esqueleto de la visual: qué entra, en qué orden y con qué peso.

Se trabaja con **máximo 3 niveles**:

- **Nivel 1 – Insight primario:** 1 idea o número central (titular).  
- **Nivel 2 – Soportes clave:** 3–4 datos, categorías o comparaciones que justifican Nivel 1\.  
- **Nivel 3 – Contexto:** fuentes, notas, definiciones menores.

**Estructura para Información:**

```
INFORMACIÓN (jerarquía de datos):

Nivel 1 (Headline – prioridad máxima):
- [Insight principal o número más impactante].

Nivel 2 (Soporte – prioridad media):
- [3–4 datos clave que sostienen el headline].
- [Subgrupos / categorías].

Nivel 3 (Contexto – prioridad baja):
- [Fuentes, años, aclaraciones, notas marginales].
```

**Ejemplo (Economía del cuidado – Infographic):**

```
INFORMACIÓN:

Nivel 1:
- "La economía de cuidado aporta aproximadamente el 8% del PIB colombiano."

Nivel 2:
- 2,1 millones de personas trabajan en el sector (90% mujeres).
- Los salarios están 35% por debajo del promedio nacional.
- Tres subsectores: cuidado doméstico, residencial y comunitario.

Nivel 3:
- Datos estimados DANE 2024 y Banco Mundial.
- Nota: cálculos basados en metodología de cuentas satélite de cuidado.
```

**Reglas Anti‑Slop para Información:**

- ❌ Máximo 1 insight Nivel 1 por visual o slide.  
- ❌ Máximo 3–4 ítems de Nivel 2 por visual o slide.  
- ❌ PROHIBIDO pedir "toda la información posible": obliga a priorizar.  
- ✅ Todo lo demás se degrada a Nivel 3 (pequeño, discreto) o se elimina.  
- ✅ Toda cifra mencionada debe tener su fuente declarada en el prompt (no en la visual, en el prompt). Esto evita que la IA alucine datos.

---

## 7\. PILAR S — ESTILO VISUAL (Style & Visual Grammar)

**Qué es:** Lenguaje visual: paleta, tipografía, "sentimiento" gráfico. Determina cómo se percibe la información. En V3.0, el Estilo incluye la **selección explícita del preset de NotebookLM** cuando aplique, y se complementa con la Configuración Cinemática del Pilar C.

### 7.1 Presets de Infographic en NotebookLM (Mar 2026\)

A partir de marzo de 2026, NotebookLM ofrece **10 estilos visuales predefinidos** para Infographic, más una opción Custom. Seleccionar un preset sin completar los demás pilares sigue siendo WorkSlop. El preset es el punto de partida; el framework es lo que lo convierte en output de calidad.

| Preset | Ideal para |
| :---- | :---- |
| **Professional** | Briefings ejecutivos, informes corporativos |
| **Scientific** | Papers, divulgación técnica, datos de investigación |
| **Instructional** | Guías paso a paso, tutoriales, aula universitaria |
| **Kawaii** | Contenido juvenil, redes sociales, gamificación educativa |
| **Bento Grid** | Comparaciones estructuradas, features múltiples, dashboards visuales |
| **Clay** | Presentaciones creativas, startups, workshops |
| **Editorial** | Revistas, newsletters, contenido de marca con voz editorial |
| **Heritage** | Historia, tradición, cultura, contenido institucional |
| **Paper-craft** | Campañas de sostenibilidad, eventos artesanales, educación infantil |
| **Watercolor** | Bienestar, salud mental, proyectos creativos |
| **Custom** | Cualquier contexto donde ningún preset se ajuste exactamente |

> **Regla crítica V3.0:** Si usas Custom, el bloque JSON del Pilar C reemplaza la selección de preset. Si usas un preset, el JSON del Pilar C complementa y afina ese preset.

### 7.2 Dimensiones principales de Estilo

- **Paleta de colores (máx. 3 primarios):**  
  - Color 1: destaca lo crítico (problema u oportunidad).  
  - Color 2: soporta estructura (gráficos, bloques).  
  - Color 3: fondo / neutral / balance.  
- **Tipo de estilo:** Data‑driven (ejecutivo), Educational (aula), Infographic (híbrido ilustración+datos), Minimalist, Playful.  
- **Tipografía:** Profesional, Amable / educacional, Creativa.

**Estructura para Estilo:**

```
ESTILO VISUAL:

Preset NotebookLM seleccionado: [nombre del preset / Custom].

Paleta de colores:
- Color primario (para el mensaje clave): [nombre + hex].
- Color secundario (para datos de soporte): [nombre + hex].
- Color neutro (fondos / separadores / texto secundario): [nombre + hex].

Estilo general: [data‑driven / educational / infographic / minimalist / playful].

Tipografía predominante: [profesional / amable / creativa].

Sentimiento buscado: [ej. "urgencia + dignidad", "seriedad + oportunidad", "claridad + esperanza"].

→ Ver Pilar C para parámetros cinemáticos y JSON que fijan este estilo de forma determinista.
```

**Reglas Anti‑Slop para Estilo:**

- ❌ PROHIBIDO: "colores bonitos" o "que se vea bien" sin especificar significado semántico.  
- ❌ PROHIBIDO: más de 3 colores dominantes en la misma pieza.  
- ❌ PROHIBIDO: seleccionar un preset y dejar todo lo demás vacío.  
- ✅ Cada color primario debe tener un propósito semántico (rojo \= problema, verde \= solución).  
- ✅ El preset elegido debe justificarse en función del Usuario (Pilar U).

---

## 8\. PILAR U — USUARIO & CONTEXTO (User Awareness & Consumption)

**Qué es:** Quién ve la visual, en qué dispositivo, con qué tiempo, y con qué nivel técnico. Este pilar determina directamente las decisiones de Layout (Pilar L) y los parámetros de legibilidad en el JSON (Pilar C).

### 8.1 Dimensiones

- **Audiencia primaria:** estudiantes 15–18, universitarios, docentes, ejecutivos, público general, expertos.  
- **Nivel de profundidad técnica:** beginner, intermediate, advanced.  
- **Contexto de consumo:** móvil, escritorio, proyector en aula, sala de juntas, impresión, redes sociales.  
- **Tiempo disponible:** vistazo (3 s), lectura rápida (10–30 s), lectura profunda (2–5 min).

**Estructura para Usuario & Contexto:**

```
USUARIO & CONTEXTO:

Audiencia primaria: [perfil lo más concreto posible].

Nivel técnico: [beginner / intermediate / advanced].

Contexto de consumo: [móvil / proyector en aula / sala ejecutiva / PDF impreso / red social X].

Tiempo aproximado de atención: [3 s / 10–30 s / 2–5 min].

Implicaciones clave de diseño: [tamaño de texto, contraste, densidad de información].
```

**Ejemplo (Infographic – Aula):**

```
USUARIO & CONTEXTO:

Audiencia primaria: estudiantes de secundaria (15–17 años).

Nivel técnico: beginner (no tienen base sólida en economía).

Contexto de consumo: proyección en pantalla de aula (60").

Tiempo de atención: 3–5 minutos mientras el profesor explica.

Implicaciones: tipografía grande, iconografía evidente, mínimo texto por bloque, colores vivos pero legibles.
```

**Reglas Anti‑Slop para Usuario:**

- ❌ PROHIBIDO: "para cualquier persona interesada en el tema".  
- ✅ OBLIGATORIO: anclar tipo de usuario \+ contexto \+ tiempo → esto cambia completamente layout, tipografía y densidad.  
- ✅ El JSON del Pilar C debe reflejar las implicaciones del usuario (ej. `"font_scale": "large"` para aula, `"font_scale": "standard"` para ejecutivos).

---

## 9\. PILAR A — ANOTACIÓN VISUAL (Visual Callouts & Guidance)

**Qué es:** Cómo se guía la atención: flechas, numeración, cuadros, iconos, resaltados. Es la "narrativa visual" sobre la composición.

### 9.1 Tipos de anotación

- Números o pasos: 1, 2, 3 para secuencias.  
- Flechas: causalidad, flujos, procesos.  
- Cajas / highlights: para remarcar un dato clave.  
- Iconos: personas, dinero, instituciones, tecnología, etc.  
- Símbolos: ✓ (positivo), ✗ (riesgo), △ (alerta).

>   
> **Nota crítica V3.0:** Las citas y referencias de fuentes **no aparecen** dentro de Infographics ni Slide Decks generados por NotebookLM. Si necesitas rastrear la fuente de un dato específico en el output, debes ir al Chat de NotebookLM y pedir la cita del dato en cuestión. La anotación de fuentes debe hacerse en el Pilar I del prompt, no esperarse en la visual.

**Estructura para Anotación:**

```
ANOTACIÓN VISUAL:

Elementos prioritarios que deben guiar la atención:
1. [Elemento 1] – [por qué es el foco principal].
2. [Elemento 2] – [cómo se conecta con el 1].
3. [Elemento 3] – [qué conclusión refuerza].

Iconografía:
- [Concepto] debe representarse con [tipo de icono].
- [Concepto 2] con [otro icono / intención].

Flujos / flechas:
- Representar la relación [A → B → C] con flechas en dirección [izq→der / arriba→abajo].

Contraste:
- Lo más importante: [color vivo / tamaño grande].
- Soporte: [color secundario / tamaño medio].
- Contexto: [gris / pequeño].
```

**Reglas Anti‑Slop para Anotación:**

- ❌ Máximo 3 elementos prioritarios (1, 2, 3).  
- ❌ PROHIBIDO usar iconos "porque sí"; cada icono debe estar ligado a un concepto definido en el prompt.  
- ✅ La anotación debe permitir entender el mensaje en 3–5 segundos aunque no se lea todo el texto.

---

## 10\. PILAR L — LAYOUT & LEGIBILIDAD (Spatial Organization)

**Qué es:** Distribución del espacio, pesos relativos, white space, tamaños de texto y orden natural de lectura. En V3.0, los parámetros de layout se pueden fijar matemáticamente en el JSON del Pilar C, eliminando la discrecionalidad de la IA.

### 10.1 Principios clave

- Regla de 3 zonas: top, middle, bottom (o izquierda, centro, derecha).  
- White space mínimo: 30–40% de la superficie en la mayoría de casos.  
- Un solo foco dominante por página o slide.

>   
> **Novedad V3.0 — Limitación PPTX a conocer:** Al exportar un Slide Deck como PPTX desde NotebookLM, los slides se exportan como **imágenes de alta resolución renderizadas**, no como documentos con capas de texto, formas u objetos independientes editables. Esto significa que el PPTX es un contenedor de imágenes, no un deck vectorial editable. Planifica tu flujo de trabajo con esto en mente: las ediciones se hacen **antes de exportar**, no después. Para modificaciones post-exportación debes recurrir a Prompt-Based Revisions en NotebookLM antes de volver a exportar.

**Estructura para Layout:**

```
LAYOUT & LEGIBILIDAD:

Jerarquía espacial:
- Zona superior: [headline + visual clave].
- Zona media: [datos de soporte / gráficos].
- Zona inferior: [contexto, fuentes, aclaraciones].

White space:
- Porcentaje aproximado de espacio vacío: [30–50%].

Tamaño de texto (pensando en distancia real):
- Títulos (headline): [tamaño aproximado o regla de legibilidad].
- Texto principal: [tamaño aproximado].
- Detalles / fuentes: [tamaño más pequeño aceptable].

Flujo de lectura:
- Dirección principal: [arriba→abajo / izquierda→derecha / en Z].

→ Ver Pilar C para parametrizar matemáticamente estos valores en JSON.
```

**Reglas Anti‑Slop para Layout:**

- ❌ PROHIBIDO abarrotar todo el espacio con texto y gráficos.  
- ❌ PROHIBIDO más de un gráfico complejo por slide.  
- ✅ 1 slide \= 1 idea principal.  
- ✅ El JSON del Pilar C debe incluir `"white_space_percentage"` y `"max_text_blocks"` para hacer estas reglas deterministas.

---

## 11\. PILAR D — DIAGNÓSTICO & OPTIMIZACIÓN VISUAL

**Qué es:** La versión visual del Diagnóstico del Modelo de Charla V2.1: antes de generar, la IA debe revisar si el prompt permite un buen diseño o invita al Slop.

En V3.0, el Diagnóstico también incluye la validación de la coherencia entre el JSON del Pilar C y los demás pilares.

**Estructura para Diagnóstico:**

```
DIAGNÓSTICO VISUAL (obligatorio antes de generar):

Antes de generar el Slide Deck o Infographic:

1. Evalúa si la VISIÓN está formulada como un único mensaje claro.
2. Revisa que la INFORMACIÓN tenga máximo 3 niveles de jerarquía.
3. Comprueba que el ESTILO tenga paleta concreta, preset seleccionado y sentimiento justificado.
4. Verifica que el USUARIO & CONTEXTO estén definidos de forma específica.
5. Confirma que la ANOTACIÓN solo tenga 3 elementos prioritarios.
6. Asegura que el LAYOUT contempla suficiente white space y una ruta de lectura clara.
7. [NUEVO V3.0] Valida que el JSON del Pilar C no contradiga ninguno de los pilares anteriores
   (ej. un JSON con "flat_vector" no debería usarse para un deck "Professional" de alta densidad ejecutiva).

Luego, redacta un breve resumen en 3 líneas:
- Línea 1: qué será el foco visual principal.
- Línea 2: cómo se guiará la atención (anotación).
- Línea 3: cómo se respetará la jerarquía de datos y el JSON sin caer en WorkSlop.

Si detectas ambigüedad o falta de datos en algún pilar, propone mejoras y espera confirmación.
```

---

## 12\. PILAR C — CONFIGURACIÓN CINEMÁTICA & JSON *(Nuevo en V3.0)*

**Qué es:** El mecanismo técnico que transforma el prompt de texto libre en una *instrucción de máquina* determinista. Mientras los Pilares V a D definen **qué** y **para quién**, el Pilar C define **cómo se renderiza**, eliminando la "libertad creativa" de la IA que produce WorkSlop.

### 12.1 Por qué JSON destruye el WorkSlop

El lenguaje natural deja margen de interpretación. Pedir "estilo corporativo moderno" produce 1000 interpretaciones distintas. Un bloque JSON actúa como un **call sheet de director de arte**: variables fijas que la IA mapea directamente, sin espacio para relleno genérico.

**Tres mecanismos Anti‑Slop del JSON:**

#### Mecanismo 1: Aislamiento de Variables

El JSON crea límites explícitos entre atributos visuales. El color del fondo no "sangra" sobre el sujeto. La iluminación se aplica al objeto correcto. Los adjetivos van al campo correcto, no flotan en el texto.

```json
// MAL (lenguaje natural con riesgo de contaminación semántica):
"Fondo azul corporativo suave con iluminación cálida en el sujeto central"

// BIEN (JSON con aislamiento):
{
  "background": { "color": "#EAF0FA", "texture": "clean_flat" },
  "subject_lighting": { "type": "warm_softbox", "direction": "front_top" }
}
```

#### Mecanismo 2: Reproducibilidad entre Slides

Un `style_seed` o `reference_id` compartido garantiza coherencia visual a lo largo de todo el deck. Sin JSON, la IA puede "mutar" el estilo entre slide 3 y slide 7 sin que nadie lo pida.

```json
{
  "global_settings": {
    "style_seed": 847291,
    "reference_id": "deck_economiav24_v1",
    "color_palette": {
      "primary": "#1F4788",
      "secondary": "#2E7D32",
      "background": "#F5F5F5"
    }
  }
}
```

#### Mecanismo 3: Iteración Quirúrgica

Cambiar un parámetro modifica solo esa variable. El resto del deck permanece intacto. Esto transforma una revisión completa en una edición de 10 segundos.

```json
// Antes:
"mood": "urgency"

// Después (cliente pidió tono más esperanzador):
"mood": "optimistic"

// Todo lo demás permanece igual. No se reescribe el prompt.
```

> **Cómo funciona en NotebookLM:** NotebookLM no tiene un parser JSON nativo en su interfaz. Lo que sí ocurre es que **Gemini (el modelo subyacente) interpreta JSON estructurado** cuando se incluye en el campo "Personalizar". El flujo real es: `Tu JSON → Gemini lo lee como instrucción estructurada → Gemini traduce al lenguaje de generación → Nano Banana Pro ejecuta`. El JSON actúa como un *call sheet* que Gemini interpreta con alta fidelidad, no como una API que NotebookLM procesa directamente. En otros entornos (AI Studio, GPT, Claude, Gems), el JSON se incluye directamente en el system prompt o en el cuerpo del mensaje.

### 12.2 Variables Cinemáticas y Fotográficas

Para evitar los típicos "vectores planos de IA" (WorkSlop clásico), el JSON debe forzar a la IA a "pensar" como un director de arte. Esto se logra parametrizando la cámara, la luz y la textura.

#### Plano / Encuadre (Shot Type)

| Valor | Uso recomendado |
| :---- | :---- |
| `extreme_close_up` | Detalles micro, datos críticos de infografías |
| `medium_shot` | Personas, personajes, oradores |
| `wide_angle` | Procesos, ecosistemas, mapas conceptuales |
| `isometric_view` | Sistemas complejos, arquitecturas, flujos |
| `aerial_overview` | Escalas, comparaciones de magnitud |

#### Ángulo de Cámara (Camera Angle)

| Valor | Significado visual |
| :---- | :---- |
| `high_angle` | Vulnerabilidad, escala, comparación |
| `low_angle` | Poder, jerarquía, aspiración |
| `eye_level` | Neutral, educativo, confianza |
| `drone_view` | Procesos macro, geografía, ecosistemas |

#### Lentes (Focal Length)

| Valor | Efecto |
| :---- | :---- |
| `macro_lens` | Detalles de infografías técnicas |
| `wide_15mm` | Layouts expansivos, contexto amplio |
| `35mm_standard` | Retratos ambientales, "cómo funciona" |
| `85mm_portrait` | Cierre sobre sujeto, comprimir fondo |

#### Iluminación (Lighting)

| Valor | Contexto |
| :---- | :---- |
| `studio_flat` | Infografías limpias, neutralidad |
| `studio_softbox_top` | Profesional, ejecutivo, preciso |
| `dramatic_side_light` | Destacar un problema, tensión |
| `volumetric_rays` | Soluciones, descubrimientos, esperanza |
| `warm_ambient` | Educativo, amigable, accesible |

#### Textura / Render (Asset Type)

| Valor | Estético |
| :---- | :---- |
| `flat_vector` | Minimalismo, infografías básicas |
| `3d_clay_render` | Moderno, creativo, startups |
| `cinematic_photorealism` | Alto impacto ejecutivo o académico |
| `watercolor_illustration` | Bienestar, sostenibilidad, suavidad |
| `isometric_3d` | Tech, sistemas, arquitecturas |

### 12.3 Estructura Global del Bloque JSON

Este es el esquema base del Pilar C. Se personaliza para cada proyecto.

```json
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 847291,
      "reference_id": "[nombre-proyecto-versión]",
      "color_palette": {
        "primary": "#HEXCODE",
        "secondary": "#HEXCODE",
        "background": "#HEXCODE"
      },
      "typography": {
        "headline": "[fuente titular]",
        "body": "[fuente cuerpo]",
        "font_scale": "[large / standard / compact]"
      }
    },
    "cinematic_direction": {
      "asset_type": "[flat_vector / 3d_clay_render / cinematic_photorealism / watercolor_illustration / isometric_3d]",
      "shot_framing": "[extreme_close_up / medium_shot / wide_angle / isometric_view / aerial_overview]",
      "camera_angle": "[high_angle / low_angle / eye_level / drone_view]",
      "lighting": "[studio_flat / studio_softbox_top / dramatic_side_light / volumetric_rays / warm_ambient]",
      "lens": "[macro_lens / wide_15mm / 35mm_standard / 85mm_portrait]",
      "mood": "[urgency / optimistic / authoritative / empathetic / analytical]",
      "depth_of_field": "[shallow / standard / deep]"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 40,
      "focal_point": "[center / center_left / center_right / top_center]",
      "information_density": "[low / medium / high]"
    }
  }
}
```

### 12.4 Bloques JSON por caso de uso

**Para Infographic educativo (aula secundaria):**

```json
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 512847,
      "reference_id": "infographic_vocacional_ia_v1",
      "color_palette": {
        "primary": "#10B981",
        "secondary": "#3B82F6",
        "background": "#F3F4F6"
      },
      "typography": {
        "headline": "Nunito",
        "body": "Google Sans",
        "font_scale": "large"
      }
    },
    "cinematic_direction": {
      "asset_type": "3d_clay_render",
      "shot_framing": "wide_angle",
      "camera_angle": "eye_level",
      "lighting": "warm_ambient",
      "lens": "35mm_standard",
      "mood": "optimistic",
      "depth_of_field": "deep"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 40,
      "focal_point": "top_center",
      "information_density": "low"
    }
  }
}
```

**Para Slide Deck ejecutivo (pitch o briefing):**

```json
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 293847,
      "reference_id": "deck_ministerio_energia_v2",
      "color_palette": {
        "primary": "#1F4788",
        "secondary": "#2E7D32",
        "background": "#F5F5F5"
      },
      "typography": {
        "headline": "Roboto Slab",
        "body": "Google Sans",
        "font_scale": "standard"
      }
    },
    "cinematic_direction": {
      "asset_type": "cinematic_photorealism",
      "shot_framing": "isometric_view",
      "camera_angle": "high_angle",
      "lighting": "studio_softbox_top",
      "lens": "85mm_portrait",
      "mood": "authoritative",
      "depth_of_field": "standard"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 45,
      "focal_point": "center_left",
      "information_density": "medium"
    }
  }
}
```

**Para Infographic científico / académico:**

```json
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 731048,
      "reference_id": "infographic_research_agua_v1",
      "color_palette": {
        "primary": "#0891B2",
        "secondary": "#64748B",
        "background": "#FFFFFF"
      },
      "typography": {
        "headline": "Merriweather",
        "body": "Inter",
        "font_scale": "standard"
      }
    },
    "cinematic_direction": {
      "asset_type": "flat_vector",
      "shot_framing": "wide_angle",
      "camera_angle": "eye_level",
      "lighting": "studio_flat",
      "lens": "wide_15mm",
      "mood": "analytical",
      "depth_of_field": "deep"
    },
    "layout_constraints": {
      "max_text_blocks": 4,
      "white_space_percentage": 35,
      "focal_point": "center",
      "information_density": "high"
    }
  }
}
```

### 12.5 Flujo de Iteración Quirúrgica con JSON

Una de las mayores ventajas del Pilar C es que convierte cada revisión en una operación modular, no en una regeneración completa.

```
FLUJO DE ITERACIÓN:

1. GENERACIÓN INICIAL:
   → Completa los 8 pilares → incluye JSON base → genera.

2. REVISIÓN QUIRÚRGICA (si un slide específico falla):
   → En NotebookLM: usa Prompt-Based Revisions.
     Ejemplo: "En el Slide 4, reduce el texto a máximo 2 bullets y 
     aumenta el contraste del número central."
   → Cola múltiples ediciones antes de regenerar → regenera una sola vez.
   → En otros entornos: ajusta solo el parámetro JSON que falló y re-prompt.

3. CAMBIO DE TONO GLOBAL (el cliente pide otro mood):
   → Cambia solo "mood" en el JSON: "urgency" → "optimistic".
   → El resto del JSON permanece intacto.
   → Regenera. El style_seed mantiene coherencia visual.

4. CAMBIO DE AUDIENCIA (el mismo deck para otro público):
   → Cambia "font_scale", "information_density" y "mood" en el JSON.
   → Cambia el Pilar U.
   → Regenera. La paleta y el estilo cinemático se preservan.
```

### 12.6 Reglas Anti‑Slop para Configuración Cinemática & JSON

- ❌ PROHIBIDO usar JSON sin haber completado los Pilares V, I, S, U, A, L primero. El JSON fija parámetros; los pilares definen el contenido.  
- ❌ PROHIBIDO copiar el JSON base sin personalizar `reference_id`, `style_seed` y `color_palette`.  
- ✅ El `style_seed` debe ser el mismo en todos los slides del mismo deck.  
- ✅ El campo `mood` debe ser coherente con el sentimiento definido en el Pilar S.  
- ✅ El campo `information_density` debe reflejar el nivel técnico del Usuario (Pilar U).  
- ✅ Si cambias el `asset_type` entre slides, debe haber una razón narrativa explícita (ej. un slide de "problema" en `dramatic_side_light` y el de "solución" en `volumetric_rays`).

---

## 13\. PROTOCOLO ANTI‑SLOP VISUAL UNIFICADO

Añadir al final de cada prompt para Slide Deck o Infographic:

```
PROTOCOLO ANTI‑SLOP VISUAL:

─ PROHIBICIONES ─
- PROHIBIDO: Relleno visual que no refuerce la VISIÓN central.
- PROHIBIDO: Usar más de 3 colores primarios.
- PROHIBIDO: Texto tan pequeño que no sea legible en el contexto de uso previsto.
- PROHIBIDO: Iconografía genérica sin relación clara con conceptos del CONTEXTO.
- PROHIBIDO: Más de 1 idea principal por slide.
- PROHIBIDO: Ignorar el bloque JSON del Pilar C o reinterpretarlo libremente.
- PROHIBIDO: Incluir citas o referencias dentro del visual (van en el Pilar I del prompt,
  no en la infografía ni en los slides).

─ REQUISITOS ─
- REQUERIDO: Una jerarquía clara de 3 niveles (insight principal, datos de soporte, contexto).
- REQUERIDO: Que cualquier persona de la audiencia pueda captar el mensaje principal en 3–5 s.
- REQUERIDO: Que todo número o dato esté respaldado por una fuente declarada en el PROMPT.
- REQUERIDO: Que el bloque JSON del Pilar C sea procesado antes de cualquier decisión de estilo.
- REQUERIDO: Mostrar primero el resumen del DIAGNÓSTICO VISUAL de 3 líneas antes de generar.
- REQUERIDO: Que el style_seed del JSON sea consistente en todos los slides del mismo deck.

─ CHECK SEND-READY (antes de entregar o compartir el output) ─
□ ¿El mensaje principal se entiende en 3 segundos?
□ ¿Los datos clave tienen fuente declarada en el prompt original?
□ ¿El estilo visual es coherente entre todos los slides / secciones?
□ ¿El mood del JSON coincide con el sentimiento del Pilar S?
□ ¿La densidad de información respeta el nivel técnico del Pilar U?
□ ¿El output se "ve de IA" o se ve de autor?
```

---

## 14\. INFOGRAPHIC VS SLIDE DECK: CUÁNDO USAR CADA UNO

### Usa Infographic cuando:

- Quieres condensar un solo insight complejo en una pieza.  
- El consumo es rápido (aula, redes, briefing, referencia rápida).  
- La visual se reutilizará como "hoja de referencia" o se publicará en redes.  
- Tienes datos relacionales que se benefician de una vista espacial simultánea.  
- **Preset recomendado:** depende del contexto (ver tabla de Presets en Pilar S).

### Usa Slide Deck cuando:

- Necesitas una narrativa (problema → análisis → recomendación → acción).  
- Hay interacción oral (clase, pitch, defensa académica).  
- La audiencia tiene más tiempo y espera profundidad progresiva.  
- Los datos son demasiado complejos para una sola pieza; requieren slides separados.

### Flujo de trabajo post-generación (actualizado V3.0)

| Acción | Infographic | Slide Deck |
| :---- | :---- | :---- |
| Editar contenido específico | Regenerar con prompt ajustado | Prompt-Based Revisions (slide a slide) |
| Cambiar tono global | Modificar `mood` en JSON \+ regenerar | Modificar `mood` en JSON \+ regenerar |
| Exportar | PNG / PDF de alta resolución | PPTX (imágenes renderizadas, no vectores editables) |
| Editar tras exportación | No recomendado (regenerar en NotebookLM) | Posible solo para texto superpuesto en PPTX; para cambios visuales, regenerar |
| Buscar fuentes de un dato | Ir al Chat de NotebookLM y pedir la cita | Ir al Chat de NotebookLM y pedir la cita |

---

## 15\. EL STACK DE PRODUCCIÓN 2026: GEMINI 3 \+ NANO BANANA PRO \+ VEO 3

Entender el stack de modelos que opera detrás de NotebookLM Studio te permite escribir mejores prompts porque sabes a quién le estás hablando en cada capa.

| Componente | Rol | Impacto en tu prompt |
| :---- | :---- | :---- |
| **Gemini 3** | Director Creativo — analiza fuentes, determina estructura narrativa y síntesis | Los Pilares V, I y D dialogan principalmente con Gemini 3 |
| **Nano Banana Pro** | Motor de síntesis visual — genera imágenes de 1–4K con detalle preciso | El Pilar C (JSON cinemático) le habla directamente a Nano Banana Pro |
| **Nano Banana 2** | Procesamiento eficiente — usado en flujos de infografía estándar | Presets estándar de Infographic usan principalmente este motor |
| **Veo 3** | Física y movimiento — animaciones fluidas y sincronización de audio | Relevant solo para Cinematic Video Overviews (Ultra), no para Slide Deck ni Infographic |

**Implicación práctica:** Cuando incluyes el JSON del Pilar C, le estás dando instrucciones de director de arte a Nano Banana Pro *a través* de Gemini 3\. Gemini actúa como el intermediario que traduce tu call sheet JSON al lenguaje de generación que Nano Banana Pro ejecuta. Cuanto más específico y estructurado sea tu JSON, menos "creatividad" discrecional ejerce Gemini — y eso es exactamente lo que quieres.

---

## 16\. GUÍA DE ADAPTACIÓN MULTI-PLATAFORMA *(Nuevo en V3.0)*

El Framework V3.0 es **multi-herramienta**. Aunque NotebookLM es el entorno de referencia central, el mismo framework y sus bloques JSON funcionan en cualquier motor de IA generativa visual.

### 16.1 NotebookLM Studio

- **Dónde va el prompt:** campo "Personalizar" en Slide Deck o Infographic.  
- **Cómo incluir el JSON:** pégalo al final del campo "Personalizar", después de todos los pilares de texto.  
- **Prompt-Based Revisions:** disponible desde Feb 2026\. Usa lenguaje natural para editar slides individuales. Puedes encolar múltiples ediciones y regenerar una sola vez.  
- **Exportación:** PPTX disponible (imágenes renderizadas, no vectores editables). PDF disponible.  
- **Presets de Infographic:** elige primero el preset; el JSON complementa y afina.  
- **Citas:** solo disponibles en Chat, no dentro de las visuales generadas.

### 16.2 Google AI Studio / Gemini API

- **Dónde va el prompt:** system instruction o cuerpo del mensaje.  
- **Cómo incluir el JSON:** como parte del system instruction, precediendo al prompt de tarea.  
- **Ventaja:** mayor control sobre el modelo base (Gemini 3 directo), posibilidad de iterar con llamadas sucesivas.  
- **Diferencia clave:** sin los presets de NotebookLM; el JSON del Pilar C es el único vector de control estético.

### 16.3 Gems (Google) / GPTs (OpenAI) / Projects (Anthropic/Claude)

- **Dónde va el framework:** en las instrucciones del sistema del Gem / GPT / Project.  
- **Cómo incluir el JSON:** como parte del System Prompt base, o pedirle al usuario que lo llene y lo pegue en el mensaje.  
- **Uso recomendado:** guarda el framework completo (secciones 5 a 13\) como instrucción de sistema. Cuando el usuario pide una infografía o deck, el Gem/GPT/Project ya tiene el contexto metodológico y solo necesita el brief específico (Pilares V, I, U y el JSON del Pilar C).  
- **Diferencia clave:** el output no se genera directamente en la plataforma; el Gem/GPT/Project produce el **prompt optimizado** que el usuario lleva a NotebookLM, Nano Banana Pro, Flux 2 o el motor visual de su elección.

### 16.4 Plantilla de adaptación por plataforma

```
[PLATAFORMA: NotebookLM / AI Studio / Gem / GPT / Project]

CÓMO USAR ESTE FRAMEWORK EN [PLATAFORMA]:

1. [Dónde pegar los pilares de texto]
2. [Dónde incluir el bloque JSON del Pilar C]
3. [Cómo hacer Prompt-Based Revisions / iteraciones en esta plataforma]
4. [Formato de exportación disponible]
5. [Limitaciones específicas de la plataforma a tener en cuenta]
```

---

## 17\. EJEMPLOS COMPLETOS DE PROMPTS CON JSON

### 17.1 Infographic educativo (estudiantes de secundaria)

```
[Personalizar > Infographic > Preset: Clay]

VISIÓN:
La visión central es: Mostrar que la IA en el sector tech crea 3 veces más empleos
de los que desplaza.
Propósito: Que estudiantes de 15–18 años pierdan el miedo a la IA y consideren
carreras relacionadas con tecnología.
Contexto de uso: Infografía proyectada en clase de orientación vocacional (3–5 min).

INFORMACIÓN:
Nivel 1:
- "La IA crea 3x más empleos que los que desplaza en tech."

Nivel 2:
- Sector salud: +45% nuevos roles asistidos por IA.
- Sector finanzas: +38% nuevos roles analíticos con IA.
- Sector manufactura: –12% roles clásicos, compensados por nuevos perfiles.

Nivel 3:
- Datos 2024 de OIT, WEF, ONU.
- Nota: "Requiere recapacitación y actualización de habilidades."

ESTILO VISUAL:
Preset NotebookLM: Clay.
Paleta:
- Primario: #10B981 (verde crecimiento/esperanza).
- Secundario: #3B82F6 (azul tecnología).
- Neutro: #F3F4F6 (gris claro, fondos).
Sentimiento: Oportunidad + claridad + optimismo.

USUARIO & CONTEXTO:
Audiencia primaria: estudiantes de secundaria (15–18).
Nivel técnico: beginner.
Contexto: proyector en aula.
Tiempo de atención: 3–5 minutos.
Implicaciones: texto grande, iconografía clara, cero jerga técnica.

ANOTACIÓN VISUAL:
1. "3x más empleos" en verde grande en el centro superior – foco principal.
2. Tres bloques (salud, finanzas, manufactura) con números clave en azul.
3. Nota inferior sobre recapacitación como puente hacia acción futura.

LAYOUT & LEGIBILIDAD:
Zona superior: titular central + número grande.
Zona media: tres bloques sectoriales en disposición horizontal.
Zona inferior: nota de recapacitación + fuentes.
White space: ~40%.
Tipografía grande legible a 1 m mínimo desde el fondo del aula.

DIAGNÓSTICO VISUAL:
Antes de generar, valida que:
- El titular verde domina claramente.
- Hay solo tres bloques sectoriales bien separados.
- La nota inferior no compite con el mensaje principal.

PROTOCOLO ANTI‑SLOP VISUAL:
[Incluir bloque completo de sección 13]

CONFIGURACIÓN CINEMÁTICA & JSON (Pilar C):
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 512847,
      "reference_id": "infographic_vocacional_ia_v1",
      "color_palette": {
        "primary": "#10B981",
        "secondary": "#3B82F6",
        "background": "#F3F4F6"
      },
      "typography": {
        "headline": "Nunito",
        "body": "Google Sans",
        "font_scale": "large"
      }
    },
    "cinematic_direction": {
      "asset_type": "3d_clay_render",
      "shot_framing": "wide_angle",
      "camera_angle": "eye_level",
      "lighting": "warm_ambient",
      "lens": "35mm_standard",
      "mood": "optimistic",
      "depth_of_field": "deep"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 40,
      "focal_point": "top_center",
      "information_density": "low"
    }
  }
}
```

---

### 17.2 Slide Deck académico (defensa de tesis)

```
[Personalizar > Slide Deck]

VISIÓN:
La visión central es: Demostrar la viabilidad económica y ambiental de la transición
a energías renovables en Colombia.
Propósito: Que el jurado académico entienda el rigor del estudio y considere sólidas
las recomendaciones.
Contexto: defensa de tesis de pregrado, 15 minutos totales.

INFORMACIÓN (narrativa de slides):
Slide 1 – Portada: título, autor, universidad, fecha.
Slide 2 – Problema: % actual de matriz energética en fósiles + consecuencias.
Slide 3 – Metodología: fuentes, período, enfoque de análisis.
Slides 4–6 – Hallazgos (1 hallazgo por slide): hallazgo + gráfico + interpretación.
Slide 7 – Recomendaciones: 3 claras (policy, inversión, educación).
Slide 8 – Conclusión: "La transición es viable, urgente y rentable."

ESTILO VISUAL:
Preset NotebookLM: Professional.
Paleta:
- Verde renovable: #16A34A.
- Azul datos: #0891B2.
- Neutro: #F5F5F5.
Tipografía: Sans-serif profesional.
Sentimiento: Rigor + esperanza.

USUARIO & CONTEXTO:
Audiencia: 3–5 docentes (PhD).
Nivel técnico: advanced.
Contexto: aula con proyector, 15 minutos.
Implicaciones: más densidad conceptual permitida, pero visualmente limpia.

ANOTACIÓN VISUAL:
- Cada slide: un único titular y máximo 3 bullets.
- Los gráficos resaltan solo 1–2 números clave.
- Flechas en diagramas para mostrar flujos energéticos o transiciones.

LAYOUT & LEGIBILIDAD:
Top: título + número de slide discreto.
Middle: 1 gráfico dominante + 1–3 bullets.
Bottom: fuente de datos.
White space: 40–50%.

DIAGNÓSTICO VISUAL:
- Confirmar que no hay más de 1 idea principal por slide.
- Verificar que cada gráfico pueda explicarse en 30–60 segundos.

PROTOCOLO ANTI‑SLOP VISUAL:
[Incluir bloque completo de sección 13]

CONFIGURACIÓN CINEMÁTICA & JSON (Pilar C):
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 293847,
      "reference_id": "tesis_energia_renovable_col_v1",
      "color_palette": {
        "primary": "#16A34A",
        "secondary": "#0891B2",
        "background": "#F5F5F5"
      },
      "typography": {
        "headline": "Roboto Slab",
        "body": "Inter",
        "font_scale": "standard"
      }
    },
    "cinematic_direction": {
      "asset_type": "cinematic_photorealism",
      "shot_framing": "isometric_view",
      "camera_angle": "eye_level",
      "lighting": "studio_softbox_top",
      "lens": "35mm_standard",
      "mood": "authoritative",
      "depth_of_field": "standard"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 45,
      "focal_point": "center_left",
      "information_density": "medium"
    }
  }
}
```

---

### 17.3 Slide Deck ejecutivo (pitch a ministerio o empresa)

```
[Personalizar > Slide Deck]

VISIÓN:
La visión central es: Presentar la propuesta de expansión al mercado centroamericano
y su ROI proyectado en 18 meses.
Propósito: Que el comité directivo apruebe la inversión inicial de USD 2M.
Contexto: pitch ejecutivo, sala de juntas, 20 minutos + Q&A.

INFORMACIÓN:
Slide 1 – Portada ejecutiva.
Slide 2 – El problema de mercado (1 cifra de oportunidad).
Slide 3 – La solución (propuesta diferenciada).
Slide 4 – Evidencia de tracción (métricas actuales).
Slide 5 – Proyección financiera (ROI a 18 meses).
Slide 6 – El equipo (credenciales clave).
Slide 7 – Llamada a la acción (monto, uso de fondos, próximos pasos).

ESTILO VISUAL:
Preset NotebookLM: Professional.
Paleta:
- Primario: #1F4788 (azul corporativo).
- Secundario: #2E7D32 (verde ROI/crecimiento).
- Neutro: #F5F5F5.
Tipografía: Profesional sans-serif.
Sentimiento: Seriedad + oportunidad + credibilidad.

USUARIO & CONTEXTO:
Audiencia: 5–8 directivos C-suite.
Nivel técnico: intermediate-advanced en negocios, no en tecnología.
Contexto: sala de juntas, pantalla 80", 20 minutos.
Implicaciones: alta densidad de datos económicos; cero decoración gratuita.

ANOTACIÓN VISUAL:
1. Cifra de oportunidad de mercado en azul grande – Slide 2.
2. ROI proyectado en verde – Slide 5.
3. Monto de inversión solicitado + próximos pasos – Slide 7.

LAYOUT & LEGIBILIDAD:
Top: titular de slide + logo.
Middle: 1 gráfico o visual dominante.
Bottom: fuente + dato de soporte secundario.
White space: 45%.

DIAGNÓSTICO VISUAL:
- Confirmar que cada slide puede explicarse en 90 segundos.
- Verificar que el slide 5 (financiero) tiene solo 1 gráfico dominante.

PROTOCOLO ANTI‑SLOP VISUAL:
[Incluir bloque completo de sección 13]

CONFIGURACIÓN CINEMÁTICA & JSON (Pilar C):
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": 847291,
      "reference_id": "pitch_expansion_centroamerica_v2",
      "color_palette": {
        "primary": "#1F4788",
        "secondary": "#2E7D32",
        "background": "#F5F5F5"
      },
      "typography": {
        "headline": "Roboto Slab",
        "body": "Google Sans",
        "font_scale": "standard"
      }
    },
    "cinematic_direction": {
      "asset_type": "cinematic_photorealism",
      "shot_framing": "medium_shot",
      "camera_angle": "eye_level",
      "lighting": "studio_softbox_top",
      "lens": "85mm_portrait",
      "mood": "authoritative",
      "depth_of_field": "shallow"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 45,
      "focal_point": "center_left",
      "information_density": "medium"
    }
  }
}
```

---

## 18\. GUÍA DE JERARQUÍA VISUAL Y TEST DE 3 SEGUNDOS

**Principio:** Si en 3 segundos una persona no puede decir "de qué va" tu visual, hay Slop.

- Nivel 1 debe ocupar poco espacio pero mucha atención (tamaño grande, color primario, posición dominante).  
- Nivel 2 ocupa más espacio pero menos contraste.  
- Nivel 3 casi pasa desapercibido a primera vista.

**El JSON del Pilar C garantiza esta jerarquía** al fijar `focal_point` y `information_density` antes de la generación.

**Test práctico:**

1. Genera la pieza.  
2. Mírala 3 segundos y apártala.  
3. Escribe cuál fue el primer mensaje que te quedó.  
4. Si ese mensaje no coincide con tu VISIÓN, ajusta: V (mensaje), A (anotación) o C (JSON `focal_point`).

**Versión V3.0 del test — con JSON:**

Después de regenerar con el JSON del Pilar C:

- Si el test de 3 segundos sigue fallando → cambia `focal_point` en el JSON.  
- Si el estilo visual se siente genérico → ajusta `asset_type` o `mood`.  
- Si hay incoherencia entre slides → verifica que el `style_seed` es el mismo en todos.

---

## 19\. TROUBLESHOOTING ACTUALIZADO

| Síntoma | Causa probable | Solución |
| :---- | :---- | :---- |
| "Se ve bonita pero no dice nada" | Visión vaga o Nivel 2 sobrecargado | Revisar Pilar V; reducir Nivel 2 a máx. 3 ítems |
| "Hay demasiado texto" | `max_text_blocks` no definido o Nivel 2 excesivo | Endurecer Anti-Slop \+ ajustar `"max_text_blocks": 2` en JSON |
| "No se lee de lejos" | `font_scale` incorrecto para el contexto | Cambiar a `"font_scale": "large"` en JSON; revisar Pilar U |
| "Parece genérico de IA" | `asset_type: flat_vector` sin personalización | Cambiar a `3d_clay_render` o `cinematic_photorealism`; revisar Pilar S |
| "Los datos no cuadran" | Datos no declarados en el prompt | Explicitar en Pilar I los números exactos y sus fuentes |
| "Los slides 1–3 son de un estilo y los 4–6 de otro" | `style_seed` ausente o diferente entre prompts | Verificar que el mismo `style_seed` está en todos los slides |
| "El PPTX no tiene capas editables" | Limitación real de NotebookLM 2026 | Hacer todas las ediciones en NotebookLM antes de exportar; usar Prompt-Based Revisions |
| "No aparecen citas en la infografía" | Comportamiento por diseño de NotebookLM | Las citas no se incluyen en outputs visuales; ir al Chat para rastrear fuentes |
| "El deck cambió de mood sin pedirlo" | `mood` no fijado en JSON | Declarar `"mood"` explícitamente en el JSON del Pilar C |
| "Quiero cambiar solo el tono sin rehacerlo todo" | Iteración sin JSON modular | Cambiar solo `"mood"` en el JSON \+ Prompt-Based Revision o regeneración |
| "El preset elegido no refleja mi marca" | Preset elegido sin JSON complementario | Usar `Custom` y completar el JSON del Pilar C con la paleta exacta de marca |

---

## 20\. CHECKLISTS

### Para Infographic

```
□ Visión: 1 frase clara y específica con audiencia + resultado esperado.
□ Información: máx. 3 niveles; Nivel 1 con solo 1 insight.
□ Estilo: preset seleccionado + paleta definida con hex + sentimiento justificado.
□ Usuario: audiencia, contexto y tiempo de atención concretos.
□ Anotación: máx. 3 elementos prioritarios con rol definido.
□ Layout: white space explícito + tamaños de texto para el contexto de uso.
□ Diagnóstico: 3 líneas de resumen antes de generar.
□ Configuración JSON: bloque Pilar C completo con style_seed, reference_id, asset_type, mood.
□ Anti-Slop: bloque incluido.
□ Test de 3 segundos: ¿el mensaje principal es claro en 3 s?
□ Check Send-Ready: todos los ítems del Protocolo Anti-Slop marcados.
```

### Para Slide Deck

```
□ Visión: narrativa global en 1 frase; estructura problema → análisis → solución → acción.
□ Información: 1 idea por slide; máx. 3 bullets por slide.
□ Estilo: preset coherente con audiencia + paleta definida + sentimiento.
□ Usuario: tiempo total y tiempo por slide definidos.
□ Anotación: 1 idea principal por slide; gráficos solo cuando aportan a la Visión.
□ Layout: 40–50% white space; 1 gráfico complejo por slide máximo.
□ Diagnóstico: validar que cada slide se explica en 30–90 s sin leer texto literal.
□ Configuración JSON: style_seed consistente en todos los slides; mood coherente con S.
□ Anti-Slop: sin párrafos largos; sin decoración gratuita.
□ Revisiones: usar Prompt-Based Revisions para ediciones puntuales antes de exportar.
□ Exportación: recordar que el PPTX exporta imágenes renderizadas, no capas editables.
□ Check Send-Ready: todos los ítems del Protocolo Anti-Slop marcados.
```

---

## 21\. TEMPLATES COPIAR‑PEGAR (con bloques JSON)

### 21.1 Template general para Infographic

```
[Personalizar > Infographic > Preset: ____________]

VISIÓN:
La visión central es: [tu insight en 1 frase muy clara].
Propósito: Que [audiencia concreta] entienda [qué] y [concluya / decida / haga qué].
Contexto de uso: [aula / informe / red social / briefing ejecutivo],
visto en [dispositivo] durante [tiempo].

INFORMACIÓN:
Nivel 1:
- [headline principal].

Nivel 2:
- [dato clave 1].
- [dato clave 2].
- [dato clave 3].
- [dato clave 4, si aplica].

Nivel 3:
- [fuentes, notas, aclaraciones].

ESTILO VISUAL:
Preset NotebookLM: [nombre del preset / Custom].
Paleta:
- Primario: [nombre + hex + significado].
- Secundario: [nombre + hex + significado].
- Neutro: [nombre + hex + función].
Estilo general: [data-driven / educational / infographic / minimalist / playful].
Tipografía: [profesional / amable / creativa].
Sentimiento: [emoción deseada].

USUARIO & CONTEXTO:
Audiencia primaria: [perfil concreto].
Nivel técnico: [beginner / intermediate / advanced].
Contexto de consumo: [móvil / proyector / escritorio / impresión / red social].
Tiempo de atención: [3 s / 10–30 s / 2–5 min].
Implicaciones de diseño: [tamaño de letra, densidad visual, etc.].

ANOTACIÓN VISUAL:
1. [Elemento visual prioritario] – [por qué es foco].
2. [Segundo elemento] – [cómo apoya al primero].
3. [Tercero] – [qué contexto cierra].

LAYOUT & LEGIBILIDAD:
Jerarquía espacial:
- Zona superior: [headline + visual clave].
- Zona media: [datos de soporte / gráficos].
- Zona inferior: [contexto, fuentes].
White space aproximado: [30–50%].
Tamaños de texto: [rangos razonables para el contexto].
Flujo de lectura: [arriba→abajo / izq→der / en Z].

DIAGNÓSTICO VISUAL:
Antes de generar, valida que:
1. La Visión está formulada como un único mensaje claro.
2. La Información tiene máx. 3 niveles de jerarquía.
3. El Estilo tiene paleta concreta y preset seleccionado.
4. El Usuario está definido de forma específica.
5. La Anotación tiene solo 3 elementos prioritarios.
6. El Layout contempla suficiente white space.
7. El JSON del Pilar C no contradice ningún pilar anterior.
Resumen en 3 líneas: [foco visual / cómo se guía la atención / cómo se respeta la jerarquía].

PROTOCOLO ANTI‑SLOP VISUAL:
[Pegar bloque completo de sección 13]

CONFIGURACIÓN CINEMÁTICA & JSON (Pilar C):
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": [número de 6 dígitos],
      "reference_id": "[nombre-proyecto-tipo-versión]",
      "color_palette": {
        "primary": "#HEXCODE",
        "secondary": "#HEXCODE",
        "background": "#HEXCODE"
      },
      "typography": {
        "headline": "[fuente titular]",
        "body": "[fuente cuerpo]",
        "font_scale": "[large / standard / compact]"
      }
    },
    "cinematic_direction": {
      "asset_type": "[flat_vector / 3d_clay_render / cinematic_photorealism / watercolor_illustration / isometric_3d]",
      "shot_framing": "[extreme_close_up / medium_shot / wide_angle / isometric_view / aerial_overview]",
      "camera_angle": "[high_angle / low_angle / eye_level / drone_view]",
      "lighting": "[studio_flat / studio_softbox_top / dramatic_side_light / volumetric_rays / warm_ambient]",
      "lens": "[macro_lens / wide_15mm / 35mm_standard / 85mm_portrait]",
      "mood": "[urgency / optimistic / authoritative / empathetic / analytical]",
      "depth_of_field": "[shallow / standard / deep]"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 40,
      "focal_point": "[center / center_left / center_right / top_center]",
      "information_density": "[low / medium / high]"
    }
  }
}
```

---

### 21.2 Template general para Slide Deck

```
[Personalizar > Slide Deck]

VISIÓN:
La visión central es: [narrativa general en 1 frase].
Propósito: Que [audiencia] entienda [qué] y decida [qué].
Contexto: [defensa académica / pitch / clase / reporte interno],
duración total [X minutos], [X] minutos por slide.

INFORMACIÓN (estructura de slides):
Slide 1 – [Portada].
Slide 2 – [Situación / problema].
Slide 3 – [Contexto / antecedentes].
Slides 4–N – [Hallazgos / argumentos clave, 1 idea por slide].
Última slide – [Conclusión / llamada a la acción].

ESTILO VISUAL:
Preset NotebookLM: [nombre del preset].
Paleta:
- Primario: [hex + significado].
- Secundario: [hex + significado].
- Neutro: [hex + función].
Estilo: [academic / corporate / educational / creative].
Tipografía: [profesional / amable / combinada].
Sentimiento: [emoción principal].

USUARIO & CONTEXTO:
Audiencia: [perfil].
Nivel técnico: [beginner / intermediate / advanced].
Contexto: [sala / aula / online], dispositivo [proyector / pantalla].
Tiempo total: [X min]. Tiempo por slide: [X min].

ANOTACIÓN VISUAL:
- Cada slide: 1 titular claro + máximo 3 bullets.
- Gráficos solo cuando aporten a la Visión.
- Indicar slides que requieren iconos, flechas o diagramas específicos.

LAYOUT & LEGIBILIDAD:
Top: título + número de slide discreto.
Middle: gráfico o contenido principal.
Bottom: fuentes / logotipo si aplica.
White space: [40–50%].
Flujo de lectura por slide: [arriba→abajo].

DIAGNÓSTICO VISUAL:
Antes de generar, valida que:
1. Cada slide tiene 1 sola idea principal.
2. Ningún slide tiene más de 1 gráfico complejo.
3. La narrativa global sigue la estructura declarada en Información.
4. El JSON del Pilar C tiene el mismo style_seed en todos los slides.
Resumen en 3 líneas: [narrativa / atención / jerarquía sin WorkSlop].

PROTOCOLO ANTI‑SLOP VISUAL:
[Pegar bloque completo de sección 13]

CONFIGURACIÓN CINEMÁTICA & JSON (Pilar C):
{
  "visual_configuration": {
    "anti_slop_enforcement": true,
    "global_settings": {
      "style_seed": [número de 6 dígitos — MISMO EN TODOS LOS SLIDES],
      "reference_id": "[nombre-proyecto-tipo-versión]",
      "color_palette": {
        "primary": "#HEXCODE",
        "secondary": "#HEXCODE",
        "background": "#HEXCODE"
      },
      "typography": {
        "headline": "[fuente titular]",
        "body": "[fuente cuerpo]",
        "font_scale": "[large / standard / compact]"
      }
    },
    "cinematic_direction": {
      "asset_type": "[flat_vector / 3d_clay_render / cinematic_photorealism / watercolor_illustration / isometric_3d]",
      "shot_framing": "[extreme_close_up / medium_shot / wide_angle / isometric_view / aerial_overview]",
      "camera_angle": "[high_angle / low_angle / eye_level / drone_view]",
      "lighting": "[studio_flat / studio_softbox_top / dramatic_side_light / volumetric_rays / warm_ambient]",
      "lens": "[macro_lens / wide_15mm / 35mm_standard / 85mm_portrait]",
      "mood": "[urgency / optimistic / authoritative / empathetic / analytical]",
      "depth_of_field": "[shallow / standard / deep]"
    },
    "layout_constraints": {
      "max_text_blocks": 3,
      "white_space_percentage": 45,
      "focal_point": "[center / center_left / center_right / top_center]",
      "information_density": "[low / medium / high]"
    }
  }
}
```

---

## 22\. CÓMO USAR ESTE FRAMEWORK

### En NotebookLM (caso de uso principal)

1. Guarda este documento como archivo markdown en tu cuaderno de NotebookLM.  
2. Nómbralo: **"Framework V3.0 – Prompt Engineering Visual Anti-Slop"**.  
3. Al usar "Personalizar" en Slide Deck o Infographic, incluye:

>   
> *"Aplica explícitamente el 'Framework V3.0 – Prompt Engineering Visual Anti-Slop' incluido como fuente en este cuaderno. Respeta todos sus pilares (V, I, S, U, A, L, D, C) y su Protocolo Anti-Slop Visual. Procesa el bloque JSON del Pilar C antes de cualquier decisión de estilo."*  
> 

4. Pega el prompt estructurado usando los templates de la sección 21\.  
5. Selecciona el preset de Infographic o usa el campo de texto libre en Slide Deck.  
6. Para ediciones puntuales: usa Prompt-Based Revisions slide a slide; encola múltiples ediciones y regenera una sola vez.  
7. Exporta solo cuando el Test de 3 Segundos y el Check Send-Ready estén aprobados.

### En Gems / GPTs / Projects (caso de uso multi-plataforma)

1. Copia el framework completo (secciones 5 a 13\) como instrucción de sistema del Gem/GPT/Project.  
2. Configura el agente para que, cuando el usuario pida una infografía o deck, solicite el brief y genere el prompt optimizado usando los templates.  
3. El Gem/GPT/Project produce el **prompt listo para pegar** en NotebookLM, Nano Banana Pro o el motor visual de elección.  
4. El usuario lleva ese prompt al motor visual y ejecuta.

### Flujo maestro de uso

```
1. BRIEF DEL USUARIO
   ↓
2. COMPLETAR 8 PILARES (V → I → S → U → A → L → D → C)
   ↓
3. DIAGNÓSTICO (validar coherencia entre todos los pilares y el JSON)
   ↓
4. GENERAR (pegar en NotebookLM / Gem / GPT / AI Studio)
   ↓
5. TEST DE 3 SEGUNDOS + CHECK SEND-READY
   ↓
6. ITERAR si es necesario:
   - Edición quirúrgica: cambiar 1 parámetro JSON + Prompt-Based Revision
   - Cola de ediciones: encolar múltiples y regenerar una sola vez
   ↓
7. EXPORTAR (PPTX / PDF / PNG)
   ↓
8. ENTREGAR
```

---

*Este framework es un documento vivo. Se actualiza con cada ciclo de mejoras relevantes de NotebookLM Studio, Gemini y el ecosistema de IA generativa visual.* *Versión 3.0 \| Marzo 7 de 2026 \| Mauricio Ortega \| @invernante*
