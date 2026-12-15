"""Mini historia: Juan recibe una llamada de sí mismo desde el día 28, sin luz y sin un chele."""
from reparto import *

FUTURO = {**JUAN, 'ropa': '#6d7486'}


def mesita(e, vibra):
    """Mesa de noche con el teléfono sonando."""
    e.rect(90, 1010, 230, 210, '#6b4428', 18)
    e.rect(112, 1060, 186, 60, '#85583a', 10)
    e.circulo(205, 1090, 9, mc.SOL)
    with e.grupo(205 + vibra * 7 * math.sin(e.t * 70), 994, 1, vibra * 4 * math.sin(e.t * 62)):
        if vibra:
            e.brillo(0, -10, 260, '#7fd0ff', .55 + .2 * math.sin(e.t * 12))
        e.rect(-82, -16, 164, 30, '#0a1030', 14, borde='#8fb0ff', grosor=4)
        if vibra:
            for s in (-1, 1):
                for j in range(2):
                    e.trazo(arco(0, -20, 120 + j * 34, 90 + j * 26, -90 + s * 52, s * 28), '#bfe6ff', 8, alfa=.8 - .3 * j)


def llamada(e, x, y, escala=1.0, texto='YO MISMO'):
    """Pantalla de llamada entrante con su propia cara."""
    with movil(e, x, y, 560, 980, 2.5 * math.sin(e.t * 40) * (e.t % 1 < .5), escala, '#15204f'):
        e.texto('Llamada entrante', 0, -380, 40, '#a9bdf5', negra=False)
        e.texto(texto, 0, -305, 76)
        for j in range(3):
            q = (e.t * .8 + j / 3) % 1
            e.trazo(arco(0, -60, 140 + 110 * q, 140 + 110 * q, 0, 359.9), '#7fa4ff', 6, alfa=.7 * (1 - q))
        reaccion(e, 0, -60, 140, FUTURO, 'triste', color='#39406a')
        for s, c in ((-1, '#e0343f'), (1, '#1fa463')):
            e.circulo(s * 130, 330, 66, c)
            with e.grupo(s * 130, 330, 1, 135 if s < 0 else 0):
                e.trazo(curva([(-26, -18), (-14, 16), (20, 26)]), '#ffffff', 17)


def oscuras(e, vela=True):
    """Casa del día 28: sin luz, con una vela."""
    f = .5 + .06 * math.sin(e.t * 13) + .04 * math.sin(e.t * 29)
    e.fondo('#1d1626', '#08060c')
    e.rect(-200, 1130, 1500, 900, '#1a1218', luz=False)
    e.trazo([(770, -10), (770, 250)], '#4a3f52', 8)  # bombillo apagado
    e.circulo(770, 300, 52, '#3a3346')
    e.rect(744, 236, 52, 36, '#5a5068', 8)
    e.rect(120, 340, 230, 280, '#0d0a14', 12, borde='#2e2638', grosor=12, luz=False)
    if vela:
        e.brillo(250, 900, 760, '#ff9d3a', f)


def vela(e, x, y, s=1.0):
    with e.grupo(x, y, s):
        e.rect(-26, -130, 52, 130, '#f4ead2', 10)
        e.elipse(0, 0, 70, 16, '#8d98bd')
        a = 8 * math.sin(e.t * 11)
        e.mancha([(-20, -150), (a, -230), (20, -150), (0, -134)], '#ff9d3a', luz=False)
        e.mancha([(-9, -150), (a * .5, -192), (9, -150), (0, -140)], '#fff0a8', luz=False)


def escena_1(e):
    su, ll = e.dice('suena'), e.dice('llama')
    if e.t < ll - .1:
        cuarto(e, 'dormido' if e.t < su + .5 else 'sorpresa')
        with e.camara(1):
            mesita(e, e.t > su - .05)
            if e.t < su:
                e.zetas(850, 730, 70)
        rotulo(e, '3:00 a. m.', 320, 380, .1, '#151a3a', '#8fe0ff', 92, -3)
        e.vineta(.6)
    else:
        e.fondo('#1c2560', '#070a1e', (540, 700), '#6f9dff', .35)
        with e.camara(1 + .07 * e.desde(ll, 1.2)):
            llamada(e, 540, 720, 1.06)
        if e.t > e.dice('soy'):
            e.estallido(540, 640, e.dice('soy'), '#ffffff', 16, 560)
        e.destello(ll - .1, '#bfe6ff', .3, .8)
        e.vineta(.55)


