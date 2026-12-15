"""El café no te da energía. Adenosina = morada y dormilona; cafeína = naranja y despierta."""
import math
from lienzo import *

ADE, CAF = '#9a6bff', '#ff9838'
CALIDO, NOCHE = ('#4a1d3f', '#180a26'), ('#1b1547', '#0a0720')


def moleculas(e, n, cx, cy, rx, ry, r=42, aparece=lambda j: 1.0, color=ADE, cara='sueño'):
    """Grupo de moléculas repartidas en espiral dentro de una elipse."""
    for j in range(n):
        a, q = j * 2.4, math.sqrt((j + .5) / n)
        k = aparece(j)
        if k > 0:
            e.molecula(cx + rx * q * math.cos(a) + 8 * math.sin(e.t * 1.6 + j), cy + ry * q * math.sin(a) + 8 * math.cos(e.t * 1.9 + j * 2),
                       r * rebote(k), color, giro=20 * math.sin(e.t + j), cara=cara)


def escena_1(e):
    no, engana = e.dice('no'), e.dice('engaña')
    e.fondo('#5a2340', '#1a0a24', (540, 760), '#ff9a50', .5)
    e.polvo('#ffd9a0', 36)
    g = suave(e.desde(engana - .15, .5))
    with e.camara(1.02 + .05 * e.p, temblor=14 * (1 - e.desde(no, .35)) if e.t > no else 0):
        with e.grupo(entre(540, 320, g), entre(1080, 1120, g), entre(1.75, 1.0, g) * rebote(e.desde(-.2, .5)), 2 * math.sin(e.t * 2)):
            e.taza(-20, 0, 1)
            # batería falsa en la taza
            with e.grupo(0, -130):
                e.rect(-78, -42, 140, 84, '#2c1a2e', 16, luz=False)
                e.rect(64, -18, 18, 36, '#2c1a2e', 6, luz=False)
                for j in range(3):
                    if e.t < no or (e.t * 9) % 2 < 1 and e.t < no + .5:
                        e.rect(-66 + j * 40, -30, 34, 60, '#6be58a', 7)
                k = e.desde(no, .22)
                e.trazo([(-100, -80), (90, 80)], '#ff3d5a', 24, k)
                e.trazo([(90, -80), (-100, 80)], '#ff3d5a', 24, e.desde(no + .12, .22))
        k = rebote(e.desde(engana - .1, .5))
        if e.t > engana - .1:
            with e.grupo(720, 640, k * 1.15, 3 * math.sin(e.t * 3)):
                e.brillo(0, 0, 420, '#ff8fa8', .4)
                e.cerebro(0, 0)
                for s in (-1, 1):  # gafas hipnotizadas
                    e.circulo(s * 66 - 10, -20, 56, '#ffffff', luz=False)
                    esp = [((6 + q * 3.1) * math.cos(q * .75 + e.t * 7) + s * 66 - 10, (6 + q * 3.1) * math.sin(q * .75 + e.t * 7) - 20) for q in range(15)]
                    e.trazo(curva(esp), '#7b2cff', 8)
        e.estallido(720, 640, engana, '#ffd23f', 14, 400)
    e.destello(no, '#ff5a6a', .25, .35)
    e.vineta()


def escena_2(e):
    ac, ad = e.dice('acumula'), e.dice('adenosina')
    e.fondo(*CALIDO, (540, 700), '#ff8fa8', .4)
    # el día pasa: un sol cruza el cielo
    x = e.p
    e.brillo(entre(60, 1020, x), 330 - 130 * math.sin(math.pi * x), 260, '#ffc45c', .8)
    e.circulo(entre(60, 1020, x), 330 - 130 * math.sin(math.pi * x), 58, '#ffd66b')
    e.polvo('#ffb7c8', 24, 5)
    with e.camara(1 + .12 * suave(e.p), 540, 800):
        e.cerebro(540, 800, 1.75 + .03 * math.sin(e.t * 3))
        moleculas(e, 15, 530, 780, 260, 170, 46, lambda j: e.desde(ac - .1 + j * .15, .35))
    if e.t > ad - .05:
        with e.grupo(540, 1180, rebote(e.desde(ad - .05, .4))):
            e.rect(-300, -58, 600, 116, '#2a1458', 58, sombra=True, borde=ADE, grosor=6)
            e.texto('ADENOSINA', 0, 0, 78, '#e6d9ff')
    e.vineta()


