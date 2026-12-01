---
name: actualizar-panel
description: Revisa qué se hizo en el repo desde la última revisión y lo sube al panel de Eduardo Hernández (tareas hechas, pendientes nuevos y clientes atendidos de los reportes de atención). Úsala cuando pidan "revisa el repo", "qué pendientes se completaron", "actualiza el panel" o "sube lo del repo al panel".
---

# Actualizar el panel con lo del repo

Objetivo: dejar el panel al día gastando lo mínimo. No leas archivos completos ni el historial entero: el script ya resume todo.

Panel: proyecto de Lovable "Eduardo Hernández", `project_id` `31eb7ad3-327e-43ed-9449-1c7cda622ec0`, herramienta `query_database`. Si Lovable no está disponible, dilo y para.

## Pasos

1. **¿Desde cuándo?** Una sola consulta:
   ```sql
   select coalesce(max(created_at), now() - interval '2 days') at time zone 'UTC' as desde
   from integraciones_log where fuente = 'repo_sync' and ok;
   ```

2. **Qué hay de nuevo:** corre
   `bash .claude/skills/actualizar-panel/scripts/revisar-repo.sh "<desde>"`.
   Sale una lista corta: commits nuevos, tabla de totales de cada reporte de atención y ramas fuera de main. Abre un archivo solo si un commit no se entiende con su título.

3. **Qué ya tiene el panel:** una sola consulta, solo con títulos:
   ```sql
   select estado, titulo from tareas
   where estado <> 'hecha' or updated_at > '<desde>'::timestamptz - interval '1 day'
   order by estado, titulo;
   ```
   Las otras sesiones de Claude ya anotan su trabajo (por `CLAUDE.md`). No dupliques: compara por título parecido.

4. **Escribe todo en una sola consulta** (varias sentencias separadas por `;`):
   - Pendientes o en curso que el repo muestra terminados → `estado = 'hecha'`, con la evidencia en `descripcion`.
   - Trabajo terminado que no está en el panel → `insert` como `hecha`, con `completada_at` = fecha del commit en hora de México.
   - Pendientes nuevos que salgan de los commits o reportes → `insert` como `pendiente`.
   - **Clientes atendidos:** por cada reporte de atención, cuenta lo que ya hay ese día por canal y agrega solo la diferencia (reglas en `CLAUDE.md`, sección "Clientes atendidos en el panel"). Un cliente que sale en dos filas del reporte cuenta una vez.
   - Al final, la marca de revisión:
     ```sql
     insert into integraciones_log (fuente, tipo, evento, ok, mensaje, registros)
     values ('repo_sync','sync','sync_claude', true, '<resumen de una línea>', <n cambios>);
     ```

5. **Ramas fuera de main:** solo avísalo y pregunta si se unen. No las unas sin permiso explícito en ese mismo mensaje del usuario. Si dice que sí: une todo en `claude/eduardo-hernandez-panel-issue-qt1zpk` partiendo de `origin/main`, abre el PR con `gh api` y únelo con el número que regrese GitHub (nunca uno supuesto).

6. **Responde corto**, en español y sin tecnicismos:
   - qué se completó;
   - qué agregaste;
   - pendientes nuevos;
   - clientes del día;
   - ramas fuera de main.

## Qué no hacer
- No releas reportes de días que ya están cargados.
- No publiques nada en Lovable desde esta skill.
- No cambies tareas recurrentes (WhatsApp, atender clientes, editar videos, SEO).