def escena_2(e):
    d = e.dice('día')
    oscuras(e)
    with e.camara(1.03 + .08 * e.p):
        retrato(e, 600, 800, 2.1, FUTURO, 'triste', -.2, e.voz)
        e.rect(815, 730, 78, 170, '#0a1030', 20, borde='#8fb0ff', grosor=5)  # teléfono en la oreja
        e.trazo(curva([(862, 950), (960, 1250), (730, 1260)]), oscuro(FUTURO['ropa'], .12), 100)
        e.circulo(860, 905, 56, JUAN['piel'])
        vela(e, 180, 1180, 1.2)
        e.brillo(180, 940, 560, '#ff9d3a', .35)
    rotulo(e, 'DÍA 28', 540, 310, d - .05, mc.ROJO, tam=130)
    e.vineta(.75)


def escena_3(e):
    l, p = e.dice('luz'), e.dice('pan')
    oscuras(e)
    with e.camara(1.02 + .05 * e.p, temblor=4 if e.t < l + .3 else 0):
        e.persona(610, 1210, 1.12, 'normal', 'triste', mira=-.4, habla=e.voz, **FUTURO)
        e.rect(120, 1010, 840, 46, '#6b4428', 16)  # mesa delante
        for x in (180, 880):
            e.rect(x, 1050, 34, 210, '#553520', 8)
        vela(e, 250, 1012, 1.0)
        e.brillo(250, 830, 520, '#ff9d3a', .4)
        if e.t > l - .3:  # polilla en el bombillo
            a = e.t * 5
            e.elipse(770 + 90 * math.cos(a), 300 + 46 * math.sin(a * 1.3), 12, 8, '#d9cfe8', luz=False)
        if e.t > p - .1:
            with e.grupo(600, 992, rebote(e.desde(p - .1, .35))):
                e.elipse(0, 0, 190, 34, '#f4f0ff', sombra=True)
                e.mancha([(-96, -8), (-104, -62), (-50, -96), (50, -96), (104, -62), (96, -8)], '#d99a52')
                for s in (-40, 0, 40):
                    e.trazo([(s - 12, -78), (s + 12, -50)], '#f3c98c', 9)
            for j in range(3):  # el aire
                q = (e.t * .7 + j / 3) % 1
                e.trazo(curva([(480 + j * 110, 860 - 90 * q), (510 + j * 110, 840 - 90 * q), (540 + j * 110, 860 - 90 * q), (570 + j * 110, 840 - 90 * q)]), '#cfe8ff', 8, alfa=.8 * math.sin(math.pi * q))
    if e.t > p:
        rotulo(e, 'PAN CON AIRE', 500, 420, p, mc.SOL, mc.TINTA, 86)
    else:
        rotulo(e, 'SIN LUZ', 480, 420, l - .05, '#151a2e', '#ff6a74', 110)
    e.vineta(.7)


def escena_4(e):
    e.fondo('#39408f', '#0f1233', (540, 760), '#8fa3ff', .4)
    with e.camara(1 + .18 * frena(e.t / 1.2), 540, 800, temblor=4):
        retrato(e, 540, 820, 2.3, PIJAMA, 'sorpresa', .6, e.voz)
        e.rect(265, 750, 80, 175, '#0a1030', 20, borde='#8fb0ff', grosor=5)
        e.trazo(curva([(285, 985), (175, 1310), (410, 1300)]), oscuro(PIJAMA['ropa'], .12), 108)
        e.circulo(290, 930, 60, JUAN['piel'])
    e.vineta(.5)


def escena_5(e):
    m, n = e.dice('nueve'), e.dice('no')
    e.fondo('#5a2a7a', '#170a2a', (540, 700), '#ff9df0', .4)
    with e.camara(1.02 + .05 * e.p, temblor=16 * (1 - e.desde(n, .4)) if e.t > n else 0):
        for j in range(12):
            a = j / 12 * math.tau + e.t * .35
            e.poli([(540, 730), (540 + 1500 * math.cos(a), 730 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a + .2), 730 + 1500 * math.sin(a + .2))], '#ffd7ff', alfa=.1, luz=False)
        e.elipse(540, 990, 360, 60, '#2a1440')
        e.brillo(540, 720, 520, '#ff9df0', .5)
        tenis(e, 540, 750 + 22 * math.sin(e.t * 3), 1.75 * rebote(e.desde(0, .4)), -9 + 3 * math.sin(e.t * 2))
        if e.t > m - .05:
            rotulo(e, 'RD$9,000', 540, 380, m - .05, mc.SOL, mc.TINTA, 120)
        if e.t > n:
            e.trazo([(230, 470), (850, 1030)], mc.ROJO, 60, e.desde(n, .16))
            e.trazo([(850, 470), (230, 1030)], mc.ROJO, 60, e.desde(n + .12, .16))
    reaccion(e, 190, 1120, 130, FUTURO, 'triste', .8, e.voz, '#4a3550')
    e.vineta(.5)


