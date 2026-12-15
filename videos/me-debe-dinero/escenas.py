"""Mini historia: el amigo que debe dos mil pesos y sube fotos en la playa."""
from reparto import *


def foto_playa(e, x, y, escala, giro=0.0):
    """Foto publicada: el amigo en la playa."""
    with e.grupo(x, y, escala, giro):
        e.rect(-300, -370, 600, 740, '#ffffff', 34, sombra=True, luz=False)
        c = mc.redondo(-270, -280, 540, 500, 20)
        with e.recorte(c):
            with e.grupo(-290, -420, .54):
                playa(e)
            retrato(e, 20, -20, 1.25, AMIGO, 'feliz')
            lentes(e, 20, -20, 1.25)
        e.circulo(-232, -325, 28, AMIGO['ropa'])
        e.texto('tu.amigo.del.alma', -190, -325, 34, mc.TINTA, 'l')
        e.mancha([(-250, 262), (-232, 248), (-214, 262), (-196, 248), (-178, 262), (-214, 308)], mc.ROJO)
        e.texto('Aquí, sufriendo', -150, 278, 38, mc.TINTA, 'l')


def escena_1(e):
    d, f = e.dice('debe'), e.dice('acaba')
    e.fondo('#ff9d5c', '#8a2f4e', (540, 620), '#fff0b0', .45)
    e.polvo('#fff3c4', 26)
    e.elipse(540, 1270, 720, 80, '#5f1f3c', luz=.2)
    k = suave(e.desde(f - .1, .4))
    with e.camara(1.02 + .05 * e.p):
        if k < 1:
            with e.grupo(0, 0, alfa=1 - k):
                e.persona(540, 1250, 1.35, 'normal', 'serio', mira=.6 * math.sin(e.t * 2), **JUAN)
                rotulo(e, 'ME DEBE RD$2,000', 540, 380, d - .05, tam=84)
        if k > 0:
            foto_playa(e, 540, 720 + 700 * (1 - frena(k)), 1.25, -3)
            if e.t > f + .9:
                reaccion(e, 890, 1130, 130, JUAN, 'serio', -.9)
    e.vineta(.4)


def calle(e):
    e.fondo('#8fd3ff', '#ffe2b8', (800, 360), '#ffffff', .5)
    for j, (x, w, h, c) in enumerate(((-40, 320, 560, '#ff8f7a'), (270, 300, 460, '#ffd166'), (560, 260, 620, '#6fc3b2'), (810, 330, 500, '#b79bf0'))):
        e.rect(x, 1120 - h, w, h + 20, c, 8, luz=.25)
        for a in range(2):
            for b in range(2):
                e.rect(x + 45 + a * (w - 160), 1120 - h + 60 + b * 170, 70, 96, '#fff7e0', 8, luz=False)
    e.rect(-200, 1120, 1500, 900, '#7a6f8f', luz=.2)
    e.rect(-200, 1120, 1500, 26, '#e8e1f2', luz=False)


def escena_2(e):
    calle(e)
    with e.camara(1.03 + .04 * e.p):
        e.persona(310, 1250, 1.12, 'normal', 'feliz', mira=.8, **JUAN)
        e.persona(770, 1250, 1.12, 'piensa', 'triste', mira=-.8, **AMIGO)
        p = e.dice('pidió')
        for j in range(2):
            q = e.desde(p + j * .18, .5)
            if 0 < q < 1:
                billete(e, entre(400, 690, suave(q)), 900 - 190 * math.sin(math.pi * q), .85, 20 * math.sin(q * 6))
        with e.grupo(540, 360, rebote(e.desde(.02, .35)), -3):
            e.rect(-190, -78, 380, 156, '#ffffff', 30, sombra=True, luz=False)
            e.texto('MARZO', 0, 0, 84, mc.ROJO)
    e.c.drawColor(skia.Color(120, 80, 30, 40))  # recuerdo
    e.vineta(.5)


