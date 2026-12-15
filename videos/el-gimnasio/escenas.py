"""Mini historia: dos años pagando un gimnasio al que Juan fue una sola vez."""
from reparto import *

DEPORTE = {**JUAN, 'ropa': '#ffb02e', 'pantalon': '#23263a'}


def cinta(e, x, y, s=1.0):
    """Cinta de la frente; (x, y) es el centro de la cara."""
    with e.grupo(x, y, s):
        e.trazo(curva([(-98, -42), (-50, -66), (0, -72), (50, -66), (98, -42)]), '#e23d6d', 26)


def selfie(e, x, y, s=1.0, giro=0.0):
    """La única foto."""
    with e.grupo(x, y, s, giro):
        e.rect(-210, -250, 420, 500, '#ffffff', 16, sombra=True, luz=False)
        c = mc.redondo(-184, -224, 368, 384, 10)
        e.forma(c, '#6a5fc0', luz=.5)
        with e.recorte(c):
            mancuerna(e, 110, -150, .7, -24)
            retrato(e, -10, -10, 1.15, DEPORTE, 'feliz')
            cinta(e, -10, -10, 1.15)
        e.texto('#VidaNueva', 0, 204, 48, '#6a5fc0')


def escena_1(e):
    d, u = e.dice('dos'), e.dice('una')
    gimnasio(e)
    with e.camara(1.02 + .06 * e.p):
        e.elipse(540, 1262, 420, 34, '#1a1533', luz=.2)
        e.persona(540, 1250, 1.2, 'normal', 'feliz' if e.t < u - .3 else 'triste', mira=.5 * math.sin(e.t * 2), **DEPORTE)
        cinta(e, 540, 1250 - 520 * 1.2, 1.2)
        mancuerna(e, 655, 985, .8, -8)
    rotulo(e, 'PAGUÉ: 24 MESES', 540, 290, d - .1, mc.ROJO, tam=86, giro=-3)
    rotulo(e, 'FUI: 1 VEZ', 540, 455, u - .1, mc.SOL, mc.TINTA, 92, 3)
    e.vineta(.45)


def escena_2(e):
    p, f = e.dice('pagué'), e.dice('foto')
    if e.t < p - .15:
        e.fondo('#1b2160', '#070a22', (540, 600), '#7f8fff', .35)
        e.estrellas(60)
        with e.camara(1.02 + .05 * e.p):
            for j, (x, y, c) in enumerate(((230, 420, '#ffcf45'), (850, 360, '#ff5a7a'), (540, 560, '#4fd0ff'), (170, 700, '#6fe08a'), (910, 680, '#ffcf45'))):
                e.estallido(x, y, j * .42, c, 18, 260, .9)
                e.estallido(x, y, 1.6 + j * .3, c, 18, 240, .9)
            e.persona(540, 1250, 1.15, 'animo', 'feliz', **JUAN)
        rotulo(e, '¡FELIZ ENERO!', 540, 330, e.dice('enero') - .1, '#6a5fc0', tam=100)
        e.vineta(.5)
        return
    gimnasio(e)
    with e.camara(1.03 + .04 * e.p):
        e.persona(540, 1250, 1.2, 'señala', 'feliz', mira=.8, **DEPORTE)
        cinta(e, 543, 1250 - 520 * 1.2, 1.2)
        with e.grupo(828, 660, 1.1, 8):  # teléfono de la selfie
            e.rect(-48, -92, 96, 184, '#0a1030', 22, sombra=True, borde='#8fb0ff', grosor=5)
        if e.t < f:
            rotulo(e, '−RD$1,500', 400, 340, p, mc.ROJO, tam=92)
        else:
            selfie(e, 540, 660, 1.35 * rebote(e.desde(f + .05, .35)), -5)
    e.destello(f, d=.4, alfa=1)
    e.vineta(.4)


