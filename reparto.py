"""Personajes y decorados que se repiten en las historias de Mis Cheles. Uso: `from reparto import *`."""
import math
from contextlib import contextmanager
import skia
from lienzo import *
from marcas import mis_cheles as mc

JUAN = dict(ropa='#86b8ee', piel='#8f5a3c', pelo='#1d1518', pantalon='#2b3a66', peinado='rastas')
PIJAMA = {**JUAN, 'ropa': '#8c7be6', 'pantalon': '#8c7be6'}
PRIMO = dict(ropa='#ff7a4d', piel='#b97a50', pelo='#2a1a18', pantalon='#4d5a78')  # vino por dos días y no se ha ido
AMIGO = dict(ropa='#17b3a3', piel='#d79a6c', pelo='#6b3d22', pantalon='#f0e2c0')  # el que debe
COACH = dict(ropa='#e23d6d', piel='#a86a45', pelo='#3a1d16', pantalon='#23263a')
PLUS = 'Ejemplo ilustrativo · función de Mis Cheles Plus'


def aviso(e, texto=PLUS):
    e.texto(texto, 540, 1570, 30, '#ffffff', negra=False, alfa=.75)


def retrato(e, x, y, escala, quien, animo='feliz', mira=0.0, habla=0.0):
    """Primer plano de hombros y cara; (x, y) es el centro de la cara."""
    with e.grupo(x, y, escala):
        e.mancha([(-104, 900), (-100, 420), (-92, 172), (-48, 126), (48, 126), (92, 172), (100, 420), (104, 900)], quien['ropa'])
        e.trazo([(0, 132), (0, 90)], oscuro(quien['piel'], .2), 48)
        e.cara(0, 0, 1.0, animo, quien['piel'], quien['pelo'], habla, mira, quien.get('peinado', 'rizos'))


def reaccion(e, x, y, r, quien, animo='serio', mira=0.0, habla=0.0, color='#ffcf45', gafas=False):
    """Cara en un círculo, como cámara de reacción."""
    e.circulo(x, y, r + 10, '#ffffff', sombra=True, luz=False)
    c = skia.Path().addCircle(x, y, r)
    e.forma(c, color, luz=.3)
    with e.recorte(c):
        retrato(e, x, y + r * .12, r / 150, quien, animo, mira, habla)
        if gafas:
            lentes(e, x, y + r * .12, r / 150)


def melena(e, x, y, escala, quien):
    """Pelo largo; se dibuja antes de la cara, con (x, y) en su centro."""
    with e.grupo(x, y, escala):
        e.mancha([(-118, -30), (-100, -120), (0, -162), (100, -120), (118, -30), (134, 130), (96, 172), (-96, 172), (-134, 130)], quien['pelo'])


def lentes(e, x, y, escala=1.0):
    """Gafas de sol; (x, y) es el centro de la cara."""
    with e.grupo(x, y, escala):
        e.trazo([(-92, -6), (92, -6)], '#14121f', 9)
        for s in (-1, 1):
            e.rect(s * 41 - 34, -20, 68, 48, '#14121f', 20)
            e.trazo([(s * 41 - 16, -4), (s * 41 - 4, -12)], '#8fb5ff', 7)


@contextmanager
def movil(e, x, y, w=500, h=900, giro=0.0, escala=1.0, color='#ffffff'):
    """Teléfono; dentro se dibuja con (0, 0) en el centro de la pantalla."""
    with e.grupo(x, y, escala, giro):
        e.rect(-w / 2, -h / 2, w, h, '#0a1030', 58, sombra=True, borde='#6d8be8', grosor=6)
        c = mc.redondo(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40, 42)
        e.forma(c, color, luz=False)
        with e.recorte(c):
            yield


