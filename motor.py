"""Motor de AviTech Studio AI: valida proyectos, dibuja los cuadros, arma el audio y exporta MP4 + SRT.

Todas las medidas están en un lienzo lógico de 540x960 y se multiplican por `k` al dibujar,
de modo que 720p y 1080p se dibujan a su resolución real (no se amplían).
"""
import array, asyncio, math, os, re, shutil, subprocess, sys, tempfile, wave
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / 'media'
W, H = 540, 960
HZ = 48000
TRANSICION = .45  # segundos

# fondo, medio, acento, texto
PALETTES = {'mint': ['#081c23', '#10383c', '#50e5af', '#eefcf6'], 'violet': ['#14112c', '#35275a', '#bf9aff', '#faf6ff'],
            'sunset': ['#251322', '#50283e', '#ffb15d', '#fff6ec'], 'blue': ['#101d32', '#1e3e69', '#77c9ff', '#f1f8ff']}
TIPOS = ('hook', 'problem', 'solution', 'feature', 'cta')
VISUALES = ('auto', 'character', 'phone', 'card', 'full', 'logo', 'none')
TRANSICIONES = ('fade', 'slide', 'zoom', 'wipe', 'cut')
ETIQUETAS = {'hook': 'EL COMIENZO', 'problem': 'EL PROBLEMA', 'solution': 'LA SOLUCIÓN', 'feature': 'ASÍ FUNCIONA', 'cta': 'TU SIGUIENTE PASO'}
IMAGENES = ('.png', '.jpg', '.jpeg', '.webp')
AUDIOS = ('.mp3', '.wav', '.m4a', '.aac', '.ogg', '.opus', '.webm', '.flac')
NOMBRE_MEDIA = re.compile(r'[A-Za-z0-9_-]{1,80}\.[a-z0-9]{2,5}')


class Cancelado(Exception):
    pass


# ---------------------------------------------------------------- utilidades

def ffmpeg():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        p = shutil.which('ffmpeg')
        if not p:
            raise RuntimeError('Instala las dependencias o FFmpeg.')
        return p


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(p.stderr.decode(errors='replace')[-1500:])
    return p.stdout


def rgb(c):
    return tuple(bytes.fromhex(c[1:]))