def escena_3(e):
    d, v = e.dice('dolía'), e.dice('volví')
    with e.camara(1.1, 600, 830, temblor=8 * (1 - e.desde(d, .5)) if e.t > d else 0):
        cuarto(e, 'triste', mira=-.4)
        for x, y, g in ((520, 960, 40), (640, 930, -40)):  # curitas en la cobija
            with e.grupo(x, y, 1, g):
                e.rect(-46, -16, 92, 32, '#f2c79a', 14)
                e.rect(-16, -14, 32, 28, '#ffe4c8', 4, luz=False)
        for j in range(6):  # rayos de dolor
            a = math.radians(-160 + j * 36)
            r = 190 + 16 * math.sin(e.t * 16 + j)
            x, y = 800 + r * math.cos(a), 850 + r * math.sin(a)
            if e.t > d - .1:
                e.trazo([(x, y), (x + 26 * math.cos(a + .6), y + 26 * math.sin(a + .6)), (x + 52 * math.cos(a), y + 52 * math.sin(a))], '#ff6a74', 11)
    if e.t < v - .2:
        rotulo(e, '¡AY! ¡AY! ¡AY!', 400, 380, d, mc.ROJO, tam=86)
    else:
        rotulo(e, 'NO VOLVÍ', 400, 380, v - .2, '#151a2e', mc.SOL, 110)
    e.vineta(.55)


MESES = ('ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC')


def escena_4(e):
    f, m, t = e.dice('febrero'), e.dice('marzo'), e.dice('todos')
    e.fondo('#4a2050', '#150a20', (540, 560), '#ff8fb0', .35)
    with e.camara(1.01 + .04 * e.p, temblor=5 if e.t > t else 0):
        for j in range(24):
            t1 = 0 if j == 0 else f if j == 1 else m if j == 2 else t + (j - 3) * .045
            if e.t < t1 - .05:
                continue
            x, y = 165 + j % 6 * 150, 270 + j // 6 * 158
            with e.grupo(x, y, 1 + .7 * (1 - frena(e.desde(t1 - .05, .2)))):
                e.rect(-68, -70, 136, 140, '#ffffff', 18, sombra=True, luz=False)
                e.rect(-68, -70, 136, 46, '#6a5fc0' if j else '#1fa463', 18, luz=False)
                e.texto(MESES[j % 12], 0, -47, 32)
                e.texto('−1,500', 0, 22, 35, mc.ROJO)
        # la mancuerna cobradora
        with e.grupo(800, 1120, rebote(e.desde(.1, .4)), 6 * math.sin(e.t * 6)):
            mancuerna(e, 0, 0, 1.35, 0, '#e23d6d')
            for s in (-1, 1):
                e.circulo(s * 34, -26, 24, '#ffffff', luz=False)
                e.circulo(s * 34 - 7, -22, 12, '#23152b', luz=False)
                e.trazo([(s * 58, -70), (s * 16, -52)], '#23152b', 10)
            e.trazo(arco(0, 8, 34, 26, 15, 150), '#23152b', 9)
        with e.grupo(250, 1235):
            e.persona(0, 15, .62, 'normal', 'dormido', **JUAN)
            e.zetas(50, -330, 52)
    e.vineta(.4)


def escena_5(e):
    f = e.dice('foto')
    n = round(entre(0, 36000, suave(e.desde(.05, e.dice('pesos') + .1))) / 100) * 100
    e.fondo('#3a1522', '#0c0408')
    e.rect(-100, 1140, 1300, 900, '#1c0a10', luz=False)
    e.rayo(540, -60, '#ffe9a8', .32, 1500, .3)
    with e.camara(1.02 + .08 * e.p):
        with e.grupo(540, 780):
            e.rect(-290, -330, 580, 660, '#c8962e', 18, sombra=True)
            e.rect(-256, -296, 512, 592, '#8a6118', 8, luz=False)
            selfie(e, 0, 0, 1.08)
        for s in (-1, 1):  # cordón de museo
            e.rect(540 + s * 380 - 12, 1020, 24, 220, '#c8962e', 10)
            e.circulo(540 + s * 380, 1012, 24, mc.SOL)
        e.trazo(curva([(160, 1050), (540, 1170), (920, 1050)]), '#c22a3a', 22)
    with e.grupo(540, 320, 1 + .06 * math.sin(min(1, e.desde(f, .3)) * math.pi)):
        e.texto(f'RD${n:,}', 0, 0, 172, mc.SOL, borde='#1a0508', sombra=True)
    e.vineta(.6)


