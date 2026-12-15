"""La trampa de la tarjeta. Rojo = intereses, verde = lo que baja la deuda, cian = la deuda.

Cálculo: RD$50,000 al 60 % anual (5 % mensual), tasa fija, sin compras nuevas ni otros cargos.
"""
import math
from lienzo import *
import neon as n
from neon import CIAN, ROSA, VERDE, ROJO, AMBAR, pesos


def simular(cuota, deuda=50000.0, tasa=.05):
    saldos, total = [(0, deuda)], 0
    while deuda > .005:
        deuda += deuda * tasa
        pago = min(cuota, deuda)
        deuda -= pago
        total += pago
        saldos.append((len(saldos), deuda))
    return saldos, total


LENTA, TOTAL_LENTA = simular(2800)   # 46 meses, RD$128,194
RAPIDA, TOTAL_RAPIDA = simular(5000)  # 15 meses, RD$71,054


def escena_1(e):
    a, b = e.dice('cincuenta'), e.dice('ciento')
    malo = suave(e.desde(b - .5, .5))
    col = mezcla(CIAN, ROJO, malo)
    n.fondo(e, col)
    with e.camara(1.02 + .08 * e.p, temblor=16 * (1 - e.desde(b + .1, .5)) if e.t > b + .1 else 0):
        n.tarjeta(e, 540, 560 + 10 * math.sin(e.t * 2), 1.25 + .06 * malo, col, -7 + 3 * math.sin(e.t * 1.5), e.desde(-.35, .8))
        if e.t < b - .3:
            if e.t > a - .1:
                with e.grupo(540, 980, rebote(e.desde(a - .1, .35))):
                    n.texto(e, 'RD$50,000', 0, 0, 150, CIAN)
        else:
            with e.grupo(540, 980, 1 + .14 * suave(e.desde(b - .3, .8))):
                n.cifra(e, 50000, TOTAL_LENTA, e.desde(b - .3, .9), 0, 0, 132, ROJO)
        e.estallido(540, 980, b + .45, ROJO, 18, 480, grosor=12)
    e.destello(b, ROJO, .3, .3)
    e.vineta()


def escena_2(e):
    s = e.dice('sesenta')
    n.fondo(e, ROSA)
    with e.camara(1 + .07 * e.p):
        v = suave(e.desde(s - .9, 1.2)) * .6
        for j in range(60):  # marcas del medidor
            ang = math.radians(-90 + j * 6)
            on = j / 60 < v
            e.trazo([(540 + 350 * math.cos(ang), 700 + 350 * math.sin(ang)), (540 + 385 * math.cos(ang), 700 + 385 * math.sin(ang))], ROJO if on else '#33406e', 8, e.desde(j * .012, .2))
        n.aro(e, 540, 700, 290, '#33406e', 12, e.desde(0, .6), alfa=.5)
        if v > 0:
            n.aro(e, 540, 700, 290, ROJO, 26, v)
            g = math.radians(-90 + 360 * v)
            e.brillo(540 + 290 * math.cos(g), 700 + 290 * math.sin(g), 130, '#ffffff', .8)
        if e.t < s - .9:
            n.tarjeta(e, 540, 700, .72 * rebote(e.desde(.1, .5)), CIAN, 5 * math.sin(e.t * 2))
        else:
            with e.grupo(540, 680, 1 + .12 * (1 - e.desde(s + .3, .3)) * (e.t > s + .3)):
                texto = f'{round(v * 100)}%'
                n.texto(e, texto, 0, 0, 220, ROJO)
            n.texto(e, 'AL AÑO', 540, 835, 72, ROSA, alfa=e.desde(s + .2, .3))
        e.estallido(540, 700, s + .3, ROSA, 20, 560)
    e.texto('Tasa promedio aproximada · 2026', 540, 1205, 34, '#9fb2dd', negra=False, alfa=e.desde(s, .4))
    e.vineta()


