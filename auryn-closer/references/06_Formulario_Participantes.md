# PLANTILLA DE FORMULARIO PARA PARTICIPANTES

## Propósito

Este formulario se comparte con los participantes **antes** de la sesión de prototipado. Las respuestas se exportan como CSV y se cargan como archivo de contexto en el Claude Project "Jarvis Leonardo Prototipador". Esto permite que el asistente identifique a cada participante por nombre y personalice la experiencia desde la Fase 1\.

---

## Campos del Formulario

Recomendación: usar Google Forms, Typeform, Tally o cualquier herramienta que exporte a CSV.

### Campos obligatorios

| \# | Campo | Tipo | Descripción para el participante |
| :---: | :---- | :---- | :---- |
| 1 | **Nombre completo** | Texto corto | Tu nombre y apellido. |
| 2 | **Empresa u organización** | Texto corto | Nombre de la empresa donde trabajas. Si es un emprendimiento propio, escribe su nombre. Si es un proyecto personal, escribe "Independiente". |
| 3 | **Cargo o rol** | Texto corto | Tu cargo actual (Ej: Gerente de Operaciones, Fundador, Analista de Marketing, Estudiante). |
| 4 | **Área que representas** | Selección múltiple | Opciones sugeridas: Operaciones / Comercial y Ventas / Marketing / Finanzas / Recursos Humanos / Tecnología / Producto / Servicio al Cliente / Dirección General / Otro (especificar). |
| 5 | **Sector o industria** | Texto corto | El sector de tu empresa o proyecto (Ej: Salud, Educación, Fintech, Retail, Logística, Alimentos, Tecnología, Consultoría, etc.). |
| 6 | **Nombre del proyecto a prototipar** | Texto corto | El nombre (o nombre provisional) de la idea, producto o servicio que quieres prototipar. |
| 7 | **Descripción breve del proyecto** | Texto largo (2-3 oraciones) | ¿Qué es y qué problema resuelve? Sé concreto. Ejemplo: "Una app que permite a gerentes de restaurantes predecir la demanda diaria de platos para reducir desperdicio de alimentos." |
| 8 | **Problema que resuelve** | Texto largo | Describe el dolor o problema específico que tu proyecto ataca. Si tienes datos (encuestas, entrevistas, métricas), inclúyelos aquí. Ejemplo: "El 65% de los restaurantes encuestados desperdicia entre 15% y 25% de la comida preparada diariamente." |
| 9 | **Usuario final** | Texto largo | ¿Quién usaría tu prototipo? Describe su perfil: cargo, edad, contexto, frustraciones. Ejemplo: "Gerente de cocina de restaurante mediano en Bogotá, 30-45 años, maneja equipo de 8-12 personas, frustrado por la imprecisión de los pedidos a proveedores." |
| 10 | **Tipo de prototipo deseado** | Selección única | Opciones: (a) App web interactiva (con login, datos, flujos) / (b) Dashboard o panel de gestión / (c) Landing page o sitio web de presentación / (d) Presentación o pitch deck / (e) No estoy seguro — necesito orientación. |

### Campos opcionales (recomendados)

| \# | Campo | Tipo | Descripción para el participante |
| :---: | :---- | :---- | :---- |
| 11 | **Datos de validación** | Texto largo | ¿Tienes datos que respalden el problema? Cifras de encuestas, entrevistas, métricas operativas, quejas recurrentes. Si no tienes, escribe "Aún no he validado formalmente". |
| 12 | **Colores o identidad de marca** | Texto corto | Si tu proyecto tiene marca, colores o logo definidos, descríbelos aquí (Ej: "Azul \#003366 y naranja \#FF6600, tipografía moderna"). Si no, escribe "Sin definir". |
| 13 | **Referencia visual** | Texto corto | ¿Hay alguna app, sitio web o producto existente que se parezca a lo que imaginas? (Ej: "Algo como Rappi pero para reservas de salas", "Un dashboard tipo Notion"). |
| 14 | **Herramienta preferida** | Selección única | ¿Ya tienes preferencia? Opciones: Lovable / Bolt / Gamma / No sé — que Jarvis Leonardo me recomiende. |

---

## Instrucciones para el facilitador

1. **Antes de la sesión:** Envía el formulario a los participantes con al menos 48 horas de anticipación.  
2. **Al cerrar respuestas:** Exporta como CSV (Google Forms: Respuestas \> Descargar CSV).  
3. **Carga en el Claude Project:** Sube el archivo `participantes.csv` como documento de contexto en el Project "Jarvis Leonardo Prototipador".  
4. **Durante la sesión:** Cuando un participante inicie su conversación con Jarvis Leonardo, solo necesita decir su nombre. El sistema cruzará con el CSV y arrancará la Fase 1 con contexto.

---

## Ejemplo de CSV resultante

```
nombre_completo,empresa,cargo,area,sector,nombre_proyecto,descripcion_proyecto,problema,usuario_final,tipo_prototipo,datos_validacion,colores_marca,referencia_visual,herramienta_preferida
"Ana García","RestauranTech SAS","Gerente de Operaciones","Operaciones","Alimentos","PredictMenu","App que predice demanda diaria de platos para reducir desperdicio","65% de restaurantes desperdicia 15-25% de comida diaria","Gerente de cocina, 30-45 años, restaurante mediano en Bogotá","App web interactiva","Encuesta a 40 restaurantes en Chapinero","Verde #2E7D32 y blanco","Algo como un dashboard de analytics","Lovable"
"Carlos Ruiz","Independiente","Fundador","Dirección General","Logística","LastMile Express","Plataforma de conexión entre conductores independientes y comercios para entregas mismo día","Comercios pequeños no pueden competir con tiempos de entrega de grandes retailers","Dueño de tienda de barrio, 40-55 años, sin flota propia","Dashboard o panel de gestión","Aún no he validado formalmente","Sin definir","Rappi para logística B2B","No sé"
```

---

*Plantilla de Formulario V1.0 \| Marzo 2026*  