def escena_6(e):
    m, s = e.dice('mis'), e.dice('suscripciones')
    mc.fondo(e, (640, 700))
    filas = (('Gimnasio', 1500, '#e23d6d'), ('Películas', 450, '#7b4ee0'), ('Música', 300, '#1fa463'))
    with e.camara(1.01 + .04 * e.p):
        with e.grupo((1 - rebote(e.desde(0, .45))) * 600, 0):
            mc.telefono(e, 660, 720, 660, 980)
            e.texto('Lo que se te va', 376, 452, 44, mc.TINTA, 'l')
            e.texto('Suscripciones · cada mes', 376, 506, 29, mc.GRIS, 'l', negra=False)
            for j, (n, v, c) in enumerate(filas):
                t1 = m + .5 + (2 - j) * .3
                if e.t > t1:
                    with e.grupo(660, 600 + j * 124, rebote(e.desde(t1, .3))):
                        e.rect(-290, -52, 580, 104, '#ffffff', 24, luz=False)
                        if j == 0 and e.t > s - .2:
                            e.trazo(mc.redondo(-290, -52, 580, 104, 24), mc.ROJO, 9, alfa=.6 + .4 * math.sin(e.t * 12))
                        e.circulo(-232, 0, 36, c)
                        if j == 0:
                            mancuerna(e, -232, 0, .17, -30, '#ffffff')
                        else:
                            e.texto(n[0], -232, 0, 40)
                        e.texto(n, -176, 0, 38, mc.TINTA, 'l')
                        e.texto(f'−RD${v:,}', 270, 0, 38, mc.ROJO, 'r')
            if e.t > s - .1:
                with e.grupo(660, 1040, rebote(e.desde(s - .1, .35))):
                    e.rect(-290, -66, 580, 132, mc.AZUL, 34, sombra=True)
                    e.texto('Total al mes', -260, 0, 36, '#dfe9ff', 'l')
                    e.texto('RD$2,250', 262, 0, 56, mc.SOL, 'r')
        mc.chelito(e, 175, 1235, .95, 'atento' if e.t < s else 'feliz', 'señala', mira=.8)
        sombrero(e, 168, 1235 - .95 * 268 + 4.5 * math.sin(e.t * 3), 1.0, -7)
    aviso(e)
    e.vineta(.3)


def escena_7(e):
    en, a = e.dice('entré'), e.dice('aplausos')
    if e.t < en - .05:
        e.fondo('#8fd3ff', '#ffe2b8', (800, 360), '#ffffff', .5)
        e.rect(-200, 1180, 1500, 900, '#7a6f8f', luz=.2)
        with e.camara(1 + .25 * suave(e.desde(0, en)), 640, 800):
            e.rect(330, 420, 800, 780, '#6a5fc0', 14, luz=.3)
            e.rect(400, 480, 560, 130, '#23263a', 20, sombra=True)
            mancuerna(e, 470, 545, .3, -20, '#ffffff')
            e.texto('GIMNASIO', 735, 545, 70, mc.SOL)
            e.rect(560, 760, 260, 440, '#2a2550', 12)
            e.rect(580, 780, 220, 420, '#bfe6ff', 8, luz=.4)
            e.persona(entre(160, 420, suave(e.t / max(.4, en))), 1250, 1.0, 'normal', 'serio', camina=e.t * 8, mira=.8, **JUAN)
        e.vineta(.35)
        return
    gimnasio(e)
    with e.camara(1.04 + .05 * e.desde(en, 2)):
        with e.grupo(540, 330, rebote(e.desde(en, .4))):
            e.rect(-430, -84, 860, 168, '#e23d6d', 30, sombra=True)
            e.texto('¡BIENVENIDO!', 0, 0, 112)
        salta = lambda f: 1245 - 34 * abs(math.sin(e.t * 7 + f)) * (e.t > a - .3)
        e.persona(190, salta(0), .95, 'animo', 'feliz', **{**PRIMO, 'ropa': '#17b3a3', 'piel': '#e0b08a', 'pelo': '#a8592c'})
        melena(e, 890, salta(1.2) - 494, .95, COACH)
        e.persona(890, salta(1.2), .95, 'animo', 'feliz', **COACH)
        e.persona(540, 1255, 1.1, 'normal', 'sorpresa', **JUAN)
    confeti(e, en - 1)
    e.destello(en - .05, d=.3, alfa=.8)
    e.vineta(.3)