def mezcla(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def suave(x):
    """Desaceleración cúbica, 0..1."""
    return 1 - (1 - min(1, max(0, x))) ** 3


def rebote(x):
    """Entrada con un pequeño exceso al final."""
    x = min(1, max(0, x)) - 1
    return 1 + 2.4 * x ** 3 + 1.4 * x ** 2


# ---------------------------------------------------------------- validación

def _opcion(v, opciones, defecto):
    return v if isinstance(v, str) and v in opciones else defecto


def _media(v, extensiones, que):
    """Nombre de un archivo de media/ o '' si no se indicó ninguno."""
    if not v:
        return ''
    if not isinstance(v, str) or not NOMBRE_MEDIA.fullmatch(v) or Path(v).suffix not in extensiones:
        raise ValueError(f'Archivo de {que} no válido.')
    if not (MEDIA / v).is_file():
        raise ValueError(f'Falta el archivo de {que} «{v}» en la carpeta media. Súbelo otra vez o quítalo.')
    return v


def validate(p):
    if not isinstance(p, dict):
        raise ValueError('El proyecto debe ser un objeto JSON.')
    scenes = p.get('scenes')
    if not isinstance(scenes, list) or not 1 <= len(scenes) <= 16:
        raise ValueError('Se requieren entre 1 y 16 escenas.')
    texto = lambda o, c, n, d='': str(o.get(c) if o.get(c) is not None else d)[:n]
    volumen = float(p.get('music_volume', .25))
    if not math.isfinite(volumen):
        raise ValueError('Volumen de música no válido.')
    acento = p.get('accent')
    tel = p.get('phone') if isinstance(p.get('phone'), dict) else {}
    clean = {
        'title': texto(p, 'title', 65, 'Mi video'), 'brand': texto(p, 'brand', 35, 'AviTech'),
        'palette': _opcion(p.get('palette'), PALETTES, 'mint'),
        'accent': acento if isinstance(acento, str) and re.fullmatch(r'#[0-9a-fA-F]{6}', acento) else '',
        'character': _opcion(p.get('character'), ('warm', 'light', 'deep'), 'warm'),
        'hair': _opcion(p.get('hair'), ('short', 'long'), 'short'),
        'transition': _opcion(p.get('transition'), TRANSICIONES, 'fade'),
        'voice': _opcion(p.get('voice'), ('none', 'edge', 'system'), 'none'),
        'voice_id': texto(p, 'voice_id', 80, 'es-DO-EmilioNeural'),
        'logo': _media(p.get('logo'), IMAGENES, 'logo'),
        'music': _media(p.get('music'), AUDIOS, 'música'), 'music_volume': min(1, max(0, volumen)),
        'phone': {c: texto(tel, c, n) for c, n in (('label', 18), ('value', 14), ('badge', 14), ('footer', 24))},
        'scenes': []}
    for s in scenes:
        if not isinstance(s, dict):
            raise ValueError('Escena inválida.')
        duration = float(s.get('duration', 4))
        if not math.isfinite(duration) or not 2 <= duration <= 20:
            raise ValueError('Cada escena debe durar de 2 a 20 segundos.')
        clean['scenes'].append({
            'type': _opcion(s.get('type'), TIPOS, 'feature'), 'headline': texto(s, 'headline', 105),
            'narration': texto(s, 'narration', 320), 'detail': texto(s, 'detail', 90), 'duration': duration,
            'visual': _opcion(s.get('visual'), VISUALES, 'auto'),
            'image': _media(s.get('image'), IMAGENES, 'imagen'), 'audio': _media(s.get('audio'), AUDIOS, 'voz')})
    return clean


# ---------------------------------------------------------------- texto

EMOJI = re.compile('([\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]+)')
MODIFICADORES = re.compile('[\u200d\ufe0f\U0001F3FB-\U0001F3FF]')


@lru_cache(maxsize=200)
def fuente(size, bold=False, emoji=False):
    wind = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
    if emoji:
        paths = [wind / 'seguiemj.ttf']
    else:
        paths = [wind / ('segoeuib.ttf' if bold else 'segoeui.ttf'),
                 Path('/usr/share/fonts/truetype/dejavu') / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'),
                 Path('/System/Library/Fonts/Supplemental/Arial.ttf')]
    for p in paths:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return fuente(size, bold) if emoji else ImageFont.load_default(size=size)


def _tramos(t, px, bold):
    return [(x, fuente(px, bold, bool(EMOJI.fullmatch(x)))) for x in EMOJI.split(MODIFICADORES.sub('', t)) if x]


@lru_cache(maxsize=4000)
def ancho(t, px, bold=True):
    return sum(f.getlength(x) for x, f in _tramos(t, px, bold))


@lru_cache(maxsize=1200)
def rotulo(t, px, color, bold=True):
    """Imagen RGBA de un texto en una línea."""
    asc, desc = fuente(px, bold).getmetrics()
    # Fondo transparente del mismo color: evita un borde oscuro en el suavizado.
    im = Image.new('RGBA', (math.ceil(ancho(t, px, bold)) + 4, asc + desc), color + (0,))
    d = ImageDraw.Draw(im)
    x = 1
    for parte, f in _tramos(t, px, bold):
        d.text((x, asc), parte, font=f, fill=color + (255,), anchor='ls', embedded_color=True)
        x += f.getlength(parte)
    return im


def _lineas(t, px, maxw):
    lineas, linea = [], ''
    for palabra in t.split():
        trozos = [palabra]
        if ancho(palabra, px) > maxw:
            trozos, trozo = [], ''
            for c in palabra:
                if trozo and ancho(trozo + c, px) > maxw:
                    trozos.append(trozo)
                    trozo = c
                else:
                    trozo += c
            trozos.append(trozo)
        for w in trozos:
            prueba = (linea + ' ' + w).strip()
            if linea and ancho(prueba, px) > maxw:
                lineas.append(linea)
                linea = w
            else:
                linea = prueba
    return lineas + [linea] if linea else lineas


@lru_cache(maxsize=300)
def componer(t, size, maxw, maxlineas, k):
    """Ajusta el tamaño hasta que el texto quepa. Devuelve (tamaño lógico, líneas)."""
    while True:
        lineas = _lineas(t, round(size * k), maxw * k)
        if len(lineas) <= maxlineas or size <= 18:
            return size, tuple(lineas[:maxlineas])
        size -= 2


# ---------------------------------------------------------------- dibujo

class Pincel:
    """Dibuja a doble resolución en coordenadas lógicas y reduce al final (bordes suaves)."""

    def __init__(self, w, h, k):
        self.e = k * 2
        self.final = (round(w * k), round(h * k))
        self.im = Image.new('RGBA', (self.final[0] * 2, self.final[1] * 2))
        self.d = ImageDraw.Draw(self.im)

    def _c(self, *v):
        return tuple(round(x * self.e) for x in v)

    def rect(self, x, y, w, h, r, fill, borde=None, grosor=2):
        self.d.rounded_rectangle(self._c(x, y, x + w, y + h), radius=r * self.e, fill=fill, outline=borde, width=round(grosor * self.e))

    def elipse(self, x0, y0, x1, y1, fill=None, borde=None, grosor=2):
        self.d.ellipse(self._c(x0, y0, x1, y1), fill=fill, outline=borde, width=round(grosor * self.e))

    def linea(self, pts, fill, grosor):
        pts = [self._c(*p) for p in pts]
        self.d.line(pts, fill=fill, width=round(grosor * self.e), joint='curve')
        r = grosor * self.e / 2
        for x, y in (pts[0], pts[-1]):
            self.d.ellipse((x - r, y - r, x + r, y + r), fill=fill)

    def arco(self, x0, y0, x1, y1, a, b, fill, grosor):
        self.d.arc(self._c(x0, y0, x1, y1), a, b, fill=fill, width=round(grosor * self.e))

    def fin(self):
        return self.im.resize(self.final, Image.Resampling.LANCZOS)


def pegar(im, sp, x, y, alfa=1.0):
    if alfa <= .004:
        return
    m = sp.getchannel('A')
    if alfa < .996:
        m = m.point([round(i * alfa) for i in range(256)])
    im.paste(sp, (round(x), round(y)), m)


def mascara_redonda(size, r):
    m = Image.new('L', (size[0] * 2, size[1] * 2))
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1), radius=r * 2, fill=255)
    return m.resize(size, Image.Resampling.LANCZOS)


def degradado(puntos, size):
    """Máscara vertical a partir de [(y 0..1, alfa 0..1), ...]."""
    col = Image.new('L', (1, 256))
    for i in range(256):
        y = i / 255
        for (y0, a0), (y1, a1) in zip(puntos, puntos[1:]):
            if y0 <= y <= y1:
                col.putpixel((0, i), round(255 * (a0 + (a1 - a0) * (y - y0) / max(1e-6, y1 - y0))))
                break
    return col.resize(size, Image.Resampling.BILINEAR)


def abrir_imagen(nombre, maxlado):
    with Image.open(MEDIA / nombre) as im:
        im = ImageOps.exif_transpose(im).convert('RGBA')
    im.thumbnail((maxlado, maxlado * 3), Image.Resampling.LANCZOS)
    return im


