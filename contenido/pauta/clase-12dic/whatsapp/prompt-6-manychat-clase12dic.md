# Prompt 6: montar en ManyChat las plantillas de WhatsApp de la clase del 12 de diciembre

> Para un Claude Code con acceso a Chrome (sesión de ManyChat abierta). Pégalo completo.

---

Necesito que montes en **ManyChat** (canal WhatsApp de la cuenta "Compra en Fábricas de China") dos plantillas de marketing para la **clase en vivo del sábado 12 de diciembre de 2026, 11:00 am (hora CDMX), $990 MXN**, con sus respuestas automáticas, etiquetas y envíos programados. Usa mi Chrome, donde ya tengo la sesión de ManyChat abierta.

## Reglas (no te las saltes)

1. **No envíes ningún broadcast a contactos sin que yo lo confirme en el chat.** Puedes crear, guardar, mandar plantillas a aprobación de Meta y dejar envíos *programados en borrador*; antes de activar o programar un envío real, me muestras el resumen (plantilla, segmento, número de contactos, fecha y hora) y esperas mi "sí".
2. **No cambies textos, precios, fechas ni links.** Cópialos exactamente como están abajo (incluidos emojis, asteriscos y saltos de línea). Si ManyChat o Meta rechaza algo, me dices qué y me propones el cambio mínimo antes de hacerlo.
3. **No borres ni edites** plantillas, flujos, secuencias o etiquetas que ya existan, salvo apagar temporalmente la bienvenida automática como se indica abajo (y me avisas).
4. No metas datos de pago, contraseñas ni nada sensible en ningún lado. Si ManyChat pide pagar o recargar saldo, te detienes y me avisas.
5. Antes de hacer clic en algo que gaste dinero o mande mensajes, pregunta.
6. Al terminar, me das un resumen con lo que quedó hecho, lo que está pendiente de aprobación y los links/nombres de cada cosa en ManyChat.

## Material

- **Vista previa interactiva (privada, para ver cómo debe quedar):** https://claude.ai/artifact/EQqPMYHGvMsHvwz5PPgxAm
  Arriba eliges la plantilla ("Gancho · grupos C y D" o "Confianza · grupos A y B"); ahí ves el celular con la imagen, el texto, los botones y lo que contesta cada botón. Si necesitas las imágenes desde ahí: plantilla Gancho → diseño **"A2 · Etiquetas, menos texto"**; plantilla Confianza → diseño **"1 · Su historia"**; formato **Cuadrada 1:1**; botón **"Descargar imagen"**.
- **Imágenes (1080 × 1080 JPG, menos de 200 KB)** en el repo `EHIntelia/compraenfabricas`, rama `claude/youthful-davinci-r5xzro`, carpeta `contenido/pauta/clase-12dic/whatsapp/`:
  - `wa-clase12dic-header-gancho.jpg` (título "Trae de China ese producto que tanto quieres. Yo te enseño cómo." con dos etiquetas: "Te cuesta $25" y "Lo vendes en $75 o más")
  - `wa-clase12dic-header-confianza.jpg` (foto de Eduardo con "Quebró 2 veces importando. Hoy tiene 5 negocios.")
  Para tenerlas en la compu: `git fetch origin claude/youthful-davinci-r5xzro && git checkout claude/youthful-davinci-r5xzro` dentro de la carpeta del repo.
- **Guía de referencia** en esa misma carpeta: `manychat-plantillas-clase12dic.md` (mismo contenido que este prompt).

---

## Paso 1 · Crear la plantilla `clase12d_gancho`

En ManyChat: Configuración → WhatsApp → Plantillas de mensaje (Message Templates) → Nueva plantilla.

- **Nombre:** `clase12d_gancho`
- **Categoría:** Marketing
- **Idioma:** Español (MEX) / Spanish (Mexico)
- **Encabezado:** Imagen → sube `wa-clase12dic-header-gancho.jpg`
- **Cuerpo** (la variable `{{1}}` es el nombre de pila; en ManyChat se conecta al campo **First Name**; valor de ejemplo para Meta: `Ana`; valor de respaldo: vacío):

```
Hola {{1}} 👋

Una pieza de joyería de acero te cuesta unos *$25* ya puesta en México… y aquí se vende *al triple o más*.

Y como ese hay miles de productos que puedes traer directo de fábrica en China. No es tan difícil como parece.

Este *sábado 12 de diciembre a las 11 am (CDMX)* Eduardo da una clase en vivo. Te enseña cómo hacerlo y ahí mismo le puedes preguntar por el producto que te interesa, para saber si se puede traer de China y si te conviene.

$990, con grabación y 5 proveedores de regalo.
```

