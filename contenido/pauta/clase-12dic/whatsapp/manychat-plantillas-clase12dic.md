# WhatsApp · Clase del 12 de diciembre · Plantillas para ManyChat

Dos plantillas de marketing, una por tipo de contacto. Vista previa interactiva (privada): https://claude.ai/artifact/EQqPMYHGvMsHvwz5PPgxAm

| | Gancho | Confianza |
|---|---|---|
| Para quién | C · nuevos (después del 20 nov) y D · base fría | A · checkout abandonado y B · interesados |
| Por qué | No conocen la clase: hay que hacer que lean | Ya recibieron WA-01 ("cualquier producto") y no compraron: su freno es la confianza |
| Imagen | `wa-clase12dic-header-gancho.jpg` | `wa-clase12dic-header-confianza.jpg` |
| UTM | `utm_content=wa-gancho` | `utm_content=wa-confianza` |

Las dos imágenes son 1080 × 1080 JPG (menos de 200 KB). Fuentes HTML en `src/`.

---

## Plantilla 1 · `clase12d_gancho`

- **Categoría:** Marketing · **Idioma:** Español (MEX)
- **Encabezado:** imagen `wa-clase12dic-header-gancho.jpg`
- **Variable {{1}}:** nombre de pila (ejemplo para Meta: `Ana`; valor de respaldo vacío)

**Cuerpo:**
```
Hola {{1}} 👋

Una pieza de joyería de acero te cuesta unos *$25* ya puesta en México… y aquí se vende *al triple o más*.

Y como ese hay miles de productos que puedes traer directo de fábrica en China. No es tan difícil como parece.

Este *sábado 12 de diciembre a las 11 am (CDMX)* Eduardo da una clase en vivo. Te enseña cómo hacerlo y ahí mismo le puedes preguntar por el producto que te interesa, para saber si se puede traer de China y si te conviene.

$990, con grabación y 5 proveedores de regalo.
```

**Pie:** `Si ya tienes tu lugar, ignora este mensaje.`

**Botones:**
1. Visitar sitio web · `Apartar mi lugar` · `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=broadcast&utm_campaign=clase12d&utm_content=wa-gancho`
2. Respuesta rápida · `Quiero más info`
3. Respuesta rápida · `No me interesa`

**Al tocar "Quiero más info":** etiqueta `wa12d_quiere` + avisar al equipo + este mensaje (con botón "Apartar mi lugar" al mismo link):
```
¡Va! Esto incluye tu lugar:

✅ Cómo saber si es fábrica de verdad
✅ Cómo pagar sin arriesgar tu dinero
✅ Cómo traer tu mercancía a México
✅ Le preguntas en vivo a Eduardo por tu producto
🎁 Grabación, material y 5 proveedores de regalo

Es pago único de $990 MXN con tarjeta y en cuanto pagas te sale el link del grupo de la clase.

Si tienes una duda, escríbela aquí y alguien del equipo te contesta.
```

**Al tocar "No me interesa":** etiqueta `wa12d_no` + este mensaje:
```
Entendido, no te volveremos a mandar promociones de la clase. Si cambias de opinión, escríbenos aquí. 🙌
```

---

## Plantilla 2 · `clase12d_confianza`

- **Categoría:** Marketing · **Idioma:** Español (MEX)
- **Encabezado:** imagen `wa-clase12dic-header-confianza.jpg`
- **Variable {{1}}:** nombre de pila (ejemplo: `Ana`; respaldo vacío)

**Cuerpo:**
```
Hola {{1}} 👋

Hace unos días te interesó la clase de Eduardo. Si te quedaste con la duda de "¿esto es verdad?", es normal: es tu dinero.

Eduardo lleva más de 26 años comprando directo en fábricas de China, tiene 5 negocios propios y ha pasado por 2 bancarrotas. Por eso enseña a revisar a un proveedor *antes* de pagarle.

La clase en vivo es este *sábado 12 de diciembre a las 11 am (CDMX)*. Le haces tus preguntas ahí mismo y te quedas con la grabación.

$990 MXN, pago seguro con tarjeta. Incluye 5 proveedores de regalo.
```

**Pie:** `Si ya tienes tu lugar, ignora este mensaje.`

**Botones:**
1. Visitar sitio web · `Apartar mi lugar` · `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=broadcast&utm_campaign=clase12d&utm_content=wa-confianza`
2. Respuesta rápida · `Tengo una duda`
3. Respuesta rápida · `No me interesa`

**Al tocar "Tengo una duda":** etiqueta `wa12d_duda` + avisar al equipo (contestar a mano en menos de 2 horas) + este mensaje (con botón "Apartar mi lugar" al mismo link):
```
Claro, escríbenos tu duda aquí y alguien del equipo de Eduardo te contesta en un rato. No es un robot. 🙂

Si ya quieres apartar tu lugar, toca el botón.
```

**Al tocar "No me interesa":** etiqueta `wa12d_no` + el mismo mensaje de la plantilla 1.

---

## Envíos (ajustado: las plantillas aún no están aprobadas el 8 dic)

| Día | Hora | Plantilla | Segmento | Etiqueta |
|---|---|---|---|---|
| Mié 9 dic | 8 pm | Gancho | C · nuevos (~116) | `wa12d_env_C` |
| Mié 9 dic | 8 pm | Gancho | D1 · 200 más recientes de la base fría | `wa12d_env_D1` |
| Jue 10 dic | 8 pm | Confianza | A · checkout abandonado (~31) | `wa12d_env_A` |
| Jue 10 dic | 8 pm | Confianza | B · interesados (~90) | `wa12d_env_B` |
| Jue 10 dic | 8 pm | Gancho | D2, solo si D1 pasó la prueba | `wa12d_env_D2` |
| Vie 11 dic | 7 pm | Mensaje libre | Quien tocó "Quiero más info" o "Tengo una duda" y no pagó (ventana de 24 h) | `wa12d_recordatorio` |
| Sáb 12 dic | 9 am | Mensaje libre | Quien tocó un botón el 11 dic: "Hoy a las 11, aún puedes entrar" | — |

**Prueba de D1 para seguir con D2:** lectura ≥ 50 %, calidad del número en verde en WhatsApp Manager y ≤ 3 respuestas de "no me escriban".

**Excluir de todos:** compradores de la clase (`compro_clase_21nov`, `compro_clase_12dic`, lista de Stripe), `wa21_no`, `excluir_campanas`, `excluir_equipo`.

**Antes de enviar:**
- Apagar la bienvenida automática (`china-bienvenida-v2`) para quien tenga `wa12d_env_*`.
- Recargar el monedero de ManyChat (≈ USD 40 para diciembre).
- Mandar una prueba a tu propio WhatsApp de cada plantilla y revisar cómo recorta la imagen.

**Después:** registrar en el panel la campaña `WA-12D` (`campanas`, `campana_segmentos`, cortes a las 24 h, el día de la clase y 2 días después), con el mismo cruce Stripe ↔ ManyChat de WA-01.
