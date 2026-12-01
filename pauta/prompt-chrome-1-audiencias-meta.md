# Prompt 1 de 2: audiencias de Meta para la campaña DIC (para Claude Code con Chrome)

> Copia todo lo de abajo en tu Claude Code con Chrome, con sesión iniciada en **ManyChat**, **Stripe** y **Meta (Administrador de anuncios)**. Hazlo hoy: las audiencias de lista tardan unas horas en llenarse.

---

Necesito que desde mi Chrome (ya tengo sesión iniciada) prepares las audiencias de Meta para la campaña de la clase del sábado 12 de diciembre de Compra en Fábricas. Son 3 partes: exportar contactos de ManyChat, exportar compradores de Stripe y crear las audiencias en Meta. **No crees campañas ni anuncios: solo audiencias.**

## Parte 1 · Exportar contactos de WhatsApp de ManyChat
1. ManyChat → **Contacts** (Contactos).
2. Filtra los contactos que tengan **WhatsApp activo** (suscritos u opt-in de WhatsApp). Deberían ser unos 5,988.
3. **Export** (Exportar) a CSV con estas columnas: nombre, teléfono de WhatsApp, correo (si existe).
4. Guarda el archivo en Descargas como `manychat-whatsapp.csv`.

## Parte 2 · Exportar compradores de la clase de Stripe
1. Stripe → **Pagos** (Payments).
2. Filtra: estado **Exitoso** y monto **$990.00 MXN**. Si deja filtrar por Payment Link, usa el link `buy.stripe.com/9B69AMg9m1wPdmQdai6Zy01`.
3. **Exportar** a CSV con correo y teléfono del cliente.
4. Guarda el archivo en Descargas como `stripe-compradores-clase.csv`.

## Parte 3 · Crear las audiencias en Meta
Administrador de anuncios → menú → **Audiencias** → **Crear audiencia** → **Audiencia personalizada**. Crea estas, con el nombre exacto:

| Nombre | Fuente | Configuración |
|---|---|---|
| `CF · Lista WhatsApp ManyChat` | Lista de clientes | Subir `manychat-whatsapp.csv`. Mapear teléfono (país México, +52) y correo. |
| `CF · Compradores clase` | Lista de clientes | Subir `stripe-compradores-clase.csv`. Mapear correo y teléfono. |
| `CF · Interacción Facebook 365d` | Página de Facebook | Página "Compra en Fábricas de China" · Todas las personas que interactuaron · 365 días |
| `CF · Interacción Instagram 365d` | Cuenta profesional de Instagram | Todas las personas que interactuaron · 365 días |
| `CF · Video 50% 365d` | Video | Personas que vieron al menos el 50 % · todos los videos de la página y de Instagram · 365 días |
| `CF · Mensajes 365d` | Página de Facebook | Personas que enviaron un mensaje a la página · 365 días |
| `CF · Visitantes sitio 180d` | Sitio web (Pixel "Compra en fabricas" 2025163421539121) | Todos los visitantes · 180 días |
| `CF · Visitantes clase 90d` | Sitio web (mismo Pixel) | Personas que visitaron páginas cuya URL **contiene** `/clase` · 90 días |
| `CF · Compra Pixel 180d` | Sitio web (mismo Pixel) | Evento **Purchase** · 180 días (puede quedar vacía por ahora; es normal) |

Si alguna fuente no aparece (por ejemplo, "Mensajes"), no la inventes: anótala como "no disponible".

## Reglas (importante)
- **Si Meta te pide aceptar los Términos de audiencias personalizadas o de listas de clientes, detente y pregúntame.** Yo los acepto.
- No crees campañas, conjuntos ni anuncios. No borres ni cambies audiencias que ya existan.
- No subas los archivos a ningún otro lado que no sea Meta.
- **Al terminar, borra de Descargas** `manychat-whatsapp.csv` y `stripe-compradores-clase.csv`: tienen datos personales de clientes.
- Si algo te pide pagar, cambiar permisos o verificar la cuenta, detente y pregúntame.

## Qué me entregas
Una tabla con cada audiencia: nombre, si se creó, tamaño estimado que muestra Meta (o "llenándose") y notas. Además: cuántos contactos traía cada CSV y la confirmación de que borraste los dos archivos.