def playa(e, suelo=1180):
    e.fondo('#4cc3ff', '#ffe9b0', (820, 330), '#fff6c8', .6)
    e.circulo(840, 330, 84, '#ffe37a', luz=False)
    e.rect(-300, 800, 1700, 260, '#1c93c9', luz=False)
    for j in range(5):
        y = 826 + j * 44
        e.trazo(curva([(-100 + q * 130, y + 9 * math.sin(q + e.t * 2 + j)) for q in range(11)]), '#8fe0ff', 7, alfa=.7)
    e.mancha([(-300, suelo - 170), (300, suelo - 205), (800, suelo - 165), (1400, suelo - 200), (1500, 2300), (-300, 2300)], '#f3d492', luz=.2)
    with e.grupo(150, suelo - 60, giro=2 * math.sin(e.t * 1.3)):
        e.trazo(curva([(0, 60), (25, -240), (80, -520)]), '#9a6a3d', 40)
        for g in (-105, -60, -15, 30, 75, 112):
            with e.grupo(80, -520, giro=g + 3 * math.sin(e.t * 2 + g)):
                e.mancha([(0, 0), (-38, -130), (0, -270), (38, -130)], '#2f9e5d')


def cuarto(e, animo='dormido', mira=-.7, pie=True):
    """Cuarto de noche con Juan en la cama."""
    e.fondo('#2b2f6b', '#10122e', (820, 420), '#9fb0ff', .25)
    e.rect(620, 270, 330, 360, '#0c1030', 18, borde='#4a4f94', grosor=16, luz=False)
    e.luna(790, 420, 62)
    e.rect(-200, 1180, 1500, 900, '#1a1a40', luz=False)
    e.rect(930, 760, 70, 450, '#6b4428', 20)
    e.rect(350, 990, 640, 190, '#7a4f30', 24)
    e.rect(370, 930, 600, 120, '#e8e9ff', 44)
    e.rect(740, 860, 210, 120, '#ffffff', 50)
    with e.grupo(800, 850, .95, 72):
        e.cara(0, 0, 1.0, animo, JUAN['piel'], JUAN['pelo'], peinado='rastas', mira=mira)
    r = 8 * math.sin(e.t * 2.2)
    e.mancha([(360, 1130), (360, 960), (470, 900 - r), (620, 860 - r), (730, 890), (745, 1130)], '#5a6be0')


def tenis(e, x, y, escala=1.0, giro=0.0, color='#ff3d6e'):
    """Tenis de lado, mirando a la derecha; (x, y) es el centro."""
    with e.grupo(x, y, escala, giro):
        e.mancha([(-190, 60), (-196, -60), (-170, -128), (-96, -122), (-70, -78), (40, -40), (140, -2), (168, 34), (164, 62)], color, sombra=True)
        e.mancha([(90, 62), (96, -18), (150, -4), (198, 36), (190, 66)], '#ffffff')
        for j in range(4):
            e.trazo([(-58 + j * 34, -70 + j * 14), (-24 + j * 34, -90 + j * 16)], '#ffffff', 11)
        e.trazo(curva([(-168, 20), (-80, 34), (30, -18)]), mc.SOL, 22)
        e.rect(-206, 52, 412, 46, '#ffffff', 23)
        e.rect(-206, 78, 412, 20, '#c9d3ee', 10, luz=False)


def mancuerna(e, x, y, escala=1.0, giro=0.0, color='#39415f'):
    with e.grupo(x, y, escala, giro):
        e.rect(-110, -14, 220, 28, '#b9c2da', 12)
        for s in (-1, 1):
            e.rect(s * 92 - 22, -66, 44, 132, color, 16)
            e.rect(s * 134 - 16, -46, 32, 92, claro(color, .15), 12)


