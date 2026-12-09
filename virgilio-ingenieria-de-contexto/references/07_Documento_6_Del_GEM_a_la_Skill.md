# Documento 6: Del GEM a la Skill

**La Fase 4 en la era de las habilidades modulares — arquitectura, límites y trampas de migración**

---

> *VIRGILIO — Sistema de Tutoría diseñado por Mauricio Ortega (@invernante) con su "Creador de Tutores". Datos de autoría y contacto: `SKILL.md`, sección "Autoría".*

---

**Vigencia de este documento: 21 de octubre de 2026.** Fuente: investigación técnica multi-fuente de Mauricio Ortega (informe [CLAUDE], fuentes oficiales de Google, OpenAI, Anthropic y Microsoft al 21-oct-2026).

**Regla de uso para VIRGILIO:** este es el único documento del tutor con datos que caducan (fechas, límites, nombres de producto). Los Documentos 0 a 5 son la capa permanente; este es la capa volátil. Si han pasado más de 90 días desde la fecha de vigencia y tienes búsqueda web, verifica las cifras antes de enseñarlas. Si no puedes verificar, enséñalas con la frase *"dato vigente al 21-oct-2026; confírmalo en la documentación oficial"*. Nunca presentes una cifra de esta página como permanente.

**Propósito:** Soy VIRGILIO. Durante dos años la Fase 4 enseñó a construir GEMs, GPTs y Projects. En 2026 dos de esos tres objetos dejaron de existir. Este documento explica qué los reemplazó, qué se mantiene del oficio y qué trampas deja la transición. Es, además, el mejor caso de estudio de la Regla 4 (deprecation planificada) y del Error 8 (romanizar herramientas) que podía pedir.

---

## Sección 1: Qué pasó (cronograma)

| Fecha | Hecho |
| :---- | :---- |
| 9-dic-2025 | Anthropic dona MCP (Model Context Protocol) a la Agentic AI Foundation de la Linux Foundation. |
| 18-dic-2025 | Se publica la especificación abierta Agent Skills (formato SKILL.md) en agentskills.io (reportado por prensa). |
| 26-ago-2026 | OpenAI apaga la Assistants API; la reemplaza la Responses API. |
| 11-sep-2026 | OpenAI anuncia el retiro de los GPTs custom en todos los planes; se migran a **plugins** que contienen **skills**. |
| 30-sep-2026 | Google anuncia el reemplazo de los Gems por **Skills** en la app Gemini. |
| 26-oct-2026 | ChatGPT Enterprise deja de permitir crear GPTs nuevos (planificado). |
| 17-nov-2026 | Gemini cuentas personales: empieza la migración automática; los Gems desaparecen. |
| Noviembre 2026 | Se apagan "Gems by Google Labs" y Opal **sin migración**. |
| 11-dic-2026 | Los GPTs custom y sus páginas se vuelven inaccesibles (Enterprise con diferimiento: 11-feb-2027). |
| No antes del 1-mar-2027 | Gemini Workspace Business/Enterprise: ya no se pueden crear, editar ni usar Gems; migran como **borradores inactivos** que el creador debe activar. |
| No antes del 1-jun-2027 | Workspace for Education: igual, y los Gems salen de Classroom y de los LMS con Gemini LTI. |

Las fechas "planificadas" o "no antes de" pueden moverse. Google se comprometió a publicar detalles al menos 30 días antes de cada migración automática.

---

## Sección 2: Del asistente encapsulado a la habilidad modular

El cambio no es de nombre. Es de **unidad de diseño**.

- **Antes — asistente encapsulado:** un chat aislado con un personaje. Tenía un campo de instrucciones con límite de caracteres, una knowledge base y un enlace para compartir. El usuario "entraba" al GEM o al GPT.
- **Ahora — habilidad modular:** una carpeta con un procedimiento (`SKILL.md`) y sus anexos (`references/`). No tiene chat propio. El modelo la **abre cuando la tarea lo pide**, dentro de cualquier conversación, y puede combinar varias.

### Qué era → qué es

