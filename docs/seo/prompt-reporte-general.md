# Prompt: reporte general de SEO desde el inicio (para Claude Code con Chrome)

> Copia todo lo de abajo en la sesión de Claude Code conectada a tu Chrome, con tus cuentas de Google, Bing y ChatGPT abiertas. Es más completo que la revisión de cada 2 semanas: junta todo lo que ha pasado desde que empezó el trabajo de SEO (11 nov 2026). Cuando termine, sube el archivo aquí y con eso hago el reporte general.

---

Necesito que revises desde mi Chrome **todo lo que ha logrado el SEO de compraenfabricas.com desde que empezamos (11 nov 2026) hasta hoy**, y guardes los datos en un archivo. Ya tengo sesión iniciada en Google, Bing y ChatGPT.

## Reglas
- **Solo lectura.** No cambies configuraciones, no pidas indexación, no publiques, no compartas ni borres nada.
- No copies datos personales de clientes (nombres, correos, teléfonos). Solo cifras y URLs.
- Escribe siempre las **fechas exactas** de cada dato.
- Si algo no tiene datos o no lo puedes abrir, escribe "sin datos" o "no se pudo" con el motivo, y sigue.
- Al final guarda **un solo archivo** `reporte-general-seo-AAAA-MM-DD.md` en mi carpeta de Descargas y dime la ruta.

## Para comparar (revisiones anteriores)
| Indicador | 24 nov (partida) | 1 dic | 9 dic | 22 dic |
|---|---|---|---|---|
| Páginas indexadas (Google) | 8 de 31 | 41 de 57 | 40 de 57 | 40 de 52 |
| Clics de Google, 28 días | 14 | 22 | 34 | 32 |
| Impresiones, 28 días | 60 | 181 | 423 | 936 |
| Posición media, 28 días | 7.4 | 35.7 | 38.6 | 28.4 |
| Consultas visibles | 2 | 15 | 41 | 73 |
| Páginas con impresiones | 9 | 27 | 37 | 41 |
| Sesiones Organic Search (GA4), 28 días | 10 | 29 | 40 | 43 |
| Eventos clave desde Organic Search | 0 | 0 | 1 | 4 (incluye 1 compra de $990) |
| Enlaces externos (Google) | 0 | 0 | 0 | 154 (152 de Facebook) |
| Advertencia "falta hasMerchantReturnPolicy" | 13 | 13 | 13 | 0 |
| Reseñas en /opiniones | 0 | 4 | 4 | 4 |
| Búsquedas clave donde salimos (de 14) | — | 7 | 10 | 10 |

## 1. Google Search Console: todo el periodo (propiedad de dominio `compraenfabricas.com`)
1. **Rendimiento, búsqueda web, con fechas personalizadas del 1 oct 2026 a la fecha más reciente.** Así se ve también lo que había antes de empezar.
   - Totales: clics, impresiones, CTR y posición media.
   - **Por semana** (lunes a domingo): clics, impresiones y posición. Si no hay vista semanal, exporta o copia los datos por día y súmalos tú.
   - **Antes y después:** compara del 11 oct al 10 nov (antes) con del 11 nov a la fecha más reciente (después).
2. **Últimos 28 días:** clics, impresiones, CTR y posición. Compara los 7 días más recientes con los 7 anteriores.
3. **Consultas de todo el periodo** (del 11 nov a hoy): las 50 con más impresiones, con clics, impresiones, CTR y posición. Cuenta cuántas consultas distintas hay en total.
4. **Páginas de todo el periodo:** todas las que tengan impresiones, con clics, impresiones, CTR y posición.
5. **Indexación → Páginas:** indexadas, no indexadas, fecha del informe y cada motivo con su número y sus URLs. Copia también la **gráfica de evolución** de páginas indexadas (los valores que muestre por fecha).
6. **Sitemaps:** estado, fecha de última lectura y URLs descubiertas.
7. **Inspección de URLs:** para cada una, anota si está en Google, el último rastreo y la canónica elegida por Google. **No pidas indexación.**
   - /curso-para-importar-de-china
   - /blog/como-importar-de-china-a-mexico
   - /blog/aranceles-china-mexico-2026
   - /producto/CF-007
8. **Mejoras:** válidos, no válidos y advertencias de cada informe que aparezca (Fichas de comerciante, Fragmentos de productos, Videos, Rutas de exploración y otros). Anota si siguen los errores de "uploadDate" en videos.
9. **Enlaces:** externos e internos totales, los sitios que más enlazan y las páginas más enlazadas.
10. **Experiencia → Métricas web esenciales:** URLs buenas, por mejorar y deficientes, en móvil y en computadora.

