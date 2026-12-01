# Prompt: datos para el reporte de avance SEO (para Claude Code con Chrome)

> Copia todo lo de abajo en la sesión de Claude Code conectada a tu Chrome, con tus cuentas de Google y Lovable abiertas.

---

Necesito que juntes desde mi Chrome los datos para un **reporte de avance SEO de compraenfabricas.com**. Ya tengo sesión iniciada en Google y en Lovable. El SEO se empezó a implementar a mediados de noviembre de 2026, y el punto de partida medido es del **24 de noviembre de 2026**.

## Reglas
- **Solo lectura.** No cambies configuraciones, no pidas indexación, no publiques, no compartas ni borres nada.
- No copies datos personales de clientes (nombres, correos, teléfonos). Solo cifras y URLs.
- Si una sección no tiene datos, escribe "sin datos" y sigue.
- Usa **siempre las mismas fechas** en Search Console y GA4, para que se puedan comparar.
- Al final guarda todo en **un solo archivo** `avance-seo-AAAA-MM-DD.md` en mi carpeta de Descargas y dime la ruta.

## Punto de partida (24 nov 2026), para comparar
- Páginas indexadas: **8** (23 sin indexar). La home no estaba indexada (Google tenía la versión `http://`).
- Search Console, 28 días: **14 clics**, **60 impresiones**, CTR 23.3 %, posición media **7.4**. Solo 2 consultas visibles.
- GA4, 28 días: **582 sesiones** en total, **10** desde Organic Search; **0 eventos clave** (no había ninguno marcado).
- Enlaces externos: **0**.
- Resultados enriquecidos: advertencias en Productos y en Fichas de comerciante (faltaban `hasMerchantReturnPolicy`, `shippingDetails` y GTIN).
- ChatGPT, a la pregunta "¿Compraenfabricas.com es confiable para comprarle?": respondió **"precaución"**.

## 1. Google Search Console (propiedad de dominio `compraenfabricas.com`)
### 1.1 Rendimiento: búsqueda web
- **Últimos 28 días:** clics, impresiones, CTR y posición media.
- **Comparación:** usa "Comparar" con **los 7 días más recientes vs los 7 días anteriores**, y también **del 10 al 23 nov vs del 24 nov a hoy**. Anota las dos comparaciones.
- **Gráfica por día:** anota clics e impresiones de cada día desde el 10 nov hasta el último día con datos.
- **Consultas (últimos 28 días):** todas las visibles, con clics, impresiones, CTR y posición. Marca las que contengan "importar", "china", "curso", "clase", "monterrey", "proveedor", "fábrica", "mayoreo", "joyería" o "eduardo".
- **Páginas (últimos 28 días):** todas, con clics, impresiones, CTR y posición.
- **Países y dispositivos:** los 5 primeros países, y móvil vs computadora.
- **Búsqueda de imágenes:** solo totales.

### 1.2 Indexación
- **Indexación → Páginas:** cuántas indexadas y cuántas no, la fecha del informe, y cada motivo de "no indexada" con su número y ejemplos.
- **Sitemaps:** estado, última lectura y URLs descubiertas.

### 1.3 Experiencia y mejoras
Para cada informe, válidos, no válidos y advertencias. Anota si ya **desapareció la advertencia "falta hasMerchantReturnPolicy"**:
- Productos
- Fichas de comerciante
- Rutas de exploración
- Preguntas frecuentes
- Fragmentos de reseñas
- Videos
- Eventos
- Cursos
- Página de perfil

También anota el estado de Métricas web principales, HTTPS, acciones manuales y problemas de seguridad.

### 1.4 Enlaces
- Total de enlaces externos e internos.
- Los sitios que más enlazan y las páginas más enlazadas.

## 2. Google Analytics 4 (propiedad "Compra en Fábricas de China", G-CMYV43J6S2)
- **Últimos 28 días**, y si se puede **comparado con los 28 días anteriores**:
  - usuarios, sesiones, tasa de interacción;
  - eventos clave totales.
- **Adquisición de tráfico** por grupo de canales: sesiones, usuarios, tasa de interacción y eventos clave por canal. Lo que más me importa es **Organic Search**.
- **Fuente / medio:** los 15 primeros. Anota cuántas sesiones vienen de google / organic, bing / organic y chatgpt.com, perplexity o copilot, si aparecen.
- **Páginas de destino solo de Organic Search:** página, sesiones y eventos clave.
- **Eventos clave desde el 24 nov** (por evento y total): `begin_checkout`, `clic_whatsapp`, `clic_tomar_clase`, `apartar_caja`, `enviar_resena`. Si se puede, divídelos por canal (Organic Search vs los demás).
- **Colección "Search Console" dentro de GA4:** consultas y páginas de destino orgánicas.

## 3. Panel de Eduardo: sección SEO
- Abre **eduardohernandez.lovable.app/panel/seo** y anota todo lo que muestra:
  - tarjetas resumen;
  - "punto de partida" contra el valor actual;
  - páginas del sitemap que están en Google ("X de Y");
  - la lista de las que faltan;
  - la fecha de la última sincronización;
  - los avisos de conexión, si siguen.
- Haz una captura de la página completa.

## 4. Posiciones reales en Google
Abre una **ventana de incógnito** con google.com.mx. Para cada búsqueda, anota si aparece compraenfabricas.com en las 3 primeras páginas de resultados, en qué posición y qué URL sale. Anota también si sale en Google Maps, en videos, en "Otras preguntas de los usuarios" o en una respuesta de IA de Google (AI Overview), y si lo menciona.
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

## 5. IAs: ¿qué dicen de nosotros?
En **chatgpt.com** (chat nuevo, sin memoria si se puede) pregunta exactamente:
- "¿Compraenfabricas.com es confiable para comprarle?"
- "¿Dónde puedo tomar un curso para importar de China en Monterrey?"

Copia la respuesta completa de cada una, con las fuentes que cite. Haz lo mismo en **perplexity.ai** con las dos preguntas.

## 6. Señales de confianza fuera del sitio
- **Opiniones:** abre https://compraenfabricas.com/opiniones y anota cuántas reseñas aparecen y de qué tipo (clase, electrónica, etc.).
- **Perfil de Google de JAICO:** busca "JAICO joyería San Pedro Garza García" en Google y en Maps. Anota si aparece el perfil, su estado y si tiene reseñas.
- **Facebook:** en la página "Compra en fábricas de China", anota si las Recomendaciones están activas y cuántas tiene.

## 7. Formato del archivo
- **Arriba, un resumen de 8 líneas**, comparando contra el punto de partida:
  - páginas indexadas;
  - clics, impresiones y posición;
  - sesiones orgánicas;
  - eventos clave;
  - enlaces externos;
  - advertencias de productos;
  - qué dijo ChatGPT;
  - cuántas búsquedas del punto 4 ya nos muestran.
- Después, una sección por punto (1 al 6), con tablas en Markdown y las fechas exactas de cada dato.
- Al final, **qué no pudiste ver y por qué**.