def escena_6(e):
    a, p = e.dice('abajo'), e.dice('puestos')
    k = suave(e.desde(a - .1, .7))
    e.fondo('#39408f', '#0f1233', (540, 700), '#8fa3ff', .35)
    z = entre(2.0, 2.4, k)
    with e.camara(z, 540, entre(640, 1120, k)):
        e.rect(-200, 1195, 1500, 900, '#23275e', luz=False)
        e.elipse(540, 1210, 260, 34, '#8c7be6', alfa=.35, luz=False)
        e.persona(540, 1190, 1.0, 'normal', 'sorpresa', mira=0, **PIJAMA)
        for s in (-1, 1):
            tenis(e, 540 + s * 64 + 10, 1160 - (9 * abs(math.sin(e.t * 9)) if e.t > p - .2 and s > 0 else 0), .34)
        for j in range(5):  # brillan de nuevos
            q = (e.t * .9 + j * .2) % 1
            x, y = 420 + j * 62, 1120 - 70 * q
            e.trazo([(x - 9, y), (x + 9, y)], '#fff6c8', 4, alfa=math.sin(math.pi * q))
            e.trazo([(x, y - 9), (x, y + 9)], '#fff6c8', 4, alfa=math.sin(math.pi * q))
    if e.t > p:
        rotulo(e, 'UPS…', 540, 330, p, mc.SOL, mc.TINTA, 140)
    e.vineta(.5)


def quincena(e, x, y, escala, tengo, falta, bien, k):
    """Tarjeta «¿Te alcanza hasta la quincena?»."""
    with e.grupo(x, y, escala):
        e.texto('¿Te alcanza hasta', 0, -240, 44, mc.TINTA)
        e.texto('la quincena?', 0, -188, 44, mc.TINTA)
        for j, (t, v, c) in enumerate((('Tienes', tengo, '#1c9c5a'), ('Pagos que vienen', falta, mc.ROJO))):
            yy = -96 + j * 92
            e.rect(-260, yy - 38, 520, 76, '#ffffff', 20, luz=False)
            e.texto(t, -236, yy, 30, mc.GRIS, 'l')
            e.texto(f'RD${v:,}', 236, yy, 38, c, 'r')
        if k > 0:
            d = tengo - falta
            with e.grupo(0, 160, k):
                e.rect(-260, -78, 520, 156, '#1fa463' if bien else mc.ROJO, 34, sombra=True)
                e.texto('Sí te alcanza' if bien else 'No te alcanza', 0, -26, 56)
                e.texto(f"{'Te sobran' if bien else 'Te faltan'} RD${abs(d):,}", 0, 34, 36, '#ffffff')


def escena_7(e):
    m, al, n = e.dice('mis'), e.dice('alcanza'), e.dice('no')
    mc.fondo(e, (640, 700))
    with e.camara(1.01 + .04 * e.p, temblor=12 * (1 - e.desde(n, .3)) if e.t > n else 0):
        with e.grupo((1 - rebote(e.desde(0, .45))) * 600, 0):
            mc.telefono(e, 660, 720, 660, 980)
            if e.t > m + .3:
                quincena(e, 660, 760, rebote(e.desde(m + .3, .35)), 6000, 9500, False, rebote(e.desde(n - .05, .35)))
        mc.chelito(e, 175, 1235, .95, 'atento' if e.t > n else 'feliz', 'señala', mira=.8)
        if e.t > n:
            tenis(e, 175, 400, .6 * rebote(e.desde(n, .35)), -8)
    aviso(e)
    e.vineta(.3)


def escena_8(e):
    d, t = e.dice('devolví'), e.dice('tenis')
    mc.fondo(e, (540, 600))
    with e.camara(1 + .02 * e.p):
        k = suave(e.desde(d - .1, .45))
        e.poli([(90, 760), (470, 760), (440, 700), (120, 700)], '#a8713f', luz=False)  # caja
        tenis(e, 285, entre(420, 790, k), .85, entre(-14, 0, k))
        e.rect(80, 740, 400, 270, '#d39a5f', 14, sombra=True)
        e.texto('DEVOLUCIÓN', 280, 870, 46, '#7a4a22')
        mc.telefono(e, 780, 720, 560, 900)
        quincena(e, 780, 760, .88, 15000 if e.t > t else 6000, 9500, e.t > t, 1 if e.t < t else rebote(e.desde(t, .35)))
        e.persona(260, 1280, .42, 'animo' if e.t > t else 'normal', 'feliz' if e.t > t else 'triste', **JUAN)
        e.estallido(780, 900, t, '#ffffff', 14, 380)
    aviso(e)
    e.vineta(.3)


