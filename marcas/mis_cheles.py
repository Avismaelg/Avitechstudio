"""Marca Mis Cheles: colores, logo, mascota Chelito, piezas de la app y cierre para cualquier video.

Uso en escenas.py: `from marcas import mis_cheles as mc` y `mc.cierre(e)` en la última escena.
Datos comprobados en mischeles.com y App Store el 15-dic-2026: disponible en App Store (iPhone); Google Play figura
como «Próximamente», así que en Android se usa app.mischeles.com. La descarga es gratis y hay compras dentro de la app.
"""
import math
from pathlib import Path
import skia
from lienzo import ancho_texto, arco, cae, camino, curva, frena, rebote

AZUL, NOCHE, SOL, ROJO, TINTA, GRIS = '#0d50f2', '#04124a', '#ffcf45', '#d8232f', '#0b1a4a', '#7b88a8'
LOGO = Path(__file__).with_name('mis-cheles-logo.png')


def redondo(x, y, w, h, r):
    return skia.Path().addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def ovalo(x, y, rx, ry):
    return skia.Path().addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))


def fondo(e, foco=(540, 560)):
    e.fondo(AZUL, NOCHE, foco, '#6f9dff', .38, 900)
    e.polvo('#bcd2ff', 26, 21, 14, .35, 5)


def chelito(e, x, y, escala=1.0, animo='feliz', pose='arriba', corre=0.0, mira=0.0, giro=0.0, chispas=True):
    """Moneda con brazos y piernas; (x, y) es el suelo. Mide unos 330 a escala 1.

    animo: feliz, picaro, atento. pose: arriba, corre, señala, normal. corre: fase de la carrera.
    """
    oro, canto, tinta = '#ffc52e', '#ee8a12', '#5a2c05'
    salto = abs(math.sin(corre)) * 26 if corre else 5 * math.sin(e.t * 3)
    with e.grupo(x, y, escala, giro):
        if abs(giro) < 15:  # si va girando por el aire, no lleva sombra
            e.elipse(0, 4, 92 - salto, 13, '#020824', alfa=.35, luz=False)
        with e.grupo(0, -salto):
            b = 54 * math.sin(corre) if corre else 0
            for s in (-1, 1):  # piernas
                pie = (s * 40 + s * b, -14 - max(0, s * math.cos(corre)) * 26 * bool(corre))
                e.trazo(curva([(s * 34, -80), (s * 46 + s * b * .4, -48), pie]), canto, 24)
                e.elipse(pie[0] + 9, pie[1] + 3, 30, 17, oro)
            v = 10 * math.sin(e.t * 9)
            manos = {'arriba': ((-148, -262 + v), (148, -262 - v)), 'corre': ((-128 + b * .4, -150), (128 + b * .4, -188)),
                     'señala': ((-126, -110), (186, -222)), 'normal': ((-128, -108), (128, -108))}[pose]
            for s, m in zip((-1, 1), manos):
                e.trazo(curva([(s * 88, -165), (s * 126, (m[1] - 165) / 2 - 12), m]), canto, 24)
                e.circulo(m[0], m[1], 25, oro)
                if pose == 'arriba':
                    for q in (-32, 0, 32):
                        a = math.radians(q - 90)
                        e.trazo([m, (m[0] + 34 * math.cos(a), m[1] + 34 * math.sin(a))], oro, 14)
                elif pose == 'señala' and s > 0:
                    e.trazo([m, (m[0] + 48, m[1] - 10)], oro, 15)
            e.elipse(-20, -180, 112, 116, canto)  # canto estriado
            for j in range(9):
                a = math.radians(112 + j * 17)
                e.trazo([(-20 + 108 * math.cos(a), -180 + 112 * math.sin(a)), (106 * math.cos(a), -180 + 110 * math.sin(a))], '#c9650a', 6)
            e.circulo(0, -180, 114, oro)
            e.trazo(arco(0, -180, 96, 96, 0, 359.9), '#f2a51c', 8)
            e.trazo(arco(0, -180, 96, 96, 190, 70), '#fff0b0', 8, alfa=.8)
            m = mira * 12
            parpadeo = e.t % 2.9 > 2.78
            for s in (-1, 1):
                ex = s * 36 + m
                if animo == 'feliz' or parpadeo:
                    e.trazo(arco(ex, -190, 18, 18, 195, 150), tinta, 10)
                else:
                    e.elipse(ex, -196, 19, 25, '#ffffff', luz=False)
                    e.circulo(ex + mira * 8, -192, 12, tinta, luz=False)
                    e.circulo(ex + mira * 8 + 4, -198, 4, '#ffffff', luz=False)
                    if animo == 'picaro':
                        e.trazo([(ex - s * 20, -216), (ex + s * 20, -232)], tinta, 10)
                e.circulo(s * 66, -158, 15, '#ff7b4a', alfa=.45, luz=False)
            if animo == 'picaro':
                e.trazo(curva([(m - 26, -150), (m + 4, -138), (m + 34, -158)]), tinta, 9)
            else:
                with e.recorte(camino([(m - 60, -166), (m + 60, -166), (m + 60, -80), (m - 60, -80)], True)):
                    with e.recorte(ovalo(m, -166, 38, 46)):
                        e.circulo(m, -150, 60, '#7a1d12', luz=False)
                        e.elipse(m, -122, 26, 20, '#ff6f61', luz=False)
        if chispas and pose == 'arriba':
            for s in (-1, 1):
                for q in (-24, 0, 24):
                    a = math.radians(-90 + s * 32 + q)
                    r = 46 + 8 * math.sin(e.t * 9 + q)
                    cx, cy = s * 152, -288
                    e.trazo([(cx + r * math.cos(a), cy + r * math.sin(a)), (cx + (r + 26) * math.cos(a), cy + (r + 26) * math.sin(a))], SOL, 9)