class Dibujo:
    """Dibuja los cuadros de un proyecto ya validado. Guarda en memoria las piezas que se repiten."""

    def __init__(self, p, ancho_px):
        self.p, self.w, self.h, self.k = p, ancho_px, ancho_px * 16 // 9, ancho_px / W
        self.bg, self.mid, self.acc, self.fg = map(rgb, PALETTES[p['palette']])
        if p['accent']:
            self.acc = rgb(p['accent'])
        # Texto legible sobre el color de acento, sea claro u oscuro.
        self.sobre = self.bg if sum(a * b for a, b in zip(self.acc, (.3, .59, .11))) > 115 else (255, 255, 255)
        self.piezas = {}

    def pieza(self, clave, crear):
        if clave not in self.piezas:
            self.piezas[clave] = crear()
        return self.piezas[clave]

    def rotulo(self, t, size, color, bold=True):
        return rotulo(t, round(size * self.k), color, bold)

    def texto(self, im, x, y, t, size, color, bold=True, ancla='l', alfa=1.0):
        """Texto centrado en vertical sobre `y`; ancla l, m o r en horizontal."""
        if not t:
            return
        sp = self.rotulo(t, size, color, bold)
        dx = {'l': 0, 'm': sp.width / 2, 'r': sp.width}[ancla]
        pegar(im, sp, x * self.k - dx, y * self.k - sp.height / 2, alfa)

    # ---- fondo
    def _fondo(self):
        k = self.k
        col = Image.new('RGB', (1, 256))
        for i in range(256):
            col.putpixel((0, i), mezcla(self.mid, self.bg, min(1, .2 + i / 255)))
        im = col.resize((self.w, self.h), Image.Resampling.BICUBIC)
        d = ImageDraw.Draw(im)
        punto = mezcla(self.mid, self.fg, .22)
        for x in range(20, W, 54):
            for y in range(20, H, 54):
                d.ellipse((x * k, y * k, (x + 2) * k, (y + 2) * k), fill=punto)
        return im

    def _brillo(self, color, lado):
        m = Image.new('L', (64, 64))
        m.putdata([round(255 * max(0, 1 - math.hypot(x - 31.5, y - 31.5) / 31.5) ** 2) for y in range(64) for x in range(64)])
        n = round(lado * self.k)
        sp = Image.new('RGBA', (n, n), color + (0,))
        sp.putalpha(m.resize((n, n), Image.Resampling.BICUBIC))
        return sp

    def fondo(self, tg):
        im = self.pieza('fondo', self._fondo).copy()
        k = self.k
        for j, (cx, cy, vel, a) in enumerate(((120, 330, .5, .2), (430, 640, .37, .14))):
            sp = self.pieza(('brillo', j), lambda: self._brillo(self.acc, 560))
            pegar(im, sp, (cx - 280 + 60 * math.sin(tg * vel + j)) * k, (cy - 280 + 50 * math.cos(tg * vel * 1.3)) * k, a)
        return im

    # ---- logo
    def _logo(self, w, h):
        """Logo ajustado a w x h; si es oscuro lleva una placa clara para que se lea."""
        def crear():
            lg = abrir_imagen(self.p['logo'], 1200)
            lg = lg.crop(lg.getchannel('A').getbbox() or (0, 0, *lg.size))
            peq = lg.resize((24, 24))
            opacos = [q for q in zip(*(peq.getchannel(c).tobytes() for c in 'RGBA')) if q[3] > 128]
            luz = sum(.3 * r + .59 * g + .11 * b for r, g, b, _ in opacos) / max(1, len(opacos))
            placa = luz < 110 and len(opacos) < 560
            m = h * .16 if placa else 0
            k = self.k
            f = min((w - 2 * m) * k / lg.width, (h - 2 * m) * k / lg.height)
            lg = lg.resize((max(1, round(lg.width * f)), max(1, round(lg.height * f))), Image.Resampling.LANCZOS)
            if not placa:
                return lg
            p = Pincel(lg.width / k + 2 * m, lg.height / k + 2 * m, k)
            p.rect(0, 0, lg.width / k + 2 * m - 1, lg.height / k + 2 * m - 1, h * .18, self.fg)
            sp = p.fin()
            sp.alpha_composite(lg, (round(m * k), round(m * k)))
            return sp
        return self.pieza(('logo', w, h), crear)

    # ---- personaje
    def _colores(self):
        piel = rgb({'warm': '#b87955', 'light': '#e0ad87', 'deep': '#80513c'}[self.p['character']])
        return piel, mezcla(piel, (40, 15, 10), .28), rgb('#20242c')

    def _torso(self):
        piel, sombra, _ = self._colores()
        p = Pincel(240, 190, self.k)
        p.rect(94, 0, 52, 62, 18, sombra)
        p.rect(14, 38, 212, 220, 62, self.acc)
        p.elipse(88, 18, 152, 66, piel)
        p.linea([(86, 46), (120, 84), (154, 46)], mezcla(self.acc, self.bg, .45), 5)
        return p.fin()

    def _brazo(self):
        piel, _, _ = self._colores()
        p = Pincel(60, 240, self.k)  # gira sobre su centro (30, 120), que es el hombro
        p.elipse(9, 4, 51, 50, piel)
        for x in (13, 23, 33):
            p.rect(x, -4, 9, 26, 4, piel)
        p.rect(13, 42, 34, 98, 17, mezcla(self.acc, self.bg, .14))
        return p.fin()

    def _melena(self):
        p = Pincel(190, 250, self.k)  # va detrás del torso
        p.rect(12, 14, 166, 232, 70, self._colores()[2])
        return p.fin()

    def _cabeza(self, triste, parpadeo, boca):
        piel, sombra, pelo = self._colores()
        p = Pincel(190, 220, self.k)
        largo = self.p['hair'] == 'long'
        p.elipse(16, 92, 40, 130, sombra)
        p.elipse(150, 92, 174, 130, sombra)
        p.elipse(24, 12, 166, 140, pelo)
        if not largo:
            for x, y in ((20, 30), (42, 10), (70, 2), (98, 2), (124, 12), (142, 32)):
                p.elipse(x, y, x + 32, y + 34, pelo)
        p.rect(31, 52, 128, 142, 60, piel)
        p.d.pieslice(p._c(29, 8, 161, 92), 180, 360, fill=pelo)  # flequillo
        for s in (-1, 1):
            x = 95 + s * 28
            if parpadeo:
                p.linea([(x - 7, 109), (x + 7, 109)], pelo, 3)
            else:
                p.elipse(x - 6, 101, x + 6, 116, pelo)
                p.elipse(x - 1, 103, x + 3, 107, (255, 255, 255))
            dentro, fuera = (82, 89) if triste else (84, 86)
            p.linea([(x - s * 11, dentro), (x, min(dentro, fuera) - (0 if triste else 4)), (x + s * 11, fuera)], pelo, 4)
            mejilla = mezcla(piel, (235, 95, 85), .22)
            p.elipse(95 + s * 43 - 11, 127, 95 + s * 43 + 11, 141, mejilla)
        p.linea([(95, 112), (91, 130), (98, 131)], sombra, 3)
        if boca == 0:
            if triste:
                p.arco(77, 152, 113, 176, 195, 345, pelo, 4)
            else:
                p.arco(73, 134, 117, 166, 20, 160, pelo, 4)
        else:
            alto = 10 if boca == 1 else 19
            p.rect(80, 150, 30, alto, min(9, alto / 2), rgb('#4a1a1f'))
            if boca == 2:
                p.rect(85, 151, 20, 5, 2, (255, 255, 255))
        return p.fin()

    def _aro(self):
        p = Pincel(320, 320, self.k)
        p.elipse(1, 1, 319, 319, borde=self.acc, grosor=2)
        p.elipse(16, 16, 304, 304, fill=self.mid)
        return p.fin()

    def personaje(self, im, s, t, cy, voz):
        k, cx = self.k, 270
        e = rebote(t / .55)
        pegar(im, self.pieza('aro', self._aro), (cx - 160) * k, (cy - 160) * k, suave(t / .3))
        triste = s['type'] == 'problem'
        n = round(320 * k)
        capa = Image.new('RGBA', (n, n), self.mid + (0,))
        pone = lambda sp, x, y: capa.alpha_composite(sp, (max(0, round(x * k)), max(0, round(y * k))))
        respira = math.sin(t * 2.2) * 2.5
        base = (1 - e) * 70 + respira + 5
        if not triste:
            giro = -30 + 11 * math.sin(t * 6.5) * (1 if t < 2.6 else .25)
            brazo = self.pieza('brazo', self._brazo).rotate(giro, Image.Resampling.BICUBIC, expand=True)
            capa.alpha_composite(brazo, (max(0, round(238 * k - brazo.width / 2)), max(0, round((208 + base) * k - brazo.height / 2))))
        if self.p['hair'] == 'long':
            pone(self.pieza('melena', self._melena), 65, 8 + base)
        pone(self.pieza('torso', self._torso), 40, 152 + base)
        boca = 0 if voz < .18 else 1 if voz < .5 else 2
        estado = (triste, t % 3.4 > 3.25, boca)
        cabeza = self.pieza(('cabeza',) + estado, lambda: self._cabeza(*estado))
        giro = (4 if triste else 2.2) * math.sin(t * 1.5) + (3 if triste else 0)
        pone(cabeza.rotate(giro, Image.Resampling.BICUBIC), 65, 8 + base + math.sin(t * 2.2 + .6) * 2)

        def mascara():  # lo de abajo se recorta con el círculo; la cabeza y el brazo pueden sobresalir
            m = Image.new('L', (n * 2, n * 2))
            d = ImageDraw.Draw(m)
            d.rectangle((0, 0, 2 * n, n), fill=255)
            d.ellipse((16 * k * 2, 16 * k * 2, 304 * k * 2, 304 * k * 2), fill=255)
            return m.resize((n, n), Image.Resampling.LANCZOS)
        m = self.pieza('recorte', mascara)
        pegar(im, Image.composite(capa, Image.new('RGBA', (n, n), self.mid + (0,)), m), (cx - 160) * k, (cy - 160) * k, suave(t / .25))
        # globo con el símbolo de la escena
        g = rebote((t - .35) / .4)
        if t > .35:
            def globo():
                p = Pincel(74, 74, k)
                p.rect(1, 1, 72, 72, 24, self.bg, self.acc)
                if s['type'] == 'cta':
                    p.linea([(22, 38), (33, 49), (53, 26)], self.acc, 6)
                    return p.fin()
                sp = p.fin()
                r = self.rotulo('!' if triste else '?', 38, self.acc)
                sp.alpha_composite(r, (round((sp.width - r.width) / 2), round((sp.height - r.height) / 2)))
                return sp
            sp = self.pieza(('globo', s['type']), globo)
            lado = max(2, round(sp.width * g))
            pegar(im, sp.resize((lado, lado), Image.Resampling.BILINEAR), (cx - 148) * k - lado / 2, (cy - 70 + math.sin(t * 2) * 5) * k - lado / 2)

    # ---- teléfono
    def _pantalla(self, s):
        """Contenido del teléfono a 206 de ancho; con una captura puede ser más alto que la pantalla."""
        k = self.k
        if s['image']:
            cap = abrir_imagen(s['image'], 1600)
            f = round(206 * k) / cap.width
            cap = cap.resize((round(206 * k), max(1, round(cap.height * f))), Image.Resampling.LANCZOS)
            base = Image.new('RGB', cap.size, (255, 255, 255))
            base.paste(cap, (0, 0), cap)
            return base
        p = Pincel(206, 440, k)
        p.rect(-5, -5, 220, 460, 0, self.mid)
        p.rect(13, 62, 180, 84, 15, self.bg)
        suave_ = mezcla(self.mid, self.fg, .18)
        tel = self.p['phone']
        if not tel['value']:
            p.rect(27, 80, 70, 9, 4, suave_)
            p.rect(27, 104, 126, 20, 8, self.acc)
        for j in range(3):
            y = 270 + j * 52
            p.rect(13, y, 180, 42, 12, mezcla(self.mid, self.bg, .5))
            p.elipse(22, y + 9, 46, y + 33, mezcla(self.mid, self.acc, .55))
            p.rect(56, y + 11, 84 - j * 14, 7, 3, suave_)
            p.rect(56, y + 25, 50, 6, 3, mezcla(self.mid, self.fg, .1))
        im = p.fin().convert('RGB')
        self.texto(im, 14, 43, self.p['brand'][:17], 16, self.fg)
        if tel['value']:
            self.texto(im, 26, 84, tel['label'], 12, self.fg, False)
            self.texto(im, 26, 114, tel['value'], 26, self.acc)
        self.texto(im, 103, 256, tel['footer'], 11, self.fg, ancla='m')
        return im

    def telefono(self, im, s, idx, t, dur, top, bottom):
        k = self.k
        alto = 452
        visible = bottom - top
        marco = self.pieza('marco', lambda: self._marco(alto))
        pantalla = self.pieza(('pantalla', idx), lambda: self._pantalla(s))
        ph = round((alto - 24) * k)
        sobra = max(0, pantalla.height - round((visible - 40) * k)) if s['image'] else 0
        # La captura se recorre despacio para que se vea más allá de lo que cabe.
        paso = min(1, max(0, (t - 1.1) / max(.5, dur - 1.7)))
        paso = paso * paso * (3 - 2 * paso)
        corte = round(min(sobra, 330 * k) * paso)
        tel = marco.copy()
        zona = pantalla.crop((0, corte, pantalla.width, corte + ph))
        tel.paste(zona, (round(12 * k), round(12 * k)), self.pieza('mpant', lambda: mascara_redonda((pantalla.width, ph), 24 * k)))
        if not s['image']:
            d = ImageDraw.Draw(tel)
            for j, v in enumerate((.32, .56, .43, .78, .95)):
                bh = 78 * v * suave((t - .35 - j * .07) / .6)
                d.rounded_rectangle([round(q * k) for q in (34 + j * 33, 250 - bh, 56 + j * 33, 251)], radius=round(5 * k), fill=self.acc + (255,))
        pegar(tel, self.pieza('isla', self._isla), 86 * k, 20 * k)
        y = (1 - rebote(t / .6)) * 130 + math.sin(t * 1.7) * 4
        vis = round((visible + 4) * k)
        tel = tel.crop((0, 0, tel.width, min(tel.height, max(1, round(vis - y * k)))))
        a = tel.getchannel('A')
        franja = min(tel.height, round(46 * k))  # se desvanece por abajo, hacia el texto
        pie = Image.new('L', (tel.width, franja))
        pie.paste(a.crop((0, tel.height - franja, tel.width, tel.height)), (0, 0), degradado([(0, 1), (1, 0)], (tel.width, franja)))
        a.paste(pie, (0, tel.height - franja))
        tel.putalpha(a)
        pegar(im, tel, (270 - 115) * k, (top + y) * k, suave(t / .3))
        placa = self.p['phone']['badge']
        if placa and not s['image'] and t > .6:
            r = self.rotulo(placa, 15, self.sobre)
            def crear():
                p = Pincel(r.width / k + 32, 42, k)
                p.rect(0, 0, r.width / k + 31, 41, 20, self.acc)
                sp = p.fin()
                sp.alpha_composite(r, (round((sp.width - r.width) / 2), round((sp.height - r.height) / 2)))
                return sp
            sp = self.pieza('placa', crear)
            pegar(im, sp, min(self.w - sp.width - 24 * k, 345 * k), (top + 150 - math.sin(t * 2) * 5 + (1 - suave((t - .6) / .4)) * 20) * k, suave((t - .6) / .3))

    def _marco(self, alto):
        p = Pincel(230, alto, self.k)
        p.rect(0, 0, 229, alto - 1, 36, mezcla(self.bg, (0, 0, 0), .35), mezcla(self.acc, self.bg, .25), 2.5)
        return p.fin()

    def _isla(self):
        p = Pincel(58, 17, self.k)
        p.rect(0, 0, 57, 16, 8, (5, 8, 12))
        return p.fin()

    # ---- imágenes
    def tarjeta(self, im, s, idx, t, dur, top, bottom):
        k = self.k
        foto = self.pieza(('foto', idx), lambda: abrir_imagen(s['image'], 1600))
        f = min(460 / foto.width, (bottom - top) / foto.height)
        w, h = max(2, round(foto.width * f * k)), max(2, round(foto.height * f * k))
        z = 1 + .07 * t / dur
        mx, my = foto.width * (1 - 1 / z) / 2, foto.height * (1 - 1 / z) / 2
        sp = foto.resize((w, h), Image.Resampling.BICUBIC, box=(mx, my, foto.width - mx, foto.height - my))
        sp.putalpha(Image.composite(sp.getchannel('A'), Image.new('L', (w, h)), self.pieza(('mfoto', idx), lambda: mascara_redonda((w, h), 22 * k))))
        e = suave(t / .55)
        pegar(im, sp, self.w / 2 - w / 2, ((top + bottom) / 2 + (1 - e) * 50) * k - h / 2, e)

    def completa(self, im, s, idx, t, dur):
        foto = self.pieza(('full', idx), lambda: ImageOps.fit(Image.alpha_composite(Image.new('RGBA', (q := abrir_imagen(s['image'], 2200)).size, self.bg + (255,)), q).convert('RGB'), (round(self.w * 1.1), round(self.h * 1.1)), Image.Resampling.LANCZOS))
        z = 1 + .1 * t / dur
        mx, my = foto.width * (1 - 1 / z) / 2, foto.height * (1 - 1 / z) / 2
        im.paste(foto.resize((self.w, self.h), Image.Resampling.BILINEAR, box=(mx, my, foto.width - mx, foto.height - my)))
        velo = self.pieza('velo', lambda: degradado([(0, .86), (.3, .7), (.45, .12), (.58, .15), (.72, .75), (1, .92)], (self.w, self.h)))
        im.paste(self.bg, (0, 0, self.w, self.h), velo)

    def logo_grande(self, im, t, cy, alto):
        sp = self._logo(380, min(230, alto))
        e = max(.02, rebote(t / .6)) * (1 + .015 * math.sin(t * 2.4))
        sp = sp.resize((max(1, round(sp.width * e)), max(1, round(sp.height * e))), Image.Resampling.BICUBIC)
        pegar(im, sp, self.w / 2 - sp.width / 2, cy * self.k - sp.height / 2, suave(t / .3))

    # ---- cuadro completo
    def cuadro(self, i, t, dur, tg=0, palabras=(), voz=0.0):
        """Cuadro de la escena `i` en el segundo `t`. `tg`: tiempo global; `voz`: intensidad 0..1 (mueve la boca)."""
        p, k = self.p, self.k
        s = p['scenes'][i]
        visual = s['visual']
        if visual == 'auto':
            visual = 'phone' if s['image'] or s['type'] in ('solution', 'feature') else 'character'
        if visual in ('card', 'full') and not s['image'] or visual == 'logo' and not p['logo']:
            visual = 'none'
        im = self.fondo(tg)
        if visual == 'full':
            self.completa(im, s, i, t, dur)

        # titular: las palabras entran una tras otra
        size, lineas = componer(s['headline'], 44, 476, 3, k)
        y = 152
        n = 0
        for linea in lineas:
            x = self.w / 2 - ancho(linea, round(size * k)) / 2
            for w in linea.split():
                e = suave((t - .08 - n * .055) / .38)
                sp = self.rotulo(w, size, self.fg)
                pegar(im, sp, x, (y + (1 - e) * 20) * k, e)
                x += ancho(w + ' ', round(size * k))
                n += 1
            y += size * 1.17
        top, bottom = y + 24, 628
        if not s['detail']:
            bottom += 30

        if visual == 'character':
            self.personaje(im, s, t, (top + bottom) / 2, voz)
        elif visual == 'phone':
            self.telefono(im, s, i, t, dur, top, bottom)
        elif visual == 'card':
            self.tarjeta(im, s, i, t, dur, top, bottom)
        elif visual == 'logo':
            self.logo_grande(im, t, (top + bottom) / 2, bottom - top)

        # cabecera
        self.cabecera(im, i)
        self.texto(im, 270, 130, ETIQUETAS[s['type']], 15, self.acc, ancla='m', alfa=suave(t / .4))

        if s['detail']:
            self.detalle(im, s, t)
        self.subtitulo(im, t, palabras)
        d = ImageDraw.Draw(im)
        barra = lambda a, c: d.rounded_rectangle([round(q * k) for q in (30, 926, 30 + max(5, a), 931)], radius=round(2 * k), fill=c)
        barra(480, self.mid)
        barra(480 * (i + t / dur) / len(p['scenes']), self.acc)
        return im

    def cabecera(self, im, i):
        def crear():
            pc = Pincel(480, 54, self.k)
            pc.rect(0, 0, 479, 53, 19, self.bg + (225,))
            if not self.p['logo']:
                pc.elipse(16, 17, 36, 37, self.acc)
                return pc.fin()
            sp = pc.fin()
            lg = self._logo(120, 36)
            sp.alpha_composite(lg, (round(13 * self.k), round((sp.height - lg.height) / 2)))
            return sp
        pegar(im, self.pieza('cabecera', crear), 30 * self.k, 44 * self.k)
        x = 77 if not self.p['logo'] else 30 + 13 + self._logo(120, 36).width / self.k + 11
        self.texto(im, x, 70, self.p['brand'], 20, self.fg)
        if len(self.p['scenes']) > 1:
            self.texto(im, 493, 70, f'{i + 1:02d} / {len(self.p["scenes"]):02d}', 14, self.fg, False, 'r')

    def detalle(self, im, s, t):
        e = suave((t - .45) / .4)
        boton = s['type'] == 'cta'
        size, lineas = componer(s['detail'], 25, 420 if boton else 468, 2, self.k)
        if boton and len(lineas) == 1:
            def crear():
                r = self.rotulo(lineas[0], size, self.sobre)
                w = r.width / self.k + 60
                pc = Pincel(w, 56, self.k)
                pc.rect(0, 0, w - 1, 55, 27, self.acc)
                sp = pc.fin()
                sp.alpha_composite(r, (round((sp.width - r.width) / 2), round((sp.height - r.height) / 2)))
                return sp
            sp = self.pieza(('boton', s['detail']), crear)
            z = 1 + .03 * math.sin(max(0, t - .9) * 4.5)
            sp = sp.resize((round(sp.width * z), round(sp.height * z)), Image.Resampling.BILINEAR)
            pegar(im, sp, self.w / 2 - sp.width / 2, (666 + (1 - e) * 18) * self.k - sp.height / 2, e)
            return
        for j, linea in enumerate(lineas):
            self.texto(im, 270, 666 + (j - (len(lineas) - 1) / 2) * size * 1.2 + (1 - e) * 18, linea, size, self.acc, ancla='m', alfa=e)

    def subtitulo(self, im, t, palabras):
        """Grupo de palabras que se está diciendo, con la actual resaltada."""
        grupo = next((g for g in reversed(agrupar(palabras)) if g[0][0] <= t + .05), None)
        if not grupo:
            return
        k = self.k
        size, lineas = componer(' '.join(w for _, _, w in grupo), 29, 440, 2, k)
        alto = len(lineas) * size * 1.25 + 26
        y = 766 - alto / 2

        def caja():
            pc = Pincel(486, alto, k)
            pc.rect(0, 0, 485, alto - 1, 19, self.bg + (215,))
            return pc.fin()
        pegar(im, self.pieza(('caja', alto), caja), 27 * k, y * k)
        actual = max((j for j, g in enumerate(grupo) if g[0] <= t), default=-1)
        n = 0
        for j, linea in enumerate(lineas):
            x = self.w / 2 - ancho(linea, round(size * k)) / 2
            for w in linea.split():
                sp = self.rotulo(w, size, self.acc if n == actual else self.fg)
                pegar(im, sp, x, (y + 13 + (j + .5) * size * 1.25) * k - sp.height / 2)
                x += ancho(w + ' ', round(size * k))
                n += 1


