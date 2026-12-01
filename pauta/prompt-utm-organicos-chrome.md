# Prompt: poner UTM en los links orgánicos (para Claude Code con Chrome)

> Copia todo lo de abajo en una sesión de Claude Code que tenga acceso a tu Chrome, con sesión iniciada en ManyChat, Instagram, Facebook (Meta Business Suite) y TikTok.

---

Necesito que entres desde mi Chrome (ya tengo sesión iniciada) y cambies los links que mandan a la clase de Compra en Fábricas para que lleven UTM. Así el sitio sabe de dónde viene cada venta. **Solo cambias links; nada más.**

## Qué link poner en cada lugar

Todos llevan a la página de la clase. **Regla:** si el link va **dentro de un botón** de ManyChat (la persona solo ve el texto del botón), usa el link largo con UTM. Si el link **se ve** (bio, perfil, texto de un mensaje), usa el **link corto** (`/ig`, `/fb`, `/tiktok`, `/yt`, `/wa`): por dentro lleva la misma UTM. Usa `utm_campaign=organico` en todos: es fijo y no hay que cambiarlo después de cada clase.

| Dónde | Link exacto |
|---|---|
| ManyChat: mensaje que se manda cuando alguien comenta en **Facebook** (CLASE, CHINA, etc.) | `https://compraenfabricas.com/clase?utm_source=facebook&utm_medium=organico&utm_campaign=organico&utm_content=manychat-comenta-fb` |
| ManyChat: mensaje que se manda cuando alguien comenta en **Instagram** | `https://compraenfabricas.com/clase?utm_source=instagram&utm_medium=organico&utm_campaign=organico&utm_content=manychat-comenta-ig` |
| ManyChat: cualquier flujo de **WhatsApp** que mande el link de la clase (por ejemplo `china-bienvenida-v2`) | `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=organico&utm_campaign=organico&utm_content=manychat-NOMBRE-DEL-FLUJO` |
| ManyChat: cualquier flujo de **Messenger** que mande el link de la clase | `https://compraenfabricas.com/clase?utm_source=messenger&utm_medium=organico&utm_campaign=organico&utm_content=manychat-NOMBRE-DEL-FLUJO` |
| **Bio de Instagram** (o el link de la bio, si hay varios) | `https://compraenfabricas.com/ig` (link corto; por dentro lleva la UTM) |
| **Página de Facebook**: sitio web del perfil y botón de acción, solo si hoy apuntan a /clase | `https://compraenfabricas.com/fb` |
| **Bio de TikTok** | `https://compraenfabricas.com/tiktok` |
| **Descripción del canal de YouTube** | `https://compraenfabricas.com/yt` |
| Cualquier mensaje de **WhatsApp** donde el link va **escrito en el texto** (no en un botón) | `https://compraenfabricas.com/wa` |

En `NOMBRE-DEL-FLUJO` pon el nombre del flujo en minúsculas, con guiones y sin acentos (ej. `manychat-china-bienvenida-v2`).

## Cómo hacerlo

1. **ManyChat → Automatizaciones.** Abre cada automatización y flujo que mande un link a `compraenfabricas.com/clase`, a `/curso-para-importar-de-china` o un link acortado que lleve ahí. Revisa también los botones de URL dentro de los mensajes.
2. En cada uno, cambia solo la URL del botón o del texto por la de la tabla según su canal (Facebook, Instagram, WhatsApp o Messenger).
3. Después de editar cada flujo, dale **Publicar** (Publish). Si no se publica, el cambio no aplica.
4. **Instagram:** Editar perfil → Enlaces → cambia el link de la clase.
5. **Facebook:** Meta Business Suite → Configuración de la página → sitio web y botón de acción. Cámbialos solo si hoy apuntan a /clase.
6. **TikTok:** Editar perfil → Sitio web, si existe la opción.
7. Al terminar, abre cada link nuevo una vez en una pestaña para confirmar que carga la página de la clase.

## Reglas (importante)

- **No cambies nada más:** ni textos de los mensajes, ni disparadores, ni palabras clave, ni etiquetas, ni condiciones, ni el orden de los pasos.
- **No mandes mensajes** a ningún contacto ni actives transmisiones (broadcasts).
- **No toques** links de Stripe (`buy.stripe.com`), Skool, joyería (`info.joyeria.shop`), Hotmart ni grupos de WhatsApp. Si un flujo manda directo a Stripe, **no lo cambies**: anótalo en el reporte.
- Si un link ya trae `?` con otros parámetros, avísame antes de cambiarlo.
- Si algo te pide pagar, aceptar términos, cambiar permisos o borrar algo, **detente y pregúntame**.
- Si no encuentras una opción, no la inventes: anótala como "no encontrada".

## Qué me entregas al final

Una tabla con una fila por cada link que tocaste o revisaste:

| Lugar (plataforma + nombre del flujo o perfil) | Link antes | Link después | ¿Publicado? | Notas |
|---|---|---|---|---|

Y una lista aparte de lo que **no** cambiaste y por qué: links a Stripe, links que ya tenían parámetros, opciones que no encontraste.