def escena_8(e):
    f, n = e.dice('favorito'), e.dice('paga')
    gimnasio(e)
    with e.camara(1.03 + .06 * e.p):
        melena(e, 540, 820, 2.15, COACH)
        retrato(e, 540, 820, 2.15, COACH, 'feliz', .2 * math.sin(e.t * 3), e.voz)
        for s in (-1, 1):
            e.circulo(540 + s * 212, 896, 20, mc.SOL)
        e.trazo(curva([(880, 1200), (930, 1440), (720, 1370)]), oscuro(COACH['ropa'], .12), 100)
        with e.grupo(880, 1010, rebote(e.desde(f - .1, .4)), 5 * math.sin(e.t * 5)):  # trofeo
            for s in (-1, 1):
                e.trazo(arco(s * 78, -50, 44, 50, 0, 359.9), '#e0a020', 17)
            e.mancha([(-92, -130), (92, -130), (70, 0), (0, 60), (-70, 0)], mc.SOL, sombra=True)
            e.rect(-16, 46, 32, 60, '#e0a020')
            e.rect(-70, 100, 140, 44, '#7a4a22', 10)
            e.texto('1', 0, -52, 100, '#b36a08')
        e.circulo(880, 1170, 54, COACH['piel'])
    confeti(e, -2, 40, 9)
    if e.t < n - .3:
        rotulo(e, 'CLIENTE FAVORITO', 540, 320, f - .1, '#6a5fc0', tam=82)
    else:
        rotulo(e, 'PAGA Y NO VIENE', 540, 320, n - .1, mc.ROJO, tam=86)
    e.vineta(.35)


def escena_9(e):
    f = e.dice('foto')
    e.fondo('#6a5fc0', '#2a2458', (540, 660), '#e8dcff', .4)
    for j in range(9):
        e.trazo([(j * 135, 0), (j * 135, 1180)], '#5a50ad', 6, alfa=.6)
    e.rect(-100, 1180, 1300, 900, '#241d42', luz=.2)
    z = frena(e.desde(f - .1, .4))
    with e.camara(1 + .18 * z, 540, 800 - 90 * z):
        e.rayo(540, -80, '#fff0b8', .3, 1400, .3)
        e.rect(230, 300, 620, 800, '#c8962e', 20, sombra=True)
        e.rect(262, 332, 556, 736, '#fff8e6', 10, luz=False)
        selfie(e, 540, 640, 1.02)
        e.rect(290, 924, 500, 116, '#23263a', 16)
        e.texto('CLIENTE DEL MES', 540, 962, 50, mc.SOL)
        e.texto('24 veces seguidas', 540, 1012, 34, '#ffffff')
        for s in (-1, 1):  # velitas de altar
            x = 540 + s * 390
            e.rect(x - 24, 1080, 48, 100, '#f4ead2', 10)
            a = 6 * math.sin(e.t * 11 + s)
            e.brillo(x, 1040, 130, '#ff9d3a', .6)
            e.mancha([(x - 14, 1066), (x + a, 1006), (x + 14, 1066), (x, 1078)], '#ffb03a', luz=False)
    if z < .5:
        pass
    else:
        reaccion(e, 165, 420, 112, JUAN, 'sorpresa', .7)
    e.vineta(.45)