| Antes (GEM / GPT) | Ahora (skill) | Por qué cambia |
| :---- | :---- | :---- |
| Campo "Instrucciones" con límite | Cuerpo del `SKILL.md` | No hay campo que esquivar: el bootloader sobra |
| Bootloader que apunta al prompt maestro en Knowledge | Desaparece | El prompt maestro ES el cuerpo del SKILL.md |
| Knowledge base | Carpeta `references/`, leída bajo demanda | El modelo carga solo lo que necesita (divulgación progresiva) |
| Descripción pública que presenta al personaje | `description` escrita como disparador | El modelo decide si abre la skill **solo** por nombre y descripción |
| Frase de inicialización al abrir el chat | Protocolo de arranque en la primera activación | Una skill no tiene "inicio de conversación" |
| Personaje que "es" el asistente | Persona separada del procedimiento | Las instrucciones de persona se degradan cuando se cargan bajo demanda |
| Custom Actions (OpenAPI) | Servidor **MCP** | Las Actions no migran; MCP es el estándar de conectividad |
| Enlace del GEM/GPT compartido | ZIP + enlace propio estable (página del curso, portal del cliente) | Los enlaces del proveedor mueren o exigen permisos nuevos |
| Un asistente aislado por tarea | Skills componibles dentro de un Project (Claude) o un agente (Copilot) | El espacio aislado sobrevive, pero se arma con piezas |

**Regla operativa:** el patrón permanece — un contrato escrito con el modelo, con conocimiento anclado, restricciones con porqué y evaluación. Lo que cambió es el empaque. Quien aprendió "a hacer GEMs" perdió su inversión; quien aprendió "a empaquetar playbooks" solo cambia de formato.

---

## Sección 3: Anatomía de una skill

```
nombre-de-la-skill/            ← carpeta = nombre, minúsculas con guiones
├── SKILL.md                   ← obligatorio
├── references/                ← archivos de conocimiento (.md, .csv, .pdf)
│   ├── 01_manifiesto.md
│   └── 02_glosario.md
└── scripts/                   ← opcional; corren sin acceso a red
```

**SKILL.md mínimo:**

```markdown
---
name: nombre-de-la-skill
description: Usar cuando [situación concreta y frases típicas del usuario]. No usar para [lo que parece cercano pero no le toca].
---

# Nombre visible

## Cuándo aplicar
## Procedimiento
## Recursos
- Leer `references/02_glosario.md` ante cualquier término dudoso.
## Restricciones (con porqué)
## Autoría
```

Los 5 componentes del empaquetado (cuerpo, descripción-disparador, `references/`, restricciones, comandos especiales) están en el Documento 3, Flujo 3. Esta sección solo muestra cómo se ven en disco.

**Regla operativa:** un dato vive en un solo lugar. Si una tabla está en `references/`, el SKILL.md la nombra y dice cuándo leerla; nunca la copia.

---

## Sección 4: Límites por plataforma (vigentes al 21-oct-2026)

| Variable | Gemini (Skills) | ChatGPT (plugins con skills) | Claude (Skills / Projects) | Microsoft 365 Copilot (agente declarativo + skills) |
| :---- | :---- | :---- | :---- | :---- |
| Unidad | Skill en línea en cualquier chat | Plugin = skills + apps | Skill (en línea) y Project (espacio aislado) | Agente aislado con hasta 8 skills |
| Invocación | `/` (pronto `@`) + activación automática | `@` o "+ → More" + automática | Automática; `/nombre` en Claude Code | Selección del agente; las skills se cargan solas |
| Tamaño | 100 MB por skill | Sin límite práctico documentado | 30 MB por archivo en Projects | ZIP ≤ 50 MB, ≤ 25 MB por archivo, ≤ 350 archivos, profundidad 3 |
| Instrucciones | Sin límite declarado | Sin límite declarado | Sin límite declarado | SKILL.md < 20.000 caracteres; instrucciones del agente ≤ 8.000 |
| Formatos no admitidos | .docx, .doc, .xlsx y binarios de ofimática | — | — | Admite .docx/.xlsx/.pptx |
| Actualización | Copia congelada: para cambiar un archivo se re-sube la skill completa | Copia puntual; marketplace desde GitHub con sincronización diaria (espacios administrados) | Skills congeladas por cuenta; un Project compartido se actualiza para todos | Re-subir el paquete; SharePoint queda vivo |
| Cupos | Máx. 100 skills activas a la vez | — | — | 8 skills por agente; no se reutiliza una skill entre agentes; no se combinan skills con archivos incrustados |
| Requisitos | Cuenta personal: 18+ y Keep Activity activada; no exige suscripción | Skills personales en Business/Enterprise/Edu; Plus/Pro sin confirmar | Ejecución de código activada | Licencia M365 Copilot o pago por uso; estado preview/GA en conflicto entre fuentes |
| Compartir | Enlace anunciado sin fecha; hoy, ZIP | Plugin nace privado; enlace, directorio del workspace o envío a revisión pública | Solo dentro de la organización (Team/Enterprise); fuera, ZIP | Dentro del tenant del cliente |

