# Ventas de cajas

Registro de cada caja vendida: acuerdo de compra (PDF), ficha de la venta y el SQL con que se cargó al panel de eduardohernandez.com.

**Cómo se marca una caja como vendida**
1. compraenfabricas.com → Lovable "China Direct Connect" → `src/lib/cajas.ts`: agregar `vendida: true` a la caja (por su `code` CF-0xx del catálogo) y publicar.
2. Panel de eduardohernandez.com → Lovable "Eduardo Hernández" → insertar la caja en `cajas` con estado `vendida`. El trigger `sync_caja_venta` crea solo la venta en `ventas` (`external_id = caja-<code>`, transferencia, pagada) y la liga. Después, si hace falta, actualizar en `ventas` el cliente y las notas (el trigger reescribe las notas cada vez que cambia la fila de `cajas`).
3. Aquí: copiar el PDF, crear la ficha y guardar el SQL.

| Fecha | Orden | Caja | Cliente | Piezas | Monto mercancía | Ficha |
|---|---|---|---|---|---|---|
| 18-nov-2026 | CF-2026-007 | CF-038 YJ12 Lentes Bluetooth | Rocío Ríos (Zacatecas) | 93 | $17,847.63 (+ $778.56 DHL, opción A) | [ver](./CF-2026-007_YJ12_Rocio_Rios.md) |
| 27-nov-2026 | ~~CF-2026-008~~ **CANCELADA** | CF-022 CH-M802 Mochila Bluetooth | Martín Castillo (San Luis Potosí) | 10 | No depositó el apartado de $315: no apartó. La caja se vendió completa en CF-2026-009 | [nota de compra](./Nota_de_Compra_CF-2026-008_Martin_Castillo.pdf) |
| 30-nov-2026 | CF-2026-009 | CF-022 CH-M802 Mochila Bluetooth (caja completa) + CF-008 Q8 Cámara deportiva (20 de 40) | Ricardo Ayala · **cliente FRÍO** | 50 + 20 | $7,868.00 + $12,282.16 = **$20,150.16** (precio de catálogo). Quedan 20 Q8 | [ver](./CF-2026-009_Ricardo_Ayala.md) |
| 3-dic-2026 | CF-2026-010 | CF-008 Q8 Cámara deportiva (2 pzs) + SAG20 lentes deportivos Bluetooth (30 pzs) | Jorge Ruiz · **venta FRÍA** | 2 + 30 | 2 × $532 + 30 × $240 = **$8,264** | — |
| 3-dic-2026 | CF-2026-011 | CF-018 D8 Dashcam (10 de 100) + SAG20 lentes deportivos (10 pzs) | Fermín Trejo · **venta FRÍA** | 10 + 10 | D8: 10 × $337.76 = $3,377.59 (catálogo). Lentes: **[PENDIENTE: precio]** | — |
| 7-dic-2026 | CF-2026-012 | CF-018 D8 Dashcam (89 pzs; la caja queda vendida completa, 1 pieza se dio de muestra) | Daniel Martínez · **venta FRÍA** | 89 | 89 × $300 = **$26,700** | — |
| 7-dic-2026 | CF-2026-013 | SAG20 lentes deportivos Bluetooth (60 pzs, resto de la caja de 100) | Sergio Hinojosa · **venta CALIENTE** | 60 | 60 × $243 = **$14,580** | — |

**Ventas frías y calientes:** desde el 3-dic-2026 el panel marca cada venta como fría o caliente (campo `ventas.temperatura`). Regla (8-dic-2026): **toda venta con acuerdo de compra es fría**, salvo la de Sergio Hinojosa.
- **Frías (con acuerdo):** CF-2026-003 Carlos Guerrero (YSF-501) · CF-2026-005 cliente ···1743 (RM28 + D14) · CF-2026-006 Hugo Limas (walkie-talkie, CH-M814, SAG11, S2 Max) · CF-2026-007 Rocío Ríos (YJ12) · CF-2026-009 Ricardo Ayala (CH-M802 + Q8) · CF-2026-010 Jorge Ruiz · CF-2026-011 Fermín Trejo · CF-2026-012 Daniel Martínez. CF-2026-008 (Martín Castillo) quedó cancelada.
- **Frías (sin acuerdo):** todas las ventas de la clase, proveedores, validación de proveedor, ADN de tu negocio y Skool.
- **Calientes:** CF-2026-013 Sergio Hinojosa (SAG20) y las cajas sin acuerdo: BW11s, TK30, X90, R36S, G28, DJ05, BR-016, BR-018, F2, YSF-502, K9, 5in1, W11 Pro, ZP1, S100, F51 y WK104.
- Acuerdos y recibos: en Drive, una carpeta por cliente ("Carlos Guerrero CF-2026-003", "Hugo Limas CF-2026-006", etc.).