def transicion(tipo, a, b, x, acento):
    """Mezcla el último cuadro de la escena anterior (a) con el nuevo (b); x va de 0 a 1."""
    w, h = b.size
    e = x * x * (3 - 2 * x)
    if tipo == 'slide':
        im = Image.new('RGB', (w, h))
        im.paste(a, (-round(w * e), 0))
        im.paste(b, (w - round(w * e), 0))
        return im
    if tipo == 'wipe':
        y = round(h * (1 - e))
        im = a.copy()
        im.paste(b.crop((0, y, w, h)), (0, y))
        im.paste(acento, (0, max(0, y - round(h * .012)), w, y))
        return im
    if tipo == 'zoom':
        m = .16 * e
        a = a.resize((w, h), Image.Resampling.BILINEAR, box=(w * m / 2, h * m / 2, w * (1 - m / 2), h * (1 - m / 2)))
    return Image.blend(a, b, e)


# ---------------------------------------------------------------- tiempos de las palabras

@lru_cache(maxsize=64)
def agrupar(palabras):
    """Parte la narración en grupos de hasta 6 palabras, cortando en la puntuación."""
    grupos, g = [], []
    for x in palabras:
        g.append(x)
        if len(g) >= 6 or (len(g) >= 2 and x[2][-1] in '.?!…;:') or (len(g) >= 4 and x[2][-1] == ','):
            grupos.append(g)
            g = []
    if len(g) == 1 and grupos and len(grupos[-1]) < 6 and grupos[-1][-1][2][-1] not in '.?!…':
        grupos[-1].extend(g)
    elif g:
        grupos.append(g)
    return grupos