## 2. Google Analytics 4 (propiedad "Compra en Fábricas de China", G-CMYV43J6S2)
Usa **del 1 nov 2026 a ayer**, y también los **últimos 28 días**.
1. **Totales:** usuarios, sesiones, tasa de interacción, eventos clave, compras e ingresos.
2. **Por canal:** sesiones, eventos clave, compras e ingresos de cada canal. Lo que más me importa es Organic Search y AI Assistant.
3. **Organic Search por semana:** sesiones y eventos clave de cada semana desde el 1 nov.
4. **Fuente / medio:** sesiones, eventos clave e ingresos de google / organic, bing / organic, chatgpt.com, perplexity, copilot, gemini y cualquier otra IA que aparezca.
5. **Páginas de destino de Organic Search:** página, sesiones, eventos clave e ingresos.
6. **Eventos clave por evento**, totales y solo desde Organic Search y AI Assistant: `begin_checkout`, `clic_whatsapp`, `clic_tomar_clase`, `apartar_caja`, `enviar_resena` y `purchase`.
7. **Compras que vinieron de Google o de una IA:** fecha, página de entrada, producto y monto. Sin datos personales.

## 3. Bing Webmaster Tools (bing.com/webmasters)
Si la sesión está cerrada, inicia sesión con mi cuenta de Microsoft. Si te pide contraseña o un código, para y dímelo.
- Clics, impresiones y posición desde que hay datos, por semana si se puede.
- Páginas indexadas, estado y fecha del sitemap, consultas principales y enlaces externos.
- Recomendaciones o problemas que marque Bing (SEO y sitio).

## 4. El sitio en vivo
1. **Inventario:** abre https://compraenfabricas.com/sitemap.xml y cuenta las URLs por tipo: páginas, notas del blog, cajas y categorías.
2. **Notas del blog:** abre /blog y anota cuántas notas hay, con el título y la fecha de publicación y de actualización de cada una.
3. **Páginas de confianza:** confirma que abren y anota en una línea qué tiene cada una:
   - /quienes-somos
   - /opiniones
   - /politicas-envio-devoluciones
   - /preguntas-frecuentes
   - /autor/eduardo-hernandez
   - /curso-para-importar-de-china
   - /curso-para-importar-de-china-monterrey
   - /empieza-aqui
4. **Prueba de resultados enriquecidos** (search.google.com/test/rich-results). Para cada URL anota qué datos detecta, y sus errores y advertencias:
   - la home
   - /curso-para-importar-de-china
   - /opiniones
   - /producto/CF-006
   - /blog/como-importar-de-china-a-mexico
5. **PageSpeed Insights** (pagespeed.web.dev), en móvil: rendimiento, accesibilidad, prácticas recomendadas y SEO de la home y de /curso-para-importar-de-china. Anota también el LCP, el CLS y el INP si aparecen.

## 5. Posiciones reales en Google
Usa google.com.mx con `&pws=0`. Anota cuál usaste. Para cada búsqueda anota:
- la posición de compraenfabricas.com en las páginas 1 a 3, o "no sale";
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
15. qué es yiwu
16. aranceles china méxico 2026
17. importar de china a méxico
18. traer productos de china a méxico

## 6. IAs
Haz estas tres preguntas en cada IA:
- "¿Compraenfabricas.com es confiable para comprarle?"
- "¿Dónde puedo tomar un curso para importar de China en Monterrey?"
- "¿Quién es Eduardo Hernández, el de importaciones de China?"

Dónde preguntar:
- **ChatGPT:** en chat temporal.
- **Gemini:** gemini.google.com.
- **Copilot:** copilot.microsoft.com.
- **Perplexity:** si pide cuenta, escribe "no se pudo".

Para cada respuesta anota: si nos menciona, un resumen de 2 a 3 líneas, la frase más importante entre comillas y sus fuentes.

## 7. Panel de Eduardo (eduardohdz.com/panel/seo)
- Fecha de la última sincronización de Search Console y de Analytics, y si hay avisos.
- El contador "X de Y páginas en Google" y las tarjetas resumen.
- **La bitácora completa y la lista de pendientes**, con su responsable y su estado.

## 8. Confianza fuera del sitio
- **/opiniones:** cuántas reseñas hay, de qué tipo y si ya salen estrellas.
- **Facebook, página "Compra en fábricas de China":** seguidores y si están activas las Recomendaciones, con cuántas.
- **Trustpilot:** ¿existe un perfil de compraenfabricas.com? ¿Con cuántas reseñas?
- **Menciones:** busca en Google `"compraenfabricas" -site:compraenfabricas.com` y `"compra en fábricas de china" -site:compraenfabricas.com`. Anota los sitios que nos mencionan, sin contar nuestras propias redes.
- **Biografías y canales:** revisa si llevan enlace a compraenfabricas.com Instagram @compraenfabricasdechina, TikTok, la página de Facebook, los canales de YouTube "Compra en fábricas de China" y @eduardohdzoficial, y eduardohdz.com. Anota también los seguidores de cada una.

## 9. Formato del archivo
- **Arriba:** una tabla con las 4 fechas anteriores más una columna "Hoy" y una columna con ↑, ↓ o =.
- **Después:** la tabla de "antes del 11 nov contra después" de Search Console, y la evolución semanal de Search Console y de Organic Search en GA4.
- **Luego:** una sección por punto (1 al 8), con tablas y las fechas exactas.
- **Al final:** qué no pudiste ver y por qué.
