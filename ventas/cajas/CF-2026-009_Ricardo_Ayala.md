# Venta CF-2026-009 · Mochilas CH-M802 (caja completa) + 20 cámaras Q8

**Estado:** VENDIDA · registrada el 30 de noviembre de 2026
**Cliente:** Ricardo Ayala · **cliente FRÍO** ⚠️

> **Ricardo es un cliente frío.** Hay que tenerlo presente en el seguimiento y al medir de dónde vienen las ventas.

## Pedido

| Caja del catálogo | Piezas | Precio por pieza (catálogo) | Monto |
|---|---:|---:|---:|
| CF-022 · CH-M802 Mochila Bluetooth con luz (caja completa) | 50 | $157.37 | **$7,868.00** |
| CF-008 · Q8 Cámara deportiva (20 de 40) | 20 | $614.11 | **$12,282.16** |
| **Total mercancía** | **70** | | **$20,150.16** |

- Se respetó el precio por pieza del catálogo.
- La caja de mochilas se va completa: **Martín Castillo (CF-2026-008) no depositó el apartado**, así que no apartó sus 10 piezas y su orden queda cancelada.
- De la caja de cámaras Q8 **quedan 20 piezas disponibles** (antes 40): 20 × $614.11 = **$12,282.16**.
- Envío y forma de pago: **[PENDIENTE: confirmar]**.

## Qué cambia en el inventario

| Caja | Antes | Ahora |
|---|---|---|
| CF-022 CH-M802 Mochila | 50 pzs disponibles (10 "apartadas" por Martín) | **VENDIDA** |
| CF-008 Q8 Cámara deportiva | 40 pzs · $24,564 | **20 pzs · $12,282.16** |

## Dónde falta registrarlo

| Sistema | Estado |
|---|---|
| **Repo** | Hecho: esta ficha, la tabla de `README.md` y los creativos (`contenido/creativos-cajas-disponibles/generar.py`: CH-M802 como vendida y Q8 con 20 piezas). |
| **Panel de eduardohernandez.com** (Lovable "Eduardo Hernández") | **Hecho el 30 nov.** Tabla `cajas`: CF-022 (50 pzs, $7,868.00) y CF-008 (20 pzs, $12,282.16), estado `vendida`. El trigger creó las ventas `caja-CF-022` y `caja-CF-008` (pagadas), con cliente "Ricardo Ayala (cliente frío)". SQL en [`sql/CF-2026-009_panel.sql`](./sql/CF-2026-009_panel.sql). Las tareas de Martín Castillo quedaron como canceladas. |
| **compraenfabricas.com** (Lovable "China Direct Connect", `src/lib/cajas.ts`) | **Pendiente:** marcar CF-022 como `vendida: true` y cambiar CF-008 a 20 piezas / $12,282.16. |
| **Facebook Marketplace** | **Pendiente:** quitar la caja y el paquete de 10 de la mochila CH-M802, y actualizar la Q8 a 20 piezas. |