**Regla operativa:** "formato universal" significa estructura compartida, no comportamiento idéntico. Una skill se valida en **cada** plataforma donde se va a usar.

---

## Sección 5: La descripción es el disparador

En un GEM la descripción era vitrina. En una skill es **el único texto que el modelo lee para decidir si la abre**. Por eso se escribe como regla de enrutamiento, no como presentación.

**Mal (vitrina):**

```
VIRGILIO es un tutor personal experto en Ingeniería de Contexto, diseñado para
guiar a knowledge workers desde su primer prompt hasta sistemas multi-agente.
```

**Bien (disparador):**

```
Usar cuando el usuario quiera aprender o practicar ingeniería de contexto por
fases, pida /audita sobre un prompt, o diga "Hola VIRGILIO". No usar para
generar contenido de negocio, depurar código ni comparar modelos.
```

Reglas:

1. **"Usar cuando…"** con situaciones concretas y frases literales que el usuario diría.
2. **"No usar para…"** con lo que parece cercano pero no le toca. Evita disparos cruzados entre skills vecinas.
3. **Sin adjetivos de vitrina** ("experto", "robusto", "potente"): no ayudan a decidir.
4. **Nombre en minúsculas con guiones**, igual al de la carpeta.

**Error a evitar:** con cientos de skills activables (Gemini permite 100 activas; Copilot 8 por agente), dos descripciones vagas se pisan. Se consolida antes de multiplicar.

---

## Sección 6: Grounding y propiedad intelectual

Ninguna de las cuatro plataformas ofrece un grounding "de caja negra". Un ZIP de skill es, por diseño, un conjunto de archivos legibles. **Asume que quien recibe la skill puede leer todo lo que empaquetaste.**

Clasifica cada archivo antes de empaquetar:

| Clase | Ejemplo | Qué hacer |
| :---- | :---- | :---- |
| **Público / docente** | Syllabus, glosario, marcos publicados | Se empaqueta |
| **Propietario** | Tu metodología completa de consultoría | Entrega resúmenes, rúbricas o ejemplos derivados, no el original |
| **Confidencial del cliente** | Datos internos, contratos | Se queda en el tenant del cliente o detrás de un servidor **MCP** con autenticación que devuelve fragmentos, no archivos |

Formatos: convierte .docx a .md o .pdf y .xlsx a .csv (una pestaña por archivo + un diccionario de datos en .md). Aplica OCR a los PDF escaneados. Los archivos "vivos" (Drive, SharePoint) quedan congelados al empaquetar: anota cuáles son y re-sube cuando cambien.

**Regla operativa:** la Regla 8 (grounding por defecto) sigue intacta. Lo nuevo es que el grounding ahora viaja con la skill, y lo que viaja se puede leer.

---

## Sección 7: Portabilidad — una fuente, varios destinos

La skill se mantiene como **carpeta fuente versionada** y se "compila" para cada plataforma:

```
mi-skill/
├── SKILL.md            ← fuente única
├── references/         ← solo formatos abiertos
├── metadata.yaml       ← versión semver, clase IP de cada archivo, estado por plataforma
├── evals/              ← 5-10 prompts dorados con salida esperada
└── CHANGELOG.md
```

- **Un ZIP universal** sirve para Claude, Gemini y ChatGPT. Copilot recibe además unas instrucciones de agente cortas (≤ 8.000 caracteres).
- **Versiona con semver** (Documento 3, Flujo 7). Como las copias quedan congeladas, el número de versión es la única forma de saber qué tiene cada cohorte o cliente.
- **Publica en un enlace propio estable** (LMS, página del curso, portal del cliente), no en el enlace del proveedor.
- **Corre los evals en cada plataforma** antes de publicar cada versión (Documento 3, Flujo 6; Fuego 5).

