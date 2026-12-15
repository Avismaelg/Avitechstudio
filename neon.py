"""Estilo «Datos Neón»: trazos de luz sobre fondo oscuro, gráficos que se dibujan solos y cifras que corren.

Se usa dentro de escenas.py junto con lienzo: `from lienzo import *` y `import neon as n`.
Todas las funciones reciben la escena `e` como primer argumento.
"""
import math
import skia
from lienzo import H, W, _col, ancho_texto, arco, camino, claro, curva, entre, frena, fuente, limita, mezcla, rebote, suave

CIAN, ROSA, VERDE, ROJO, AMBAR, BLANCO = '#22dfff', '#ff45e0', '#3dffa0', '#ff3f62', '#ffc83d', '#eaf6ff'
FONDO = '#070a1c'


def _pincel(color, grosor, alfa, difuso=0, avance=1.0):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=grosor, StrokeCap=skia.Paint.kRound_Cap,
                   StrokeJoin=skia.Paint.kRound_Join, Color=_col(color, alfa), BlendMode=skia.BlendMode.kScreen)
    if difuso:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, difuso))
    if avance < 1:
        p.setPathEffect(skia.TrimPathEffect.Make(0, limita(avance)))
    return p


def linea(e, cam, color=CIAN, grosor=9, avance=1.0, alfa=1.0):
    """Tubo de neón: resplandor ancho, color y centro casi blanco. `cam`: camino o lista de puntos."""
    if avance <= 0 or alfa <= 0:
        return
    if not isinstance(cam, skia.Path):
        cam = camino(cam)
    e.c.drawPath(cam, _pincel(color, grosor * 3.4, .34 * alfa, grosor * 2, avance))
    e.c.drawPath(cam, _pincel(color, grosor * 1.5, .6 * alfa, grosor * .5, avance))
    e.c.drawPath(cam, _pincel(color, grosor, alfa, 0, avance))
    e.c.drawPath(cam, _pincel(claro(color, .75), grosor * .4, .95 * alfa, 0, avance))


def caja(e, x, y, w, h, color=CIAN, r=24, grosor=8, relleno=.1, avance=1.0, alfa=1.0):
    """Rectángulo de neón con interior translúcido."""
    if w <= 0 or h <= 0:
        return
    c = skia.Path().addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), min(r, w / 2, h / 2), min(r, w / 2, h / 2))
    if relleno:
        e.forma(c, color, alfa=relleno * limita(avance) * alfa, luz=False)
    linea(e, c, color, grosor, avance, alfa)


def aro(e, x, y, r, color=CIAN, grosor=9, avance=1.0, inicio=-90, alfa=1.0):
    linea(e, arco(x, y, r, r, inicio, max(.01, 359.9 * limita(avance))), color, grosor, alfa=alfa if avance > 0 else 0)


def texto(e, t, x, y, tam, color=CIAN, ancla='m', alfa=1.0):
    """Texto encendido: centro claro con resplandor."""
    f = fuente(tam)
    x0 = x - {'l': 0, 'm': .5, 'r': 1}[ancla] * f.measureText(t)
    for difuso, a in ((tam * .22, .6), (tam * .07, .7)):
        e.c.drawString(t, x0, y + tam * .36, f, skia.Paint(AntiAlias=True, Color=_col(color, a * alfa), BlendMode=skia.BlendMode.kScreen,
                                                         MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, difuso)))
    e.texto(t, x, y, tam, claro(color, .62), ancla, alfa=alfa)


def pesos(v):
    return f'RD${round(v):,}'


def cifra(e, a, b, avance, x, y, tam, color=CIAN, formato=pesos):
    """Número que corre de a hasta b. El tamaño no cambia mientras corre."""
    texto(e, formato(entre(a, b, frena(avance))), x, y, tam, color)


def fondo(e, color=CIAN, horizonte=1120, vel=.35, alfa=1.0):
    """Noche con rejilla en perspectiva que avanza hacia la cámara."""
    e.fondo('#0b1030', FONDO)
    e.brillo(540, horizonte, 900, color, .22 * alfa)
    for j in range(-14, 15):
        e.trazo([(540 + j * 46, horizonte), (540 + j * 330, H + 60)], color, 2.5, alfa=.2 * alfa)
    for j in range(12):
        u = ((j + e.t * vel * 3) % 12) / 12
        y = horizonte + (H + 60 - horizonte) * u ** 2.4
        e.trazo([(-20, y), (W + 20, y)], color, 1.5 + 3 * u, alfa=.34 * u ** .5 * alfa)
    e.trazo([(-20, horizonte), (W + 20, horizonte)], color, 3, alfa=.45 * alfa)
    e.polvo(color, 26, 11, 14, .35, 4)


