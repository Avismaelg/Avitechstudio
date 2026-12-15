"""Anuncio de Mis Cheles: los cheles tienen patas y se escapan, hasta que llega Chelito."""
import math
from lienzo import *
from marcas import mis_cheles as mc

GASTOS = (('cafe', 'Cafecito', 'Bebidas', 250), ('taxi', 'Taxi', 'Transporte', 450), ('comida', 'Comidita', 'Comida', 1200))
JUAN = dict(ropa='#86b8ee', piel='#8f5a3c', pelo='#1d1518', pantalon='#2b3a66', peinado='rastas')


def cartera(e, x, y, escala=1.0, abre=0.0):
    """Billetera de cuero; (x, y) es el centro de la base."""
    with e.grupo(x, y, escala):
        e.elipse(0, 6, 250, 26, '#020824', alfa=.35, luz=False)
        e.mancha([(-225, -250 - 46 * abre), (0, -285 - 60 * abre), (225, -250 - 46 * abre), (232, -60), (-232, -60)], '#5d3520')
        for j in range(3):  # billetes
            if abre > 0:
                e.rect(-180 + j * 34, -262 - 70 * abre + j * 14, 290, 160, ('#5fbf7a', '#4aa869', '#7bd493')[j], 12)
        e.rect(-240, -235, 480, 240, '#8a4f2d', 40, sombra=True)
        e.trazo(mc.redondo(-222, -217, 444, 204, 30), '#c98a5a', 5, punteado=(18, 14))
        e.rect(150, -150, 116, 72, '#6d3b20', 26)
        e.circulo(196, -114, 16, mc.SOL)


def escena_1(e):
    d, l = e.dice('dónde'), e.dice('lunes')
    n = suave(e.desde(l - .2, .5))
    e.fondo(mezcla('#ffb84d', '#5d7396', n), mezcla('#f0603a', '#1c2440', n), (540, 620), '#fff0b0', .5 * (1 - .6 * n))
    e.polvo('#fff3c4', 26)
    e.elipse(540, 1270, 720, 90, mezcla('#b8432c', '#151c36', n), luz=.2)
    with e.camara(1.02 + .05 * e.p):
        with e.grupo(250, 420, rebote(e.desde(.02, .4)), -6):  # calendario
            e.rect(-150, -140, 300, 290, '#ffffff', 30, sombra=True, luz=False)
            e.rect(-150, -140, 300, 86, mc.ROJO, 30, luz=False)
            e.texto('LUN' if e.t > l else 'VIE', 0, -96, 56)
            if e.t < l:
                e.texto('PAGO', 0, 45, 82, '#1c9c5a')
            else:
                e.texto('RD$0', 0, 45, 82, mc.ROJO)
        e.persona(760, 1250, 1.12, 'animo' if e.t < l else 'normal', 'feliz' if e.t < l else 'sorpresa', mira=-.8 * n, **JUAN)
        cartera(e, 330, 1240, 1.0, (1 - n) * rebote(e.desde(.15, .4)))
        for j in range(6):  # los cheles huyen
            t0 = l - .1 + j * .17
            if e.t > t0:
                u = e.t - t0
                y = 1245 - 250 * math.sin(math.pi * min(1, u * 2.2)) * (u < .46)
                mc.chelito(e, 330 - u * 420, y, .42, 'picaro', 'corre', corre=e.t * 15 + j, mira=-.8)
        if e.t > d - .05:
            with e.grupo(760, 420, rebote(e.desde(d - .05, .3)), 8 + 4 * math.sin(e.t * 5)):
                e.texto('¿?', 0, 0, 190, mc.SOL, borde=mc.TINTA, grosor=26)
    e.vineta(.45)


