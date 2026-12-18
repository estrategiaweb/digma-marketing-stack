# 01 — Cómo funciona ChatGPT Ads

*Verificado el 18-dic-2026. Cada dato lleva su fuente. "DATO DE TERCEROS" = guía no oficial: confirmar en Ads Manager antes de decidir.*

## 1. Qué es y dónde sale

- El anuncio aparece **debajo de la respuesta de ChatGPT**, separado y marcado como patrocinado. Muestra nombre del anunciante, favicon, titular, descripción, imagen y página de llegada. *(help.openai.com, "ChatGPT Ads overview for advertisers", art. 20001207)*
- Principios que OpenAI declara: los anuncios no cambian las respuestas, las conversaciones no se comparten con los anunciantes, la persona puede apagar la personalización y borrar datos de anuncios, y existe un plan pago sin anuncios. *(openai.com, "Our approach to advertising and expanding access to ChatGPT", 16-ene-2026)*

## 2. Quién lo ve

- Usuarios de los planes Free y Go. **No** Plus, Pro ni Business. *(art. 20001207)*
- No se muestra a cuentas identificadas como menores de 18 (edad de la cuenta y predicción de edad). *(art. 20001207)*
- Si la persona tiene la personalización activa, la selección puede usar señales de su uso más amplio de ChatGPT. *(art. 20001207)*

## 3. Países

- 89 mercados desde el **21-oct-2026**, con 14 países de Latinoamérica nuevos, entre ellos **Argentina, Chile, Colombia y Perú**. Compra por Ads Manager (autoservicio) o por socios tecnológicos. *(openai.com, "ChatGPT Ads expands to 26 new countries", 21-oct-2026)*
- La lista oficial vive en el artículo de disponibilidad de Ads Manager (help.openai.com, art. 20001245). Revisarla antes de cada campaña.
- DATO DE TERCEROS: la entidad que paga debe estar en un país de la lista, y algunas cuentas nuevas solo pueden anunciar en su país hasta completar verificación y un nivel de gasto. *(everything-pr.com, guía actualizada 8-dic-2026)*

## 4. Formatos y medidas

| Formato | Medida | Nota |
|---|---|---|
| Titular | hasta 50 caracteres (ideal 16-24) | Contar espacios |
| Descripción | hasta 100 caracteres (ideal 32-48) | |
| Imagen compacta | 1:1, 1200 × 1200 px | Formato por defecto |
| Imagen hero | 16:9, 1200 × 675 px | Aún en despliegue: no todas las cuentas la tienen |
| Carrusel | 4 a 6 imágenes 1:1 | Todas llevan a la misma landing |
| Anuncios de catálogo | feed de productos | Formato aparte; los ítems del feed vencen a las 2 semanas *(DATO DE TERCEROS)* |

*(art. 20001207)*

Otros: Ads Manager trae herramientas de IA que sugieren copy e imagen a partir de la landing, y una opción voluntaria que adapta el titular a la conversación. *(DATO DE TERCEROS, everything-pr.com)* Si el usuario la activa, el titular base igual debe cumplir todo lo de `02`.

## 5. Cómo se elige qué anuncio sale

- Por relevancia y resultado esperado, usando el contexto e intención de la conversación, la landing, el titular, la descripción, los **context hints** del anunciante y, si aplica, la personalización. *(art. 20001207)*
- **Context hints:** se ponen por grupo de anuncios; describen conversaciones, temas o palabras relacionadas. **No son palabras clave de coincidencia exacta** y no garantizan entrega. *(art. 20001207)*
- Seguridad de marca: los anuncios solo aparecen junto a chats considerados seguros. Algunos anunciantes tienen **Negative Phrases** (frases negativas); no todos. *(art. 20001207)*

## 6. Objetivos, cobro y puja

| Objetivo | Cobro | Puja manual (si existe) |
|---|---|---|
| Views (alcance) | por impresiones (CPM) | CPM máximo por grupo |
| Clicks (tráfico) | por clic válido (CPC) | CPC máximo por grupo |
| Conversions | por clic válido (oCPC): **nunca se paga por conversión** | — |

- Puja inteligente: ajusta sola; los elegibles pueden fijar CPC objetivo o CPA objetivo como promedio. *(art. 20001207)*
- Puja manual: la guía oficial sugiere **empezar entre 3 y 5 USD por clic**. Ads Manager puede mostrar si la puja es competitiva. *(art. 20001207)*
- DATO DE TERCEROS: presupuesto mínimo **25 USD por día por campaña** (USD, CAD, AUD; 15 EUR o GBP); el diario se promedia en 7 días y un día puede gastar hasta el doble. *(everything-pr.com)*

## 7. Medición

- Métricas: impresiones, clics, gasto, CTR, CPC promedio, CPM promedio, conversiones. *(art. 20001207)*
- Impresiones, clics y CTR se actualizan cada ~15 minutos; **el gasto puede tardar 7-8 horas**: un gasto en 0 no significa que no haya cobro. *(art. 20001207)*
- Conversiones: se configuran en Ads Manager (beta), con guía en developers.openai.com/ads. *(art. 20001207)*
- **UTMs estáticas** en la URL de la landing se conservan en el clic y funcionan con GA4 u otra analítica. *(art. 20001207)*
- Las visitas del rastreador de revisión pueden verse como tráfico pago en la analítica, pero no se cobran. *(art. 20001207)*

## 8. Montaje paso a paso

1. Entrar a Ads Manager (ads.openai.com) y confirmar que el país del negocio está en la lista.
2. Verificar identidad (nombre legal como en el documento) y negocio (nombre legal y datos tributarios que pida el formulario; la marca pública puede ser otra). Personas naturales con negocio pueden registrarse; no se permiten cuentas para uso personal. *(help.openai.com, "Troubleshooting onboarding and policy issues in Ads Manager", art. 20001534)*
3. El dominio de la landing debe coincidir con la identidad del anunciante, o no se aprueba. *(art. 20001534)*
4. Agregar método de pago.
5. Crear campaña: objetivo, presupuesto, países.
6. Crear grupos de anuncios con context hints y varias variantes por oferta.
7. Revisar que la landing cargue, tenga UTMs y permita los rastreadores de OpenAI (DATO DE TERCEROS: OAI-AdsBot y OAI-SearchBot; OpenAI tiene un artículo propio, "Advertiser Guidance for Allowing OpenAI Web Crawlers", art. 20001243).
8. Enviar a revisión y vigilar el estado "Serving".
9. Puede pedirse verificación adicional al llegar a cierto nivel de gasto. *(art. 20001534)*

## 9. Fechas clave

| Fecha | Hecho | Fuente |
|---|---|---|
| 16-ene-2026 | OpenAI anuncia su enfoque de anuncios | openai.com |
| 9-feb-2026 | Arranca la prueba en EE. UU. | DATO DE TERCEROS |
| 21-oct-2026 | 89 mercados, Colombia incluida | openai.com |
| 9-dic-2026 | Políticas actualizadas (v1.8) | openai.com/policies/ad-policies |

## 10. Qué revisar antes de cada campaña

La plataforma cambia rápido. Antes de montar: (1) política vigente y su versión, (2) lista de países, (3) medidas de formatos, (4) mínimo de presupuesto en la moneda de facturación.