def escena_3(e):
    s = e.dice('sueño')
    n = suave(e.desde(.4, s))
    e.fondo(mezcla('#4a2a66', '#15103a', n), mezcla('#2a1440', '#070518', n), (540, 560), ADE, .3)
    e.estrellas(60)
    e.luna(830, entre(520, 320, n), 90)
    e.polvo(ADE, 20, 2)
    e.elipse(540, 1260, 620, 90, '#1d1540', luz=.2)
    baja = suave(e.desde(s - .5, .9))
    with e.camara(1.05 + .08 * e.p, 540, 780):
        animo = 'dormido' if e.t > s else 'triste'
        e.persona(540, 1230 + 12 * baja, 1.12, 'cansado' if e.t > .8 else 'normal', animo, mira=.2)
        # la pila de moléculas crece sobre su cabeza
        for j in range(10):
            t0 = .1 + j * .17
            if e.t > t0:
                fila = 0 if j < 4 else 1 if j < 7 else 2 if j < 9 else 3
                k = j - (0, 4, 7, 9)[fila]
                ancho = (4, 3, 2, 1)[fila]
                e.molecula(560 + 18 * baja + (k - (ancho - 1) / 2) * 92, entre(-100, 555 - fila * 82 + 24 * baja, cae(e.desde(t0, .5))), 46, ADE, cara='sueño')
        if e.t > s:
            e.zetas(760, 700)
    e.vineta()


def membrana(e, y, color, abertura, semilla=0):
    """Superficie de la neurona con un receptor en el centro."""
    e.mancha([(-80, y + 70), (120, y + 20), (320, y + 6), (760, y + 6), (960, y + 20), (1160, y + 70), (1160, 2100), (-80, 2100)], color)
    for j in range(22):
        x = -20 + j * 53
        if abs(x - 540) > 165:
            yy = y + 22 + abs(x - 540) ** 2 / 9000
            e.circulo(x, yy, 25, claro(color, .25))
    for s in (-1, 1):
        e.mancha([(540 + s * 70, y - 70), (540 + s * 150, y - 90), (540 + s * 180, y + 60), (540 + s * 150, y + 210), (540 + s * 40, y + 230), (540 + s * 66, y + 110)], '#36d6c3')
    e.mancha([(470, y + 120), (540, y + 160), (610, y + 120), (600, y + 230), (480, y + 230)], '#1f9d90')
    if abertura > 0:
        e.brillo(540, y + 110, 420 * abertura, '#36d6c3', .7)


def escena_4(e):
    ll, ce = e.dice('llave'), e.dice('cerradura')
    e.fondo('#123a5c', '#0b1030', (540, 620), '#36d6c3', .3)
    e.polvo('#9fe8ff', 34, 8)
    m = frena(e.desde(ce, .22))
    with e.camara(entre(1, 1.22, suave(e.desde(ll - .3, .7))), 540, entre(800, 900, suave(e.desde(ll - .3, .7))), temblor=10 * (1 - e.desde(ce + .1, .3)) if e.t > ce + .1 else 0):
        membrana(e, 960, '#2b5f9e', suave(e.desde(ce + .1, .3)))
        y = entre(entre(260, 720, rebote(e.desde(0, .8))), 985, m)
        e.molecula(540, y, 92, ADE, giro=entre(50 * math.sin(e.t * 2), 0, suave(e.desde(ll - .2, .4))) + 30, cara='sueño')
        # pista visual de la llave
        k = e.desde(ll - .1, .35)
        if k > 0 and m < 1:
            with e.grupo(800, 620, rebote(k), -18 + 6 * math.sin(e.t * 5), alfa=1 - m):
                e.circulo(0, 0, 62, '#ffd23f', sombra=True)
                e.circulo(0, 0, 26, '#17406a', luz=False)
                e.rect(-15, 54, 30, 170, '#ffd23f', 8)
                e.rect(10, 150, 46, 24, '#ffd23f', 6)
                e.rect(10, 192, 60, 24, '#ffd23f', 6)
        e.estallido(540, 985, ce + .1, '#baffef', 16, 330)
        for j in range(3):  # señal de sueño que baja por la neurona
            u = (e.t - ce - .2 - j * .18) / .7
            if 0 < u < 1:
                e.trazo(arco(540, 1130, 120 + 420 * u, 60 + 260 * u, 20, 140), '#b79bff', 16, alfa=1 - u)
    e.vineta()


