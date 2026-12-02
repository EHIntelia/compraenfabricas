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
Ves muchos "expertos en China" y no sabes a quién creerle.

Eduardo tiene 49 años y lleva más de 26 importando de China. Tiene 5 negocios propios y equipo en China. Pasó por dos bancarrotas y se levantó. No te va a vender humo, porque ya le costó caro aprender.

En la clase en vivo te enseña su proceso para comprar directo de fábrica y le haces tus preguntas ahí mismo. Pago seguro con tarjeta.

📅 Sábado 12 de diciembre · 11 am (CDMX) · $990 MXN. Toca el botón.
```
- Titular: `26 años comprando en China`
- Descripción: `Clase en vivo · incluye grabación`
- URL: `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-E3A`

### Anuncio 3 · `DIC-CA-E3B` (imagen)
- Feed → `meta-caliente-3B-feed.png`; historias y reels → `meta-caliente-3B-story.png`.
- Texto principal:
```
"Lo veo después" es lo que más negocios ha frenado. Pasa diciembre, pasa enero, y sigues comprándole al intermediario.

Eduardo da esta clase en vivo pocas veces. La de diciembre es este sábado.

Te llevas la grabación, plantillas y 5 proveedores de regalo, para que empieces el año ya con un plan.

📅 Sábado 12 de diciembre · 11 am (CDMX) · $990 MXN. Toca el botón.
```
- Titular: `Este sábado 12 de diciembre`
- Descripción: `Clase en vivo con Eduardo`
- URL: `https://compraenfabricas.com/clase?utm_source=meta&utm_medium=paid&utm_campaign=clase12d&utm_content=DIC-CA-E3B`

### Anuncio 4 · `DIC-CA-C` (carrusel, 6 tarjetas)
- Formato **Secuencia / Carrusel**. Imágenes 1080×1080, en este orden: `meta-caliente-carrusel-1.png` … `meta-caliente-carrusel-6.png`.
- **Apaga** "Mostrar automáticamente las tarjetas con mejor rendimiento primero" (el orden importa).
- Texto principal:
```
$990 es dinero, y quieres saber qué te llevas antes de pagar.

Esto es lo que incluye: clase en vivo con Eduardo (26 años importando), grabación para repasarla, plantillas para tus primeras compras y 5 proveedores de regalo: 2 de electrónica y 3 de surtido general de Yiwu.

Un solo error comprando a ciegas cuesta más que la clase.

📅 Sábado 12 de diciembre · 11 am (CDMX) · $990 MXN. Toca el botón.
```
- Titular y descripción de cada tarjeta:

| Tarjeta | Titular | Descripción |
|---|---|---|
| 1 | Clase en vivo · $990 | Este sábado 12 dic |
| 2 | Clase en vivo con Eduardo | 26 años importando |
| 3 | Queda grabada | Repásala cuando quieras |
| 4 | Plantillas incluidas | Para tus primeras compras |
| 5 | 5 proveedores de regalo | 2 electrónica · 3 Yiwu |
| 6 | Aparta tu lugar | Sábado 12 dic · 11 am |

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