def taxi(e):
    with e.grupo(540 + 4 * math.sin(e.t * 22), 1215 + 4 * math.sin(e.t * 18), 1.25):
        e.mancha([(-190, -205), (-110, -330), (110, -330), (200, -205)], '#ffd23f')
        e.poli([(-160, -212), (-98, -306), (-8, -306), (-8, -212)], '#bfe6ff')
        e.poli([(12, -212), (12, -306), (100, -306), (168, -212)], '#bfe6ff')
        e.rect(-330, -220, 660, 160, '#ffc21f', 56, sombra=True)
        for j in range(10):
            e.rect(-270 + j * 54, -150 + 24 * (j % 2), 27, 24, '#2a2230', luz=False)
        e.rect(-62, -384, 124, 56, '#ffffff', 14)
        e.texto('TAXI', 0, -356, 40, '#2a2230')
        e.circulo(316, -165, 22, '#fff6c8')
        for s in (-190, 190):
            e.circulo(s, -50, 62, '#1b1724')
            e.circulo(s, -50, 28, '#c9cfdd')
            a = e.t * 14
            e.trazo([(s + 24 * math.cos(a), -50 + 24 * math.sin(a)), (s - 24 * math.cos(a), -50 - 24 * math.sin(a))], '#6d7488', 7)


def plato(e):
    """La bandera: arroz, habichuelas y carne."""
    e.elipse(540, 1170, 370, 84, '#f4f0ff', sombra=True)
    e.elipse(540, 1154, 285, 56, '#ded6f2')
    e.mancha([(300, 1150), (325, 1045), (420, 1000), (530, 1025), (560, 1150)], '#fff7e6')
    for j in range(14):
        e.elipse(345 + (j * 53) % 180, 1050 + (j * 29) % 80, 10, 5, '#e4d5b4', luz=False)
    e.mancha([(530, 1152), (545, 1050), (640, 1022), (750, 1060), (775, 1152)], '#8a2f1f')
    for j in range(9):
        e.elipse(585 + (j * 47) % 155, 1065 + (j * 31) % 62, 18, 12, '#c25538')
    e.mancha([(430, 1030), (450, 930), (545, 895), (640, 935), (652, 1030), (545, 1062)], '#c9742e', sombra=True)
    e.trazo(curva([(480, 960), (530, 935), (590, 945)]), '#f0ab62', 12, alfa=.8)


def escena_2(e):
    ts = [e.dice(w) for w in ('cafecito', 'taxi', 'comidita')]
    i = sum(e.t > t - .3 for t in ts[1:])
    t0 = 0 if i == 0 else ts[i] - .3
    paleta = (('#c98a5a', '#5d2f1c'), ('#3a4fa8', '#10163a'), ('#ff8a5c', '#8a2342'))[i]
    e.fondo(*paleta, (540, 700), '#fff0c0', .4)
    e.polvo('#fff3c4', 26, 3 + i)
    u = e.t - t0
    with e.camara(1.16 - .12 * frena(u / .35) + .03 * u, temblor=10 * max(0, 1 - u / .25) if i else 0):
        e.elipse(540, 1240, 640, 80, oscuro(paleta[1], .35), luz=.2)
        if i == 0:
            e.taza(520, 1220, 1.5)
        elif i == 1:
            taxi(e)
        else:
            plato(e)
        for j in range(4):  # cheles que saltan al gasto
            q = (u - .12 - j * .17) / .5
            if 0 < q < 1:
                x, y = entre(-60, 520, q), entre(1180, 880, q) - 420 * math.sin(math.pi * q)
                mc.chelito(e, x, y, .5 * (1 - .55 * acelera(q)), 'picaro', 'corre', corre=e.t * 14 + j, giro=200 * q)
        mc.gasto(e, 540, 400, GASTOS[i][1], f'−RD${GASTOS[i][3]:,}', 1.45 * rebote(e.desde(t0 + .22, .35)), -4)
    e.vineta(.45)


def escena_3(e):
    c = e.dice('cuenta')
    e.fondo('#4c5878', '#0f1326', (540, 560), '#aab8e0', .3)
    e.polvo('#c8d2f0', 18, 7)
    e.elipse(540, 1270, 720, 90, '#171c36', luz=.2)
    with e.camara(1.03 + .07 * e.p):
        e.persona(560, 1225, 1.1, 'piensa', 'triste' if e.t > c else 'serio', mira=.7 * math.sin(e.t * 1.5), **JUAN)
        for j in range(7):  # fila de cheles que pasa por delante
            mc.chelito(e, 1130 - ((e.t * 330 + j * 180) % 1260), 1268, .36, 'picaro', 'corre', corre=e.t * 14 + j * 1.3, mira=-.7)
        total = round(entre(0, 1900, suave(e.desde(.1, c))) / 10) * 10
        with e.grupo(540, 370, rebote(e.desde(.02, .35))):
            e.rect(-330, -90, 660, 180, '#0b0f22', 44, alfa=.8, luz=False)
            e.texto(f'−RD${total:,}', 0, -18, 112, '#ff6a74')
            e.texto('¿en qué?', 0, 58, 42, '#d5dcf5')
    e.vineta()