def escena_5(e):
    ca, ro = e.dice('cafeína'), e.dice('roba')
    e.fondo('#5a2a1c', '#190b1c', (540, 620), CAF, .4)
    e.polvo('#ffd0a0', 34, 8)
    with e.camara(1.1, 540, 860, temblor=18 * (1 - e.desde(ro, .35)) if e.t > ro else 0):
        membrana(e, 960, '#7a3f5c', 0)
        # la adenosina llega y sale rebotada
        g = e.desde(ro, .6)
        ax, ay = (entre(300, 330, e.desde(0, .8)), entre(300, 640, rebote(e.desde(0, .8)))) if e.t < ro else (entre(330, 60, frena(g)), 640 - 260 * math.sin(math.pi * min(1, g * .7)))
        e.molecula(ax, ay, 84, ADE, giro=-300 * frena(g) + 10 * math.sin(e.t * 3), cara='sueño' if e.t < ro else 'viva')
        k = e.desde(ca - .15, .4)
        y = entre(entre(120, 600, rebote(k)), 985, acelera(e.desde(ro - .22, .22)))
        if k > 0:
            x = entre(760, 540, suave(e.desde(ro - .4, .4)))
            e.brillo(x, y, 330, CAF, .5)
            e.molecula(x, y, 92, CAF, giro=30 + 12 * math.sin(e.t * 9) * (e.t < ro), cara='viva')
        e.estallido(540, 960, ro, '#ffd23f', 18, 420, grosor=14)
        if e.t > ro + .25:
            with e.grupo(800, 800, rebote(e.desde(ro + .25, .3)), 9):
                e.rect(-150, -52, 300, 104, '#ff3d5a', 20, sombra=True)
                e.texto('OCUPADO', 0, 0, 58)
    e.destello(ro, '#ffb060', .22, .5)
    e.vineta()


def escena_6(e):
    si, no = e.dice('sigue'), e.dice('no')
    e.fondo('#f08a4b', '#5c2350', (540, 600), '#ffe0a0', .5)
    with e.grupo():  # rayos alegres que giran
        for j in range(12):
            a = j / 12 * math.tau + e.t * .25
            e.poli([(540, 760), (540 + 1600 * math.cos(a), 760 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 760 + 1600 * math.sin(a + .2))], '#ffd28a', alfa=.12, luz=False)
    e.elipse(540, 1270, 700, 80, '#43193f', luz=.2)
    with e.camara(1 + .05 * e.p, 540, 800):
        k = rebote(e.desde(.25, .6))
        v = entre(1, .32, suave(e.desde(no - .1, .5)))  # el cansancio se vuelve casi invisible
        with e.grupo(340, 1000 + 8 * math.sin(e.t * 8), k, -6, alfa=v):
            e.mancha([(-200, 60), (-225, -150), (-150, -330), (20, -370), (150, -300), (190, -90), (150, 90), (-40, 130)], '#54338f', sombra=True)
            moleculas(e, 13, -25, -130, 150, 190, 44)
            if v > .9:
                e.texto('CANSANCIO', -25, 70, 44, '#e6d9ff')
        e.persona(620, 1250, 1.2, 'normal', 'feliz', '#ff5f7a', camina=e.t * 8, mira=.6)
        with e.grupo(738, 975 + 6 * math.sin(e.t * 8), .3):
            e.taza(0, 60, 1)
    e.vineta(.4)


