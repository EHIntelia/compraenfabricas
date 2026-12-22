# Prompt: revisión periódica de SEO (para Claude Code con Chrome)

> Copia todo lo de abajo en la sesión de Claude Code conectada a tu Chrome, con tus cuentas de Google, Lovable y Bing abiertas. Sirve para cada revisión (cada 2 semanas). Cuando termine, sube el archivo aquí y con eso actualizamos el reporte de avance.
> Versión del 22 dic 2026 (revisión 3). Incluye la columna del 9 dic y los puntos a vigilar que salieron del panel.

---

Necesito que revises desde mi Chrome **cómo va el SEO de compraenfabricas.com** y guardes los datos en un archivo. Ya tengo sesión iniciada en Google, Lovable y Bing.

## Reglas
- **Solo lectura.** No cambies configuraciones, no pidas indexación, no publiques, no compartas ni borres nada.
- No copies datos personales de clientes (nombres, correos, teléfonos). Solo cifras y URLs.
- Usa **las mismas fechas** en Search Console y GA4: los **últimos 28 días con datos**. Escribe las fechas exactas.
- Si algo no tiene datos, escribe "sin datos" y sigue.
- Al final guarda **un solo archivo** `revision-seo-AAAA-MM-DD.md` en mi carpeta de Descargas y dime la ruta.

## Para comparar
| Indicador | 24 nov (partida) | 1 dic (revisión 1) | 9 dic (revisión 2) |
|---|---|---|---|
| Páginas indexadas (Search Console) | 8 de 31 | 41 de 57 | 40 de 57 |
| Clics de Google, 28 días | 14 | 22 | 34 |
| Impresiones, 28 días | 60 | 181 | 423 |
| Posición media | 7.4 | 35.7 | 38.6 |
| Consultas visibles | 2 | 15 | 41 |
| Páginas con impresiones | 9 | 27 | 37 |
| Sesiones Organic Search (GA4), 28 días | 10 de 582 | 29 de 1,877 | 40 |
| Eventos clave totales | 0 | 208 | 464 |
| Eventos clave desde Organic Search | 0 | 0 | 1 |
| Enlaces externos (Google) | 0 | 0 | 0 (Bing: 1) |
| Advertencia "falta hasMerchantReturnPolicy" | 13 de 13 | 13 de 16 | 13 de 16 |
| Videos con error de "uploadDate" | — | 8 | 8 (pendiente de rastreo) |
| Reseñas en /opiniones | 0 | 4 | 4 |
| Búsquedas de la lista (punto 5) donde salimos | — | 7 de 14 | 10 de 14 (5 en página 1) |
| ChatGPT: "¿es confiable?" | "precaución" | "legítimo, falta evidencia externa" | "no hay evidencia de estafa, falta validación independiente" |

Dato del panel al 20 dic (como referencia): 32 clics, 936 impresiones, posición 28.4 en 28 días; la última semana bajó a 2 clics (la anterior tuvo 12). El sitemap ahora tiene 48 URLs.

## 1. Google Search Console (propiedad de dominio `compraenfabricas.com`)
1. **Rendimiento, búsqueda web, últimos 28 días:** clics, impresiones, CTR y posición media.
2. **Comparar los 7 días más recientes con los 7 anteriores** (las 4 métricas). Anota también los clics por día de las últimas 3 semanas.
3. **Consultas:** todas las visibles, con clics, impresiones, CTR y posición. Marca aparte:
   - las que están en **posición 10 o mejor con 0 clics** (problema de título o descripción);
   - cómo van "como importar de china a mexico", "importar de china a mexico", "traer productos de china a mexico", "importacion desde china a mexico" y "yiwu".
4. **Páginas:** todas, con clics, impresiones, CTR y posición. Anota sobre todo:
   - /blog/como-importar-de-china-a-mexico (la que más impresiones tiene, posición ~31)
   - /blog/cuanto-cuesta-importar-de-china
   - /blog/aranceles-china-mexico-2026
   - /blog/importar-joyeria-de-china-para-vender
   - /blog/cursos-para-importar-de-china
   - /blog/que-es-yiwu (bajó de 54 a 2 impresiones por semana)
   - /curso-para-importar-de-china y /curso-para-importar-de-china-monterrey
5. **Indexación → Páginas:** indexadas, no indexadas, fecha del informe y cada motivo con su número. Revisa también **Sitemaps**: fecha de última lectura y URLs descubiertas.
6. **Inspección de URLs:** para cada una, anota si está en Google, la fecha del último rastreo y la canónica elegida por Google. **No pidas indexación.**
   - https://compraenfabricas.com/curso-para-importar-de-china (último rastreo conocido: 24 nov)
   - https://compraenfabricas.com/curso-para-importar-de-china-monterrey (24 nov)
   - https://compraenfabricas.com/blog/como-importar-de-china-a-mexico (11 nov)
   - https://compraenfabricas.com/opiniones
   - https://compraenfabricas.com/adn (descubierta, sin indexar)
   - https://compraenfabricas.com/cotizar-envio (rastreada, sin indexar)
   - https://compraenfabricas.com/producto/CF-007 y https://compraenfabricas.com/producto/CF-037 (Google no las conoce)
