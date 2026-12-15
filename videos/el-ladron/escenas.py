"""Mini historia: alguien le roba a Juan de noche. El ladrón es él mismo, pidiendo pizza dormido."""
import math
from contextlib import contextmanager
import skia
from lienzo import *
from marcas import mis_cheles as mc

JUAN = dict(ropa='#86b8ee', piel='#8f5a3c', pelo='#1d1518', pantalon='#2b3a66', peinado='rastas')
PIJAMA = {**JUAN, 'ropa': '#8c7be6', 'pantalon': '#8c7be6'}
PRIMO = dict(ropa='#ff7a4d', piel='#b97a50', pelo='#2a1a18', pantalon='#4d5a78')
PRUEBAS = (('LUNES', 'taxi', 'Taxi', 500), ('MARTES', 'comida', 'Pizza', 800), ('MIÉRCOLES', 'tele', 'Suscripción', 600))


# ---------------------------------------------------------------- piezas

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


def cobija(e, x, y, escala, camina=0.0):
    """Figura tapada con una manta: solo se le ven los ojos."""
    with e.grupo(x, y, escala, 2.5 * math.sin(camina or e.t * 2)):
        v = 14 * math.sin(camina)
        e.mancha([(-150 + v, 0), (-165, -250), (-120, -520), (0, -640), (120, -520), (165, -250), (150 + v, 0), (75, -26), (0, 0), (-75, -26)], '#07140d', luz=False)
        for s in (-1, 1):
            e.brillo(s * 36 - 18, -480, 46, '#c8ffdc', .7)
            e.elipse(s * 36 - 18, -480, 15, 19, '#eafff2', luz=False)


def visor(e, hora, pausa=False):
    """Rótulos de la cámara de seguridad."""
    for y in range(0, 1920, 14):
        e.rect(0, y, 1080, 4, '#000000', alfa=.16, luz=False)
    e.rect(0, 14 * ((e.t * 420) % 1920) / 14, 1080, 70, '#b8ffd4', alfa=.05, luz=False)
    for sx, sy, x, y in ((1, 1, 60, 170), (-1, 1, 1020, 170), (1, -1, 60, 1260), (-1, -1, 1020, 1260)):
        e.trazo([(x, y + sy * 90), (x, y), (x + sx * 90, y)], '#d8ffe6', 9, alfa=.85)
    if pausa:
        for q in (0, 34):
            e.rect(96 + q, 215, 20, 64, '#ffffff', 5, luz=False)
        e.texto('PAUSA', 180, 247, 50, ancla='l')
    else:
        if e.t % 1 < .6:
            e.circulo(116, 247, 21, '#ff3b4a', luz=False)
        e.texto('REC', 154, 247, 50, ancla='l')
    e.texto(hora, 984, 247, 50, '#d8ffe6', 'r')
    e.texto('CÁMARA 1 · COCINA', 96, 1205, 36, '#d8ffe6', 'l', alfa=.85)