def escena_7(e):
    va, cae_ = e.dice('va'), e.dice('cae')
    n = suave(e.desde(va, .8))
    e.fondo(mezcla('#b0563c', '#1b1547', n), mezcla('#43193f', '#070518', n), (540, 600), ADE, .25)
    e.elipse(540, 1280, 700, 90, oscuro('#43306f', .4 * n), luz=.2)
    golpe = e.t > cae_ + .12
    with e.camara(1.04, 540, 800, temblor=26 * (1 - e.desde(cae_ + .12, .5)) if golpe else 0):
        # la cafeína se marcha
        for j in range(3):
            u = e.desde(.2 + j * .12, 1.1)
            if u < 1:
                e.molecula(entre(540 + (j - 1) * 190, 1250, acelera(u)), 480 + 60 * j - 220 * u, 52, CAF, giro=200 * u, cara='viva')
        if golpe:
            with e.grupo(560, 1225, 1.1, -86):
                e.persona(0, 120, 1, 'cansado', 'dormido')
        else:
            e.persona(540, 1250, 1.15, 'normal', 'sorpresa' if e.t > va else 'feliz', mira=.8 if e.t < va else 0)
        # avalancha
        for j in range(26):
            t0 = cae_ - .28 + (j % 7) * .035 + (j // 7) * .07
            fila = j // 7
            x = 130 + (j % 7) * 137 + (fila % 2) * 60
            y = 1120 - fila * 112 - 30 * math.cos((x - 540) / 260)
            if e.t > t0 - .2:
                e.molecula(x, entre(-200, y, cae(e.desde(t0 - .2, .55))), 66, ADE, giro=j * 40, cara='sueño')
        if golpe:
            e.zetas(700, 620, 90)
    e.destello(cae_ + .12, ADE, .3, .5)
    e.vineta()


def escena_8(e):
    ci, mi = e.dice('cinco'), e.dice('mitad')
    e.fondo('#20406b', '#0f0b2c', (540, 560), '#ffb35c', .35)
    e.polvo('#ffd9a0', 26, 4)
    a = suave(e.desde(ci - .3, 1.3))
    with e.camara(1 + .04 * e.p):
        with e.grupo(540, 480, rebote(e.desde(0, .45))):
            e.brillo(0, 0, 460, '#ffb35c', .35)
            e.reloj(0, 0, 210, 3 + 5 * a)
            if a > 0:
                e.trazo(arco(0, 0, 275, 275, 0, 150), '#ffd23f', 24, a)
        if e.t > ci:
            with e.grupo(850, 330, rebote(e.desde(ci, .35)), 8):
                e.circulo(0, 0, 100, '#ff3d5a', sombra=True)
                e.texto('+5 h', 0, 0, 74)
        # vaso transparente de cafeína que baja a la mitad
        nivel = entre(1, .5, suave(e.desde(ci, mi - ci)))
        x0, x1, y0, y1 = 330, 750, 830, 1230
        vaso = camino([(x0, y0), (x1, y0), (x1 - 46, y1), (x0 + 46, y1)], True)
        with e.recorte(vaso):
            e.rect(x0, y0, x1 - x0, y1 - y0, '#ffffff', alfa=.1, luz=False)
            ys = y1 - (y1 - y0 - 30) * nivel
            e.mancha([(x0 - 60, ys), (430, ys + 12 * math.sin(e.t * 4)), (540, ys), (650, ys - 12 * math.sin(e.t * 4)), (x1 + 60, ys), (x1 + 60, y1 + 90), (x0 - 60, y1 + 90)], '#7a3b1c')
            for j in range(10):
                yy = y1 - 45 - (j // 4) * 105
                if yy > ys + 35:
                    e.molecula(x0 + 100 + (j % 4) * 74 + (j // 4 % 2) * 30, yy + 6 * math.sin(e.t * 3 + j), 36, CAF, giro=j * 50, cara='viva')
        e.trazo(camino([(x0, y0), (x0 + 46, y1), (x1 - 46, y1), (x1, y0)]), '#dff1ff', 14, alfa=.85)
        if e.t > mi - .05:
            k = e.desde(mi - .05, .3)
            ym = y1 - (y1 - y0 - 30) * .5
            e.trazo([(250, ym), (830, ym)], '#ffd23f', 10, k, punteado=(26, 22) if k >= 1 else None)
            with e.grupo(905, ym, rebote(k)):
                e.texto('50%', 0, 0, 92, '#ffd23f', borde='#1a0f2e')
    e.vineta()


def escena_9(e):
    se, ro = e.dice('seis'), e.dice('robó')
    e.fondo(*NOCHE, (780, 330), '#8fa8ff', .25)
    e.estrellas(80, 6, 800)
    e.luna(840, 320, 100)
    with e.camara(1.03 + .05 * e.p, 540, 800):
        e.rect(-200, 1180, 1500, 800, '#2a2058', luz=False)
        # cama
        e.rect(130, 800, 40, 440, '#7d4a35', 16)
        e.rect(130, 1080, 830, 100, '#8f573d', 22, sombra=True)
        e.rect(920, 980, 40, 260, '#7d4a35', 16)
        e.rect(160, 1010, 770, 90, '#e9e4ff', 34)
        e.elipse(290, 985, 125, 52, '#ffffff')
        despierto = e.t > ro
        with e.grupo(300, 905, .92, -14):
            e.cara(0, 0, 1, 'sorpresa' if despierto else 'dormido', mira=.7 if despierto else 0)
        e.mancha([(350, 1090), (370, 930), (470, 890 + 8 * math.sin(e.t * 2)), (640, 915), (820, 930), (930, 990), (935, 1095)], '#4d6bff', sombra=True)
        if not despierto:
            e.zetas(400, 800, 64)
        if e.t > se - .1 and e.t < ro + .2:
            with e.grupo(330, 330, rebote(e.desde(se - .1, .4)), alfa=1 - e.desde(ro, .2)):
                e.taza(-20, 130, .62)
                e.texto('6 h antes', 0, 195, 68, '#ffd23f', borde='#120a2a')
        # barra de horas de sueño a la que le arrancan una
        k = e.desde(1.1, .5)
        if k > 0:
            n, w = 8, 96
            for j in range(n):
                u = e.desde(1.1 + j * .06, .25)
                robada = j == n - 1
                dx = dy = gi = 0
                if robada and e.t > ro:
                    q = e.desde(ro, .9)
                    dx, dy, gi = 60 * q, -420 * frena(q) + 160 * q * q, 80 * q
                with e.grupo(156 + j * 110 + dx, 660 + dy, rebote(u), gi):
                    e.rect(-w / 2, -44, w, 88, '#ff3d5a' if robada and e.t > ro else '#7f95ff', 20, sombra=True)
                    e.texto('1 h', 0, 0, 40)
            if e.t > ro:
                e.rect(156 + 770 - 48, 616, 96, 88, '#0a0720', 20, luz=False, borde='#ff3d5a', grosor=6)
    e.estallido(930, 660, ro, '#ff8a9a', 12, 220)
    e.vineta()


def escena_10(e):
    te, ma = e.dice('temprano'), e.dice('mándaselo')
    if e.t < ma - .12:
        n = 1 - suave(e.desde(te - .25, .5))
        e.fondo(mezcla('#ffb45c', '#1b1547', n), mezcla('#c2506a', '#0a0720', n), (540, 560), '#ffe9a8', .5 * (1 - n))
        if n > .5:
            e.estrellas(60)
        sol = rebote(e.desde(te - .2, .55))
        e.brillo(540, entre(1300, 560, sol), 620, '#ffe9a8', .7 * (1 - n))
        e.circulo(540, entre(1500, 560, sol), 190, '#ffe07a')
        if n > 0:
            e.luna(820, entre(330, 900, 1 - n), 90 * max(.01, n))
        e.mancha([(-200, 1190), (540, 1120), (1280, 1190), (1400, 2100), (-300, 2100)], mezcla('#4f9a6a', '#1a1540', n), luz=.3)
        with e.camara(1 + .05 * e.p):
            with e.grupo(540, 1200, 1.15 * rebote(e.desde(0, .45))):
                e.taza(-20, 0)
        e.estallido(540, 560, te, '#fff3c0', 16, 420)
    else:
        t0 = ma - .12
        e.fondo('#3b1d78', '#120a2e', (540, 700), '#ff7ab8', .4)
        e.polvo('#ffc0e0', 36, 9)
        with e.camara(1.02 + .03 * e.p):
            e.elipse(540, 1270, 560, 70, '#1c0f45', luz=.2)
            e.persona(330, 1250, 1.12, 'señala', 'feliz', '#36c98f', habla=e.voz, mira=.8)
            with e.grupo(760, 760, rebote(e.desde(t0, .45)), 5 + 2 * math.sin(e.t * 2)):
                e.rect(-165, -300, 330, 600, '#120a24', 48, sombra=True, borde='#8f7bd6', grosor=8)
                e.rect(-142, -274, 284, 548, '#2b2058', 30, luz=False)
                u = rebote(e.desde(t0 + .15, .35))
                with e.grupo(0, -120, u):
                    e.rect(-118, -110, 236, 220, '#ff9838', 26)
                    e.taza(-12, 78, .5)
                v = e.desde(e.dice('café', 2) - .1, .35)
                if v > 0:
                    with e.grupo(0, 110, rebote(v)):
                        e.circulo(0, 0, 74, '#36c98f', sombra=True)
                        e.poli([(-34, -36), (46, 0), (-34, 36), (-20, 0)], '#ffffff', luz=False)
        e.estallido(760, 870, e.dice('café', 2), '#baffd9', 12, 260)
    e.vineta(.4)


def portada(e):
    e.fondo('#6a2742', '#16081f', (540, 900), '#ff9a50', .6)
    e.polvo('#ffd9a0', 40)
    e.taza(500, 1560, 1.9)
    with e.grupo(540, 1010, 1.25, -4):
        e.cerebro(0, 0)
        for s in (-1, 1):
            e.circulo(s * 66 - 10, -20, 58, '#ffffff', luz=False)
            e.trazo(curva([((6 + q * 3.1) * math.cos(q * .75) + s * 66 - 10, (6 + q * 3.1) * math.sin(q * .75) - 20) for q in range(15)]), '#7b2cff', 8)
    e.vineta(.5)
    e.texto('EL CAFÉ', 540, 380, 200, '#ffffff', borde='#12061c', sombra=True)
    e.texto('TE ENGAÑA', 540, 590, 168, '#ffd23f', borde='#12061c', sombra=True)