def gimnasio(e):
    e.fondo('#4a3f8f', '#17132e', (540, 500), '#c9b4ff', .35)
    e.rect(-200, 1180, 1500, 900, '#241d42', luz=.2)
    e.rect(60, 560, 960, 420, '#6a5fc0', 20, luz=.5)  # espejo
    e.trazo([(140, 900), (360, 600)], '#b7aef5', 16, alfa=.4)
    e.trazo([(230, 930), (480, 600)], '#b7aef5', 10, alfa=.4)
    e.rect(40, 1060, 330, 24, '#8d98bd', 10)
    for j in range(3):
        mancuerna(e, 100 + j * 105, 1030, .34, 0, ('#e23d6d', '#ffb02e', '#17b3a3')[j])


def confeti(e, t0=0.0, n=70, semilla=4):
    import random
    r = random.Random(semilla)
    for _ in range(n):
        x, v, f, c = r.uniform(0, 1080), r.uniform(330, 620), r.uniform(0, 6), r.choice(('#ffcf45', '#ff5a7a', '#4fd0ff', '#6fe08a', '#ffffff'))
        y = -60 - r.uniform(0, 900) + (e.t - t0) * v
        if e.t > t0 and -40 < (y + 900) % 2000 - 60 < 1900:
            with e.grupo(x + 30 * math.sin(e.t * 3 + f), (y + 900) % 2000 - 60, giro=math.degrees(e.t * 4 + f)):
                e.rect(-11, -7, 22, 14, c, 3, luz=False)


def billete(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.rect(-110, -56, 220, 112, '#4aa869', 12, sombra=True)
        e.rect(-96, -43, 192, 86, '#7bd493', 8, luz=False)
        e.circulo(0, 0, 32, '#4aa869', luz=False)
        e.texto('$', 0, 0, 44)


def rotulo(e, texto, x, y, t0, color=mc.ROJO, tinta='#ffffff', tam=70, giro=-4):
    """Letrero que salta en el segundo t0."""
    if e.t < t0:
        return
    w = ancho_texto(texto, tam) + 90
    with e.grupo(x, y, rebote(e.desde(t0, .35)), giro):
        e.rect(-w / 2, -tam * .82, w, tam * 1.64, color, 36, sombra=True)
        e.texto(texto, 0, 0, tam, tinta)


@contextmanager
def silueta(e, color):
    """Todo lo que se dibuje dentro sale de un solo color."""
    e.c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*rgb(color)), skia.BlendMode.kSrcIn)))
    try:
        yield
    finally:
        e.c.restore()


def perro(e, x, y, escala=1.0, mira=0.0):
    pelo, osc = '#d59a55', '#8a5528'
    with e.grupo(x, y, escala):
        e.elipse(0, 4, 190, 22, '#05020f', alfa=.38, luz=False)
        a = 18 * math.sin(e.t * 12)
        e.trazo(curva([(120, -60), (190, -100), (205 + a, -185)]), pelo, 34)
        e.mancha([(-115, 0), (-125, -130), (-70, -270), (70, -270), (130, -130), (120, 0)], pelo)
        e.elipse(0, -110, 66, 92, '#f6dfba')
        for s in (-1, 1):
            e.elipse(s * 62, -14, 50, 25, claro(pelo, .12))
        with e.grupo(0, -350, giro=7 * math.sin(e.t * 1.7)):
            e.circulo(0, 0, 128, pelo)
            for s in (-1, 1):
                e.mancha([(s * 80, -105), (s * 150, -70), (s * 168, 60), (s * 120, 92), (s * 95, 0)], osc)
                ex = s * 48 + mira * 8
                e.elipse(ex, -16, 29, 34, '#ffffff', luz=False)
                e.circulo(ex + mira * 8, -8, 21, '#23152b', luz=False)
                e.circulo(ex + mira * 8 + 7, -17, 8, '#ffffff', luz=False)
                e.trazo(curva([(ex - s * 22, -72), (ex, -70), (ex + s * 24, -54)]), osc, 10)  # cejas de inocente
            e.elipse(0, 52, 64, 46, '#f6dfba')
            e.elipse(0, 28, 25, 18, '#23152b')
            e.trazo(curva([(-32, 60), (-14, 74), (0, 58), (14, 74), (32, 60)]), '#23152b', 8)
            e.elipse(0, 92, 18, 22 + 4 * math.sin(e.t * 12), '#ff7f8c')


