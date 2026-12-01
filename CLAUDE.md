# Instrucciones para Claude en este repo

## Bitácora de trabajo en el panel (obligatorio)

Todo lo que se trabaje en este repo se documenta en la sección **Tareas** del panel de Eduardo Hernández, para que el equipo vea qué se hace hoy, qué se hizo en la semana y qué falta.

- Panel: proyecto de Lovable "Eduardo Hernández", `project_id` `31eb7ad3-327e-43ed-9449-1c7cda622ec0`. Se escribe con la herramienta `query_database` del conector de Lovable.
- Tabla `tareas`: `proyecto`, `titulo`, `descripcion`, `estado` (`pendiente` | `en_curso` | `hecha`), `area` (`contenido` | `seo` | `atencion` | `pauta` | `ventas` | `otro`), `prioridad` (`alta` | `media` | `baja`), `responsable`, `fecha_limite`, `recurrente`, `completada_at`.
- `proyecto`: `compra_en_china` para todo lo de Compra en Fábricas (blog, contenido, ventas de cajas); `eduardo_hernandez` para eduardohdz.com y la marca personal.

Cuándo escribir:
1. **Al empezar** una tarea: si ya existe en `tareas` (busca por título parecido), pásala a `en_curso`; si no, créala en `en_curso` con `responsable = 'Claude'`.
2. **Al terminar** (cuando queda hecha o publicada, no solo en borrador): pásala a `hecha`. Un trigger llena `completada_at` con la hora actual.
3. **Lo que quede pendiente** (datos que debe dar Eduardo, pasos que faltan, revisiones futuras): créalo como `pendiente`, con `responsable` (`Eduardo`, `Claude` o vacío) y `fecha_limite` si la hay.

Reglas:
- Títulos cortos y claros en español ("Blog: nota I (joyería de acero inoxidable) publicada"). Detalles en `descripcion`.
- No dupliques: antes de insertar, busca con `ilike` sobre `titulo`.
- No borres tareas de otras personas; no toques las recurrentes (WhatsApp, atender clientes, editar videos, SEO).
- Si el conector de Lovable no está disponible en la sesión, dilo al usuario al final en vez de omitirlo en silencio.

## Clientes atendidos en el panel (obligatorio)

Cada vez que se escriba o actualice un reporte en `atencion/AAAA-MM-DD.md`, hay que registrar también esos clientes en la tabla `atenciones` del panel. Si no, la tarjeta "Clientes atendidos" del panel sale vacía.

- Una fila por cliente: `tipo = 'cliente'`, `canal` (`whatsapp` | `messenger` | `instagram` | `tiktok` | `otro`), `nota` corta (empieza con `canal: …`), `registrado_por = 'Claude (reporte en el repo)'` y `created_at` del día del reporte en hora de México (ej. `timestamptz '2026-11-30 12:00-06'`).
- "WhatsApp contestados" se calcula solo con las filas de canal `whatsapp`: no insertes filas con `tipo = 'whatsapp'`.
- Antes de insertar, cuenta lo que ya hay de ese día por canal y agrega solo la diferencia, para no duplicar si el reporte se actualiza.

## Revisar el repo y actualizar el panel

Cuando pidan "revisa el repo", "qué pendientes se completaron" o "actualiza el panel", usa la skill `actualizar-panel` (`.claude/skills/actualizar-panel/`). Su script resume lo nuevo en pocas líneas para no gastar contexto, y la marca de la última revisión queda en el panel (`integraciones_log`, fuente `repo_sync`).