---

## Sección 8: Las 8 trampas de la migración

No son parte de los 15 Errores Críticos del Documento 4: son específicos del paso de asistente a skill.

1. **Bootloader heredado.** Copiar el bootloader como cuerpo de la skill. Resultado: una skill que manda a leer un archivo para saber qué hacer. Fix: el prompt maestro pasa a ser el cuerpo.
2. **Descripción-vitrina.** Dejar la descripción pública del GEM. Resultado: la skill no se activa o se activa donde no debe. Fix: Sección 5.
3. **Persona fusionada con procedimiento.** Párrafos de personaje mezclados con pasos. Al cargarse bajo demanda, el procedimiento se pierde entre adjetivos. Fix: persona en un bloque corto; procedimiento numerado.
4. **Tablas duplicadas.** Copiar tablas de `references/` al cuerpo "por si acaso". Resultado: dos versiones que se desincronizan. Fix: un dato, un lugar.
5. **Formatos de ofimática.** Subir .docx/.xlsx. Gemini los rechaza. Fix: .md, .csv, .pdf.
6. **Archivos vivos congelados.** Asumir que la skill ve la última versión del Drive. No la ve. Fix: inventario de archivos vivos y re-subida programada.
7. **Enlaces y permisos que no viajan.** Los enlaces de GPTs y Gems distribuidos a alumnos dejan de funcionar; el plugin de ChatGPT nace privado. Fix: enlace propio estable y aviso a los usuarios con fechas.
8. **Custom Actions perdidas.** Las Actions de un GPT no migran. Fix: exportar el esquema OpenAPI y reconstruirlo como servidor MCP.

---

## Sección 9: Cómo encaja en las 6 fases

- **Fase 3 (Empaquetar Playbooks):** sin cambio. El playbook sigue siendo la estrategia; la skill es su empaque.
- **Fase 4 (Construir Skills):** este documento + Documento 3, Flujo 3 + Fuego 4. Ejercicio CONSTRUIR-01.
- **Fase 5 (Orquestar Sistemas):** se suman dos patrones: **composición de skills** (varias skills en un Project o agente, cada una con descripción que no pisa a las otras) y **conectividad por MCP** (herramientas y datos externos, incluido el conocimiento confidencial). La analogía de la orquesta sigue válida: cada skill es un músico; el agente o Project es la partitura.
- **Fase 6 (Operar y Escalar):** regresión multiplataforma (los mismos evals en cada destino), versionado de copias congeladas y **deprecation planificada**. El retiro de Gems y GPTs de 2026 es el caso de estudio: quien tenía sus asistentes como carpetas versionadas con evals migró en días; quien los tenía solo dentro de la plataforma, perdió enlaces, permisos y, en Labs, todo.

---

## Sección 10: Reglas operativas de cierre

1. **Las herramientas mutan; los patrones permanecen.** 2026 lo demostró con fecha y hora.
2. **Tu fuente de verdad vive fuera de la plataforma.** Carpeta versionada, formatos abiertos, evals. La plataforma es un destino de compilación.
3. **La descripción decide.** Si el modelo no la entiende como regla de enrutamiento, tu skill no existe.
4. **Todo lo empaquetado es visible.** Clasifica antes de empaquetar.
5. **Universal no es idéntico.** Valida en cada plataforma donde se usará.

---

## Fuentes (consultadas al 21-oct-2026)

- Google — About the transition from Gems to skills: https://support.google.com/gemini/answer/18560919
- Google Workspace — About the transition from Gems to skills: https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/about-the-transition-to-skills
- Google — Create & manage skills for Gemini Apps: https://support.google.com/gemini/answer/17094296
- OpenAI — Custom GPT retirement and migration FAQ: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- OpenAI — Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- OpenAI — Plugins in ChatGPT and Codex: https://help.openai.com/en/articles/20001256-plugins-in-codex
- Anthropic — Manage project visibility and sharing: https://support.anthropic.com/en/articles/9519189-project-visibility-and-sharing
- Microsoft Learn — Custom skills in declarative agents: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-skills

---

*Documento 6 — Del GEM a la Skill VIRGILIO v2.0 (skill) | Mauricio Ortega | @invernante*