def tiempos_estimados(texto, dur, env=()):
    """Reparte las palabras según su longitud. Con `env` (30 valores/s) salta los silencios de la voz."""
    ws = texto.split()
    if not ws:
        return ()
    activos = [j / 30 for j, v in enumerate(env) if v > .12] or [dur * j / 300 for j in range(300)]
    pesos = [len(w) + 2 for w in ws]
    total, acum, fin = sum(pesos), 0, []
    for w in pesos:
        acum += w
        fin.append(activos[min(len(activos) - 1, int(acum / total * len(activos)))])
    ini = [activos[0]] + fin[:-1]
    return tuple(zip(ini, fin, ws))


def tiempos_edge(texto, marcas, dur):
    """Asocia las marcas (inicio, fin, texto) de Edge TTS con las palabras escritas en la narración."""
    pos, ubicadas = 0, []
    for a, b, t in marcas:
        j = texto.find(t, pos)
        if j >= 0:
            ubicadas.append((j, a, b))
            pos = j + len(t)
    if not ubicadas:
        return tiempos_estimados(texto, dur)
    res, ultimo = [], 0.0
    for m in re.finditer(r'\S+', texto):
        dentro = [(a, b) for j, a, b in ubicadas if m.start() <= j < m.end()]
        a, b = (dentro[0][0], dentro[-1][1]) if dentro else (ultimo, ultimo)
        res.append((a, b, m.group()))
        ultimo = b
    return tuple(res)