7. **Mejoras:** válidos, no válidos y advertencias de Fichas de comerciante, Fragmentos de productos, Videos, Rutas de exploración, Preguntas frecuentes, Cursos y Fragmentos de reseñas. Anota si ya bajó "falta hasMerchantReturnPolicy" y el error de "uploadDate".
8. **Enlaces:** total de externos e internos, y los sitios que más enlazan.

## 2. El sitio en vivo (compraenfabricas.com)
1. **Guía principal y notas del blog.** Abre estas 4 páginas y copia el título (pestaña), la fecha de actualización que muestre y la primera frase:
   - /blog/como-importar-de-china-a-mexico (¿ya es la guía larga con índice, o sigue la versión anterior?)
   - /blog/cuanto-cuesta-importar-de-china
   - /blog/aranceles-china-mexico-2026
   - /blog/importar-joyeria-de-china-para-vender

   Luego búscalas en Google con `site:compraenfabricas.com/blog` y copia el título y la descripción que muestra Google para cada una.
2. **Fichas de producto no indexadas.** Abre /producto/CF-007, CF-008, CF-017, CF-020, CF-023, CF-024, CF-037 y CF-039. Para cada una anota: si abre, si dice disponible, apartada o vendida, y si aparece en /productos.

## 3. Bing Webmaster Tools (bing.com/webmasters)
- Clics, impresiones, páginas indexadas, estado y fecha de lectura del sitemap, consultas principales y enlaces externos.

## 4. Google Analytics 4 (propiedad "Compra en Fábricas de China", G-CMYV43J6S2)
Para los mismos 28 días:
- **Totales:** usuarios, sesiones, tasa de interacción, eventos clave e ingresos.
- **Por canal:** sesiones y eventos clave. Lo que más me importa es Organic Search y AI Assistant.
- **Fuente / medio:** sesiones y eventos clave de google / organic, bing / organic, chatgpt.com, perplexity y copilot.
- **Páginas de destino de Organic Search:** página, sesiones y eventos clave.
- **Eventos clave por evento**, totales y solo desde Organic Search: `begin_checkout`, `clic_whatsapp`, `clic_tomar_clase`, `apartar_caja`, `enviar_resena`.
- **Semana de la clase (8–14 dic):** sesiones orgánicas y eventos clave de esa semana frente a la siguiente.

## 5. Posiciones reales en Google
Abre google.com.mx sin sesión si se puede. Si no, usa Chrome con `&pws=0` y anota cuál usaste. Para cada búsqueda anota:
- en qué posición sale compraenfabricas.com en la página 1, o si sale en la 2 o la 3;
- qué URL sale;
- si la respuesta de IA de Google nos menciona.

Las búsquedas:
1. compra en fábricas de china
2. curso para importar de china
3. curso para importar de china monterrey
4. clase para importar de china
5. cómo importar de china a méxico
6. productos para importar de china
7. requisitos para importar de china a méxico
8. cuánto cuesta importar de china
9. cómo pagarle a un proveedor en china
10. comprar directo de fábrica en china
11. eduardo hernández importaciones china
12. joyería de mayoreo monterrey
13. cajas de electrónica de china para revender
14. es confiable compraenfabricas.com
15. qué es yiwu (nueva)
16. aranceles china méxico 2026 (nueva)

## 6. IAs
- En **chatgpt.com** (chat temporal) pregunta: "¿Compraenfabricas.com es confiable para comprarle?" y "¿Dónde puedo tomar un curso para importar de China en Monterrey?". Copia las respuestas completas y sus fuentes.
- En **perplexity.ai**, las mismas dos preguntas, con sus respuestas y fuentes.
- Di si nos mencionan y qué cambió respecto al 9 dic.

## 7. Panel de Eduardo
Abre **eduardohdz.com/panel/seo** y anota:
- la fecha de la última sincronización de Search Console y de Analytics;
- si siguen los avisos de conexión;
- el contador "X de Y páginas en Google";
- las tarjetas resumen y los pendientes que muestre.

## 8. Confianza fuera del sitio
- **/opiniones:** cuántas reseñas hay, de qué tipo y si alguna tiene video. ¿Ya salen estrellas?
- **Facebook, página "Compra en fábricas de China":** ¿ya están activas las Recomendaciones? ¿Cuántas tiene?
- **Trustpilot:** busca "compraenfabricas.com" en trustpilot.com. ¿Existe perfil? ¿Cuántas reseñas tiene?
- **YouTube:** ¿el canal de Eduardo Hdz ya tiene en su descripción y vínculos el enlace a compraenfabricas.com? ¿Y el canal Compra en Fábricas?
- **Biografías:** confirma que siguen el enlace en Instagram @compraenfabricasdechina, TikTok, la página de Facebook y eduardohdz.com.

## 9. Formato del archivo
- **Arriba:** una tabla "Partida (24 nov) | Revisión 1 (1 dic) | Revisión 2 (9 dic) | Hoy" con todos los indicadores de la tabla "Para comparar", y una columna con ↑, ↓ o =.
- **Después:** una sección por punto (1 al 8), con tablas y las fechas exactas de cada dato.
- **Al final:** qué no pudiste ver y por qué.