def escena_9(e):
    s = e.dice('sonar')
    cuarto(e, 'dormido' if e.t < s + .25 else 'sorpresa')
    mesita(e, e.t > s - .1)
    rotulo(e, '3:00 a. m.', 320, 380, .05, '#151a3a', '#8fe0ff', 92, -3)
    e.vineta(.55)


def escena_10(e):
    l, p = e.dice('luz'), e.dice('pollo')
    if e.t < l - .05:
        oscuras(e)
        with e.camara(1.05):
            retrato(e, 540, 820, 2.0, FUTURO, 'feliz', 0, e.voz)
        e.vineta(.75)
        return
    sala(e)
    e.brillo(770, 300, 700, '#fff0a8', .6)
    with e.camara(1.02 + .05 * e.p):
        e.trazo([(770, -60), (770, 250)], '#8a5a3c', 8)
        e.circulo(770, 300, 56, '#fff3b0')
        e.rect(744, 236, 52, 36, '#b98a5c', 8)
        e.persona(540, 1235, 1.2, 'animo', 'feliz', habla=e.voz, **JUAN)
        e.rect(120, 1040, 840, 46, '#8a5a3c', 16)
        for x in (180, 880):
            e.rect(x, 1080, 34, 200, '#6d4527', 8)
        if e.t > p - .1:
            with e.grupo(540, 1030, 1.25 * rebote(e.desde(p - .1, .35))):  # pollo
                e.elipse(0, 0, 210, 36, '#ffffff', sombra=True)
                e.mancha([(-130, -8), (-140, -80), (-60, -150), (60, -150), (140, -80), (130, -8)], '#d9822e')
                for s in (-1, 1):
                    e.trazo([(s * 96, -60), (s * 176, -118)], '#c46f22', 40)
                    e.circulo(s * 188, -128, 19, '#fff4e0')
                e.trazo(curva([(-60, -108), (0, -126), (50, -116)]), '#f7bd74', 14, alfa=.8)
    if e.t > p:
        rotulo(e, '¡HASTA POLLO!', 480, 350, p, mc.SOL, mc.TINTA, 92)
    else:
        rotulo(e, '¡YA HAY LUZ!', 440, 350, l, '#1fa463', tam=92)
    e.destello(l - .05, '#fff6c8', .35, .95)
    e.vineta(.3)


def escena_11(e):
    e.fondo('#39408f', '#0f1233', (540, 760), '#8fa3ff', .4)
    with e.camara(1.02 + .12 * e.p, 540, 800):
        retrato(e, 540, 820, 2.3, PIJAMA, 'serio', .8, e.voz)
        e.rect(265, 750, 80, 175, '#0a1030', 20, borde='#8fb0ff', grosor=5)
        e.trazo(curva([(285, 985), (175, 1310), (410, 1300)]), oscuro(PIJAMA['ropa'], .12), 108)
        e.circulo(290, 930, 60, JUAN['piel'])
    e.vineta(.5)


def escena_12(e):
    s = e.dice('sigue')
    sala(e)
    with e.camara(1.03 + .06 * e.p):
        k = rebote(e.desde(s - .1, .4))
        retrato(e, 760, 620 + 500 * (1 - k), 1.45, PRIMO, 'feliz', -.6)
        if k > .3:
            with e.grupo(945, 760 + 400 * (1 - k), 1.2, 20 + 5 * math.sin(e.t * 8)):  # con su muslo de pollo
                e.trazo([(0, 60), (0, 130)], '#fff4e0', 22)
                e.mancha([(-46, 50), (-58, -20), (0, -86), (58, -20), (46, 50), (0, 76)], '#d9822e')
        retrato(e, 370, 860, 1.9, JUAN, 'serio', .7 if e.t > s else 0, e.voz)
    e.vineta(.35)


def portada(e):
    e.fondo('#1c2560', '#070a1e', (540, 1050), '#6f9dff', .5)
    e.estrellas(60)
    llamada(e, 540, 1200, 1.2, 'YO, DÍA 28')
    e.vineta(.45)
    e.texto('ME LLAMÓ MI', 540, 280, 128, borde='#050714', sombra=True)
    e.texto('YO DEL FUTURO', 540, 440, 122, mc.SOL, borde='#050714', sombra=True)