def escena_4(e):
    m, s = e.dice('mis'), e.dice('gastos')
    if e.t < m - .1:
        e.fondo('#4c5878', '#0f1326')
        e.elipse(540, 1170, 720, 90, '#171c36', luz=.2)
        for j in range(6):
            mc.chelito(e, 1150 - ((e.t * 520 + j * 230) % 1380), 1160, .7, 'picaro', 'corre', corre=e.t * 15 + j, mira=-.8)
    else:
        mc.fondo(e)
        with e.camara(1 + .05 * e.p, temblor=14 * (1 - e.desde(m + .25, .3)) if e.t > m + .25 else 0):
            for j in range(14):
                a = j / 14 * math.tau + e.t * .3
                e.poli([(540, 560), (540 + 1500 * math.cos(a), 560 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a + .18), 560 + 1500 * math.sin(a + .18))], '#8fb5ff', alfa=.1, luz=False)
            with e.grupo(540, 400, rebote(e.desde(m - .1, .5))):
                e.imagen(mc.LOGO, 0, 0, 310)
            e.texto('Mis Cheles', 540, 640, 128, alfa=e.desde(m + .1, .25), sombra=True)
            if e.t > s - .1:
                with e.grupo(540, 755, rebote(e.desde(s - .1, .35))):
                    e.rect(-370, -48, 740, 96, mc.SOL, 48, luz=.3)
                    e.texto('Tus gastos se anotan solos', 0, 0, 50, mc.TINTA)
            mc.chelito(e, 540, mc.entre_suelo(e.desde(m - .05, .6), suelo=1235), 1.15, 'feliz', 'arriba')
        e.estallido(540, 400, m + .05, mc.SOL, 18, 520, grosor=13)
    e.destello(m - .1, '#ffffff', .3, .8)
    e.vineta(.35)


def sobre(e, x, y, escala=1.0, giro=0.0):
    """Correo de aviso del banco."""
    with e.grupo(x, y, escala, giro):
        e.rect(-120, -80, 240, 160, '#ffffff', 20, sombra=True)
        e.trazo([(-108, -66), (0, 22), (108, -66)], '#8fa6dd', 9)
        e.circulo(98, -70, 32, mc.ROJO)
        e.texto('1', 98, -70, 40)


def escena_5(e):
    co, av, an = e.dice('correo'), e.dice('aviso'), e.dice('anotado')
    mc.fondo(e, (700, 700))
    with e.camara(1.01 + .04 * e.p):
        with e.grupo((1 - rebote(e.desde(0, .45))) * 500, 0):
            mc.telefono(e, 690, 740, 620, 940)
            e.texto('Hoy', 432, 478, 34, mc.GRIS, 'l')
            for j, (tipo, nombre, cat, monto) in enumerate(GASTOS):
                t1 = av + .35 + j * .5
                if e.t > t1:
                    mc.fila(e, 690, 570 + j * 128, 540, tipo, nombre, cat, f'−RD${monto:,}', 1 - e.desde(t1 + .5, .5), rebote(e.desde(t1, .3)))
            if e.t > an - .05:
                with e.grupo(690, 1010, rebote(e.desde(an - .05, .35))):
                    e.rect(-240, -60, 480, 120, '#1fa463', 60, sombra=True)
                    e.trazo([(-200, 0), (-178, 24), (-138, -24)], '#ffffff', 14)
                    e.texto('Anotado solo', 42, 0, 48)
        with e.grupo(185, 480, rebote(e.desde(co - .15, .4))):
            e.circulo(0, 0, 118, '#ffffff', alfa=.14, luz=False)
            sobre(e, 0, 0, .78, 4 * math.sin(e.t * 3))
            e.texto('Tu correo', 0, 158, 42)
        for j in range(3):  # avisos que vuelan al teléfono
            q = e.desde(av - .2 + j * .5, .55)
            if 0 < q < 1:
                sobre(e, entre(185, 600, suave(q)), entre(480, 570 + j * 128, suave(q)) - 150 * math.sin(math.pi * q), entre(.7, .3, q), 24 * math.sin(q * 6))
        mc.chelito(e, 185, 1230, .85, 'feliz' if e.t > an else 'atento', 'señala', mira=.8)
    e.texto('Ejemplo ilustrativo · con bancos compatibles', 540, 1570, 30, '#b9c9f5', negra=False)
    e.vineta(.3)