# ---------------------------------------------------------------- audio

VOZ_WINDOWS = """param($inputFile,$outputFile)
Add-Type -AssemblyName System.Speech
$s=New-Object System.Speech.Synthesis.SpeechSynthesizer
$v=$s.GetInstalledVoices() | Where-Object {$_.VoiceInfo.Culture.Name -like 'es-*' -and $_.Enabled} | Select-Object -First 1
if(-not $v){throw 'Instala una voz de Windows en español'}
$s.SelectVoice($v.VoiceInfo.Name)
$s.SetOutputToWaveFile($outputFile)
$s.Speak([IO.File]::ReadAllText($inputFile))
$s.Dispose()"""


async def _edge(texto, voz, destino, ritmo='+0%', tono='+0Hz'):
    import edge_tts
    marcas = []
    with open(destino, 'wb') as f:
        async for c in edge_tts.Communicate(texto, voz, rate=ritmo, pitch=tono, boundary='WordBoundary').stream():
            if c['type'] == 'audio':
                f.write(c['data'])
            elif c['type'] == 'WordBoundary':
                marcas.append((c['offset'] / 1e7, (c['offset'] + c['duration']) / 1e7, c['text']))
    return marcas


def _a_pcm(origen, destino):
    try:
        run([ffmpeg(), '-y', '-i', str(origen), '-vn', '-ac', '1', '-ar', str(HZ), '-c:a', 'pcm_s16le', str(destino)])
    except RuntimeError:
        raise RuntimeError(f'No se pudo leer el audio «{Path(origen).name}».')
    with wave.open(str(destino), 'rb') as f:
        return array.array('h', f.readframes(f.getnframes()))


