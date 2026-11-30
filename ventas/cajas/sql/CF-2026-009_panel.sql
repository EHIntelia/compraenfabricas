-- Venta CF-2026-009 · Ricardo Ayala (cliente FRÍO) · Mochilas CH-M802 caja completa + 20 cámaras Q8
-- Ejecutado el 30-nov-2026 en Lovable Cloud del proyecto "Eduardo Hernández" (panel de eduardohernandez.com).
-- (Antes, ese mismo día, la base respondió 403 por un problema de acceso que ya se resolvió.)
-- Antes de correrlo: revisar las columnas de `cajas` y `ventas` (pueden haber cambiado) y si ya existe
-- una fila para CF-022 (Martín Castillo, CF-2026-008, que NO depositó: su orden queda cancelada).
-- Recordatorio: el trigger sync_caja_venta crea/reescribe la venta ligada (external_id = caja-<codigo>),
-- así que las notas de `ventas` se ajustan DESPUÉS de tocar `cajas`.

-- 1) Mochilas CH-M802: caja completa vendida (50 pzs × $157.365119 = $7,868.00)
insert into cajas (codigo, modelo, nombre, piezas, precio_mxn, estado, fecha_vendida, fecha_aproximada, notas)
values ('CF-022', 'CH-M802', 'CH-M802 Mochila Bluetooth con luz', 50, 7868.00, 'vendida', '2026-11-30 18:00:00+00', true,
  'Orden CF-2026-009 · Ricardo Ayala (cliente FRÍO). Caja completa a precio de catálogo. Martín Castillo (CF-2026-008) no depositó el apartado: cancelado.');

-- 2) Cámaras Q8: 20 de 40 piezas vendidas (20 × $614.107782 = $12,282.16). Quedan 20 disponibles.
insert into cajas (codigo, modelo, nombre, piezas, precio_mxn, estado, fecha_vendida, fecha_aproximada, notas)
values ('CF-008', 'Q8', 'Q8 Cámara deportiva (20 de 40 pzs)', 20, 12282.16, 'vendida', '2026-11-30 18:00:00+00', true,
  'Orden CF-2026-009 · Ricardo Ayala (cliente FRÍO). 20 pzs a precio de catálogo. Quedan 20 pzs disponibles ($12,282.16).');

-- 3) Después de los inserts: poner el cliente en las 2 ventas que crea el trigger
update ventas set cliente_nombre = 'Ricardo Ayala (cliente frío)'
  where external_id in ('caja-CF-022', 'caja-CF-008') and proyecto = 'compra_en_china';

-- 4) Tarea en el panel
insert into tareas (proyecto, titulo, descripcion, estado, area, prioridad, responsable) values
('compra_en_china', 'Venta CF-2026-009: Ricardo Ayala (cliente FRÍO) · mochilas CH-M802 + 20 cámaras Q8',
 'Caja completa de mochilas CH-M802 (50 pzs, $7,868.00) y 20 cámaras Q8 ($12,282.16). Total $20,150.16 a precio de catálogo. Quedan 20 Q8. Martín Castillo (CF-2026-008) no depositó: cancelado.',
 'hecha', 'ventas', 'alta', 'Claude');
