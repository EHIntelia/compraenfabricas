# Prompt 2 de 2: armar la campaña DIC12 en borrador (para Claude Code con Chrome)

> **Antes de correrlo:**
> 1. El método de pago de Meta ya está listo.
> 2. Ya corriste el Prompt 1: las 7 audiencias existen.
> 3. Ya corriste el Prompt 3: la respuesta automática a comentarios de Facebook está activa.
> 4. Descomprimiste `piezas-meta-dic.zip` en **Descargas/piezas-meta-dic/**.
>
> Copia todo lo de abajo en tu Claude Code con Chrome, con sesión iniciada en el **Administrador de anuncios de Meta**.

---

Necesito que desde mi Chrome (ya tengo sesión iniciada) armes **en borrador, sin publicar** la campaña de Meta para la clase del sábado 12 de diciembre de Compra en Fábricas. Al final yo la reviso y la publico.

## 1 · Campaña
- Crear campaña nueva → objetivo **Ventas**. Configuración manual: **no** "campaña Advantage+ de ventas".
- Nombre: `DIC12 · Clase · Ventas`
- **Presupuesto Advantage+ de campaña: APAGADO** (el presupuesto va en el conjunto).
- Categoría especial de anuncios: ninguna.

## 2 · Conjunto de anuncios
- Nombre: `DIC12-Caliente`
- Ubicación de la conversión: **Sitio web**. Pixel: **Compra en fabricas (2025163421539121)**.
- Evento de conversión: **Iniciar pago** (`InitiateCheckout`). Si Meta ya muestra compras (Purchase) recientes y dejo cambiarlo a Compra, pregúntame antes.
- Presupuesto **diario $200 MXN**. Inicio: **mañana 2 dic, 6:00 am** (hora de Ciudad de México). Fin: **sábado 12 dic, 10:30 am**.
- Audiencia: **no** uses Advantage+ audiencia; usa la opción de audiencias propias o "originales".
  - **Incluir:** `CF · Lista WhatsApp ManyChat`, `CF · Interacción Facebook 365d`, `CF · Interacción Instagram 365d`, `CF · Video 50% 365d`, `CF · Visitantes sitio 180d`.
  - **Excluir:** `CF · Compradores clase` y `CF · Compra Pixel 180d`.
  - Ubicación: **solo México**. Edad: **21 a 65**. Todos los géneros.
- Ubicaciones: Advantage+ (automáticas), pero **quita Audience Network**.

## 3 · Los 4 anuncios
Para todos:
- Identidad: página **Compra en Fábricas de China** y su Instagram.
- Botón: **Registrarte** (Sign up).
- **Mejoras de creatividad Advantage+: apaga** todas las que agregan o cambian texto, generan imágenes o fondos, agregan música o traducen. Deja solo los ajustes visuales básicos, si no se pueden apagar.
- La **URL de cada anuncio es distinta** (cambia el `utm_content`). Cópiala exacta.

### Anuncio 1 · `DIC-CA-V1` (video)
- **Usar publicación existente** → la publicación de **Facebook** del reel "**Comprar en China no tiene por qué ser una apuesta**" (la de la historia del dinero prestado y "3 cosas que reviso antes de pagar"; tiene unas 147 mil vistas). Búscala por fecha o por texto.
- Si Meta deja agregar botón y sitio web a la publicación existente: botón **Registrarte**, URL:
  `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-V1`
- **Si Meta NO deja agregar el link a la publicación existente, detente y avísame**. No la reemplaces por otra cosa.

### Anuncio 2 · `DIC-CA-E3A` (imagen)
- Imágenes, con **personalización por ubicación**: feed → `Descargas/piezas-meta-dic/meta-caliente-3A-feed.png`; historias y reels → `meta-caliente-3A-story.png`.
- Texto principal:
```
¿Quieres comprar en China pero te da miedo mandar tu dinero y que no llegue nada?

Es normal. Yo empecé igual: hace 26 años le mandé dinero prestado a un proveedor que no conocía.

Hoy le compro directo a las fábricas para mis 5 negocios y he ayudado a más de 300 empresas y emprendedores a hacerlo.

En mi clase en vivo te enseño:
✅ Cómo saber si es fábrica de verdad o un intermediario
✅ Cómo pagar sin arriesgar tu dinero
✅ Cómo traer tu mercancía a México

Te llevas la grabación y 5 proveedores de regalo.

📅 Sábado 12 de diciembre · 11 am (CDMX) · $990
👉 Aparta tu lugar en el botón.
```
- Titular: `Compra en China sin que te estafen`
- Descripción: `Clase en vivo · sáb 12 dic`
- URL: `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-E3A`

### Anuncio 3 · `DIC-CA-E3B` (imagen)
- Feed → `meta-caliente-3B-feed.png`; historias y reels → `meta-caliente-3B-story.png`.
- Texto principal:
```
Cuando compras tu mercancía aquí, le pagas de más a alguien.

Ese alguien es el intermediario: le compra a la fábrica en China y te lo revende más caro.

Yo llevo 26 años comprándole directo a la fábrica. Este sábado te enseño cómo hacerlo, paso a paso y en vivo.

📅 Sábado 12 de diciembre · 11 am (CDMX)
💰 $990 · incluye la grabación y 5 proveedores de regalo
⚠️ Si no es este sábado, la siguiente clase es hasta el 16 de enero.

👉 Aparta tu lugar en el botón.
```
- Titular: `Deja de comprarle caro al intermediario`
- Descripción: `Clase en vivo · sáb 12 dic`
- URL: `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-E3B`

### Anuncio 4 · `DIC-CA-C` (carrusel, 6 tarjetas)
- Formato **Secuencia / Carrusel**. Imágenes 1080×1080, en este orden: `meta-caliente-carrusel-1.png` … `meta-caliente-carrusel-6.png`.
- **Apaga** "Mostrar automáticamente las tarjetas con mejor rendimiento primero" (el orden importa).
- Texto principal:
```
¿Quieres poner tu propio negocio? ¿O ya tienes uno y quieres comprar más barato?

Las dos cosas empiezan igual: comprarle directo a la fábrica en China, sin intermediarios.

Yo llevo 26 años haciéndolo. En mi clase en vivo te enseño:
✅ Cómo encontrar la fábrica de lo que quieres vender
✅ Cómo pagar sin que te estafen
✅ Cómo traer tu mercancía a México

Te llevas la grabación y 5 proveedores de regalo.

📅 Sábado 12 de diciembre · 11 am (CDMX) · $990
👉 Desliza y aparta tu lugar.
```
- Titular y descripción de cada tarjeta:

| Tarjeta | Titular | Descripción |
|---|---|---|
| 1 | Clase en vivo · sáb 12 dic | Para emprender o crecer |
| 2 | ¿No sabes qué vender? | Lo que aún no llega a México |
| 3 | Empieza sin contenedor | Hay fábricas que venden por caja |
| 4 | Compra directo de fábrica | Sin intermediarios |
| 5 | Compra sin que te estafen | Lo que reviso antes de pagar |
| 6 | Aparta tu lugar · $990 | Sábado 12 dic · 11 am |

- La misma URL en todas las tarjetas: `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-C`

## Reglas (importante)
- **NO publiques.** Deja todo en **borrador**: no le des a "Publicar" ni a "Revisar y publicar".
- No cambies ni borres campañas, conjuntos, anuncios ni audiencias que ya existan.
- No cambies el método de pago, la facturación ni los permisos.
- Si algún texto rebasa el límite de caracteres, avísame en lugar de recortarlo.
- Si Meta muestra una advertencia de políticas, cópiala tal cual en el reporte.

## Qué me entregas
1. Captura o resumen de la campaña, el conjunto (presupuesto, fechas, evento, audiencias incluidas y excluidas, ubicaciones) y los 4 anuncios (nombre, formato, URL, botón).
2. La vista previa de cada anuncio en Feed y en Reels.
3. Todo lo que no se pudo hacer y por qué.
