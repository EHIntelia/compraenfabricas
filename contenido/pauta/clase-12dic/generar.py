"""Genera las piezas gráficas de la campaña DIC (clase del sábado 12 dic 2026).

Uso:  python3 generar.py [dic|ene]   → escribe src/<fecha>/*.html
Luego: node render.js src/<fecha> png/<fecha>

Todas las variables de fecha están en FECHAS: para la versión de enero solo
se cambia la clave (ver estrategia, sección 8: {FECHA_LARGA}, {FECHA_CORTA},
{RELATIVO}, {HORA}). Marca: solo naranjas, texto #1A1A1A, fondo crema.
"""
import os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DS = os.path.abspath(os.path.join(ROOT, "../../../design-system/artefacto/assets"))
LOGO = f"file://{DS}/logo-horizontal.png"
ICONO = f"file://{DS}/icono.png"
FOTO_EXT = f"file://{DS}/photos/eduardo-exterior.jpg"
FOTO_INT = f"file://{DS}/photos/eduardo-interior.jpg"

FECHAS = {
    "dic": dict(larga="sábado 12 de diciembre", corta="SÁB 12 DIC", relativo="Este sábado",
                dia="12", mes="DIC", hora="11 am CDMX", siguiente="La próxima es hasta enero."),
    "ene": dict(larga="sábado 16 de enero", corta="SÁB 16 ENE", relativo="Sábado",
                dia="16", mes="ENE", hora="11 am CDMX", siguiente="Empieza el año con un plan."),
}
LEGAL = "Clase en línea en vivo · $990 MXN · Incluye grabación. Los resultados dependen de cada persona."

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:transparent}
.p{position:relative;overflow:hidden;font-family:Arial,"Liberation Sans",Helvetica,sans-serif;color:#1A1A1A;background:#FFF8F5}
.g{background:linear-gradient(90deg,#F97316,#EA580C);-webkit-background-clip:text;background-clip:text;color:transparent}
.badge{display:inline-flex;align-items:center;gap:14px;border-radius:999px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.badge-g{background:linear-gradient(90deg,#F97316,#EA580C);color:#fff}
.badge-d{background:#FFEDD5;color:#C2410C}
.dot{width:14px;height:14px;border-radius:50%;background:#fff;display:inline-block}
.h{font-weight:700;letter-spacing:-.03em;line-height:1.02}
.cta{display:inline-flex;align-items:center;justify-content:center;border-radius:999px;background:linear-gradient(90deg,#F97316,#EA580C);color:#fff;font-weight:700;box-shadow:0 14px 36px rgba(234,88,12,.35)}
.legal{color:#6B6B6B;line-height:1.35}
.card{background:#fff;border:2px solid #F3DDCF;border-radius:28px}
.foto{border-radius:32px;background-size:cover;background-repeat:no-repeat}
.logo{display:block}
"""


def doc(w, h, inner, bg="#FFF8F5", transparent=False):
    style = f"width:{w}px;height:{h}px;" + ("background:transparent;" if transparent else f"background:{bg};")
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="p" style="{style}">{inner}</div></body></html>"""


# ---------- Meta: estáticos del conjunto caliente ----------

def e3a(f, w, h):
    story = h == 1920
    top = 270 if story else 72
    foto_h = 600
    return doc(w, h, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:72px;top:{top}px;height:64px">
<div class="badge badge-g" style="position:absolute;right:72px;top:{top+6}px;padding:14px 26px;font-size:24px"><span class="dot"></span>CLASE EN VIVO</div>
<div class="foto" style="position:absolute;left:72px;right:72px;top:{top+110}px;height:{foto_h}px;background-image:url('{FOTO_EXT}');background-position:50% 18%;background-size:180%"></div>
<div style="position:absolute;left:72px;right:72px;top:{top+110+foto_h-150}px;display:flex;gap:18px">
  {''.join(f'<div class="card" style="flex:1;padding:24px 22px;box-shadow:0 10px 30px rgba(26,26,26,.10)"><div class="h g" style="font-size:58px">{n}</div><div style="font-size:24px;font-weight:700;margin-top:6px;line-height:1.2">{t}</div></div>' for n, t in [("26+","años importando de China"),("5","negocios propios"),("300+","empresas y emprendedores asesorados")])}
</div>
<div style="position:absolute;left:72px;right:72px;top:{top+110+foto_h+60}px">
  <div class="h" style="font-size:{82 if story else 78}px">26 años importando.<br>2 bancarrotas.<br><span class="g">Sigue aquí.</span></div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:22px">Clase en vivo con Eduardo · {f['relativo']} {f['corta'].split(' ',1)[1].lower()} · {f['hora']}</div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:{380 if story else 72}px;display:flex;align-items:center;justify-content:space-between;gap:24px">
  <div class="cta" style="font-size:36px;padding:28px 46px">Aparta tu lugar · $990</div>
  <div class="legal" style="font-size:19px;max-width:330px">{LEGAL}</div>
</div>""")


def e3b(f, w, h):
    story = h == 1920
    top = 270 if story else 80
    cal_w = 640 if story else 560
    return doc(w, h, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:72px;top:{top}px;height:64px">
<div style="position:absolute;left:50%;transform:translateX(-50%);top:{top+150}px;width:{cal_w}px;border-radius:40px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(26,26,26,.14);border:2px solid #F3DDCF">
  <div style="background:linear-gradient(90deg,#F97316,#EA580C);color:#fff;text-align:center;padding:30px 0;font-size:40px;font-weight:700;letter-spacing:.12em">{f['relativo'].upper()}</div>
  <div style="text-align:center;padding:26px 0 40px">
    <div class="h g" style="font-size:{340 if story else 300}px;line-height:.9;letter-spacing:-.06em">{f['dia']}</div>
    <div class="h" style="font-size:96px;letter-spacing:.04em;margin-top:6px">{f['mes']}</div>
    <div style="font-size:40px;font-weight:700;color:#C2410C;margin-top:18px">{f['hora']}</div>
  </div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:{380+190 if story else 72+190}px;text-align:center">
  <div class="h" style="font-size:{80 if story else 70}px">{f['siguiente']}</div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:18px">Clase en vivo con Eduardo · queda grabada</div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:{380 if story else 72}px;display:flex;flex-direction:column;align-items:center;gap:20px">
  <div class="cta" style="font-size:38px;padding:28px 70px">Aparta tu lugar</div>
  <div class="legal" style="font-size:19px;text-align:center">{LEGAL}</div>
</div>""")


def e3c(f, w, h):
    story = h == 1920
    top = 270 if story else 72
    items = [("Clase en vivo", "con Eduardo, 26 años importando"),
             ("Grabación", "para repasarla las veces que quieras"),
             ("Plantillas", "para tus primeras compras"),
             ("5 proveedores de regalo", "2 de electrónica · 3 de surtido general de Yiwu")]
    filas = "".join(
        f'<div class="card" style="display:flex;align-items:center;gap:26px;padding:{30 if story else 24}px 32px;box-shadow:0 8px 24px rgba(26,26,26,.07)">'
        f'<div style="flex:0 0 64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#F97316,#EA580C);color:#fff;font-size:36px;font-weight:700;display:flex;align-items:center;justify-content:center">✓</div>'
        f'<div><div class="h" style="font-size:40px">{t}</div><div style="font-size:26px;color:#6B6B6B;margin-top:4px">{s}</div></div></div>'
        for t, s in items)
    return doc(w, h, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:72px;top:{top}px;height:64px">
<div class="badge badge-d" style="position:absolute;right:72px;top:{top+6}px;padding:14px 26px;font-size:24px">{f['corta']} · 11 AM</div>
<div style="position:absolute;left:72px;right:72px;top:{top+130}px">
  <div class="h" style="font-size:{84 if story else 74}px">Todo lo que incluye<br>tu lugar en la clase</div>
</div>
<div style="position:absolute;left:72px;right:72px;top:{top+(370 if story else 330)}px;display:flex;flex-direction:column;gap:{22 if story else 16}px">{filas}</div>
<div style="position:absolute;left:72px;right:72px;bottom:{380 if story else 72}px;display:flex;align-items:flex-end;justify-content:space-between;gap:24px">
  <div>
    <div style="font-size:28px;font-weight:700;color:#6B6B6B">Todo por</div>
    <div class="h g" style="font-size:150px;line-height:.95">$990</div>
    <div style="font-size:26px;color:#6B6B6B;margin-top:6px">MXN · {f['relativo']} {f['corta'].split(' ',1)[1].lower()}</div>
  </div>
  <div style="display:flex;flex-direction:column;align-items:flex-end;gap:16px">
    <div class="cta" style="font-size:34px;padding:26px 44px">Aparta tu lugar</div>
    <div class="legal" style="font-size:18px;max-width:380px;text-align:right">{LEGAL}</div>
  </div>
</div>""")


# ---------- Video: tarjeta final y letrero ----------

def tarjeta_final(f, w=1080, h=1920):
    return doc(w, h, f"""
<div style="position:absolute;left:0;right:0;top:0;height:700px;background-image:url('{FOTO_INT}');background-size:cover;background-position:62% 20%"></div>
<div style="position:absolute;left:0;right:0;top:560px;height:140px;background:linear-gradient(180deg,rgba(255,248,245,0),#FFF8F5)"></div>
<div style="position:absolute;left:80px;right:80px;top:740px">
  <div class="badge badge-g" style="padding:14px 26px;font-size:26px"><span class="dot"></span>CLASE EN VIVO CON EDUARDO</div>
  <div class="h" style="font-size:96px;margin-top:30px">Que comprar en China <span class="g">no sea una apuesta.</span></div>
  <div style="font-size:44px;font-weight:700;margin-top:28px">{f['relativo']} {f['larga'].split(' ',1)[1]}</div>
  <div style="font-size:40px;color:#6B6B6B;margin-top:10px">{f['hora']} · $990 MXN · queda grabada</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:380px;display:flex;flex-direction:column;align-items:center;gap:12px">
  <div class="cta" style="font-size:46px;padding:30px 70px">Toca el botón</div>
  <div style="font-size:70px;color:#EA580C;line-height:1">↓</div>
</div>""")


def letrero(f, w=1080, h=200):
    return doc(w, h, f"""
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">
  <div class="badge badge-g" style="padding:26px 44px;font-size:40px;box-shadow:0 10px 30px rgba(0,0,0,.25)"><span class="dot" style="width:20px;height:20px"></span>CLASE EN VIVO · $990 · {f['corta']}</div>
</div>""", transparent=True)


# ---------- WhatsApp: imágenes de plantilla (1:1, lo importante al centro) ----------

def wa_base(contenido, f, fondo="#FFF8F5"):
    return doc(1080, 1080, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:72px;top:72px;height:58px">
<div class="badge badge-d" style="position:absolute;right:72px;top:76px;padding:12px 24px;font-size:24px">{f['corta']} · 11 AM CDMX</div>
{contenido}""", bg=fondo)


def wa_a(f):
    items = ["Clase en vivo con Eduardo", "Grabación para repasarla", "Plantillas", "5 proveedores de regalo"]
    lista = "".join(f'<div style="display:flex;align-items:center;gap:20px;font-size:38px;font-weight:700"><span style="flex:0 0 54px;height:54px;border-radius:50%;background:linear-gradient(135deg,#F97316,#EA580C);color:#fff;font-size:30px;display:flex;align-items:center;justify-content:center">✓</span>{t}</div>' for t in items)
    return wa_base(f"""
<div style="position:absolute;left:72px;top:250px;width:560px">
  <div class="h" style="font-size:92px">Estuviste<br><span class="g">a un paso.</span></div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:18px">Esto incluye tu lugar:</div>
  <div style="display:flex;flex-direction:column;gap:20px;margin-top:26px">{lista}</div>
</div>
<div class="foto" style="position:absolute;right:72px;top:250px;width:340px;height:600px;background-image:url('{FOTO_EXT}');background-size:300%;background-position:50% 12%"></div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">Clase en línea en vivo · $990 MXN · pago seguro con tarjeta</div>""", f)


def wa_b(f):
    return wa_base(f"""
<div class="foto" style="position:absolute;left:72px;top:230px;width:380px;height:640px;background-image:url('{FOTO_INT}');background-size:330%;background-position:58% 14%"></div>
<div style="position:absolute;left:500px;right:72px;top:260px">
  <div class="h g" style="font-size:150px;line-height:.7">“</div>
  <div class="h" style="font-size:72px;margin-top:-10px">¿Cómo sé que esto es verdad?</div>
  <div style="display:flex;flex-direction:column;gap:14px;margin-top:40px">
    {''.join(f'<div style="font-size:36px"><b class="g" style="font-size:44px">{n}</b> {t}</div>' for n,t in [("26+","años importando"),("5","negocios propios"),("2","bancarrotas y se levantó")])}
  </div>
</div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">Clase en vivo con Eduardo · $990 MXN · incluye grabación</div>""", f)


def wa_c(f):
    return wa_base(f"""
<div style="position:absolute;left:72px;right:72px;top:250px">
  <div class="h" style="font-size:96px">Clase en vivo:<br>compra directo<br>en <span class="g">China.</span></div>
</div>
<div class="card" style="position:absolute;left:72px;right:72px;top:640px;padding:34px 40px;display:flex;align-items:center;gap:30px;box-shadow:0 12px 30px rgba(26,26,26,.08)">
  <div class="badge badge-g" style="padding:14px 24px;font-size:26px">REGALO</div>
  <div><div class="h" style="font-size:50px">5 proveedores de regalo</div><div style="font-size:30px;color:#6B6B6B;margin-top:6px">2 de electrónica · 3 de surtido general de Yiwu</div></div>
</div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">{f['larga'].capitalize()} · {f['hora']} · $990 MXN · incluye grabación</div>""", f)


def wa_d(f):
    return wa_base(f"""
<div style="position:absolute;left:72px;right:72px;top:260px">
  <div class="h" style="font-size:104px">Compra directo<br>de fábrica,<br><span class="g">sin intermediarios.</span></div>
  <div style="font-size:40px;color:#6B6B6B;margin-top:34px">Clase en vivo con Eduardo · 26 años importando</div>
</div>
<div style="position:absolute;left:72px;bottom:150px;display:flex;gap:18px">
  <div class="cta" style="font-size:36px;padding:22px 40px">{f['corta']} · 11 am</div>
  <div class="cta" style="font-size:36px;padding:22px 40px;background:#1A1A1A;box-shadow:none">$990</div>
</div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">Clase en línea en vivo · incluye grabación y 5 proveedores de regalo</div>""", f)


def wa_manana(f):
    bloques = "".join(f'<div class="card" style="flex:1;text-align:center;padding:40px 10px;box-shadow:0 12px 30px rgba(26,26,26,.08)"><div class="h g" style="font-size:110px">{a}</div><div style="font-size:30px;font-weight:700;margin-top:8px">{b}</div></div>'
                      for a, b in [("1", "DÍA"), ("11", "AM CDMX"), (f["dia"], f["mes"])])
    return wa_base(f"""
<div style="position:absolute;left:72px;right:72px;top:240px">
  <div class="h" style="font-size:150px">Es <span class="g">mañana.</span></div>
  <div style="font-size:40px;color:#6B6B6B;margin-top:16px">Clase en vivo con Eduardo · queda grabada</div>
</div>
<div style="position:absolute;left:72px;right:72px;top:600px;display:flex;gap:22px">{bloques}</div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">Conéctate 10 minutos antes y trae tus preguntas.</div>""", f)


def wa_hoy(f):
    return wa_base(f"""
<svg width="420" height="420" viewBox="0 0 400 400" style="position:absolute;left:72px;top:300px">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F97316"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs>
  <circle cx="200" cy="200" r="190" fill="url(#g)"/><circle cx="200" cy="200" r="160" fill="#fff"/>
  <g fill="#1A1A1A"><rect x="194" y="52" width="12" height="34" rx="6"/><rect x="194" y="314" width="12" height="34" rx="6"/><rect x="52" y="194" width="34" height="12" rx="6"/><rect x="314" y="194" width="34" height="12" rx="6"/></g>
  <line x1="200" y1="200" x2="150" y2="113" stroke="#1A1A1A" stroke-width="18" stroke-linecap="round"/>
  <line x1="200" y1="200" x2="200" y2="70" stroke="#EA580C" stroke-width="10" stroke-linecap="round"/>
  <circle cx="200" cy="200" r="16" fill="#1A1A1A"/>
</svg>
<div style="position:absolute;left:560px;right:72px;top:330px">
  <div style="font-size:40px;font-weight:700;color:#C2410C">Hoy es la clase</div>
  <div class="h" style="font-size:230px;line-height:.9;letter-spacing:-.06em">11</div>
  <div class="h" style="font-size:60px">am CDMX</div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:22px">Te esperamos en vivo</div>
</div>
<div class="legal" style="position:absolute;left:72px;bottom:64px;font-size:22px">Clase en vivo con Eduardo · queda grabada</div>""", f)


def estado(f):
    return doc(1080, 1920, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:80px;top:270px;height:68px">
<div style="position:absolute;left:80px;right:80px;top:470px">
  <div class="badge badge-g" style="padding:16px 30px;font-size:30px"><span class="dot"></span>CLASE EN VIVO</div>
  <div class="h" style="font-size:190px;margin-top:40px">Faltan<br><span class="g">3 días.</span></div>
  <div class="h" style="font-size:80px;margin-top:40px">{f['corta']}</div>
  <div style="font-size:46px;color:#6B6B6B;margin-top:14px">{f['hora']} · con Eduardo · queda grabada</div>
</div>
<div class="card" style="position:absolute;left:80px;right:80px;bottom:400px;padding:44px;text-align:center;box-shadow:0 16px 40px rgba(26,26,26,.10)">
  <div style="font-size:40px;color:#6B6B6B">¿Quieres tu lugar? Escríbenos</div>
  <div class="h g" style="font-size:130px;margin-top:6px">CLASE</div>
</div>""")



# ---------- Meta: carrusel del caliente "Todo lo que incluye tu lugar" (1080×1080) ----------

def _car(f, n, cuerpo):
    return doc(1080, 1080, f"""
<img class="logo" src="{LOGO}" style="position:absolute;left:72px;top:64px;height:54px">
<div style="position:absolute;right:72px;top:72px;font-size:26px;font-weight:700;color:#C2410C">{n}/6</div>
{cuerpo}
<div style="position:absolute;left:72px;right:72px;bottom:60px;display:flex;justify-content:space-between;align-items:center">
  <div class="legal" style="font-size:22px">Clase en vivo con Eduardo · {f['corta']} · {f['hora']}</div>
  {'<div style="font-size:28px;font-weight:700;color:#EA580C">Desliza →</div>' if n < 6 else ''}
</div>""")


def _icono(svg):
    return f'<div style="width:220px;height:220px;border-radius:50%;background:linear-gradient(135deg,#F97316,#EA580C);display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(234,88,12,.30)">{svg}</div>'


def car1(f):
    return _car(f, 1, f"""
<div class="badge badge-g" style="position:absolute;left:72px;top:190px;padding:14px 26px;font-size:24px"><span class="dot"></span>CLASE EN VIVO</div>
<div style="position:absolute;left:72px;top:280px;width:560px">
  <div class="h" style="font-size:96px">Todo lo que te llevas por <span class="g">$990</span></div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:26px">{f['relativo']} {f['corta'].split(' ',1)[1].lower()} · {f['hora']}</div>
</div>
<div class="foto" style="position:absolute;right:72px;top:190px;width:340px;height:700px;background-image:url('{FOTO_EXT}');background-size:300%;background-position:50% 12%"></div>""")


def car_item(n, titulo, sub, svg):
    def fn(f):
        return _car(f, n, f"""
<div style="position:absolute;left:72px;top:230px">{_icono(svg)}</div>
<div style="position:absolute;left:72px;right:72px;top:520px">
  <div class="h" style="font-size:92px">{titulo}</div>
  <div style="font-size:40px;color:#6B6B6B;margin-top:22px;line-height:1.3">{sub}</div>
</div>""")
    return fn


SVG_PERSONA = '<svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-7 8-7s8 3 8 7"/></svg>'
SVG_PLAY = '<svg width="110" height="110" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg>'
SVG_DOC = '<svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/></svg>'
SVG_CAJA = '<svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"><path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/></svg>'

car2 = car_item(2, 'Clase en vivo <span class="g">con Eduardo</span>', '26 años importando de China. Le haces tus preguntas ahí mismo.', SVG_PERSONA)
car3 = car_item(3, 'Queda <span class="g">grabada</span>', 'Para repasarla las veces que quieras.', SVG_PLAY)
car4 = car_item(4, '<span class="g">Plantillas</span> incluidas', 'Para tus primeras compras directo de fábrica.', SVG_DOC)
car5 = car_item(5, '5 proveedores <span class="g">de regalo</span>', '2 de electrónica · 3 de surtido general de Yiwu.', SVG_CAJA)


def car6(f):
    return _car(f, 6, f"""
<div style="position:absolute;left:72px;top:200px;width:380px;border-radius:32px;overflow:hidden;background:#fff;border:2px solid #F3DDCF;box-shadow:0 24px 60px rgba(26,26,26,.12)">
  <div style="background:linear-gradient(90deg,#F97316,#EA580C);color:#fff;text-align:center;padding:22px 0;font-size:30px;font-weight:700;letter-spacing:.1em">{f['relativo'].upper()}</div>
  <div style="text-align:center;padding:18px 0 30px"><div class="h g" style="font-size:200px;line-height:.9">{f['dia']}</div><div class="h" style="font-size:64px">{f['mes']}</div><div style="font-size:30px;font-weight:700;color:#C2410C;margin-top:10px">{f['hora']}</div></div>
</div>
<div style="position:absolute;left:500px;right:72px;top:230px">
  <div class="h" style="font-size:78px">Aparta tu <span class="g">lugar.</span></div>
  <div style="font-size:34px;color:#6B6B6B;margin-top:20px;line-height:1.3">Clase en vivo + grabación + plantillas + 5 proveedores de regalo.</div>
  <div class="cta" style="font-size:36px;padding:26px 44px;margin-top:36px">$990 · Registrarte</div>
</div>
<div class="legal" style="position:absolute;left:72px;right:72px;bottom:120px;font-size:20px">{LEGAL}</div>""")

PIEZAS = [
    ("meta-caliente-3A-feed", lambda f: e3a(f, 1080, 1350)),
    ("meta-caliente-3A-story", lambda f: e3a(f, 1080, 1920)),
    ("meta-caliente-3B-feed", lambda f: e3b(f, 1080, 1350)),
    ("meta-caliente-3B-story", lambda f: e3b(f, 1080, 1920)),
    ("meta-caliente-carrusel-1", car1),
    ("meta-caliente-carrusel-2", car2),
    ("meta-caliente-carrusel-3", car3),
    ("meta-caliente-carrusel-4", car4),
    ("meta-caliente-carrusel-5", car5),
    ("meta-caliente-carrusel-6", car6),
    ("video-tarjeta-final-1", tarjeta_final),
    ("video-letrero", letrero),
    ("wa-plantilla-A", wa_a),
    ("wa-plantilla-B", wa_b),
    ("wa-plantilla-C", wa_c),
    ("wa-plantilla-D", wa_d),
    ("wa-manana", wa_manana),
    ("wa-hoy", wa_hoy),
    ("estado-faltan-3-dias", estado),
]

if __name__ == "__main__":
    clave = sys.argv[1] if len(sys.argv) > 1 else "dic"
    f = FECHAS[clave]
    out = os.path.join(ROOT, "src", clave)
    os.makedirs(out, exist_ok=True)
    for nombre, fn in PIEZAS:
        with open(os.path.join(out, nombre + ".html"), "w") as fh:
            fh.write(fn(f))
    print(f"{len(PIEZAS)} piezas en {out}")
