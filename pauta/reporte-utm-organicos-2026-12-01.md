# Reporte: UTM en links orgánicos de la clase (1 dic 2026)

Contexto: se cambiaron los links que mandan a la clase de Compra en Fábricas (`compraenfabricas.com/clase`) para que lleven UTM. Se usó `utm_campaign=organico` en todos. Regla: link dentro de un botón de ManyChat → link largo con UTM; link visible (bio, perfil) → link corto (`/ig`, `/fb`, `/tiktok`, `/yt`, `/wa`).

## Lo que quedó cambiado

| Lugar | Link antes | Link después | ¿Publicado? | Notas |
|---|---|---|---|---|
| ManyChat IG: Auto-DM de links desde comentarios copy 26 | `compraenfabricas.com/clase` | `https://compraenfabricas.com/clase?utm_source=instagram&utm_medium=organico&utm_campaign=organico&utm_content=manychat-comenta-ig` | Sí, activo | Botón "Clase de China" |
| ManyChat IG: copy 25 (el activo) | igual | igual | Sí, activo | |
| ManyChat IG: copy 24 | igual | igual | Sí, activo | |
| ManyChat IG: copy 22 | igual | igual | Sí, activo | |
| ManyChat IG: copy 21 | igual | igual | Sí, activo | |
| ManyChat IG: copy 20 | igual | igual | Sí, activo | |
| ManyChat IG: copy 19 | igual | igual | Sí, activo | |
| ManyChat IG: copy 25 (otro con el mismo nombre) | igual | igual | Guardado | Estaba detenido y sigue detenido |
| ManyChat IG: copy 23 | igual | igual | Guardado | Estaba detenido y sigue detenido |
| Facebook: presentación de la página | `compraenfabricas.com/clase` | `compraenfabricas.com/fb` | Sí | Solo cambió el link; el resto del texto quedó igual |
| YouTube: enlace del canal "Clase gratis donde te enseño" | `compraenfabricas.com/` | `compraenfabricas.com/yt` | Sí | La descripción del canal no tiene link |
| Bio de Instagram | `compraenfabricas.com` | `compraenfabricas.com/ig` | Sí | Lo cambió el dueño desde el celular |

Los 9 flujos de ManyChat se volvieron a leer después de guardar y todos tienen el link correcto. Todos los links nuevos se abrieron y cargan la página de la clase.

## Pendiente

- **Facebook:** el dueño lo va a cambiar a mano. El sitio web de la página hoy es `compraenfabricas.com` (inicio); el link corto sería `compraenfabricas.com/fb`.
- **Bio de TikTok:** hoy es `compraenfabricas.com/` (inicio). En computadora no hay campo de sitio web; hay que cambiarlo desde la app a `compraenfabricas.com/tiktok`.
- **ManyChat "china - bienvenida v2" (WhatsApp):** tiene `/clase` sin UTM en un botón. No se tocó porque ya tenía cambios sin publicar de antes, y publicarlo también publicaría esos cambios. Falta decidir si se publica. Si sí, el link sería `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=organico&utm_campaign=organico&utm_content=manychat-china-bienvenida-v2`.

## Lo que no se cambió y por qué

- **ManyChat "WA-01 F1 Quiero mi lugar (clase 21nov)" y "WA-01-S1 Seguimiento quiere (clase 21nov)":** ya traían UTM propia (`utm_source=whatsapp`, `utm_medium=broadcast`, `utm_campaign=clase21nov_wa01` / `clase21nov_wa01s`). Se dejaron igual.
- **ManyChat "Ya_lo_tiene":** usa un bit.ly que lleva a Hotmart. No se toca.
- **ManyChat Facebook y Messenger:** no hay ningún flujo de comentarios de Facebook ni de Messenger que mande a la clase. Todos los de comentarios son de Instagram.
- **Facebook botón de acción:** la página no tiene.

## Algo a tener en cuenta

Los links cortos `/ig`, `/fb`, `/tiktok` y `/yt` redirigen a `/clase` con `utm_medium=bio` (no `organico`). `/wa` sí usa `utm_medium=organico`. Todos llevan `utm_campaign=organico`. Funcionan bien; si se quiere que todos digan `organico`, hay que cambiarlo en la configuración del sitio.