def envolvente(pcm):
    """Intensidad de la voz, 30 valores por segundo entre 0 y 1, y volumen RMS de las partes habladas."""
    n = HZ // 30
    rms = []
    for j in range(0, len(pcm), n):
        m = pcm[j:j + n:8]
        rms.append(math.sqrt(sum(v * v for v in m) / len(m)))
    ref = sorted(rms)[int(len(rms) * .95)] if rms else 0
    if ref < 30:
        return [0.0] * len(rms), 0
    env = [min(1, v / ref) for v in rms]
    activos = [v for v, e in zip(rms, env) if e > .12]
    return env, math.sqrt(sum(v * v for v in activos) / len(activos))


def sintetizar(texto, modo, voz, ritmo, tmp, i, archivo=None, tono='+0Hz'):
    """Convierte texto en voz, o usa `archivo` si se da. Devuelve (pcm, palabras, envolvente)."""
    marcas = None
    if archivo:
        origen = archivo
    elif modo == 'edge':
        origen = tmp / f'voz{i}.mp3'
        try:
            marcas = asyncio.run(_edge(texto, voz, origen, ritmo, tono))
        except ImportError:
            raise RuntimeError('Instala edge-tts con instalar.bat.')
        except Exception as e:
            raise RuntimeError(f'Edge TTS no respondió ({type(e).__name__}). Revisa la conexión y el nombre de la voz, o usa la voz local.')
    else:
        origen = tmp / f'voz{i}.wav'
        if sys.platform == 'win32':
            script, inp = tmp / 'voz.ps1', tmp / 'voz.txt'
            script.write_text(VOZ_WINDOWS, encoding='utf-8-sig')
            inp.write_text(texto, encoding='utf-8')
            run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(script), str(inp), str(origen)])
        elif shutil.which('espeak'):
            run(['espeak', '-v', 'es', '-w', str(origen), texto])
        else:
            raise RuntimeError('No hay sintetizador local disponible.')
    pcm = _a_pcm(origen, tmp / f'pcm{i}.wav')
    env, rms = envolvente(pcm)
    if rms:  # iguala el volumen entre escenas sin saturar
        pico = max(max(pcm), -min(pcm))
        g = min(4200 / rms, 29000 / pico, 8)
        pcm = array.array('h', (int(v * g) for v in pcm))
    dur = len(pcm) / HZ
    palabras = tiempos_edge(texto, marcas, dur) if marcas else tiempos_estimados(texto, dur, env)
    return pcm, palabras, env