def escena_3(e):
    j = e.dice('juro')
    calle(e)
    with e.camara(1.05 + .08 * e.p):
        retrato(e, 540, 800, 2.35, AMIGO, 'feliz', .2, e.voz)
        if e.t > j - .2:
            e.trazo([(1010, 1800), (950, 1360)], AMIGO['ropa'], 150)  # mano jurando
            e.trazo([(942, 1300), (915, 1110)], AMIGO['piel'], 80)
            e.circulo(912, 1080, 58, AMIGO['piel'])
            for q in (-30, 12):
                e.trazo([(912 + q * .9, 1050), (912 + q * 1.6, 900)], AMIGO['piel'], 34)
        with e.grupo(540, 330, rebote(e.desde(e.dice('viernes') - .05, .35)), -3):
            e.rect(-390, -70, 780, 140, '#1fa463', 44, sombra=True)
            e.texto('«El viernes te pago»', 0, 0, 72)
        e.estallido(910, 890, j, '#ffffff', 10, 190)
    e.vineta(.45)


def escena_4(e):
    v = e.dice('viernes')
    n = int(entre(1, 28, suave(e.desde(.1, v + .1))))
    e.fondo(mezcla('#8fb6ff', '#6a5a8f', e.p), mezcla('#e9d8ff', '#241d3d', e.p), (540, 480), '#ffffff', .35)
    e.elipse(540, 1270, 720, 80, '#2c2348', luz=.2)
    with e.camara(1.02 + .05 * e.p):
        for j in range(7):  # hojas que se van
            q = (e.t * 1.5 + j / 7) % 1
            if e.t < v + .5:
                with e.grupo(540 + 560 * q * (-1) ** j, 480 - 260 * math.sin(math.pi * q) + 420 * q, 1 - .4 * q, 220 * q * (-1) ** j, alfa=1 - q):
                    e.rect(-120, -110, 240, 220, '#ffffff', 16, luz=False)
                    e.texto('VIE', 0, 0, 70, mc.GRIS)
        with e.grupo(540, 450):
            e.rect(-220, -210, 440, 420, '#ffffff', 34, sombra=True, luz=False)
            e.rect(-220, -210, 440, 116, mc.ROJO, 34, luz=False)
            e.texto('VIERNES', 0, -152, 76)
            e.texto(f'#{n}', 0, 58, 190, mc.TINTA)
        e.persona(540, 1250, .9, 'normal', 'serio', mira=0, **JUAN)
        b = suave(e.desde(.3, v))  # le crece la barba esperando
        e.mancha([(492, 800), (588, 800), (596, 846 + 60 * b), (540, 850 + 210 * b), (484, 846 + 60 * b)], '#e9e6f5')
        for s in (-1, 1):
            e.trazo([(540 + s * 8, 816), (540 + s * 36, 822)], '#cfcae3', 5)
    e.vineta(.45)


def langosta(e, x, y, s=1.0):
    with e.grupo(x, y, s):
        e.elipse(0, 120, 400, 110, '#ffffff', sombra=True)
        e.elipse(0, 108, 310, 74, '#e6eef8')
        rojo = '#e8432e'
        for q in (-1, 1):
            e.trazo(curva([(q * 60, -40), (q * 190, -70), (q * 220, -170)]), rojo, 34)
            e.mancha([(q * 220, -150), (q * 290, -215), (q * 270, -320), (q * 225, -262), (q * 180, -318), (q * 160, -210)], rojo)
            for j in range(3):
                e.trazo([(q * 60, 10 + j * 34), (q * 150, 44 + j * 34)], oscuro(rojo, .15), 13)
            e.trazo(curva([(q * 22, -110), (q * 60, -240), (q * 130 + 10 * math.sin(e.t * 4), -330)]), rojo, 8)
        for j in range(5):
            e.elipse(0, 130 - j * 42, 58 + j * 7, 36, claro(rojo, .05 * (j % 2)))
        e.elipse(0, -74, 84, 70, rojo)
        for q in (-1, 1):
            e.circulo(q * 34, -112, 19, '#ffffff', luz=False)
            e.circulo(q * 34, -110, 10, '#23152b', luz=False)
        e.circulo(200, 92, 46, '#ffe14d')
        e.circulo(200, 92, 34, '#fff6b0', luz=False)