- **Pie de página:**
```
Si ya tienes tu lugar, ignora este mensaje.
```

- **Botones** (en este orden):
  1. **Visitar sitio web** · texto `Apartar mi lugar` · URL estática:
     `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=broadcast&utm_campaign=clase12d&utm_content=wa-gancho`
  2. **Respuesta rápida** · `Quiero más info`
  3. **Respuesta rápida** · `No me interesa`

Mándala a aprobación.

### Respuestas de los botones de `clase12d_gancho`

**"Quiero más info"** → acciones: agregar etiqueta `wa12d_quiere`; **notificar al equipo** (Notify Admins / notificación a los admins de la cuenta: "Quiere más info de la clase 12 dic: contestar a mano en menos de 2 horas"); enviar este mensaje con un botón de link `Apartar mi lugar` a la misma URL de `wa-gancho`:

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

**"No me interesa"** → acciones: agregar etiqueta `wa12d_no`; enviar:

```
Entendido, no te volveremos a mandar promociones de la clase. Si cambias de opinión, escríbenos aquí. 🙌
```

---

## Paso 2 · Crear la plantilla `clase12d_confianza`

- **Nombre:** `clase12d_confianza`
- **Categoría:** Marketing
- **Idioma:** Español (MEX)
- **Encabezado:** Imagen → sube `wa-clase12dic-header-confianza.jpg`
- **Cuerpo** (`{{1}}` = First Name, ejemplo `Ana`, respaldo vacío):

```
Hola {{1}} 👋

Hace unos días te interesó la clase de Eduardo. Si te quedaste con la duda de "¿esto es verdad?", es normal: es tu dinero.

Eduardo lleva más de 26 años comprando directo en fábricas de China, tiene 5 negocios propios y ha pasado por 2 bancarrotas. Por eso enseña a revisar a un proveedor *antes* de pagarle.

La clase en vivo es este *sábado 12 de diciembre a las 11 am (CDMX)*. Le haces tus preguntas ahí mismo y te quedas con la grabación.

$990 MXN, pago seguro con tarjeta. Incluye 5 proveedores de regalo.
```

- **Pie de página:**
```
Si ya tienes tu lugar, ignora este mensaje.
```

- **Botones:**
  1. **Visitar sitio web** · `Apartar mi lugar` · URL estática:
     `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=broadcast&utm_campaign=clase12d&utm_content=wa-confianza`
  2. **Respuesta rápida** · `Tengo una duda`
  3. **Respuesta rápida** · `No me interesa`

Mándala a aprobación.

### Respuestas de los botones de `clase12d_confianza`

**"Tengo una duda"** → agregar etiqueta `wa12d_duda`; **notificar al equipo** ("Tiene una duda de la clase 12 dic: contestar a mano en menos de 2 horas"); enviar este mensaje con un botón de link `Apartar mi lugar` a la URL de `wa-confianza`:

```
Claro, escríbenos tu duda aquí y alguien del equipo de Eduardo te contesta en un rato. No es un robot. 🙂

Si ya quieres apartar tu lugar, toca el botón.
```

**"No me interesa"** → agregar etiqueta `wa12d_no`; enviar el mismo mensaje de "No me interesa" del paso 1.

---

## Paso 3 · Etiquetas

Crea las que no existan (no dupliques; revisa primero si ya están):
`wa12d_env_C`, `wa12d_env_D1`, `wa12d_env_D2`, `wa12d_env_A`, `wa12d_env_B`, `wa12d_quiere`, `wa12d_duda`, `wa12d_no`, `wa12d_recordatorio`, `compro_clase_12dic`.

## Paso 4 · Segmentos (condiciones exactas)

**Excluir de TODOS:** tiene `compro_clase_21nov` **o** `compro_clase_12dic` **o** `comprador_clase` **o** `wa21_no` **o** `wa12d_no` **o** `excluir_campanas` **o** `excluir_equipo`. Además, todos deben tener **WhatsApp activo (opt-in)**.

| Segmento | Condición | Tamaño aprox. | Plantilla |
|---|---|---:|---|
| **A · Checkout abandonado** | tiene `clic_pago_clase` **o** `wa21_quiere` | ~31 | `clase12d_confianza` |
| **B · Interesados** | tiene `int_clase` y **no** tiene `clic_pago_clase` | ~90 | `clase12d_confianza` |
| **C · Nuevos** | contacto creado **después del 20 nov 2026** y sin ninguna etiqueta `wa21_*` | ~116 | `clase12d_gancho` |
| **D1 · Base fría (prueba)** | no está en A, B ni C; los **200 más recientes** por fecha de alta | 200 | `clase12d_gancho` |
| **D2 · Base fría** | los siguientes ~200 por fecha de alta, sin `wa12d_env_D1` | ~200 | `clase12d_gancho` (solo si D1 pasa la prueba) |