def lupa(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.trazo([(0, 60), (0, 170)], '#7a4a2a', 30)
        e.circulo(0, 0, 66, '#bfe6ff', alfa=.35, luz=False)
        e.trazo(arco(0, 0, 66, 66, 0, 359.9), '#e8ecf5', 18)


def sombrero(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.mancha([(-84, 0), (-74, -92), (-30, -112), (0, -96), (30, -112), (74, -92), (84, 0)], '#7a5434')
        e.rect(-84, -30, 168, 26, '#2a1c1c', luz=False)
        e.elipse(0, 0, 150, 24, '#8d6340')


def corcho(e):
    e.fondo('#2d2140', '#110b1e', (540, 520), '#ffdca0', .4)
    e.rect(50, 180, 980, 720, '#6d4527', 26, sombra=True)
    e.rect(78, 208, 924, 664, '#c08a55', 12, luz=.35)
    for j in range(60):
        e.circulo(95 + (j * 137) % 890, 225 + (j * 89) % 630, 4 + j % 3, '#9c6a3c', alfa=.6, luz=False)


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


# ---------------------------------------------------------------- escenas

def escena_1(e):
    v = e.dice('vive')
    if e.t < v - .12:  # cara iluminada desde abajo con una linterna
        e.fondo('#0a0d20', '#1c1420')
        with e.camara(1.02 + .1 * e.t):
            e.mancha([(260, 2100), (270, 1330), (400, 1190), (680, 1190), (810, 1330), (820, 2100)], '#4f6f9c')
            e.trazo([(540, 1210), (540, 1080)], '#5d3826', 150)
            e.cara(540, 800, 3.1, 'sorpresa', JUAN['piel'], JUAN['pelo'], e.voz * .8, .9 * math.sin(e.t * 3.4), 'rastas')
            e.brillo(540, 1330, 760, '#ffd98a', .42)
        e.vineta(.85)
    else:
        u = e.t - v + .12
        e.fondo('#141b45', '#05060f', (800, 360), '#8fa3ff', .25)
        e.estrellas(60)
        e.luna(850, 350, 90)
        with e.camara(1 + .3 * suave(u / 1.6), 540, 790):
            e.mancha([(-300, 1230), (540, 1170), (1380, 1230), (1400, 2200), (-300, 2200)], '#0b1a1c', luz=.2)
            e.rect(230, 690, 620, 520, '#2a3160', luz=.3)
            e.poli([(160, 710), (540, 430), (920, 710)], '#1a1f42')
            e.rect(610, 930, 150, 280, '#151a38', 10)
            for x, y, w, h in ((320, 780, 220, 220),):
                e.brillo(x + w / 2, y + h / 2, 330, '#ffc860', .6)
                e.rect(x, y, w, h, '#ffd36b', 8, luz=False)
                with e.recorte(camino([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True)):
                    with silueta(e, '#1a1020'):  # sombra en la ventana
                        px = entre(600, 440, frena(u / .9))
                        e.circulo(px, 892, 50, '#000000', luz=False)
                        e.mancha([(px - 88, 1080), (px - 78, 968), (px - 30, 936), (px + 30, 936), (px + 78, 968), (px + 88, 1080)], '#000000', luz=False)
                    for q in (-1, 1):
                        e.elipse(px + q * 18, 888, 8, 10, '#ffffff', luz=False)
                e.trazo(camino([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True), '#1a1f42', 14)
                e.trazo([(x, y + 52), (x + w, y + 52)], '#1a1f42', 8)
        e.destello(v - .12, '#cfd8ff', .3, .9)
        e.vineta(.7)


def escena_2(e):
    ts = [e.dice(w) for w in ('lunes', 'martes', 'miércoles')]
    corcho(e)
    with e.camara(1 + .05 * e.p):
        xs = ((240, 400, -6), (540, 480, 4), (840, 395, -3))
        for j in range(2):
            k = e.desde(ts[j + 1] + .1, .3)
            e.trazo([xs[j][:2], xs[j + 1][:2]], mc.ROJO, 8, k)
        for (x, y, g), t, (dia, _, _, m) in zip(xs, ts, PRUEBAS):
            def pinta():
                e.texto(dia, 0, -62, 42, mc.TINTA)
                e.texto(f'−RD${m}', 0, 14, 50, mc.ROJO)
                e.texto('¿quién fue?', 0, 80, 34, mc.GRIS)
            papel(e, x, y, 262, 270, g, e.desde(t - .1, .22), pinta)
        e.elipse(540, 1270, 720, 70, '#170f28', luz=.2)
        e.persona(500, 1250, .72, 'piensa', 'sorpresa' if e.t > ts[2] else 'serio', mira=.8 * math.sin(e.t * 2), **JUAN)
        lupa(e, 690, 1060, 1.0, 22 + 6 * math.sin(e.t * 2))
    e.vineta(.5)


def escena_3(e):
    p, s = e.dice('primo'), e.dice('seis')
    segundo = e.t > p - .55
    t0 = p - .55 if segundo else 0
    e.fondo('#c9cfdd', '#8b93aa', (540, 640), '#ffffff', .5)
    for j in range(8):  # marcas de altura de la comisaría
        y = 330 + j * 120
        e.trazo([(0, y), (1080, y)], '#7d859c', 5)
        e.texto(f'{200 - j * 20}', 30, y - 26, 32, '#5d6580', 'l')
    e.rect(0, 1240, 1080, 700, '#4d5570', luz=.2)
    with e.camara(1.02 + .05 * (e.t - t0)):
        if not segundo:
            perro(e, 540, 1170, 1.45, math.sin(e.t * 2.2))
        else:
            e.persona(540, 1250, 1.28, 'señala', 'feliz', mira=.5 * math.sin(e.t * 2), **PRIMO)
            with e.grupo(850, 618, 1.15, 12 + 4 * math.sin(e.t * 4)):  # se está comiendo algo, claro
                e.mancha([(-74, 20), (0, -58), (74, 20)], '#f2c070')
                e.rect(-76, 18, 152, 17, '#6cbf4a', 8)
                e.rect(-76, 34, 152, 24, '#e8a94e', 10)
        with e.grupo(540, 1120, rebote(e.desde(t0 + .05, .3))):
            e.rect(-290, -82, 580, 164, '#151a2e', 18, sombra=True)
            e.texto('SOSPECHOSO ' + ('2' if segundo else '1'), 0, -32, 46, mc.SOL)
            quien = 'EL PERRO' if not segundo else 'EL PRIMO' if e.t < s else 'DÍA 183'
            e.texto(quien, 0, 34, 64, '#ff6a74' if quien[0] == 'D' else '#ffffff')
    e.destello(t0, d=.35, alfa=.95)
    e.vineta(.45)


def escena_4(e):
    c, a = e.dice('cámara'), e.dice('acosté')
    e.fondo('#2b2f6b', '#10122e', (820, 420), '#9fb0ff', .25)
    e.rect(620, 270, 330, 360, '#0c1030', 18, borde='#4a4f94', grosor=16, luz=False)
    e.luna(790, 420, 62)
    e.rect(-100, 1180, 1300, 900, '#1a1a40', luz=False)
    with e.camara(1.02 + .05 * e.p):
        # cama
        e.rect(930, 760, 70, 450, '#6b4428', 20)
        e.rect(350, 990, 640, 190, '#7a4f30', 24)
        e.rect(370, 930, 600, 120, '#e8e9ff', 44)
        e.rect(740, 860, 210, 120, '#ffffff', 50)
        with e.grupo(800, 850, .95, 72):
            e.cara(0, 0, 1.0, 'dormido' if e.t > a else 'feliz', JUAN['piel'], JUAN['pelo'], peinado='rastas', mira=-.7)
        r = 8 * math.sin(e.t * 2.2)
        e.mancha([(360, 1130), (360, 960), (470, 900 - r), (620, 860 - r), (730, 890), (745, 1130)], '#5a6be0')
        if e.t > a:
            e.zetas(850, 730, 70)
        # mata con la cámara escondida
        with e.grupo(210, 1230, 1.1 * rebote(e.desde(0, .4))):
            e.elipse(0, 4, 130, 18, '#05020f', alfa=.4, luz=False)
            for j, g in enumerate((-62, -34, -10, 16, 40, 66)):
                with e.grupo(0, -170, giro=g + 2 * math.sin(e.t * 1.6 + j)):
                    e.mancha([(0, 0), (-52, -150), (0, -330 + 24 * (j % 2)), (52, -150)], ('#2f9e5d', '#23804a')[j % 2])
            e.poli([(-105, -185), (105, -185), (80, 0), (-80, 0)], '#d9694a')
            with e.grupo(8, -275, rebote(e.desde(c - .1, .35))):
                e.rect(-76, -50, 152, 100, '#20242f', 26, sombra=True)
                e.circulo(-8, 0, 37, '#4a5166')
                e.circulo(-8, 0, 23, '#0a0d18')
                e.circulo(-16, -9, 7, '#ffffff', luz=False)
                if e.t % .8 < .45:
                    e.brillo(54, -27, 44, '#ff3b4a', .8)
                    e.circulo(54, -27, 10, '#ff3b4a', luz=False)
    e.vineta(.6)


def escena_5(e):
    s, a = e.dice('sombra'), e.dice('agarra')
    with e.camara(1.04 + .06 * e.p):
        cocina(e, True)
        if e.t < a + .25:
            tarjeta(e, 500, 846, .9, -6, '#7dffb0')
        if e.t > s - .5:
            q = suave((e.t - s + .5) / max(.5, a - s + .4))
            x = entre(1230, 690, q)
            anda = q < 1
            cobija(e, x, 1190, 1.0, e.t * 8 if anda else 0)
            k = e.desde(a, .25)
            if k > 0:  # sale una mano de la manta
                vuelve = suave(e.desde(a + .3, .4))
                m = (entre(x - 110, 515, k) + 70 * vuelve, 850 - 60 * vuelve)
                e.trazo(curva([(x - 100, 900), ((x - 100 + m[0]) / 2, 840), m]), '#07140d', 44)
                if e.t > a + .25:
                    tarjeta(e, m[0] - 20, m[1] - 30, .9, -14, '#7dffb0')
    visor(e, f'02:00:{int(11 + e.t):02d}')
    e.vineta(.75)


def escena_6(e):
    ac, la, y = e.dice('acerco'), e.dice('ladrón'), e.dice('era')
    z = 1 + .55 * frena(e.desde(ac, .25)) + .6 * frena(e.desde(la, .25)) - 1.02 * suave(e.desde(y, .25))
    foco = entre(entre(820, 720, e.desde(ac, .3)), 800, suave(e.desde(y, .25)))
    with e.camara(z, entre(560, 660, e.desde(ac, .3)), foco, temblor=18 * (1 - e.desde(y + .05, .4)) if e.t > y + .05 else 0):
        cocina(e, True)
        if e.t < y:
            cobija(e, 690, 1190, 1.0)
            tarjeta(e, 560, 760, .9, -14, '#7dffb0')
        else:
            e.brillo(690, 820, 620, '#ffe9a8', .55)
            e.persona(690, 1200, 1.0, 'normal', 'dormido', **PIJAMA)
            tarjeta(e, 592, 975, .85, -14)
            k = e.desde(y, .5)  # la manta cae
            with e.grupo(690, 1190 + 40 * k, 1 + .2 * k, 10 * k, alfa=1 - k * .999, sy=1 - .75 * acelera(k)):
                e.mancha([(-150, 0), (-165, -250), (-120, -520), (0, -640), (120, -520), (165, -250), (150, 0)], '#07140d', luz=False)
    visor(e, '02:00:17', True)
    if e.t > y + .1:
        with e.grupo(330, 470, rebote(e.desde(y + .1, .35)), -9):
            e.texto('¡¿YO?!', 0, 0, 170, mc.SOL, borde='#1a0a10', grosor=28)
    e.destello(y, d=.4, alfa=1)
    e.vineta(.6)


def escena_7(e):
    p, o = e.dice('pizza'), e.dice('otra')
    with e.camara(1.03 + .05 * e.p):
        cocina(e, False)
        e.brillo(420, 900, 420, '#9fd0ff', .45)
        e.persona(300, 1245, 1.22, 'piensa', 'dormido', **PIJAMA)
        e.zetas(390, 500, 84)
        with e.grupo(740, 760, rebote(e.desde(p - .35, .4)), 4):
            e.rect(-230, -400, 460, 800, '#0a1030', 56, sombra=True, borde='#8fb0ff', grosor=6)
            e.rect(-208, -378, 416, 756, '#fff4e4', 42, luz=False)
            e.texto('2:07 a. m.', 0, -325, 38, '#8a6a4a')
            with e.grupo(0, -120, 1 + .03 * math.sin(e.t * 6), 6 * math.sin(e.t * 2)):  # pizza
                e.circulo(0, 0, 148, '#d9924a', sombra=True)
                e.circulo(0, 0, 126, '#ffd257')
                for j in range(7):
                    a = j * 2.4
                    r = 30 + 12 * j
                    e.circulo(r * math.cos(a), r * math.sin(a), 22, '#d8432f')
                for j in range(4):
                    a = j * math.pi / 4
                    e.trazo([(-146 * math.cos(a), -146 * math.sin(a)), (146 * math.cos(a), 146 * math.sin(a))], '#c9853c', 5)
            e.texto('Pizza familiar', 0, 92, 46, mc.TINTA)
            e.texto('RD$950', 0, 160, 66, mc.ROJO)
            e.rect(-170, 222, 340, 96, '#1fa463', 46)
            e.texto('¡Pedida!', 0, 270, 48)
        if e.t > o - .05:
            with e.grupo(700, 290, rebote(e.desde(o - .05, .3)), -5):
                e.rect(-240, -62, 480, 124, mc.ROJO, 40, sombra=True)
                e.texto('OTRA VEZ', 0, 0, 78)
    e.vineta(.55)


def escena_8(e):
    ts, n = [e.dice(w) for w in ('taxi', 'pizza', 'suscripción')], e.dice('anotaba')
    corcho(e)
    with e.camara(1 + .05 * e.p, temblor=14 * (1 - e.desde(n + .1, .3)) if e.t > n + .1 else 0):
        def foto():
            e.rect(-95, -100, 190, 170, '#7f93c9', luz=False)
            with e.recorte(camino([(-95, -100), (95, -100), (95, 70), (-95, 70)], True)):
                e.cara(0, 0, .72, 'sorpresa', JUAN['piel'], JUAN['pelo'], peinado='rastas')
            e.texto('EL LADRÓN', 0, 98, 34, mc.ROJO)
        xs = ((240, 640, -5), (540, 700, 3), (840, 640, -3))
        for (x, y, _), t in zip(xs, ts):
            e.trazo([(540, 400), (x, y - 110)], mc.ROJO, 8, e.desde(t - .1, .25))
        papel(e, 540, 350, 220, 250, 3, e.desde(0, .25), foto)
        for (x, y, g), t, (dia, tipo, nom, m) in zip(xs, ts, PRUEBAS):
            def pinta():
                mc.icono(e, 0, -62, tipo, 42)
                e.texto(nom, 0, 14, 40, mc.TINTA)
                e.texto(f'−RD${m}', 0, 70, 48, mc.ROJO)
            papel(e, x, y, 262, 250, g, e.desde(t - .1, .22), pinta)
        e.elipse(540, 1270, 720, 70, '#170f28', luz=.2)
        e.persona(540, 1250, .56, 'animo' if e.t > n else 'normal', 'triste', mira=0, **JUAN)
        if e.t > n - .02:
            k = e.desde(n - .02, .16)
            with e.grupo(540, 560, 2.2 - 1.2 * k, -9, alfa=k):
                e.rect(-370, -82, 740, 164, '#fff1f1', 20, sombra=True, borde=mc.ROJO, grosor=14, luz=False)
                e.texto('NADA ANOTADO', 0, 0, 78, mc.ROJO)
    e.vineta(.5)


def sala(e):
    e.fondo('#ffcf8a', '#f08a5c', (540, 500), '#ffffff', .45)
    e.rect(-100, 1170, 1300, 900, '#a8553c', luz=.2)
    e.rect(120, 300, 250, 190, '#ffffff', 14, sombra=True)
    e.rect(138, 318, 214, 154, '#7fc6e8', 6, luz=False)
    e.mancha([(138, 472), (200, 390), (260, 440), (310, 380), (352, 472)], '#3fa66a', luz=False)


def escena_9(e):
    m, g = e.dice('mis'), e.dice('gastos')
    sala(e)
    with e.camara(1.02 + .05 * e.p):
        sofa(e, 330, 1230)
        e.persona(800, 1250, 1.0, 'normal', 'sorpresa' if e.t > m else 'triste', mira=-.9, **JUAN)
        e.persona(320, 1250, 1.12, 'señala', 'feliz', habla=e.voz, mira=.8, **PRIMO)
        if e.t > m - .1:
            with e.grupo(590, 650, rebote(e.desde(m - .1, .4)), 5):  # teléfono en la mano
                e.rect(-105, -185, 210, 370, '#0a1030', 34, sombra=True, borde='#5d7fe0', grosor=5)
                e.rect(-91, -171, 182, 342, mc.AZUL, 24)
                e.imagen(mc.LOGO, 0, -38, 138)
                e.texto('Mis Cheles', 0, 78, 32)
            e.estallido(590, 600, m, mc.SOL, 14, 300)
        if e.t > g - .1:
            with e.grupo(540, 290, rebote(e.desde(g - .1, .35)), -2):
                e.rect(-400, -62, 800, 124, mc.AZUL, 56, sombra=True)
                e.texto('Los gastos se anotan solos', 0, 0, 55)
    e.vineta(.3)


def escena_10(e):
    av, an, c = e.dice('aviso'), e.dice('anotado'), e.dice('cerrado')
    mc.fondo(e, (700, 700))
    filas = (('comida', 'Pizza', 'Comida · 2:07 a. m.', 950), *((t, n, d.capitalize(), m) for d, t, n, m in PRUEBAS[::-1]))
    with e.camara(1.01 + .04 * e.p, temblor=14 * (1 - e.desde(c + .1, .3)) if e.t > c + .1 else 0):
        with e.grupo((1 - rebote(e.desde(0, .45))) * 500, 0):
            mc.telefono(e, 690, 720, 620, 960)
            e.texto('Esta semana', 432, 448, 34, mc.GRIS, 'l')
            for j, (tipo, nom, cat, m) in enumerate(filas):
                t1 = av + .25 + (3 - j) * .42
                if e.t > t1:
                    mc.fila(e, 690, 540 + j * 126, 540, tipo, nom, cat, f'−RD${m}', 1 - e.desde(t1 + .5, .5), rebote(e.desde(t1, .3)))
            if e.t > an - .05:
                with e.grupo(690, 1080, rebote(e.desde(an - .05, .35))):
                    e.rect(-240, -54, 480, 108, '#1fa463', 54, sombra=True)
                    e.trazo([(-200, 0), (-178, 24), (-138, -24)], '#ffffff', 14)
                    e.texto('Anotado solo', 42, 0, 48)
        with e.grupo(185, 440, rebote(e.desde(av - .2, .4))):
            e.circulo(0, 0, 118, '#ffffff', alfa=.14, luz=False)
            sobre(e, 0, 0, .78, 4 * math.sin(e.t * 3))
            e.texto('Tu correo', 0, 158, 42)
        for j in range(4):
            q = e.desde(av - .3 + j * .42, .55)
            if 0 < q < 1:
                sobre(e, entre(185, 600, suave(q)), entre(440, 918 - j * 126, suave(q)) - 150 * math.sin(math.pi * q), entre(.7, .3, q), 24 * math.sin(q * 6))
        mc.chelito(e, 185, 1230, .9, 'feliz' if e.t > an else 'atento', 'señala', mira=.8)  # Chelito detective
        sombrero(e, 178, 1230 - .9 * 268 + 4.5 * math.sin(e.t * 3), .95, -7)
        if e.t > c - .02:
            k = e.desde(c - .02, .16)
            with e.grupo(540, 740, 2.2 - 1.2 * k, -11, alfa=k):
                e.rect(-400, -95, 800, 190, '#ffffff', 22, sombra=True, borde='#1fa463', grosor=16, luz=False)
                e.texto('CASO CERRADO', 0, 0, 88, '#1fa463')
    e.texto('Ejemplo ilustrativo · con bancos compatibles', 540, 1570, 30, '#b9c9f5', negra=False)
    e.vineta(.3)


def sobre(e, x, y, escala=1.0, giro=0.0):
    with e.grupo(x, y, escala, giro):
        e.rect(-120, -80, 240, 160, '#ffffff', 20, sombra=True)
        e.trazo([(-108, -66), (0, 22), (108, -66)], '#8fa6dd', 9)
        e.circulo(98, -70, 32, mc.ROJO)
        e.texto('1', 98, -70, 40)


def escena_11(e):
    p = e.dice('primo')
    sala(e)
    z = suave(e.desde(p - .15, .35))
    with e.camara(1.02 + .05 * z):
        sofa(e, 400, 1230)
        with e.recorte(camino([(0, 0), (1080, 0), (1080, 1085), (0, 1085)], True)):  # sentado: el sofá tapa las piernas
            e.persona(330, 1330, 1.0, 'animo', 'feliz', mira=.4, **PRIMO)
        e.trazo([(300, 1080), (290, 1215)], PRIMO['pantalon'], 54)
        e.trazo([(370, 1080), (385, 1215)], PRIMO['pantalon'], 54)
        for x in (300, 398):
            e.elipse(x, 1226, 42, 20, '#f2f0ff')
        perro(e, 600, 1085, .62, -.6)
        e.persona(900, 1255, 1.0, 'normal', 'serio', mira=-.9 if e.t < p + .9 else 0, **JUAN)
        if e.t > p:
            with e.grupo(400, 470, rebote(e.desde(p, .35)), -5):
                e.rect(-190, -66, 380, 132, '#151a2e', 30, sombra=True)
                e.texto('DÍA 184', 0, 0, 82, '#ff6a74')
    e.vineta(.35)


def escena_12(e):
    mc.cierre(e)
    e.estallido(540, 345, .2, mc.SOL, 16, 430)


def portada(e):
    e.fondo('#0a0d20', '#1c1420')
    with e.grupo(900, 1240, 1.35):
        e.brillo(0, -420, 420, '#4f6fd0', .35)
    with silueta(e, '#04060f'):
        cobija(e, 880, 1500, 1.45)
    for s in (-1, 1):
        e.brillo(854 + s * 52, 804, 80, '#ff5a5a', .8)
        e.elipse(854 + s * 52, 804, 20, 25, '#ffe2e2', luz=False)
    with e.grupo(-110, 330):
        e.mancha([(260, 2100), (270, 1330), (400, 1190), (680, 1190), (810, 1330), (820, 2100)], '#4f6f9c')
        e.trazo([(540, 1210), (540, 1080)], '#5d3826', 150)
        e.cara(540, 800, 2.9, 'sorpresa', JUAN['piel'], JUAN['pelo'], mira=.9, peinado='rastas')
        e.brillo(540, 1330, 800, '#ffd98a', .42)
    e.vineta(.7)
    e.texto('ALGUIEN ME', 540, 300, 132, borde='#12060c', sombra=True)
    e.texto('ESTÁ ROBANDO', 540, 450, 116, mc.SOL, borde='#12060c', sombra=True)
    e.texto('y vive en mi casa…', 540, 575, 72, '#ffffff', borde='#12060c', sombra=True)