def escena_6(e):
    es, cl = e.dice('escribir'), e.dice('clave')
    mc.fondo(e)
    with e.camara(1.02 + .05 * e.p, temblor=12 * (1 - e.desde(cl + .12, .3)) if e.t > cl + .12 else 0):
        seg = suave(e.desde(cl - .75, .4))
        if seg < 1:
            with e.grupo(540, 700, 1 - .12 * seg, alfa=1 - seg):  # libreta tachada
                with e.grupo(0, 0, rebote(e.desde(-.1, .4)), -5):
                    e.rect(-240, -290, 480, 580, '#fff8e6', 26, sombra=True)
                    for j in range(7):
                        e.trazo([(-185, -190 + j * 68), (185, -190 + j * 68)], '#c9d3ee', 5)
                        e.circulo(-210, -190 + j * 68, 9, '#b6bfd8', luz=False)
                    for j, largo in enumerate((240, 190, 280)):
                        e.trazo(curva([(-170 + q * largo / 6, -206 + j * 68 + 12 * (-1) ** q) for q in range(7)]), '#4a5680', 8)
                    with e.grupo(130, 60, 1, 35):
                        e.rect(-20, -190, 40, 200, '#ffb02e', 8)
                        e.poli([(-20, 10), (20, 10), (0, 54)], '#f2d7ae')
                e.trazo([(-260, -270), (260, 270)], mc.ROJO, 40, e.desde(es, .2))
                e.trazo([(260, -270), (-260, 270)], mc.ROJO, 40, e.desde(es + .13, .2))
        if seg > 0:
            with e.grupo(540, 660, rebote(e.desde(cl - .7, .45))):
                e.brillo(0, 0, 520, '#7fb0ff', .5)
                e.mancha([(0, -330), (130, -272), (262, -250), (252, 40), (150, 220), (0, 316), (-150, 220), (-252, 40), (-262, -250), (-130, -272)], '#ffffff', sombra=True)
                e.mancha([(0, -282), (115, -232), (222, -214), (212, 32), (126, 186), (0, 266), (-126, 186), (-212, 32), (-222, -214), (-115, -232)], '#2f6bff')
                e.trazo(arco(0, -70 - 34 * (1 - e.desde(cl, .16)), 66, 74, 180, 180), '#ffffff', 30)
                e.rect(-104, -72, 208, 172, mc.SOL, 34)
                e.circulo(0, -4, 24, mc.TINTA, luz=False)
                e.rect(-10, 0, 20, 56, mc.TINTA, 8, luz=False)
            e.texto('No pide la clave de tu banco', 540, 1090, 58, alfa=e.desde(cl, .25), sombra=True)
            e.estallido(540, 660, cl + .1, mc.SOL, 16, 480)
    e.vineta(.35)