Dime cuántos contactos sale en cada segmento. Si alguno es muy distinto al tamaño aproximado, avísame antes de seguir.

## Paso 5 · Antes de cualquier envío

1. **Bienvenida automática:** en el disparador de `china-bienvenida-v2`, agrega la condición "no tiene etiqueta que empiece con `wa12d_env`" (o la equivalente que ManyChat permita) para que no le salte la bienvenida a quien conteste la campaña. Si no se puede filtrar, avísame; no la apagues para todos sin preguntarme.
2. **Saldo:** revisa el saldo de WhatsApp en ManyChat. Se necesitan ~USD 40 para todos los envíos de diciembre (USD 0.046 por plantilla). Si no alcanza, me avisas; no recargues tú.
3. **Prueba:** cuando las dos plantillas estén **aprobadas**, envía cada una solo a mi número (el contacto de Eduardo Hernández en ManyChat) y me pides que revise en mi teléfono la imagen, el texto y los 3 botones.

## Paso 6 · Calendario (programar solo cuando yo confirme)

Cada broadcast, al enviarse, debe agregar su etiqueta `wa12d_env_*` a los contactos.

| Día | Hora (CDMX) | Plantilla | Segmento | Etiqueta al enviar |
|---|---|---|---|---|
| Mié 9 dic | 8:00 pm | `clase12d_gancho` | C | `wa12d_env_C` |
| Mié 9 dic | 8:00 pm | `clase12d_gancho` | D1 (200) | `wa12d_env_D1` |
| Jue 10 dic | 8:00 pm | `clase12d_confianza` | A | `wa12d_env_A` |
| Jue 10 dic | 8:00 pm | `clase12d_confianza` | B | `wa12d_env_B` |
| Jue 10 dic | 8:00 pm | `clase12d_gancho` | D2, **solo si D1 pasó** | `wa12d_env_D2` |

**Prueba de D1 para mandar D2** (revísala el jueves a mediodía): tasa de lectura ≥ 50 %, la calidad del número sigue en **verde** en WhatsApp Manager y ≤ 3 respuestas de "no me escriban". Si no pasa, D2 no se manda.

Si las plantillas no quedan aprobadas a tiempo para el miércoles, recorre todo un día y avísame.

**Límites:** máximo 250 conversaciones iniciadas por la empresa cada 24 horas; ningún contacto debe recibir más de 2 plantillas de esta clase.

## Paso 7 · Mensajes libres de seguimiento (no son plantilla; solo a quien tenga la ventana de 24 h abierta)

Prepáralos como mensajes guardados o flujos, **sin enviarlos**:

- **Vie 11 dic, 7 pm** → a quien tenga `wa12d_quiere` o `wa12d_duda` y no tenga `compro_clase_12dic` (etiqueta `wa12d_recordatorio`):
```
Mañana a las 11 am (CDMX) es la clase en vivo con Eduardo. Si quieres tu lugar, aquí está el link. Si ya pagaste, ¡te vemos mañana!
```
  con botón `Apartar mi lugar` a `https://compraenfabricas.com/clase?utm_source=whatsapp&utm_medium=broadcast&utm_campaign=clase12d&utm_content=wa-recordatorio`

- **Sáb 12 dic, 9 am** → a quien tocó un botón el 11 dic y no compró:
```
Hoy a las 11 am (CDMX) es la clase en vivo con Eduardo. Si todavía quieres entrar, aquí está el link. Queda grabada.
```
  con el mismo botón.

## Paso 8 · Al terminar

Dame un resumen con:
- Estado de cada plantilla (en revisión / aprobada / rechazada y motivo).
- Las respuestas de los botones y qué etiqueta pone cada una.
- Los segmentos con su número de contactos.
- Los envíos programados (o en borrador esperando mi confirmación).
- Lo que quedó pendiente o no se pudo hacer.

Si en tu sesión tienes el conector de Lovable, registra el avance en el panel de Eduardo (proyecto `31eb7ad3-327e-43ed-9449-1c7cda622ec0`, tabla `tareas`, `proyecto = 'compra_en_china'`): pasa a `en_curso` y luego a `hecha` la tarea "ManyChat: montar plantillas clase12d_gancho y clase12d_confianza", y "WhatsApp: mandar a aprobación las plantillas de DIC" cuando estén enviadas a aprobación. Crea como `pendiente` lo que falte. Si no tienes el conector, dímelo al final.