def cocina(e, verde):
    """Cocina de noche; `verde` para la cámara de seguridad."""
    pared, piso, mueble, luz = ('#17402c', '#0a2016', '#235a3f', '#3f8f68') if verde else ('#253a75', '#121b40', '#34509a', '#6d8fe0')
    e.fondo(pared, oscuro(pared, .45))
    e.rect(-200, 1130, 1500, 900, piso, luz=False)
    e.rect(60, 560, 270, 590, mueble, 26, luz=.3)  # nevera
    e.trazo([(60, 770), (330, 770)], piso, 8)
    for y in (680, 840):
        e.trazo([(295, y), (295, y + 60)], luz, 13)
    e.rect(360, 890, 420, 260, mueble, 12, luz=.2)  # mesón
    e.rect(345, 868, 450, 34, luz, 10, luz=.2)
    e.trazo([(570, 920), (570, 1140)], piso, 6)
    e.rect(420, 470, 300, 220, oscuro(pared, .5), 14, luz=False)  # ventana
    e.circulo(650, 535, 30, luz, luz=False)
    e.trazo([(570, 470), (570, 690)], mueble, 12)
    e.trazo([(420, 580), (720, 580)], mueble, 12)
    e.rect(840, 500, 250, 650, oscuro(pared, .55), 10, luz=False)  # puerta


def tarjeta(e, x, y, escala=1.0, giro=0.0, color=mc.AZUL):
    with e.grupo(x, y, escala, giro):
        e.rect(-60, -38, 120, 76, color, 12, sombra=True)
        e.rect(-44, -16, 26, 20, mc.SOL, 5)
        e.trazo([(-42, 20), (30, 20)], '#ffffff', 6)


def sombrero(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.mancha([(-84, 0), (-74, -92), (-30, -112), (0, -96), (30, -112), (74, -92), (84, 0)], '#7a5434')
        e.rect(-84, -30, 168, 26, '#2a1c1c', luz=False)
        e.elipse(0, 0, 150, 24, '#8d6340')


def papel(e, x, y, w, h, giro, k, pinta):
    """Nota clavada que entra de golpe; k = avance 0..1."""
    if k <= 0:
        return
    with e.grupo(x, y, 1 + .7 * (1 - frena(k)), giro, alfa=limita(k * 3)):
        e.rect(-w / 2, -h / 2, w, h, '#fffaf0', 10, sombra=True, luz=False)
        pinta()
        e.circulo(0, -h / 2 + 16, 15, mc.ROJO)


def sofa(e, x, y):
    with e.grupo(x, y):
        e.elipse(0, 4, 400, 24, '#05020f', alfa=.35, luz=False)
        e.rect(-350, -330, 700, 260, '#2f8f86', 60)
        e.rect(-330, -170, 660, 130, '#3fb0a4', 40)
        for s in (-1, 1):
            e.rect(s * 355 - 55, -240, 110, 230, '#37a096', 50)


def sala(e):
    e.fondo('#ffcf8a', '#f08a5c', (540, 500), '#ffffff', .45)
    e.rect(-100, 1170, 1300, 900, '#a8553c', luz=.2)
    e.rect(120, 300, 250, 190, '#ffffff', 14, sombra=True)
    e.rect(138, 318, 214, 154, '#7fc6e8', 6, luz=False)
    e.mancha([(138, 472), (200, 390), (260, 440), (310, 380), (352, 472)], '#3fa66a', luz=False)


def sobre(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.rect(-120, -80, 240, 160, '#ffffff', 20, sombra=True)
        e.trazo([(-108, -66), (0, 22), (108, -66)], '#8fa6dd', 9)
        e.circulo(98, -70, 32, mc.ROJO)
        e.texto('1', 98, -70, 40)
