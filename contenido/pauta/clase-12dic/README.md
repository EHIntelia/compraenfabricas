# Piezas gráficas · Campaña DIC (clase del sábado 12 dic 2026, 11 am CDMX)

Conjunto caliente: video #1 + estáticos 3A y 3B + carrusel (decidido el 1 dic; el 3C pasó a ser el carrusel).

Fichas y textos: [`pauta/estrategia-meta-whatsapp-clase-12dic-9ene.md`](../../../pauta/estrategia-meta-whatsapp-clase-12dic-9ene.md), sección 8.
Vista rápida de todas: `hoja-de-contacto-dic.jpg`.

| Archivo (`png/dic/`) | Uso | Medida |
|---|---|---|
| `meta-caliente-3A-feed` / `-story` | Meta, conjunto caliente, estático 3A (confianza: 26 años, 2 bancarrotas) | 1080×1350 / 1080×1920 |
| `meta-caliente-3B-feed` / `-story` | Meta, caliente, 3B (fecha: "la próxima es hasta enero") | 1080×1350 / 1080×1920 |
| `meta-caliente-carrusel-1` … `-6` | Meta, caliente, carrusel `DIC-CA-C` "Todo lo que incluye tu lugar" (portada, clase en vivo, grabación, plantillas, 5 proveedores, cierre) | 1080×1080 c/u |
| `video-tarjeta-final-1` | Últimos 3–4 s del reel #1 | 1080×1920 |
| `video-letrero` | Letrero fijo arriba en los reels (fondo transparente) | 1080×200 |
| `wa-plantilla-A` … `D` | Imagen de encabezado de cada plantilla de WhatsApp | 1080×1080 |
| `wa-manana`, `wa-hoy` | Recordatorio del día anterior y del día de la clase | 1080×1080 |
| `estado-faltan-3-dias` | Estado de WhatsApp / historia orgánica | 1080×1920 |

Historias: lo importante queda fuera del 14 % de arriba y el 20 % de abajo (zona de la interfaz de Meta).

## Cómo regenerar o sacar la versión de enero

```bash
python3 generar.py dic      # o: ene
node render.js src/dic png/dic
```

Las fechas viven en `FECHAS` dentro de `generar.py`. La versión de enero cambia "Este sábado 12 dic" por "Sábado 16 ene" y en 3B "La próxima es hasta enero." por "Empieza el año con un plan.". Fuente: Arial (en Linux se renderiza con Liberation Sans, misma métrica). Marca: solo naranjas (`#F97316 → #EA580C`), texto `#1A1A1A`, fondo crema `#FFF8F5`.
