# Bitácora SEO: compraenfabricas.com

Lo que se ha hecho, por fecha, para mostrarlo en la sección SEO del panel de Eduardo.
**Formato para el panel:** cada línea = fecha · categoría · qué se hizo · resultado o enlace.
**Categorías:** Técnico, Contenido, Confianza, Local, Medición, Velocidad, Reseñas.

| Fecha | Categoría | Qué se hizo | Resultado / dónde verlo |
|---|---|---|---|
| nov 2026 (inicio) | Técnico | Auditoría inicial (Fase 0): títulos, canonical, sitemap, robots, datos estructurados, velocidad | docs/seo/fase-0-auditoria.md |
| nov 2026 | Técnico | Títulos y descripciones únicos por página, canonical absoluta, sitemap con fechas, redirecciones 301, robots.txt abierto a buscadores e IAs, llms.txt | Puntuación SEO de Lighthouse: 100 en todas las páginas principales |
| nov 2026 | Técnico | Datos estructurados: empresa, sitio, persona (Eduardo), curso, evento de la clase, preguntas frecuentes, migas, productos | Search Console: 0 errores críticos |
| nov 2026 | Técnico | /cotizador y /proveedores fuera de Google (noindex) | — |
| nov 2026 | Velocidad | Videos ligeros (clip corto y video completo solo al dar clic), imágenes WebP, letras desde el propio sitio | Home 2.9 s · clase 2.9 s (antes 24 MB, ahora 1.9 MB) · joyería 1.1 s (antes 33 MB) |
| nov 2026 | Contenido | Páginas nuevas: /curso-para-importar-de-china, /preguntas-frecuentes y /autor/eduardo-hernandez (con fotos reales) | — |
| nov 2026 | Contenido | Plan de búsquedas de gente común: unas 50 preguntas ligadas a páginas, y 9 notas nuevas para el blog | docs/seo/plan-busquedas-gente-comun.md |
| 21 nov 2026 | Local | Página /curso-para-importar-de-china-monterrey | — |
| 21 nov 2026 | Medición | GA4 instalado (G-CMYV43J6S2), con eventos: clic al pago, WhatsApp, clase, Skool, joyería, reseñas, y Search Console vinculado | — |
| 21 nov 2026 | Medición | Pagos de /validacion con su valor real en Meta y GA4 | — |
| 21 nov 2026 | Reseñas | /opiniones pública, /resenas fuera de Google, estrellas en Google solo con 5+ reseñas reales | 4 reseñas reales aprobadas el 23 nov |
| 23 nov 2026 | Reseñas | Reseñas en /clase y /productos (línea con estrellas arriba y bloque completo antes del precio), sección "Clientes de Monterrey y Nuevo León", respuesta de Eduardo, aviso automático a buscadores | — |
| 24 nov 2026 | Medición | Primera extracción de Search Console y GA4 | 8 páginas indexadas · 14 clics de Google · 0 enlaces externos · 10 sesiones orgánicas en 28 días |
| 24 nov 2026 | Confianza | Página /politicas-envio-devoluciones con la política real, y datos de devolución en las 13 cajas | Quita la advertencia "falta hasMerchantReturnPolicy" |
| 24 nov 2026 | Medición | GA4: 5 eventos clave marcados y retención de datos subida a 14 meses | — |
| 25 nov 2026 | Confianza | /proveedores protegida de verdad (contraseña en el servidor y PDFs privados) | — |
| 25 nov 2026 | Confianza | Página /quienes-somos ("¿Es confiable?"): responsable legal, ubicación, 8 videos de Eduardo en China con fecha, opiniones y preguntas frecuentes | Respuesta a ChatGPT, que el 24 nov recomendó "precaución" |
| 25 nov 2026 | Confianza | Sello "Pago seguro procesado por Stripe" (tarjeta, OXXO, SPEI) junto a los botones de pago | — |
| 25 nov 2026 | Contenido | Pedido al blog: nuevos títulos para las 3 notas que ya salen en posiciones 5 a 16 | docs/seo/pedido-blog-ctr.md |
| 25 nov 2026 | Local | Paso a paso del perfil de Google de JAICO, con la dirección oculta | docs/seo/perfil-google-jaico.md |
| 21–26 nov 2026 | Técnico | Indexación pedida a mano para unas 30 páginas, y aviso a IndexNow (Bing) de cada página nueva | docs/seo/registro-indexacion.md |
| 1 dic 2026 | Técnico | Fecha de los 8 videos corregida (uploadDate con zona horaria) | Falta que Search Console vuelva a revisar los videos |
| 2 dic 2026 | Contenido | Página del curso reforzada: temario, en vivo contra grabado, 9 preguntas y enlaces internos | — |
| dic 2026 | Técnico | Alta del sitio en Bing Webmaster | 64 páginas en Bing (28 dic) |
| dic 2026 | Confianza | Biografías con enlace al sitio: Instagram, TikTok, Facebook, YouTube Compra en Fábricas y eduardohdz.com | Google ve 128 enlaces externos (28 dic) |
| dic 2026 | Medición | Panel SEO de Eduardo con Search Console diario e inspección semanal del sitemap | — |
| 9 dic 2026 | Medición | Revisión 2 | 34 clics · 423 impresiones · primera acción importante desde Google |
| 11 dic 2026 | Medición | Primera venta que llegó desde Google: clase en vivo | $990 |
| 22 dic 2026 | Medición | Revisión 3 | 936 impresiones · posición 28.4 · advertencia de devoluciones en 0 · 5 búsquedas en #1 |
| 28 dic 2026 | Contenido | Notas de aranceles y joyería actualizadas por el equipo del blog | docs/seo/pedido-blog-aranceles.md |
| 28 dic 2026 | Medición | Reporte general desde el inicio | 52 clics y 1,319 impresiones desde el 11 nov (antes 0) · docs/seo/reportes/reporte-general-seo.html |

## Puntos de partida (para medir la mejora)
Datos de Search Console y GA4 del 24 nov 2026:
- Páginas indexadas: **8** (23 sin indexar).
- Clics desde Google (28 días): **14**. Impresiones: **60**. Posición media: **7.4**.
- Sesiones desde búsqueda orgánica (GA4, 28 días): **10** de 582 en total.
- Enlaces externos: **0**.
- Eventos clave: **0**, porque no había ninguno marcado. Se marcaron el 24 nov.
- Respuesta de ChatGPT a "¿Es confiable?": "precaución".