def escena_5(e):
    ts = [e.dice(w) for w in ('langosta', 'yate', 'masaje')]
    i = sum(e.t > t - .12 for t in ts) - 1
    e.fondo('#1a1430', '#0a0814')
    t0 = ts[i] - .12 if i >= 0 else 0
    with e.camara(1.02):
        with movil(e, 540, 730, 760, 1090, 0, 1 + .05 * (1 - e.desde(t0, .2)), '#241a44'):
            if i < 0:
                with e.grupo(-540, -800):
                    playa(e, 1150)
                retrato(e, 0, 60, 1.9, AMIGO, 'feliz')
                lentes(e, 0, 60, 1.9)
            elif i == 0:
                e.rect(-400, -600, 800, 1200, '#ff9d5c', luz=.4)
                langosta(e, 0, 120, .92)
            elif i == 1:
                with e.grupo(-540, -800):
                    e.fondo('#4cc3ff', '#d9f4ff', (820, 400), '#ffffff', .5)
                    e.rect(-300, 960, 1800, 900, '#1480b8', luz=.2)
                with e.grupo(0, 170 + 10 * math.sin(e.t * 3), 1, 3 * math.sin(e.t * 2)):
                    with e.grupo(40, -150, .62):
                        e.persona(0, 130, 1.0, 'animo', 'feliz', **AMIGO)
                        lentes(e, 0, -390)
                    e.rect(-190, -110, 330, 110, '#eaf2ff', 26)
                    for q in range(4):
                        e.circulo(-140 + q * 74, -55, 22, '#2b6fb5', luz=False)
                    e.mancha([(-330, 0), (320, -20), (360, -30), (270, 120), (-270, 120)], '#ffffff', sombra=True)
                    e.trazo([(-296, 54), (300, 46)], mc.AZUL, 16)
                for j in range(3):
                    e.trazo(curva([(-420 + q * 100, 310 + j * 70 + 12 * math.sin(q * 1.3 + e.t * 3 + j)) for q in range(9)]), '#7fd4f5', 9, alfa=.7)
            else:
                e.rect(-400, -600, 800, 1200, '#bfe8cf', luz=.4)
                e.rect(-400, 140, 800, 500, '#ffffff', 30)
                retrato(e, 0, 20, 1.75, {**AMIGO, 'ropa': '#ffffff'}, 'feliz')
                for s in (-1, 1):  # pepinos
                    e.circulo(s * 68, 22, 52, '#3f9a4a')
                    e.circulo(s * 68, 22, 42, '#c9f0a8', luz=False)
                e.mancha([(-180, -90), (-150, -250), (0, -300), (150, -250), (180, -90), (0, -130)], '#ffffff')
            for j in range(3):  # barras de historias
                e.rect(-330 + j * 224, -496, 208, 12, '#ffffff', 6, alfa=.4, luz=False)
                a = 1 if j < i else limita((e.t - t0) / .8) if j == max(i, 0) else 0
                if a > 0:
                    e.rect(-330 + j * 224, -496, 208 * a, 12, '#ffffff', 6, luz=False)
            e.circulo(-300, -440, 28, AMIGO['ropa'])
            e.texto('tu.amigo.del.alma', -258, -440, 36, ancla='l', sombra=True)
        if i >= 0:
            rotulo(e, ('LANGOSTA', 'YATE', 'MASAJE')[i], 540, 1130, t0, mc.SOL, mc.TINTA, 92)
        reaccion(e, 905, 1010, 118, JUAN, 'serio' if i < 1 else 'triste', -.9)
    e.vineta(.35)


def chat(e, arriba):
    """Cabecera y fondo de una conversación cualquiera; `arriba` es el borde superior de la pantalla."""
    e.rect(-400, -600, 800, 1200, '#f1ece4', luz=False)
    e.rect(-400, arriba, 800, 140, '#2a7d6c', luz=False)
    e.circulo(-270, arriba + 72, 38, AMIGO['ropa'])
    e.texto('Amigo del alma', -212, arriba + 54, 42, ancla='l')
    e.texto('en línea', -212, arriba + 98, 28, '#cdeee5', 'l', negra=False)