def voz_escena(p, s, tmp, i):
    """Voz de una escena del editor; sin voz, (vacío, None, [])."""
    if not s['audio'] and (not s['narration'].strip() or p['voice'] == 'none'):
        return array.array('h'), None, []
    res = sintetizar(s['narration'], p['voice'], p['voice_id'], '+0%', tmp, i, MEDIA / s['audio'] if s['audio'] else None)
    if len(res[0]) > 90 * HZ:
        raise ValueError(f'La voz de la escena {i + 1} dura más de 90 segundos.')
    return res


def mezclar(p, voz, total, destino):
    """Une la voz con la música; la música baja sola cuando alguien habla."""
    cmd = [ffmpeg(), '-y', '-i', str(voz)]
    if p['music'] and p['music_volume'] > 0:
        fin = max(0, total - 1.5)
        filtro = (f"[1:a]aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample={HZ},volume={p['music_volume']:.3f},"
                  f"afade=t=in:d=0.4,afade=t=out:st={fin:.3f}:d=1.5[m];"
                  f"[0:a]aformat=channel_layouts=stereo,asplit=2[v][s];"
                  f"[m][s]sidechaincompress=threshold=0.02:ratio=5:attack=60:release=600[b];"
                  f"[v][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9:level=0[a]")
        cmd += ['-stream_loop', '-1', '-i', str(MEDIA / p['music']), '-filter_complex', filtro, '-map', '[a]']
    run(cmd + ['-t', f'{total:.3f}', '-c:a', 'aac', '-b:a', '160k', str(destino)])


# ---------------------------------------------------------------- exportación

def vista_previa(project, i):
    p = validate(project)
    if not 0 <= i < len(p['scenes']):
        raise ValueError('La escena no existe.')
    s = p['scenes'][i]
    t = min(1.8, s['duration'] * .6)
    return Dibujo(p, W).cuadro(i, t, s['duration'], t, tiempos_estimados(s['narration'], s['duration'] * .95))


def render(project, path, width=720, fps=24, progress=lambda x: None, solo=None):
    """Exporta el proyecto a `path` (MP4) y un SRT al lado. `solo`: índice para exportar una única escena."""
    p = validate(project)
    width, fps, path = int(width), int(fps), Path(path)
    if width not in (540, 720, 1080) or fps not in (15, 24, 30):
        raise ValueError('Resolución o FPS no válidos.')
    if solo is not None and not 0 <= solo < len(p['scenes']):
        raise ValueError('La escena no existe.')
    indices = list(range(len(p['scenes']))) if solo is None else [solo]
    dib = Dibujo(p, width)
    with tempfile.TemporaryDirectory() as td:
        tmp, escenas = Path(td), []
        with wave.open(str(tmp / 'voz.wav'), 'wb') as out:
            out.setnchannels(1)
            out.setsampwidth(2)
            out.setframerate(HZ)
            for n, i in enumerate(indices):
                s = p['scenes'][i]
                pcm, palabras, env = voz_escena(p, s, tmp, i)
                cuadros = math.ceil(max(s['duration'], len(pcm) / HZ + .35) * fps)
                if palabras is None:
                    palabras = tiempos_estimados(s['narration'], cuadros / fps * .95)
                escenas.append((i, cuadros, palabras, env))
                muestras = round(cuadros / fps * HZ)
                out.writeframes(pcm.tobytes() + b'\0' * max(0, (muestras - len(pcm)) * 2))
                progress(10 * (n + 1) / len(indices))
        total = sum(e[1] for e in escenas)
        mezclar(p, tmp / 'voz.wav', total / fps, tmp / 'audio.m4a')
        video, hechos, anterior = tmp / 'video.mp4', 0, None
        with open(tmp / 'ffmpeg.log', 'wb') as log:
            proc = subprocess.Popen(
                [ffmpeg(), '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{dib.w}x{dib.h}', '-r', str(fps), '-i', '-',
                 '-i', str(tmp / 'audio.m4a'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                 '-threads', '4', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', str(video)],
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log)
            try:
                for i, cuadros, palabras, env in escenas:
                    im = None
                    for q in range(cuadros):
                        t = q / fps
                        j = int(t * 30)
                        im = dib.cuadro(i, t, cuadros / fps, hechos / fps, palabras, env[j] if j < len(env) else 0)
                        if anterior is not None and p['transition'] != 'cut' and t < TRANSICION:
                            im = transicion(p['transition'], anterior, im, t / TRANSICION, dib.acc)
                        proc.stdin.write(im.tobytes())
                        hechos += 1
                        if hechos % 10 == 0:
                            progress(10 + 88 * hechos / total)
                    anterior = im
                proc.stdin.close()
                fallo = proc.wait() != 0
            except OSError:
                proc.kill()
                proc.wait()
                fallo = True
            except BaseException:
                proc.kill()
                proc.wait()
                raise
        if fallo:
            raise RuntimeError((tmp / 'ffmpeg.log').read_text(errors='replace')[-1500:])
        shutil.move(str(video), str(path))
    path.with_suffix('.srt').write_text(srt(escenas, fps), encoding='utf-8')
    progress(100)


def srt(escenas, fps):
    def marca(seg):
        ms = round(seg * 1000)
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    pos, lineas, num = 0, [], 1
    for _, cuadros, palabras, _ in escenas:
        grupos = agrupar(palabras)
        for j, g in enumerate(grupos):
            fin = grupos[j + 1][0][0] if j + 1 < len(grupos) else min(cuadros / fps, g[-1][1] + .3)
            lineas.append(f'{num}\n{marca(pos + g[0][0])} --> {marca(pos + fin)}\n' + ' '.join(w for _, _, w in g) + '\n')
            num += 1
        pos += cuadros / fps
    return '\n'.join(lineas)