def escena_7(e):
    g, ch, ia = e.dice('gastaste'), e.dice('chelito'), e.dice('inteligencia')
    mc.fondo(e, (540, 800))
    with e.camara(1.01 + .04 * e.p):
        with e.grupo(1000, 400, rebote(e.desde(g - .4, .35))):
            e.poli([(-90, 50), (-20, 122), (-150, 70)], '#ffffff', luz=False)
            e.rect(-740, -78, 740, 156, '#ffffff', 60, sombra=True, luz=False)
            e.texto('¿En qué gasté más?', -370, 0, 64, mc.TINTA)
        mc.chelito(e, 225, 1230, .98 * rebote(e.desde(ch - .3, .45)), 'feliz' if e.t > ch + .4 else 'atento', 'arriba' if e.t > ia + .5 else 'señala', mira=.6)
        if e.t > ch + .25:
            with e.grupo(440, 830, rebote(e.desde(ch + .25, .35))):
                e.poli([(0, 60), (-70, 176), (84, 120)], mc.SOL, luz=False)
                e.rect(-20, -240, 600, 400, mc.SOL, 54, sombra=True, luz=.2)
                if e.t < ch + .85:
                    for j in range(3):
                        e.circulo(220 + j * 60, -40 - 18 * max(0, math.sin(e.t * 11 - j)), 19, mc.TINTA, luz=False)
                else:
                    e.texto('En comida: RD$1,200', 280, -176, 49, mc.TINTA)
                    for j, (tipo, _, _, monto) in enumerate(sorted(GASTOS, key=lambda x: -x[3])):
                        y = -84 + j * 84
                        mc.icono(e, 38, y, tipo, 31)
                        w = 440 * monto / 1200 * rebote(e.desde(ch + .95 + j * .12, .45))
                        e.rect(90, y - 24, max(0, w), 48, mc.ROJO if j == 0 else '#2f6bff', 18, luz=.4)
        if e.t > ia - .1:
            with e.grupo(720, 1150, rebote(e.desde(ia - .1, .35))):
                e.rect(-270, -44, 540, 88, '#ffffff', 44, alfa=.16, luz=False)
                e.texto('Chelito · asistente con IA', 0, 0, 40)
    e.texto('Ejemplo ilustrativo', 540, 1570, 30, '#b9c9f5', negra=False)
    e.vineta(.3)


def escena_8(e):
    s = e.dice('sabes')
    e.fondo('#ffd98a', '#ff8f5c', (540, 520), '#ffffff', .5)
    e.polvo('#ffffff', 26, 5)
    e.mancha([(-200, 1190), (540, 1120), (1280, 1190), (1400, 2100), (-300, 2100)], '#3fa66a', luz=.3)
    with e.camara(1.02 + .05 * e.p):
        for j, (_, _, cat, _) in enumerate(GASTOS):  # un frasco por categoría
            with e.grupo(215 + j * 325, 690, rebote(e.desde(.05 + j * .1, .4))):
                e.rect(-115, -150, 230, 300, '#ffffff', 46, alfa=.45, luz=False)
                for q in range((2, 3, 6)[j]):
                    t1 = .4 + q * .14 + j * .06
                    if e.t > t1:
                        x, y = -44 + (q % 2) * 88, entre(-420, 102 - (q // 2) * 78, cae(e.desde(t1, .4)))
                        e.circulo(x, y, 38, '#ffc52e')
                        e.texto('$', x, y, 44, '#a85a08')
                e.trazo(mc.redondo(-115, -150, 230, 300, 46), '#ffffff', 10)
                e.texto(cat, 0, -186, 44, mc.TINTA)
        e.persona(330, 1240, .62, 'animo' if e.t > s else 'normal', 'feliz', **JUAN)
        mc.chelito(e, 740, 1235, .84, 'feliz', 'arriba')
        e.estallido(540, 370, s, '#ffffff', 16, 560)
        if e.t > s - .05:
            with e.grupo(540, 370, rebote(e.desde(s - .05, .35)), -3):
                e.rect(-400, -70, 800, 140, mc.AZUL, 48, sombra=True, luz=.4)
                e.texto('Cada chele en su sitio', 0, 0, 66)
    e.vineta(.25)


def escena_9(e):
    mc.cierre(e)
    e.estallido(540, 345, .2, mc.SOL, 16, 430)


def portada(e):
    e.fondo('#ffb84d', '#e0452f', (540, 1000), '#fff0b0', .6)
    e.polvo('#fff3c4', 30)
    e.elipse(540, 1660, 760, 110, '#8a2a22', luz=.2)
    e.persona(760, 1640, 1.3, 'animo', 'sorpresa', mira=-.8, **JUAN)
    cartera(e, 330, 1640, 1.1, .5)
    for j, (x, y, s) in enumerate(((90, 1710, .62), (290, 1270, .6), (520, 1740, .58), (110, 1340, .45))):
        mc.chelito(e, x, y, s, 'picaro', 'corre', corre=1 + j * 1.4, mira=-.8, giro=-8 + j * 5)
    e.texto('¿DÓNDE ESTÁN', 540, 300, 126, borde=mc.TINTA, sombra=True)
    e.texto('TUS CHELES?', 540, 455, 150, mc.SOL, borde=mc.TINTA, sombra=True)
    e.imagen(mc.LOGO, 540, 650, 170)