def figura(e, x, y, escala=1.0, color=CIAN, pose='normal', camina=0.0, grosor=12):
    """Persona de líneas de luz; (x, y) es el suelo entre los pies. Mide unos 430 a escala 1.

    pose: normal, arriba (celebra), carga (peso sobre los hombros), empuja (hacia la derecha), señala.
    """
    resp = 4 * math.sin(e.t * 2.4)
    inclina = {'carga': 30, 'empuja': 46}.get(pose, 0)
    cad, cuello = (0, -180), (inclina, -318 + resp + (16 if pose == 'carga' else 0))
    paso = 52 * math.sin(camina) if camina else 0
    if pose == 'empuja' and not camina:
        pies = ((-96, 0), (34, 0))
    else:
        pies = ((-38 - paso, -max(0, math.cos(camina)) * 24 * bool(camina)), (38 + paso, -max(0, -math.cos(camina)) * 24 * bool(camina)))
    v = 14 * math.sin(e.t * 9)
    manos = {'normal': (((-58, -250), (-64, -176)), ((58, -250), (64, -176))),
             'arriba': (((-84, -372), (-70 + v, -462)), ((84, -372), (70 + v, -462))),
             'carga': (((-50, -372), (-34, -432)), ((104, -366), (96, -430))),
             'empuja': (((110, -286), (182, -300)), ((104, -250), (182, -240))),
             'señala': (((-58, -250), (-64, -176)), ((92, -330), (176, -372)))}[pose]
    if camina and pose == 'normal':
        b = 40 * math.sin(camina)
        manos = (((-30 + b * .6, -250), (b * 1.3, -190)), ((30 - b * .6, -250), (-b * 1.3, -190)))
    with e.grupo(x, y, escala):
        e.elipse(0, 4, 100, 14, color, alfa=.16, luz=False)
        for pie in pies:
            rod = ((cad[0] + pie[0]) / 2 + 16, (cad[1] + pie[1]) / 2)
            linea(e, curva([cad, rod, pie]), color, grosor)
        linea(e, curva([cad, (cuello[0] * .4, -250), cuello]), color, grosor)
        for codo, mano in manos:
            linea(e, curva([(cuello[0], cuello[1] + 14), (codo[0], codo[1] + resp), (mano[0], mano[1] + resp)]), color, grosor)
        aro(e, cuello[0] + inclina * .25, cuello[1] - 62, 46, color, grosor)


def ejes(e, x, y, w, h, color='#5b7bb5', avance=1.0):
    """Ejes con origen abajo a la izquierda en (x, y + h)."""
    for j in range(1, 5):
        e.trazo([(x, y + h - h * j / 4.4), (x + w, y + h - h * j / 4.4)], color, 2, alfa=.28 * avance)
    e.trazo([(x, y), (x, y + h), (x + w, y + h)], color, 6, avance)


def grafica(e, datos, x, y, w, h, maxx, maxy, color=CIAN, avance=1.0, grosor=10, area=.16, alfa=1.0, punta=True):
    """Curva de datos [(x, y), ...] que se dibuja sola. Devuelve la posición de la punta."""
    pts = [(x + w * a / maxx, y + h - h * b / maxy) for a, b in datos]
    q = limita(avance) * (len(pts) - 1)
    i = min(int(q), len(pts) - 2)
    fin = tuple(entre(pts[i][k], pts[i + 1][k], q - i) for k in (0, 1))
    vis = pts[:i + 1] + [fin]
    if avance <= 0:
        return pts[0]
    if area:
        e.poli([(x, y + h)] + vis + [(fin[0], y + h)], color, alfa=area * alfa, luz=False)
    linea(e, vis, color, grosor, alfa=alfa)
    if punta:
        e.brillo(*fin, 90, color, .8 * alfa)
        e.circulo(*fin, 15, '#ffffff', luz=False, alfa=alfa)
    return fin


def tarjeta(e, x, y, escala=1.0, color=CIAN, giro=0.0, avance=1.0):
    """Tarjeta de crédito genérica de 560 x 350, centrada en (x, y)."""
    with e.grupo(x, y, escala, giro):
        e.rect(-280, -175, 560, 350, '#0c1538', 36, alfa=.85, luz=False)
        caja(e, -280, -175, 560, 350, color, 36, 9, .12, avance)
        if avance > .5:
            a = limita(avance * 2 - 1)
            caja(e, -225, -70, 92, 70, AMBAR, 14, 6, .25, a)
            linea(e, [(-225, -35), (-133, -35)], AMBAR, 4, a)
            for j in range(4):
                for k in range(4):
                    e.circulo(-215 + j * 122 + k * 23, 62, 7, claro(color, .5), luz=False, alfa=a)
            linea(e, [(-220, 118), (-40, 118)], color, 6, a, .7)
            for j in range(3):
                linea(e, arco(150, -35, 18 + j * 20, 18 + j * 20, -48, 96), color, 6, a, .8)


def banco(e, x, y, escala=1.0, color=ROJO, avance=1.0):
    """Edificio de banco; (x, y) es el centro de la base. Mide unos 320 x 300."""
    with e.grupo(x, y, escala):
        linea(e, camino([(-160, -190), (0, -290), (160, -190)], True), color, 9, avance)
        for j in range(4):
            linea(e, [(-114 + j * 76, -172), (-114 + j * 76, -42)], color, 11, limita(avance * 2 - .4 - j * .15))
        linea(e, [(-160, -20), (160, -20)], color, 10, avance)
        linea(e, [(-184, 0), (184, 0)], color, 10, avance)
        if avance > .8:
            aro(e, 0, -226, 17, color, 6)


def moneda(e, x, y, r=34, color=AMBAR, giro=0.0):
    """Moneda que gira sobre su eje vertical (giro en radianes)."""
    s = max(.12, abs(math.cos(giro)))
    with e.grupo(x, y, r / 34, sx=s):
        e.circulo(0, 0, 34, color, alfa=.25, luz=False)
        aro(e, 0, 0, 34, color, 6)
        if s > .4:
            e.texto('$', 0, 0, 42, claro(color, .6))
