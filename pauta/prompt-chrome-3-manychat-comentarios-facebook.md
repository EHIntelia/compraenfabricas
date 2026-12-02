# Prompt 3: respuesta automática a comentarios de Facebook en ManyChat (para Claude Code con Chrome)

> Córrelo **antes de publicar la campaña DIC12**. Copia lo de abajo en tu Claude Code con Chrome, con sesión iniciada en **ManyChat** y **Facebook**.

---

Necesito que desde mi Chrome (ya tengo sesión iniciada) crees en ManyChat una respuesta automática para cuando alguien comente en **Facebook**, igual a la que ya existe para Instagram. Hoy no hay ninguna para Facebook y vamos a pautar un video de Facebook en el que la gente comenta.

## 1 · Revisa primero la de Instagram (solo leer)
Abre en ManyChat la automatización activa de Instagram **"Auto-DM de links desde comentarios copy 25"**. Anota:
- las palabras clave que la disparan,
- la respuesta pública al comentario,
- el texto del mensaje privado y su botón,
- las etiquetas que pone.

**No la cambies.** Solo la vas a copiar.

## 2 · Crea la de Facebook
1. ManyChat → Automatización → **Nueva** → disparador **"Comentarios en publicación de Facebook"** (Facebook post comments).
2. Publicación: la de **Facebook** del reel "**Comprar en China no tiene por qué ser una apuesta**" (la de la historia del dinero prestado y "3 cosas que reviso antes de pagar", ~147 mil vistas).
   - Si ManyChat deja elegir **"cualquier publicación"** o agregar también los **anuncios** que usen esa publicación, actívalo. Así contesta también los comentarios del anuncio.
3. Palabras clave: **las mismas que la de Instagram**. Si no tiene palabras fijas, usa: `CHINA`, `CLASE`, `INFO`, `QUIERO` (que el comentario las **contenga**, sin distinguir mayúsculas).
4. **Respuesta pública** al comentario: la misma de Instagram. Si no hay, usa varias al azar, cortas y **sin link**:
   - "¡Listo! Te mandé la información por mensaje."
   - "Te escribí por mensaje privado, revisa tu bandeja."
   - "Ya te llegó la info por mensaje."
5. **Mensaje privado:** el mismo texto de Instagram, con el botón **"Clase de China"**, que abre esta URL exacta:
   `https://compraenfabricas.com/clase?utm_source=facebook&utm_medium=organico&utm_campaign=organico&utm_content=manychat-comenta-fb`
6. **Etiquetas:** las mismas que pone la de Instagram (por ejemplo `int_clase`). No inventes etiquetas nuevas.
7. Nombre: `FB · Auto-DM clase desde comentarios`.
8. Dale **Publicar** y actívala.

## 3 · Revisa Instagram para el anuncio
El anuncio también sale en Instagram. Revisa si la automatización activa de Instagram ("copy 25") contesta en **cualquier publicación** o solo en publicaciones específicas.
- Si es solo en específicas y deja agregar **anuncios**, avísame antes de cambiar nada.

## Reglas
- No cambies ni detengas ninguna automatización que ya exista.
- No toques el flujo de WhatsApp "china - bienvenida v2" (tiene cambios sin publicar de otra persona).
- No mandes mensajes a ningún contacto ni actives transmisiones (broadcasts).
- Si ManyChat pide pagar, cambiar de plan o dar permisos nuevos a Facebook, detente y pregúntame.

## Prueba
Si puedes, comenta "CHINA" en esa publicación de Facebook **desde mi perfil personal** (no desde la página) y confirma:
- que llega la respuesta pública,
- que llega el mensaje privado con el botón,
- que el botón abre la clase con la UTM.

Después borra ese comentario de prueba.

## Qué me entregas
- Palabras clave, respuesta pública, texto del mensaje, URL del botón y etiquetas de la automatización nueva.
- Si quedó activa y si la prueba funcionó.
- Si la de Instagram contesta en cualquier publicación o solo en algunas.