def escena_3(e):
    c, d = e.dice('cinco'), e.dice('dos')
    n.fondo(e, CIAN)
    with e.camara(1 + .05 * e.p):
        # calendario de 12 meses
        for j in range(12):
            x, y = 225 + (j % 4) * 210, 300 + (j // 4) * 150
            u = e.desde(.05 + j * .05, .3)
            paso = e.t > c + j * .06
            with e.grupo(x, y, rebote(u)):
                n.caja(e, -85, -58, 170, 116, ROJO if paso else CIAN, 20, 6, .22 if paso else .08)
                e.texto('5%' if paso else str(j + 1), 0, 0, 58 if paso else 46, '#ffffff' if paso else '#8fb4e8')
        # la deuda y el mordisco de intereses
        n.caja(e, 140, 860, 800, 130, CIAN, 26, 9, .16, e.desde(.5, .6))
        if e.t > .9:
            n.texto(e, 'DEUDA  RD$50,000', 540, 925, 62, CIAN, alfa=e.desde(.9, .3))
        if e.t > d - .1:
            u = rebote(e.desde(d - .1, .4))
            with e.grupo(540, 1130, u, -2 + 1.5 * math.sin(e.t * 4)):
                e.rect(-360, -78, 720, 156, '#2a0716', 34, alfa=.9, luz=False)
                n.caja(e, -360, -78, 720, 156, ROJO, 34, 10, .18)
                n.cifra(e, 0, 2500, e.desde(d - .1, .7), 0, -14, 92, ROJO, lambda v: f'+ RD${round(v):,}')
                e.texto('INTERESES DE UN MES', 0, 50, 32, '#ffc2cc')
    e.vineta()


def escena_4(e):
    p, i, t3 = e.dice('dos'), e.dice('intereses'), e.dice('trescientos')
    n.fondo(e, mezcla(CIAN, ROJO, suave(e.desde(i - .4, .5)) * (1 - suave(e.desde(t3 - .4, .4)))))
    x0, w, h = 130, 820, 170
    corte = x0 + w * 2500 / 2800
    with e.camara(1 + .05 * e.p):
        sep = 36 * suave(e.desde(i - .5, .4))
        u = e.desde(p - .15, .45)
        n.banco(e, 330, 470, 1.05, ROJO, e.desde(i - .7, .7))
        if u > 0:
            k = rebote(u)
            with e.grupo(540, 700, k):
                with e.grupo(-540, -700):
                    dividido = e.t > i - .5
                    if dividido:
                        n.caja(e, x0 - sep * .4, 620, corte - x0, h, ROJO, 26, 9, .26)
                        n.caja(e, corte + sep * .6, 620, x0 + w - corte, h, VERDE, 22, 9, .3)
                    else:
                        n.caja(e, x0, 620, w, h, AMBAR, 26, 9, .14)
                    if not dividido:
                        n.texto(e, 'PAGAS RD$2,800', 540, 705, 84, AMBAR)
                    else:
                        n.texto(e, 'RD$2,500', (x0 + corte) / 2 - sep * .4, 690, 92, ROJO)
                        e.texto('INTERESES', (x0 + corte) / 2 - sep * .4, 755, 34, '#ffc2cc')
        for j in range(12):  # monedas hacia el banco
            q = (e.t - i + .2 - j * .13) / .75
            if 0 < q < 1:
                n.moneda(e, entre(200 + j * 42, 330, acelera(q)), entre(600, 330, q) - 120 * math.sin(math.pi * q), 30, ROJO, q * 9)
        # lo que de verdad baja
        n.caja(e, 170, 960, 740, 140, CIAN, 26, 9, .16, e.desde(.2, .6))
        baja = e.desde(t3 - .25, .6)
        n.cifra(e, 50000, 49700, baja, 540, 1030, 66, CIAN, lambda v: f'DEUDA {pesos(v)}')
        if baja > 0:
            cx = corte + sep * .6 + (x0 + w - corte) / 2
            n.linea(e, curva([(cx, 800), (cx, 880), (880, 945)]), VERDE, 10, baja)
            with e.grupo(800, 1170, rebote(baja)):
                n.texto(e, '− RD$300', 0, 0, 84, VERDE)
    e.vineta()


def marco_grafico(e, av=1.0):
    n.ejes(e, 150, 380, 800, 620, avance=av)
    e.texto('Deuda', 150, 335, 38, '#9fb2dd', 'l', alfa=av)
    for m in (12, 24, 36, 48):
        e.texto(f'{m // 12} año' + ('s' if m > 12 else ''), 150 + 800 * m / 50, 1045, 34, '#9fb2dd', negra=False, alfa=av)


def letrero(e, t):
    e.rect(-265, -78, 530, 156, n.FONDO, 34, alfa=.92, luz=False)
    n.caja(e, -265, -78, 530, 156, AMBAR, 34, 8, .1)
    n.texto(e, t, 0, 0, 96, AMBAR)


def escena_5(e):
    c = e.dice('cuatro')
    n.fondo(e, ROJO, 1180)
    av = suave(e.desde(.15, c + .35))
    with e.camara(1.02 + .04 * e.p):
        marco_grafico(e, e.desde(-.2, .4))
        x, y = n.grafica(e, LENTA, 150, 380, 800, 620, 50, 56000, ROJO, av, 12)
        n.figura(e, x, y - 16, .5, n.BLANCO, 'carga' if av < 1 else 'normal', e.t * 9 if av < 1 else 0)
        if av < 1:  # el peso sobre los hombros
            n.caja(e, x - 30, y - 305, 110, 70, ROJO, 12, 6, .35)
            e.texto('$', x + 25, y - 270, 48)
        if e.t > c - .05:
            with e.grupo(690, 470, rebote(e.desde(c - .05, .35)), -4):
                letrero(e, '46 MESES')
    e.vineta()


def escena_6(e):
    d = e.dice('doble')
    n.fondo(e, ROJO, 1150)
    with e.camara(1.02 + .05 * e.p, temblor=14 * (1 - e.desde(d + .2, .4)) if e.t > d + .2 else 0):
        esc = 620 / TOTAL_LENTA
        h1 = 50000 * esc * frena(e.desde(0, .5))
        h2 = TOTAL_LENTA * esc * suave(e.desde(.5, d - .3))
        n.caja(e, 190, 1120 - h1, 270, h1, CIAN, 18, 9, .25)
        n.texto(e, 'RD$50,000', 325, 1120 - h1 - 62, 62, CIAN, alfa=e.desde(.2, .3))
        e.texto('DEBÍAS', 325, 1168, 46, '#bfe9ff')
        if h2 > 2:
            n.caja(e, 620, 1120 - h2, 270, h2, ROJO, 18, 9, .3)
            n.cifra(e, 0, TOTAL_LENTA, e.desde(.5, d - .1), 755, 1120 - h2 - 62, 66, ROJO)
            e.texto('PAGASTE', 755, 1168, 46, '#ffc2cc')
            e.trazo([(190, 1120 - 50000 * esc), (930, 1120 - 50000 * esc)], CIAN, 5, alfa=.8, punteado=(18, 16))
        if e.t > d:
            with e.grupo(325, 560, rebote(e.desde(d, .35)), -10):
                n.texto(e, 'x 2.5', 0, 0, 170, AMBAR)
        e.estallido(325, 560, d, AMBAR, 14, 300)
    e.vineta()


def escena_7(e):
    c, q = e.dice('cinco'), e.dice('quince')
    n.fondo(e, VERDE, 1180)
    av = suave(e.desde(c, q - c + .25))
    with e.camara(1.02 + .04 * e.p):
        marco_grafico(e)
        n.grafica(e, LENTA, 150, 380, 800, 620, 50, 56000, ROJO, 1, 7, .05, .45, False)
        x, y = n.grafica(e, RAPIDA, 150, 380, 800, 620, 50, 56000, VERDE, av, 13, .22)
        if av >= 1:
            n.figura(e, x + 10, 996, .62, VERDE, 'arriba')
        elif av > 0:
            n.figura(e, x, y - 16, .5, n.BLANCO, 'normal', e.t * 16)
        if e.t > c - .1:
            with e.grupo(640, 470, rebote(e.desde(c - .1, .35))):
                n.texto(e, 'RD$5,000', 0, 0, 104, VERDE)
                e.texto('AL MES', 0, 76, 44, '#c8ffe2')
        if e.t > q - .05:
            with e.grupo(690, 720, rebote(e.desde(q - .05, .35)), -4):
                letrero(e, '15 MESES')
        e.estallido(x, 996, q + .25, VERDE, 14, 260)
    e.vineta()


def escena_8(e):
    c, m = e.dice('cincuenta'), e.dice('misma')
    n.fondo(e, VERDE, 1120)
    with e.camara(1.02 + .05 * e.p):
        e.brillo(540, 640, 700, VERDE, .3 * e.desde(c, .4))
        for j in range(22):  # lluvia de monedas
            v = (e.t * .55 + j * .137) % 1
            if e.t > c - .3:
                n.moneda(e, 70 + (j * 191) % 940, -80 + 1250 * v, 24 + j % 3 * 9, AMBAR if j % 3 else VERDE, e.t * 5 + j)
        n.figura(e, 540, 1170, 1.15, VERDE, 'arriba')
        with e.grupo(540, 430, rebote(e.desde(-.15, .4))):
            e.rect(-460, -150, 920, 300, '#04140f', 50, alfa=.88, luz=False)
            n.caja(e, -460, -150, 920, 300, VERDE, 50, 10, .1)
            e.texto('TE AHORRAS', 0, -84, 58, '#c8ffe2')
            n.cifra(e, 0, TOTAL_LENTA - TOTAL_RAPIDA, e.desde(c - .4, .8), 0, 28, 158, VERDE)
        e.estallido(540, 430, c + .3, VERDE, 22, 640)
        if e.t > m - .1:
            e.texto('Misma deuda, otra cuota', 540, 625, 46, '#eaf6ff', borde='#04140f', alfa=e.desde(m - .1, .3))
    e.vineta()


def escena_9(e):
    en, b = e.dice('encima'), e.dice('baja')
    n.fondo(e, CIAN, 1150)
    with e.camara(1.02 + .04 * e.p):
        base = 1120
        y_int = base - 330  # nivel de los intereses
        sube = suave(e.desde(en - .4, .6))
        # columna del pago
        n.caja(e, 150, y_int, 250, 330, ROJO, 18, 9, .26, e.desde(0, .5))
        e.texto('INTERÉS', 275, y_int + 165, 46, '#ffd5dc', alfa=e.desde(.2, .3))
        e.trazo([(90, y_int), (470, y_int)], '#ffffff', 6, e.desde(.5, .4), .8)
        if sube > 0:
            n.caja(e, 150, y_int - 16 - 300 * sube, 250, 300 * sube, VERDE, 18, 9, .32)
            if sube > .6:
                n.texto(e, 'EXTRA', 275, y_int - 16 - 150 * sube, 62, VERDE)
        e.texto('TU PAGO', 275, 1168, 44, '#eaf6ff')
        # la deuda baja
        q = suave(e.desde(b - .1, .7))
        alto = entre(720, 360, q)
        n.caja(e, 690, base - alto, 250, alto, CIAN, 18, 9, .2, e.desde(.1, .5))
        e.texto('DEUDA', 815, base - alto / 2, 56, '#d4f6ff', alfa=e.desde(.3, .3))
        e.texto('TU DEUDA', 815, 1168, 44, '#eaf6ff')
        if q > 0:
            x, y = 815, base - alto - 60
            e.flecha(x, y - 190, x, y, VERDE, 24, rebote(e.desde(b - .1, .4)))
            e.brillo(x, y, 200, VERDE, .5)
            n.linea(e, curva([(420, y_int - 170), (560, y_int - 260), (690, y - 100)]), VERDE, 10, e.desde(b - .35, .4))
    e.vineta()


def escena_10(e):
    r, m = e.dice('revisa'), e.dice('mándaselo')
    n.fondo(e, CIAN if e.t < m else ROSA, 1170)
    with e.camara(1.02 + .05 * e.p):
        if e.t < m - .1:
            with e.grupo(540, 700, rebote(e.desde(-.15, .45)), -3):
                e.rect(-270, -380, 540, 760, '#0c1538', 34, alfa=.9, luz=False)
                n.caja(e, -270, -380, 540, 760, CIAN, 34, 9, .08)
                n.texto(e, 'ESTADO DE CUENTA', 0, -310, 48, CIAN)
                for j, (t, c) in enumerate((('Balance', CIAN), ('Tasa anual', AMBAR), ('Intereses', ROJO), ('Pago mínimo', ROSA))):
                    y = -190 + j * 135
                    on = suave(e.desde(.35 + j * .28, .25))
                    n.caja(e, -225, y - 45, 450, 92, c, 18, 5, .05 + .2 * on, alfa=.45 + .55 * on)
                    e.texto(t, -195, y, 42, '#ffffff', 'l')
                    if on > .5:
                        n.linea(e, [(165, y), (182, y + 18), (212, y - 20)], c, 8, e.desde(.48 + j * .28, .2))
            u = e.desde(.2, 1.4)  # lupa que recorre las filas
            lx, ly = 770 + 20 * math.sin(e.t * 3), entre(500, 930, suave(u))
            e.circulo(lx, ly, 92, '#bff4ff', alfa=.14, luz=False)
            n.aro(e, lx, ly, 92, n.BLANCO, 13)
            n.linea(e, [(lx + 68, ly + 68), (lx + 150, ly + 150)], n.BLANCO, 20)
        else:
            t0 = m - .1
            n.figura(e, 250, 1170, 1.25, VERDE, 'señala')
            n.figura(e, 850, 1170, 1.05, CIAN, 'normal' if e.t < t0 + 1.1 else 'arriba')
            q = suave(e.desde(t0 + .15, .9))
            x, y = entre(400, 800, q), 640 - 230 * math.sin(math.pi * q)
            if q < 1:
                with e.grupo(x, y, .8 + .2 * q, entre(-18, 22, q)):
                    e.forma(camino([(-95, -62), (105, 0), (-95, 62), (-58, 0)], True), ROSA, alfa=.3, luz=False)
                    n.linea(e, camino([(-95, -62), (105, 0), (-95, 62), (-58, 0)], True), ROSA, 9)
                    n.linea(e, [(-58, 0), (105, 0)], ROSA, 6)
                n.linea(e, curva([(entre(400, 800, max(0, q - .3 + .06 * j)), 640 - 230 * math.sin(math.pi * max(0, q - .3 + .06 * j)) + 8) for j in range(5)]), ROSA, 5, alfa=.5)
            else:
                with e.grupo(850, 470, rebote(e.desde(t0 + 1.05, .35))):
                    n.caja(e, -150, -90, 300, 160, VERDE, 40, 9, .2)
                    n.linea(e, [(-50, -12), (-12, 28), (58, -48)], VERDE, 16)
            e.estallido(850, 470, t0 + 1.05, VERDE, 14, 270)
            n.texto(e, 'COMPÁRTELO', 540, 290, 104, ROSA, alfa=e.desde(t0, .3))
    e.texto('Ejemplo: 60 % anual fijo, sin compras nuevas ni otros cargos', 540, 1245, 31, '#9fb2dd', negra=False, alfa=e.desde(.3, .4))
    e.vineta(.4)


def portada(e):
    n.fondo(e, ROJO, 1350)
    n.tarjeta(e, 540, 1010, 1.45, ROJO, -9)
    n.texto(e, 'DEBES', 540, 250, 110, CIAN)
    n.texto(e, 'RD$50,000', 540, 375, 150, CIAN)
    n.texto(e, 'PAGAS', 540, 1400, 110, ROJO)
    n.texto(e, 'RD$128,000', 540, 1540, 168, ROJO)
    e.vineta(.4)