def escena_6(e):
    b1, o, b2 = e.dice('borré'), e.dice('otro'), e.dice('borré', 2)
    e.fondo('#5a4a8f', '#1b1533', (540, 500), '#c9b4ff', .3)
    textos = (('Oye, ¿y mis 2,000?', .15, b1), ('jaja ¿y el clima?', o - .35, b2))
    with e.camara(1.01 + .04 * e.p):
        with movil(e, 540, 660, 740, 960, 0):
            chat(e, -460)
            e.rect(-260, -270, 420, 92, '#ffffff', 26, luz=False)
            e.texto('El viernes te pago', -232, -224, 40, mc.TINTA, 'l')
            e.rect(-330, 290, 660, 120, '#ffffff', 56, sombra=True, luz=False)
            s = ''
            for t, a, b in textos:
                if e.t > a:
                    n = round(len(t) * e.desde(a, max(.3, b - a - .25)))
                    s = t[:max(0, round(n * (1 - e.desde(b, .35))))]
            e.texto(s + ('|' if e.t % .6 < .35 else ''), -290, 350, 50, mc.TINTA, 'l')
            if not s:
                e.texto('Mensaje', -276, 350, 46, '#b5bccb', 'l', negra=False)
        reaccion(e, 880, 800, 135, JUAN, 'triste' if e.t > b1 else 'serio', -.8)
        for j in range(2):  # gotas de sudor
            q = (e.t * .9 + j * .5) % 1
            e.elipse(972 + j * 20, 720 + 90 * q, 8, 13, '#8fd8ff', alfa=1 - q, luz=False)
    e.vineta(.4)


def recordatorio(e, x, y, escala=1.0, giro=0.0):
    """Imagen que se comparte con lo que deben."""
    with e.grupo(x, y, escala, giro):
        e.rect(-230, -190, 460, 380, mc.AZUL, 34, sombra=True, luz=.4)
        e.texto('Recordatorio', 0, -136, 46)
        e.texto('RD$2,000', 0, -56, 82, mc.SOL)
        e.texto('pendiente desde marzo', 0, 18, 33, '#dfe9ff', negra=False)
        mc.chelito(e, 0, 176, .42, 'feliz', 'arriba', chispas=False)


def escena_7(e):
    m, r = e.dice('mis'), e.dice('recordatorio')
    mc.fondo(e, (640, 700))
    with e.camara(1.01 + .04 * e.p):
        with e.grupo((1 - rebote(e.desde(0, .45))) * 600, 0):
            mc.telefono(e, 660, 720, 660, 980)
            e.texto('Lo que te deben', 376, 452, 40, mc.TINTA, 'l')
            k = rebote(e.desde(m - .3, .35))
            if k > 0:
                with e.grupo(660, 550, k):
                    e.rect(-290, -56, 580, 112, '#ffffff', 24, luz=False)
                    e.circulo(-232, 0, 38, AMIGO['ropa'])
                    e.texto('A', -232, 0, 42)
                    e.texto('Amigo del alma', -178, -18, 32, mc.TINTA, 'l')
                    e.texto('Desde marzo', -178, 22, 27, mc.GRIS, 'l', negra=False)
                    e.texto('RD$2,000', 272, 0, 36, '#1c9c5a', 'r')
            if e.t > r - .1:
                recordatorio(e, 660, 850, 1.1 * rebote(e.desde(r - .1, .4)), -2)
                with e.grupo(660, 1130, rebote(e.desde(r + .25, .35))):
                    e.rect(-210, -48, 420, 96, '#1fa463', 48, sombra=True)
                    e.texto('Compartir', 0, 0, 50)
        mc.chelito(e, 175, 1235, .95, 'feliz' if e.t > r else 'atento', 'señala', mira=.8)
    aviso(e)
    e.vineta(.3)


