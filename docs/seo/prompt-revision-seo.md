# Prompt: revisión periódica de SEO (para Claude Code con Chrome)

> Copia todo lo de abajo en la sesión de Claude Code conectada a tu Chrome, con tus cuentas de Google, Lovable y Bing abiertas. Sirve para cada revisión (cada 2 semanas). Cuando termine, sube el archivo aquí y con eso actualizamos el reporte de avance.

---

Necesito que revises desde mi Chrome **cómo va el SEO de compraenfabricas.com** y guardes los datos en un archivo. Ya tengo sesión iniciada en Google, Lovable y Bing.

## Reglas
- **Solo lectura.** No cambies configuraciones, no pidas indexación, no publiques, no compartas ni borres nada.
- No copies datos personales de clientes (nombres, correos, teléfonos). Solo cifras y URLs.
- Usa **las mismas fechas** en Search Console y GA4: los **últimos 28 días con datos**. Escribe las fechas exactas.
- Si algo no tiene datos, escribe "sin datos" y sigue.
- Al final guarda **un solo archivo** `revision-seo-AAAA-MM-DD.md` en mi carpeta de Descargas y dime la ruta.

## Para comparar
| Indicador | 24 nov (partida) | 1 dic (revisión 1) |
|---|---|---|
| Páginas indexadas (Search Console) | 8 de 31 | 41 de 57 |
| Clics de Google, 28 días | 14 | 22 |
| Impresiones, 28 días | 60 | 181 |
| Posición media | 7.4 | 35.7 |
| Consultas visibles | 2 | 15 |
| Páginas con impresiones | 9 | 27 |
| Sesiones Organic Search (GA4), 28 días | 10 de 582 | 29 de 1,877 |
| Eventos clave totales | 0 | 208 (24–29 nov) |
| Eventos clave desde Organic Search | 0 | 0 |
| Enlaces externos | 0 | 0 |
| Advertencia "falta hasMerchantReturnPolicy" | 13 de 13 | 13 de 16 |
| Videos con error de "uploadDate" | — | 8 (ya corregido en el sitio el 1 dic) |
| Reseñas en /opiniones | 0 | 4 |
| Búsquedas de la lista (punto 4) donde salimos | — | 7 de 14 |
| ChatGPT: "¿es confiable?" | "precaución" | "legítimo, falta evidencia externa" |

## 1. Google Search Console (propiedad de dominio `compraenfabricas.com`)
1. **Rendimiento, búsqueda web, últimos 28 días:** clics, impresiones, CTR y posición media.
2. **Comparar los 7 días más recientes con los 7 anteriores** (las 4 métricas).
3. **Consultas:** todas las visibles, con clics, impresiones, CTR y posición. Marca las nuevas respecto a la lista del 1 dic:
   - compra en fabricas.com
   - curso de importacion de china
   - importar de china a mexico
   - importacion desde china a mexico
   - como importar de china a mexico
   - traer productos de china a mexico
   - cotización directa de fábricas en china
   - importar mercancia de china a mexico
   - como puedo importar de china a mexico como pequeño importardor
   - comprar en yiwu
   - como traer mercancia de china
   - directo de fabrica
   - como importar mercancia de china a mexico
   - agente de compras china mexico
   - traer productos de china
4. **Páginas:** todas, con clics, impresiones y posición. Anota sobre todo:
   - /curso-para-importar-de-china (se reforzó el 2 dic)
   - /blog/como-importar-de-china-a-mexico
   - /blog/cursos-para-importar-de-china
   - /quienes-somos
   - la home `https://` frente a la `http://`
5. **Indexación → Páginas:** indexadas, no indexadas, fecha del informe y cada motivo con su número.
6. **Inspección de URLs:** para cada una, anota si está en Google y la fecha del último rastreo. **No pidas indexación.**
   - https://compraenfabricas.com/curso-para-importar-de-china
   - https://compraenfabricas.com/blog/joyeria-de-acero-inoxidable
   - https://compraenfabricas.com/empieza-aqui
   - https://compraenfabricas.com/logistica
   - https://compraenfabricas.com/adn
   - https://compraenfabricas.com/producto/CF-006
   - https://compraenfabricas.com/producto/SAG11
7. **Mejoras:** válidos, no válidos y advertencias de Fichas de comerciante, Fragmentos de productos, Videos, Rutas de exploración, Preguntas frecuentes, Cursos y Fragmentos de reseñas. Anota si ya bajó o desapareció "falta hasMerchantReturnPolicy" y el error de "uploadDate".
8. **Enlaces:** total de externos e internos, y los sitios que más enlazan.

## 2. Bing Webmaster Tools (bing.com/webmasters)
- ¿Está agregado compraenfabricas.com? Si no, escribe "no agregado" y sigue.
- Si está: clics, impresiones, páginas indexadas, estado del sitemap y las consultas principales.

## 3. Google Analytics 4 (propiedad "Compra en Fábricas de China", G-CMYV43J6S2)
Para los mismos 28 días:
- **Totales:** usuarios, sesiones, tasa de interacción, eventos clave.
- **Por canal:** sesiones y eventos clave. Lo que más me importa es Organic Search y AI Assistant.
- **Fuente / medio:** sesiones de google / organic, bing / organic, chatgpt.com, perplexity y copilot.
- **Páginas de destino de Organic Search:** página, sesiones y eventos clave.
- **Eventos clave por evento**, totales y solo desde Organic Search: `begin_checkout`, `clic_whatsapp`, `clic_tomar_clase`, `apartar_caja`, `enviar_resena`.

## 4. Posiciones reales en Google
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

## 5. IAs
- En **chatgpt.com** (chat temporal) pregunta: "¿Compraenfabricas.com es confiable para comprarle?" y "¿Dónde puedo tomar un curso para importar de China en Monterrey?". Copia las respuestas completas y sus fuentes.
- En **perplexity.ai**, las mismas dos preguntas, con sus respuestas y fuentes.
- Di si nos mencionan y qué cambió respecto al 1 dic.

## 6. Panel de Eduardo
Abre **eduardohdz.com/panel/seo** y anota:
- la fecha de la última sincronización;
- si siguen los avisos de conexión de Search Console y Analytics;
- el contador "X de Y páginas en Google";
- las tarjetas resumen.

## 7. Confianza fuera del sitio
- **/opiniones:** cuántas reseñas hay, de qué tipo y si alguna tiene video.
- **Facebook, página "Compra en fábricas de China":** ¿ya están activas las Recomendaciones? ¿Cuántas tiene?
- **Trustpilot:** busca "compraenfabricas.com" en trustpilot.com. ¿Existe perfil? ¿Cuántas reseñas tiene?
- **Biografías con enlace a compraenfabricas.com:** revisa Instagram @compraenfabricasdechina, TikTok, la página de Facebook, los 2 canales de YouTube (descripción y vínculos) y eduardohdz.com. Anota en cuáles ya está el enlace.

## 8. Formato del archivo
- **Arriba:** una tabla "Partida (24 nov) | Revisión 1 (1 dic) | Hoy" con todos los indicadores de la tabla "Para comparar", y una columna con ↑, ↓ o =.
- **Después:** una sección por punto (1 al 7), con tablas y las fechas exactas de cada dato.
- **Al final:** qué no pudiste ver y por qué.