def guagua(e, x, y, s=1.0):
    with e.grupo(x, y + 5 * math.sin(e.t * 17), s, .6 * math.sin(e.t * 13)):
        e.elipse(0, 6, 390, 22, '#05020f', alfa=.35, luz=False)
        e.rect(-370, -470, 740, 420, '#ffc21f', 50, sombra=True)
        e.rect(-370, -190, 740, 46, '#1f7fd6', luz=False)
        for j in range(4):
            e.rect(-330 + j * 170, -420, 146, 150, '#bfe6ff', 18, luz=.4)
        with e.recorte(mc.redondo(-330, -420, 146, 150, 18)):  # el primo va cómodo
            e.cara(-257, -338, .62, 'feliz', PRIMO['piel'], PRIMO['pelo'])
        for w in (-220, 220):
            e.circulo(w, -46, 62, '#1b1724')
            e.circulo(w, -46, 28, '#c9cfdd')
            a = e.t * 15
            e.trazo([(w + 24 * math.cos(a), -46 + 24 * math.sin(a)), (w - 24 * math.cos(a), -46 - 24 * math.sin(a))], '#6d7488', 7)
        e.texto('LA GUAGUA', 0, -100, 46, '#7a4a08')


def escena_10(e):
    g, c = e.dice('gratis'), e.dice('corriendo')
    if e.t < e.dice('ahora') - .12:
        mc.fondo(e)
        with e.camara(1.05, temblor=10 * (1 - e.desde(e.dice('cancelé'), .4))):
            selfie(e, 540, 720, 1.4, -4)
            k = e.desde(e.dice('cancelé'), .16)
            with e.grupo(540, 760, 2.2 - 1.2 * k, -11, alfa=k):
                e.rect(-390, -100, 780, 200, '#fff1f1', 22, sombra=True, borde=mc.ROJO, grosor=16, luz=False)
                e.texto('CANCELADO', 0, 0, 118, mc.ROJO)
        e.vineta(.4)
        return
    e.fondo('#6fc8ff', '#ffe2b8', (800, 360), '#ffffff', .5)
    v = e.t * 760  # la calle pasa
    for j in range(7):
        x = (j * 260 - v * .35) % 1820 - 320
        h = 340 + (j * 97) % 220
        e.rect(x, 1130 - h, 240, h, ('#ff8f7a', '#ffd166', '#6fc3b2', '#b79bf0', '#ff9fbf', '#8fd06a', '#f2a65a')[j], 8, luz=.2)
        for q in range(2):
            e.rect(x + 34 + q * 100, 1130 - h + 60, 66, 90, '#fff7e0', 8, luz=False)
    e.rect(-200, 1120, 1500, 900, '#6b6480', luz=.2)
    for j in range(7):
        e.rect((j * 240 - v) % 1680 - 240, 1300, 130, 18, '#ffe9a8', 8, luz=False)
    aleja = suave(e.desde(c, e.dur - c))
    guagua(e, 730 + 150 * aleja, 1180, .9)
    e.persona(230, 1262, .95, 'normal', 'sorpresa', camina=e.t * 17, mira=.9, **DEPORTE)
    cinta(e, 230, 1262 - 520 * .95, .95)
    for j in range(3):  # sudor y velocidad
        q = (e.t * 2.2 + j / 3) % 1
        e.elipse(130 - 90 * q, 720 + j * 26 - 30 * q, 10, 14, '#8fd8ff', alfa=1 - q, luz=False)
        e.trazo([(90 - 60 * q, 900 + j * 90), (-10 - 60 * q, 900 + j * 90)], '#ffffff', 8, alfa=.7 * (1 - q))
    rotulo(e, '¡EJERCICIO GRATIS!', 540, 330, g - .1, '#1fa463', tam=86)
    e.vineta(.3)


def portada(e):
    gimnasio(e)
    e.rayo(540, -60, '#ffe9a8', .3, 1700, .32)
    selfie(e, 540, 1130, 1.75, -5)
    e.vineta(.45)
    e.texto('FUI UNA VEZ', 540, 290, 150, borde='#12081c', sombra=True)
    e.texto('ME COSTÓ', 540, 440, 96, borde='#12081c', sombra=True)
    e.texto('RD$36,000', 540, 585, 172, mc.SOL, borde='#12081c', sombra=True)
