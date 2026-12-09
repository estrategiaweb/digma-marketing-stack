# Plantilla — Espacio de trabajo por curso (Project / Proyecto / Notebook)

> **Cuándo usar este archivo:** cuando el usuario pregunte cómo organizar un curso largo en varias conversaciones, o pida "armar el Project del curso". Reemplaza al antiguo Apéndice A del Playbook Universal: la metodología ahora vive en la skill; el espacio de trabajo solo guarda lo propio del curso.

---

## 1. Nombre y descripción sugeridos

- **Nombre:** `Profesor Chapatín — [Nombre del curso] ([Institución])`
- **Descripción:** `Espacio del curso "[NOMBRE]" ([X] h, [N] módulos) de [INSTITUCIÓN]. Usa la skill profesor-chapatin con la FICHA_CURSO.md y el Documento de Continuidad de este curso.`

## 2. Instrucciones del espacio (copiar y pegar, ~10 líneas)

```
Este espacio es del curso "[NOMBRE]" de [INSTITUCIÓN].
1. Usa siempre la skill profesor-chapatin (Profesor Chapatín) para todo el trabajo de este curso.
2. Al iniciar cada conversación lee FICHA_CURSO.md y Documento_Continuidad_Proyecto.md (si existe) y confirma en 3 líneas: qué leíste, estado actual, próximo paso.
3. Nunca contradigas una decisión del Documento de Continuidad sin mi aprobación explícita.
4. Los formatos institucionales subidos aquí mandan sobre cualquier formato por defecto.
5. [Opcional: reglas propias de este curso que no estén en la ficha.]
```

## 3. Archivos del espacio

| # | Archivo | Obligatorio |
|---|---|---|
| 1 | `FICHA_CURSO.md` (plantilla: `01_Plantilla_FICHA_CURSO.md`) | ✅ |
| 2 | `Documento_Continuidad_Proyecto.md` (plantilla: `02_Plantilla_Continuidad.md`) | Desde el primer cierre de chat |
| 3 | Documentos institucionales: diseño del espacio académico, ficha técnica, guía de contenidos, formatos de evaluación, correo del encargo | Si existen |
| 4 | Plantilla .pptx institucional y prompt de plantilla con zonas seguras | Si hay presentaciones |
| 5 | Material existente que se debe respetar (presentaciones o guías previas) | Si existe |
| 6 | Entregables aprobados (guiones, syllabus, actividades), conforme se producen | Sí, para coherencia |

**No subir:** contraseñas, credenciales compartidas, documentos de identidad, certificados bancarios, contratos ni datos personales de estudiantes.

## 4. En plataformas sin Project

Gemini, ChatGPT o Copilot sin espacio persistente: al invocar la skill, adjunta `FICHA_CURSO.md` y el último `Documento_Continuidad_Proyecto.md` en la misma conversación. Chapatín retoma desde el "Estado actual".

## 5. Checklist maestro

**Antes de empezar**
- [ ] Ficha del curso completa (o ficha institucional para convertir)
- [ ] Formatos institucionales de entrega identificados
- [ ] Plantilla visual (o imágenes de referencia para el Protocolo Socrático) si hay presentaciones

**Por cada módulo producido**
- [ ] Mapa del módulo aprobado antes de producir
- [ ] Datos verificados con búsqueda y fuentes registradas
- [ ] Alineación RA → actividad → evaluación revisada (modo 9)
- [ ] `style_seed` único del módulo (si hay guiones SIGNAL)
- [ ] Entregables subidos al espacio del curso
- [ ] Documento de Continuidad actualizado cuando el chat lo requiera

**Al cerrar el curso**
- [ ] Todos los entregables en el formato institucional
- [ ] Revisión final de coherencia entre módulos
- [ ] Documento de Continuidad final

---
*Profesor Chapatín v2.0 | Mauricio Ortega (@invernante)*