def gasto(e, x, y, texto, monto, escala=1.0, giro=0.0):
    """Etiqueta roja de gasto, como en los otros anuncios."""
    with e.grupo(x, y, escala, giro):
        a1, a2 = ancho_texto(monto, 58), ancho_texto(texto, 36)
        w = a1 + a2 + 82
        e.rect(-w / 2, -46, w, 92, ROJO, 30, sombra=True, luz=.35)
        e.texto(monto, -w / 2 + 30, 0, 58, ancla='l')
        e.texto(texto, -w / 2 + 50 + a1, 3, 36, '#ffe1e1', 'l')


def icono(e, x, y, tipo, r=36):
    """Íconos propios de categoría: cafe, taxi, comida, tele."""
    col = {'cafe': '#9a5a2c', 'taxi': '#f2a900', 'comida': '#f0603a', 'tele': '#7b4ee0'}[tipo]
    e.rect(x - r, y - r, 2 * r, 2 * r, col, r * .5, luz=.4)
    with e.grupo(x, y, r / 36):
        if tipo == 'cafe':
            e.rect(-17, -10, 28, 26, '#ffffff', 7, luz=False)
            e.trazo(arco(13, 2, 8, 8, -90, 180), '#ffffff', 5)
        elif tipo == 'taxi':
            e.rect(-22, -4, 44, 16, '#ffffff', 6, luz=False)
            e.poli([(-13, -4), (-7, -16), (9, -16), (15, -4)], '#ffffff', luz=False)
            for s in (-11, 11):
                e.circulo(s, 13, 6, '#4a3400', luz=False)
        elif tipo == 'tele':
            e.rect(-22, -17, 44, 30, '#ffffff', 7, luz=False)
            e.poli([(-5, -10), (9, -2), (-5, 6)], col, luz=False)
            e.trazo([(-10, 18), (10, 18)], '#ffffff', 5)
        else:
            e.trazo([(-9, -17), (-9, 18)], '#ffffff', 6)
            e.trazo(curva([(-17, -17), (-16, -4), (-9, 1), (-2, -4), (-1, -17)]), '#ffffff', 5)
            e.trazo(curva([(12, 18), (12, -16), (18, -6), (12, 2)]), '#ffffff', 6)


def fila(e, x, y, w, tipo, nombre, categoria, monto, resalta=0.0, escala=1.0):
    """Movimiento de la app; (x, y) es el centro."""
    with e.grupo(x, y, escala):
        e.rect(-w / 2, -54, w, 108, '#ffffff', 24, luz=False)
        if resalta > 0:
            e.trazo(redondo(-w / 2, -54, w, 108, 24), SOL, 7, alfa=resalta)
        icono(e, -w / 2 + 60, 0, tipo)
        e.texto(nombre, -w / 2 + 112, -18, 37, TINTA, 'l')
        e.texto(categoria, -w / 2 + 112, 24, 27, GRIS, 'l', negra=False)
        e.texto(monto, w / 2 - 24, 0, 37, ROJO, 'r')


def telefono(e, x, y, w=560, h=900):
    """Teléfono genérico con la cabecera de la app; (x, y) es el centro."""
    e.rect(x - w / 2, y - h / 2, w, h, '#0a1030', 66, sombra=True, borde='#5d7fe0', grosor=6, luz=.4)
    izq, arr, an, al = x - w / 2 + 20, y - h / 2 + 20, w - 40, h - 40
    e.rect(izq, arr, an, al, '#eef3ff', 50, luz=False)
    with e.recorte(redondo(izq, arr, an, al, 50)):
        e.rect(izq, arr, an, 142, AZUL, luz=False)
    e.rect(x - 66, arr + 14, 132, 30, '#0a1030', 15, luz=False)
    e.imagen(LOGO, izq + 58, arr + 94, 64)
    e.texto('Mis Cheles', izq + 104, arr + 94, 42, ancla='l')


def cierre(e, t0=0.0, lema='Tus gastos se anotan solos'):
    """Pantalla final: logo, nombre, lema, App Store, web y Chelito. `t0`: segundo en que empieza."""
    d = lambda t, x=.4: e.desde(t0 + t, x)
    fondo(e)
    e.brillo(540, 360, 560, '#7fb0ff', .5)
    with e.grupo(540, 345, rebote(d(0, .45)) * (1 + .012 * math.sin(e.t * 3))):
        e.imagen(LOGO, 0, 0, 280)
    e.texto('Mis Cheles', 540, 560 + 30 * (1 - frena(d(.15))), 124, alfa=d(.15, .25), sombra=True)
    e.texto(lema, 540, 655, 50, '#dfe9ff', alfa=d(.35, .25))
    with e.grupo(540, 775, rebote(d(.6))):
        e.rect(-285, -68, 570, 136, '#05070f', 34, sombra=True, borde='#93a5d8', grosor=4, luz=False)
        e.texto('Descárgala gratis en', 0, -32, 35, SOL)
        e.texto('App Store', 0, 23, 64)
    with e.grupo(540, 908, rebote(d(.85))):
        e.rect(-285, -42, 570, 84, '#ffffff', 42, luz=False)
        e.texto('Android: app.mischeles.com', 0, 0, 37, AZUL)
    if d(.4) > 0:
        chelito(e, 540, 1262, .78 * rebote(d(.4, .45)), 'feliz', 'arriba')
    e.texto('Incluye compras dentro de la app', 540, 1555, 29, '#b9c9f5', negra=False, alfa=d(.9) * .9)


def entre_suelo(x, arriba=-60, suelo=1262):
    return arriba + (suelo - arriba) * cae(x)