def escena_8(e):
    m, v = e.dice('mandé'), e.dice('visto')
    e.fondo('#5a4a8f', '#1b1533', (540, 500), '#c9b4ff', .3)
    z = suave(e.desde(v - .1, .4))
    with e.camara(1.01 + .16 * z, 540 + 30 * z, 800 - 50 * z):
        with movil(e, 540, 690, 740, 1020):
            chat(e, -490)
            k = frena(e.desde(m - .1, .4))
            if k > 0:
                with e.grupo(90, 30 + 500 * (1 - k)):
                    e.rect(-240, -350, 500, 560, '#d5f5d0', 30, luz=False)
                    recordatorio(e, 10, -140, .98)
                    e.texto('Hermano, te dejo esto', -212, 96, 38, mc.TINTA, 'l')
                    c = '#1e9bff' if e.t > v - .1 else '#9aa3b5'
                    for q in (0, 22):
                        e.trazo([(176 + q, 168), (188 + q, 182), (212 + q, 150)], c, 7)
            if e.t > v - .1:
                with e.grupo(205, 290, rebote(e.desde(v - .1, .3))):
                    e.texto('Visto · 3:42 p. m.', -75, 0, 42, '#1576c9')
        if z < .3:
            reaccion(e, 215, 1090, 125, JUAN, 'sorpresa', .9)
    e.vineta(.4 + .3 * z)


def escena_9(e):
    p = e.dice('pagó')
    if e.t < p - .05:  # espera, el reloj corre
        e.fondo('#241d3d', '#0d0a18', (540, 600), '#8f7bd6', .3)
        with e.camara(1 + .12 * e.p, temblor=3):
            e.reloj(540, 640, 270, 3.7 + .1 * e.t / max(.3, p))
            e.texto('+5 min', 540, 1060, 110, mc.SOL)
        e.vineta(.8)
        return
    e.fondo('#ffd257', '#1fa463', (540, 560), '#ffffff', .6)
    with e.camara(1.04, temblor=12 * (1 - e.desde(p, .4))):
        for j in range(14):
            a = j / 14 * math.tau + e.t * .5
            e.poli([(540, 760), (540 + 1600 * math.cos(a), 760 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 760 + 1600 * math.sin(a + .2))], '#ffffff', alfa=.16, luz=False)
        for j in range(12):
            q = ((e.t - p) * .6 + j * .083) % 1
            billete(e, 60 + (j * 283) % 980, -120 + 1500 * q, .75, 60 * math.sin(e.t * 3 + j))
        e.elipse(540, 1260, 560, 50, '#157a49', luz=.2)
        e.persona(540, 1250, 1.25, 'animo', 'feliz', **JUAN)
        rotulo(e, '+RD$2,000', 540, 350, p, '#0f7a45', tam=130)
    e.destello(p - .05, d=.35)
    e.vineta(.25)


def escena_10(e):
    p = e.dice('prestas')
    playa(e, 1250)
    with e.camara(1.04 + .12 * e.p, 540, 800):
        retrato(e, 540, 800, 2.3, AMIGO, 'feliz', 0, e.voz)
        baja = suave(e.desde(p - .3, .3))  # se baja las gafas para pedir
        lentes(e, 540, 800 + 92 * baja, 2.3)
        rotulo(e, '¿RD$3,000?', 540, 330, p, mc.ROJO, tam=100)
    e.vineta(.35)


def escena_11(e):
    e.fondo('#e0452f', '#4a0f22', (540, 760), '#ffb08a', .5)
    with e.camara(1 + .35 * frena(e.t / .9), 540, 790, temblor=5):
        retrato(e, 540, 790, 2.4, JUAN, 'sorpresa', 0, e.voz)
    rotulo(e, '¡AY, NO!', 540, 300, e.dice('ay') - .02, mc.SOL, mc.TINTA, 150)
    e.vineta(.6)


def portada(e):
    playa(e, 1500)
    retrato(e, 620, 1080, 2.5, AMIGO, 'feliz')
    lentes(e, 620, 1080, 2.5)
    retrato(e, 215, 1560, 1.35, JUAN, 'serio', .8)
    e.vineta(.35)
    e.texto('ME DEBE', 540, 290, 170, borde=mc.TINTA, sombra=True)
    e.texto('RD$2,000', 540, 470, 190, mc.SOL, borde=mc.TINTA, sombra=True)
    e.texto('y mira dónde está…', 540, 625, 76, borde=mc.TINTA, sombra=True)
