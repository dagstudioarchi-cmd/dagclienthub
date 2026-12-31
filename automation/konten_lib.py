"""DAG Studio — pustaka grafis konten (carousel 4:5, story 9:16, reel showcase, reel edukasi).

Gaya: Jost Bold (judul) + Poppins (isi), putih/hitam/oranye #FF6A00, logo DAG.
Tidak memakai emoji atau glyph panah di dalam gambar (font tidak menjamin).
Fonts dir diambil dari env DAG_FONTS.
"""
import math
import os
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / 'assets' / 'f0354482a185a020b921a155b5ed580e.png'
FONTS = Path(os.environ.get('DAG_FONTS', '.'))
OR = (255, 106, 0)
INK = (20, 20, 20)
PAPER = (247, 245, 241)
GREY = (95, 95, 95)
WA = '0852 2089 0007'
_fc = {}


def F(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(str(FONTS / name), size)
    return _fc[k]


def JB(s): return F('Jost-Bold.ttf', s)
def JM(s): return F('Jost-Medium.ttf', s)
def PR(s): return F('Poppins-Regular.ttf', s)
def PS(s): return F('Poppins-SemiBold.ttf', s)


def cover(img, w, h, fx=0.5, fy=0.5):
    iw, ih = img.size
    s = max(w / iw, h / ih)
    nw, nh = int(iw * s + .5), int(ih * s + .5)
    img = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * fx)
    y = int((nh - h) * fy)
    return img.crop((x, y, x + w, y + h))


def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        words, line = para.split(' '), ''
        for w in words:
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw:
                line = t
            else:
                if line:
                    out.append(line)
                line = w
        out.append(line)
    return out


def text_block(d, xy, text, f, fill, maxw, lh=1.25, anchor_bottom=False):
    lines = wrap(d, text, f, maxw)
    step = int(f.size * lh)
    x, y = xy
    if anchor_bottom:
        y -= step * len(lines)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += step
    return y


def grad(w, h, a0, a1, start=0.0):
    g = Image.new('L', (1, h))
    for y in range(h):
        t = max(0.0, (y / h - start) / max(1e-6, 1 - start))
        g.putpixel((0, y), int(a0 + (a1 - a0) * (t ** 1.4)))
    return g.resize((w, h))


_logo_cache = {}


def logo(color='white', width=170):
    k = (color, width)
    if k not in _logo_cache:
        lg = Image.open(LOGO).convert('RGBA')
        lg = lg.resize((width, int(lg.height * width / lg.width)), Image.LANCZOS)
        if color in ('white', 'black'):
            c = (255, 255, 255) if color == 'white' else INK
            solid = Image.new('RGBA', lg.size, c + (255,))
            solid.putalpha(lg.getchannel('A'))
            lg = solid
        _logo_cache[k] = lg
    return _logo_cache[k]


def chevron(d, x, y, s, fill, w=5):
    d.line([(x, y - s), (x + s, y), (x, y + s)], fill=fill, width=w, joint='curve')


def footer(c, d, W, H, page, total, dark=False):
    col = (255, 255, 255) if dark else INK
    m = 72
    d.line([(m, H - 96), (W - m, H - 96)], fill=col + (60,) if dark else (210, 206, 200), width=2)
    d.text((m, H - 78), '@dag.design', font=PS(24), fill=col)
    t = f'{page}/{total}'
    d.text((W - m - d.textlength(t, font=PS(24)), H - 78), t, font=PS(24), fill=GREY if not dark else (200, 200, 200))


# ---------------------------------------------------------------- carousel 4:5
def carousel(slides, out_dir, prefix, W=1080, H=1350):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    n = len(slides)
    for i, s in enumerate(slides, 1):
        img = SLIDE[s['t']](s, W, H, i, n)
        p = out_dir / f'{prefix}_{i:02d}.jpg'
        img.convert('RGB').save(p, quality=90, optimize=True)
        paths.append(p)
    return paths


def s_cover(s, W, H, i, n):
    c = cover(Image.open(s['img']).convert('RGB'), W, H, s.get('fx', .5), s.get('fy', .5)).convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    sh.putalpha(grad(W, H, 70, 235, .3))
    c = Image.alpha_composite(c, sh)
    d = ImageDraw.Draw(c)
    m = 72
    c.alpha_composite(logo('white', 150), (m, m))
    if s.get('series'):
        f = PS(24)
        tw = d.textlength(s['series'], font=f)
        d.rounded_rectangle([W - m - tw - 36, m - 4, W - m, m + 44], 22, fill=OR)
        d.text((W - m - tw - 18, m + 4), s['series'], font=f, fill='white')
    y = H - 150
    if s.get('sub'):
        sl = wrap(d, s['sub'], PR(34), W - 2 * m)
        y -= int(34 * 1.35) * len(sl)
        text_block(d, (m, y), s['sub'], PR(34), (235, 235, 235), W - 2 * m, 1.35)
        y -= 34
    ft = JB(s.get('size', 92))
    lines = wrap(d, s['title'], ft, W - 2 * m)
    y -= int(ft.size * 1.05) * len(lines)
    if s.get('kicker'):
        d.text((m, y - 64), s['kicker'].upper(), font=PS(28), fill=OR)
    for ln in lines:
        d.text((m, y), ln, font=ft, fill='white')
        y += int(ft.size * 1.05)
    d.text((W - m - 150, H - 88), 'GESER', font=PS(26), fill='white')
    chevron(d, W - m - 18, H - 72, 12, 'white')
    chevron(d, W - m - 2, H - 72, 12, OR)
    return c


def s_text(s, W, H, i, n):
    dark = s.get('dark', False)
    bg = INK if dark else PAPER
    fg = (255, 255, 255) if dark else INK
    sub = (205, 205, 205) if dark else (70, 70, 70)
    c = Image.new('RGBA', (W, H), bg + (255,))
    lay = Image.new('RGBA', (W, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    m = 84
    y = 0
    if s.get('num'):
        d.text((m, y - 20), s['num'], font=JB(170), fill=OR)
        y += 190
    if s.get('kicker'):
        d.text((m, y), s['kicker'].upper(), font=PS(28), fill=OR)
        y += 60
    y = text_block(d, (m, y), s['title'], JB(s.get('size', 80)), fg, W - 2 * m, 1.08) + 30
    d.rectangle([m, y, m + 90, y + 8], fill=OR)
    y += 50
    if s.get('body'):
        y = text_block(d, (m, y), s['body'], PR(s.get('bsize', 44)), sub, W - 2 * m, 1.45) + 20
    for b in s.get('bullets', []):
        d.ellipse([m, y + 20, m + 16, y + 36], fill=OR)
        y = text_block(d, (m + 40, y), b, PR(s.get('bsize', 40)), fg, W - 2 * m - 40, 1.4) + 18
    bottom = H - (320 if s.get('note') else 130)
    top = max(110, int(110 + (bottom - 110 - y) * 0.42))
    c.alpha_composite(lay.crop((0, 0, W, H)), (0, top))
    c.alpha_composite(logo('white' if dark else 'black', 96), (W - 84 - 96, 64))
    d = ImageDraw.Draw(c)
    if s.get('note'):
        d.rounded_rectangle([m, H - 300, W - m, H - 140], 18, fill=(255, 237, 224) if not dark else (45, 45, 45))
        text_block(d, (m + 30, H - 278), s['note'], PR(28), INK if not dark else (230, 230, 230), W - 2 * m - 60, 1.35)
    footer(c, d, W, H, i, n, dark)
    return c


def s_table(s, W, H, i, n):
    c = Image.new('RGBA', (W, H), PAPER + (255,))
    d = ImageDraw.Draw(c)
    m = 84
    y = 110
    if s.get('kicker'):
        d.text((m, y), s['kicker'].upper(), font=PS(26), fill=OR)
        y += 58
    y = text_block(d, (m, y), s['title'], JB(s.get('size', 68)), INK, W - 2 * m, 1.08) + 40
    if s.get('head'):
        d.text((m, y), s['head'][0], font=PS(26), fill=GREY)
        hw = d.textlength(s['head'][1], font=PS(26))
        d.text((W - m - hw, y), s['head'][1], font=PS(26), fill=GREY)
        y += 52
    rh = s.get('rh', 150)
    for k, (a, b, *rest) in enumerate(s['rows']):
        hl = rest and rest[0]
        if hl:
            d.rounded_rectangle([m - 20, y - 8, W - m + 20, y + rh - 22], 16, fill=(255, 237, 224))
        d.text((m, y + 10), a, font=PS(40), fill=INK)
        if len(rest) > 1:
            d.text((m, y + 54), rest[1], font=PR(26), fill=GREY)
        bw = d.textlength(b, font=JB(58))
        d.text((W - m - bw, y), b, font=JB(58), fill=OR if hl else INK)
        y += rh
        d.line([(m, y - 18), (W - m, y - 18)], fill=(215, 210, 204), width=2)
    if s.get('note'):
        d.rounded_rectangle([m, H - 330, W - m, H - 140], 18, fill=(255, 237, 224))
        text_block(d, (m + 30, H - 305), s['note'], PR(29), INK, W - 2 * m - 60, 1.38)
    footer(c, d, W, H, i, n)
    return c


def s_photo(s, W, H, i, n):
    c = cover(Image.open(s['img']).convert('RGB'), W, H, s.get('fx', .5), s.get('fy', .5)).convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    sh.putalpha(grad(W, H, 0, 220, .45))
    c = Image.alpha_composite(c, sh)
    d = ImageDraw.Draw(c)
    m = 72
    if s.get('badge'):
        f = JB(64)
        bw = d.textlength(s['badge'], font=f)
        d.rounded_rectangle([m, m, m + bw + 56, m + 96], 20, fill=OR)
        d.text((m + 28, m + 10), s['badge'], font=f, fill='white')
    y = H - 140
    if s.get('body'):
        bl = wrap(d, s['body'], PR(32), W - 2 * m)
        y -= int(32 * 1.4) * len(bl)
        text_block(d, (m, y), s['body'], PR(32), (235, 235, 235), W - 2 * m, 1.4)
        y -= 20
    tl = wrap(d, s.get('title', ''), JB(64), W - 2 * m)
    y -= int(64 * 1.08) * len(tl)
    text_block(d, (m, y), s.get('title', ''), JB(64), 'white', W - 2 * m, 1.08)
    if s.get('label'):
        d.text((m, y - 50), s['label'].upper(), font=PS(24), fill=OR)
    d.text((W - m - d.textlength(f'{i}/{n}', font=PS(24)), H - 80), f'{i}/{n}', font=PS(24), fill=(220, 220, 220))
    return c


def s_cta(s, W, H, i, n):
    c = Image.new('RGBA', (W, H), INK + (255,))
    d = ImageDraw.Draw(c)
    m = 84
    lg = logo('white', 260)
    c.alpha_composite(lg, ((W - lg.width) // 2, 170))
    y = 170 + lg.height + 120
    for ln in wrap(d, s['title'], JB(70), W - 2 * m):
        d.text(((W - d.textlength(ln, font=JB(70))) / 2, y), ln, font=JB(70), fill='white')
        y += 78
    y += 30
    for ln in wrap(d, s.get('body', ''), PR(34), W - 2 * m - 40):
        d.text(((W - d.textlength(ln, font=PR(34))) / 2, y), ln, font=PR(34), fill=(205, 205, 205))
        y += 50
    btn = s.get('button', 'Chat WA ' + WA)
    f = PS(38)
    bw = d.textlength(btn, font=f) + 100
    y = max(y + 60, H - 470)
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + 100], 50, fill=OR)
    d.text(((W - d.textlength(btn, font=f)) / 2, y + 26), btn, font=f, fill='white')
    y += 150
    for ln in s.get('foot', ['Simpan post ini & kirim ke keluarga yang lagi rencana bangun.']):
        d.text(((W - d.textlength(ln, font=PR(28))) / 2, y), ln, font=PR(28), fill=(170, 170, 170))
        y += 44
    if s.get('disclaimer'):
        t = s['disclaimer']
        d.text(((W - d.textlength(t, font=PR(22))) / 2, H - 90), t, font=PR(22), fill=(130, 130, 130))
    return c


def s_chat(s, W, H, i, n):
    """Slide gaya chat WA (TikTok-native). s['msgs'] = [(who, text)], who in 'k' (klien) / 'a' (arsitek)."""
    c = Image.new('RGBA', (W, H), (236, 229, 221, 255))
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W, 150], fill=(32, 32, 32))
    d.ellipse([40, 40, 110, 110], fill=OR)
    d.text((58, 50), 'D', font=JB(48), fill='white')
    d.text((130, 42), s.get('name', 'DAG Studio Design'), font=PS(34), fill='white')
    d.text((130, 88), 'online', font=PR(24), fill=(190, 190, 190))
    y = 230
    if s.get('top'):
        y = text_block(d, (60, y), s['top'], JB(66), INK, W - 120, 1.1) + 30
    for who, t in s['msgs']:
        f = PR(42)
        lines = wrap(d, t, f, W * 0.68)
        bw = max(d.textlength(l, font=f) for l in lines) + 64
        bh = len(lines) * 60 + 44
        x = 50 if who == 'k' else W - 50 - bw
        d.rounded_rectangle([x, y, x + bw, y + bh], 26, fill=(255, 255, 255) if who == 'k' else (220, 248, 198))
        yy = y + 20
        for l in lines:
            d.text((x + 32, yy), l, font=f, fill=INK)
            yy += 60
        y += bh + 34
    if s.get('bottom'):
        d.rounded_rectangle([50, H - 260, W - 50, H - 110], 24, fill=INK)
        text_block(d, (90, H - 232), s['bottom'], PS(34), 'white', W - 180, 1.3)
    d.text((W - 230, H - 80), '@dag.design', font=PS(24), fill=GREY)
    return c


def s_tcover(s, W, H, i, n):
    """cover tipografi (tanpa render) — oranye/hitam."""
    dark = s.get('dark', False)
    bg = INK if dark else OR
    c = Image.new('RGBA', (W, H), bg + (255,))
    d = ImageDraw.Draw(c)
    m = 84
    # motif garis arsitektur tipis
    for k in range(6):
        x = W - 120 - k * 70
        d.line([(x, 0), (x + 400, H)], fill=(255, 255, 255, 18) if not dark else (255, 106, 0, 30), width=2)
    c.alpha_composite(logo('white', 150), (m, m))
    if s.get('series'):
        f = PS(24)
        tw = d.textlength(s['series'], font=f)
        d.rounded_rectangle([W - m - tw - 36, m - 4, W - m, m + 44], 22, fill=INK if not dark else OR)
        d.text((W - m - tw - 18, m + 4), s['series'], font=f, fill='white')
    y = 360
    if s.get('kicker'):
        d.text((m, y), s['kicker'].upper(), font=PS(30), fill=INK if not dark else OR)
        y += 70
    y = text_block(d, (m, y), s['title'], JB(s.get('size', 104)), 'white', W - 2 * m, 1.02) + 40
    d.rectangle([m, y, m + 120, y + 10], fill='white' if not dark else OR)
    y += 50
    if s.get('sub'):
        text_block(d, (m, y), s['sub'], PR(38), (255, 240, 230) if not dark else (210, 210, 210), W - 2 * m, 1.4)
    d.text((W - m - 150, H - 88), 'GESER', font=PS(26), fill='white')
    chevron(d, W - m - 18, H - 72, 12, 'white')
    chevron(d, W - m - 2, H - 72, 12, INK if not dark else OR)
    return c


SLIDE = dict(tcover=s_tcover, cover=s_cover, text=s_text, table=s_table, photo=s_photo, cta=s_cta, chat=s_chat)


# ---------------------------------------------------------------- story 9:16
def story(spec, out):
    W, H = 1080, 1920
    m = 80
    t = spec['t']
    if t == 'ab':
        c = Image.new('RGBA', (W, H), INK + (255,))
        d = ImageDraw.Draw(c)
        c.alpha_composite(logo('white', 150), (m, 90))
        y = text_block(d, (m, 230), spec['q'], JB(76), 'white', W - 2 * m, 1.08) + 40
        hh = (H - y - 330) // 2
        for k, (lab, img, cap) in enumerate(spec['opts']):
            top = y + k * (hh + 30)
            ph = cover(Image.open(img).convert('RGB'), W - 2 * m, hh, .5, spec.get('fy', .5))
            mask = Image.new('L', ph.size, 0)
            ImageDraw.Draw(mask).rounded_rectangle([0, 0, ph.width, ph.height], 36, fill=255)
            c.paste(ph, (m, top), mask)
            d.rounded_rectangle([m + 30, top + 30, m + 130, top + 130], 24, fill=OR)
            d.text((m + 80 - d.textlength(lab, font=JB(72)) / 2, top + 30), lab, font=JB(72), fill='white')
            if cap:
                f = PS(32)
                cw = d.textlength(cap, font=f)
                d.rounded_rectangle([m + 30, top + hh - 90, m + 70 + cw, top + hh - 30], 18, fill=(0, 0, 0, 170))
                d.text((m + 50, top + hh - 82), cap, font=f, fill='white')
        msg = spec.get('dm', 'Balas lewat DM: A atau B?')
        f = PS(40)
        bw = d.textlength(msg, font=f) + 80
        d.rounded_rectangle([(W - bw) / 2, H - 250, (W + bw) / 2, H - 150], 50, fill=OR)
        d.text(((W - d.textlength(msg, font=f)) / 2, H - 226), msg, font=f, fill='white')
    elif t == 'photo':
        c = cover(Image.open(spec['img']).convert('RGB'), W, H, spec.get('fx', .5), .5).convert('RGBA')
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 255))
        sh.putalpha(grad(W, H, 90, 235, .35))
        c = Image.alpha_composite(c, sh)
        d = ImageDraw.Draw(c)
        c.alpha_composite(logo('white', 150), (m, 110))
        if spec.get('kicker'):
            d.text((m, H - 820), spec['kicker'].upper(), font=PS(30), fill=OR)
        y = text_block(d, (m, H - 760), spec['title'], JB(84), 'white', W - 2 * m, 1.06) + 30
        if spec.get('body'):
            text_block(d, (m, y), spec['body'], PR(36), (230, 230, 230), W - 2 * m, 1.4)
        msg = spec.get('dm', '')
        if msg:
            f = PS(38)
            bw = d.textlength(msg, font=f) + 80
            d.rounded_rectangle([m, H - 260, m + bw, H - 160], 50, fill=OR)
            d.text((m + 40, H - 236), msg, font=f, fill='white')
    else:  # cta
        c = Image.new('RGBA', (W, H), INK + (255,))
        d = ImageDraw.Draw(c)
        lg = logo('white', 300)
        c.alpha_composite(lg, ((W - lg.width) // 2, 420))
        y = 420 + lg.height + 140
        for ln in wrap(d, spec['title'], JB(78), W - 2 * m):
            d.text(((W - d.textlength(ln, font=JB(78))) / 2, y), ln, font=JB(78), fill='white')
            y += 88
        y += 40
        for ln in wrap(d, spec.get('body', ''), PR(36), W - 2 * m):
            d.text(((W - d.textlength(ln, font=PR(36))) / 2, y), ln, font=PR(36), fill=(200, 200, 200))
            y += 54
        btn = spec.get('dm', 'Balas DM: KONSUL')
        f = PS(42)
        bw = d.textlength(btn, font=f) + 100
        d.rounded_rectangle([(W - bw) / 2, H - 520, (W + bw) / 2, H - 410], 55, fill=OR)
        d.text(((W - d.textlength(btn, font=f)) / 2, H - 494), btn, font=f, fill='white')
        t2 = 'atau WA ' + WA
        d.text(((W - d.textlength(t2, font=PR(34))) / 2, H - 370), t2, font=PR(34), fill=(200, 200, 200))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    c.convert('RGB').save(out, quality=90, optimize=True)
    return out


# ---------------------------------------------------------------- video
def ss(t):  # smoothstep
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = min(1, max(0, t))
    return 1 - (1 - t) ** 3


class Still:
    """Gambar sumber resolusi tinggi untuk Ken Burns 9:16."""

    def __init__(self, path, move='in', fx=.5, blur=0):
        im = Image.open(path).convert('RGB')
        # kanvas kerja 9:16 dengan cadangan gerak
        self.base = cover(im, 1296, 2304, fx, .5) if im.width / im.height < 1.0 else None
        self.im = im
        self.move, self.fx, self.blur = move, fx, blur
        if blur:
            self.im = im.filter(ImageFilter.GaussianBlur(blur))

    def frame(self, t, W=1080, H=1920):
        im = self.im
        iw, ih = im.size
        # jendela 9:16 yang muat di gambar
        ch = ih
        cw = ch * W / H
        if cw > iw:
            cw = iw
            ch = cw * H / W
        z = {'in': 1 + .10 * ss(t), 'out': 1.10 - .10 * ss(t)}.get(self.move, 1.04)
        w, h = cw / z, ch / z
        span = iw - w
        if self.move == 'pan_r':
            cx = span * (.15 + .7 * ss(t)) + w / 2
        elif self.move == 'pan_l':
            cx = span * (.85 - .7 * ss(t)) + w / 2
        else:
            cx = span * self.fx + w / 2
        cy = ih / 2
        box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        return im.transform((W, H), Image.EXTENT, box, Image.BICUBIC)


def label(c, room, project):
    d = ImageDraw.Draw(c)
    W, H = c.size
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    sh.putalpha(grad(W, H, 0, 170, .62))
    c.alpha_composite(sh)
    lg = logo('white', 150)
    c.alpha_composite(lg, (64, H - 120 - lg.height // 2))
    f1, f2 = JB(44), PR(28)
    t1 = room.upper()
    x = W - 64
    d.text((x - d.textlength(t1, font=f1) - 26, H - 190), t1, font=f1, fill='white')
    d.rectangle([x - 8, H - 186, x - 2, H - 98], fill=OR)
    d.text((x - d.textlength(project, font=f2) - 26, H - 132), project, font=f2, fill=(225, 225, 225))


def hook_text(c, text, t, sub=None):
    """teks pembuka masuk dari bawah + garis oranye tumbuh."""
    d = ImageDraw.Draw(c)
    W, H = c.size
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    sh.putalpha(grad(W, H, 140, 40, 0).transpose(Image.FLIP_TOP_BOTTOM).point(lambda v: v))
    c.alpha_composite(sh)
    a = ease_out(t / .6)
    f = JB(78)
    lines = wrap(d, text, f, W - 160)
    y = 300 + int(60 * (1 - a))
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.rectangle([80, y - 40, 80 + int(140 * ease_out((t - .2) / .6)), y - 30], fill=OR)
    for ln in lines:
        dl.text((80, y), ln, font=f, fill='white')
        y += 86
    if sub:
        text_block(dl, (80, y + 20), sub, PR(36), (235, 235, 235), W - 160, 1.35)
    layer.putalpha(layer.getchannel('A').point(lambda v: int(v * a)))
    c.alpha_composite(layer)


def outro(t, title='Shaping Spaces, Building Futures', line2='Konsultasi desain via WhatsApp'):
    W, H = 1080, 1920
    c = Image.new('RGBA', (W, H), (20, 20, 20, 255))
    d = ImageDraw.Draw(c)
    a = ease_out(t / .7)
    lg = logo('white', 340)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.alpha_composite(lg, ((W - lg.width) // 2, 640 - int(30 * (1 - a))))
    dl = ImageDraw.Draw(layer)
    y = 640 + lg.height + 70
    dl.text(((W - dl.textlength(title, font=JM(42))) / 2, y), title, font=JM(42), fill='white')
    lw = int(220 * ease_out((t - .3) / .6))
    dl.rectangle([(W - lw) / 2, y + 90, (W + lw) / 2, y + 96], fill=OR)
    dl.text(((W - dl.textlength(line2, font=PR(34))) / 2, y + 140), line2, font=PR(34), fill=(200, 200, 200))
    dl.text(((W - dl.textlength(WA, font=JB(60))) / 2, y + 200), WA, font=JB(60), fill=OR)
    layer.putalpha(layer.getchannel('A').point(lambda v: int(v * a)))
    c.alpha_composite(layer)
    return c


def encode(frames_iter, out, fps=30, kbps=2400):
    """pipa frame mentah ke ffmpeg dua pass agar < 7 MB."""
    out = str(out)
    raw = out + '.raw.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                          '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', raw],
                         stdin=subprocess.PIPE)
    n = 0
    for fr in frames_iter:
        p.stdin.write(fr.convert('RGB').tobytes())
        n += 1
    p.stdin.close()
    p.wait()
    base = ['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kbps}k',
            '-maxrate', f'{int(kbps * 1.4)}k', '-bufsize', f'{kbps * 2}k', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
            '-movflags', '+faststart', '-an']
    plog = out + '.log'
    subprocess.run(base + ['-pass', '1', '-passlogfile', plog, '-f', 'mp4', '/dev/null'], check=True)
    subprocess.run(base + ['-pass', '2', '-passlogfile', plog, out], check=True)
    for f in Path(out).parent.glob(Path(plog).name + '*'):
        f.unlink()
    os.remove(raw)
    return n / fps


def showcase(scenes, out, project, hook, hook_sub=None, dur=3.4, xf=.5, fps=30, outro_s=3.0, kbps=2400):
    """scenes: [(path, room, move, fx)]"""
    stills = [(Still(p, mv, fx), room) for p, room, mv, fx in scenes]
    total = len(stills) * dur + outro_s

    def gen():
        N = int(total * fps)
        for k in range(N):
            t = k / fps
            i = int(t // dur)
            if i >= len(stills):
                to = t - len(stills) * dur
                c = outro(to)
                if to < xf:  # crossfade dari scene terakhir
                    st, room = stills[-1]
                    prev = st.frame(1.0).convert('RGBA')
                    label(prev, room, project)
                    c = Image.blend(prev, c, ss(to / xf))
                yield c
                continue
            lt = (t - i * dur) / (dur + xf)
            st, room = stills[i]
            c = st.frame(lt).convert('RGBA')
            if i == 0 and t < dur:
                hook_text(c, hook, t, hook_sub)
            else:
                label(c, room, project)
            # crossfade ke scene berikutnya
            tin = t - i * dur
            if tin > dur - xf and i + 1 < len(stills):
                st2, room2 = stills[i + 1]
                c2 = st2.frame((tin - dur) / (dur + xf) + 0.0).convert('RGBA')
                label(c2, room2, project)
                c = Image.blend(c, c2, ss((tin - (dur - xf)) / xf))
            yield c
    return encode(gen(), out, fps, kbps)


def edu_reel(scenes, out, fps=30, kbps=2200):
    """Reel edukasi kinetik: latar foto DAG (blur+gelap, gerak lambat) + kartu teks yang masuk bertahap,
    bar progres oranye di atas, angka berhitung. scene dict: img, dur, kicker, title, lines[], big(angka str)."""
    prepared = []
    for s in scenes:
        st = Still(s['img'], s.get('move', 'in'), s.get('fx', .5), blur=s.get('blur', 6))
        prepared.append((st, s))
    total = sum(s['dur'] for _, s in prepared) + 3.0
    W, H = 1080, 1920

    def gen():
        N = int(total * fps)
        starts = []
        acc = 0
        for _, s in prepared:
            starts.append(acc)
            acc += s['dur']
        for k in range(N):
            t = k / fps
            if t >= acc:
                yield outro(t - acc)
                continue
            i = max(j for j, s0 in enumerate(starts) if s0 <= t)
            st, s = prepared[i]
            lt = t - starts[i]
            c = st.frame(lt / s['dur']).convert('RGBA')
            dim = Image.new('RGBA', (W, H), (12, 12, 12, s.get('dim', 165)))
            c.alpha_composite(dim)
            d = ImageDraw.Draw(c)
            # progres
            d.rectangle([0, 0, int(W * t / acc), 10], fill=OR)
            c.alpha_composite(logo('white', 130), (70, 70))
            layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            dl = ImageDraw.Draw(layer)
            y = s.get('y', 520)
            if s.get('kicker'):
                a = ease_out(lt / .4)
                dl.text((80 - int(40 * (1 - a)), y), s['kicker'].upper(), font=PS(34), fill=OR + (int(255 * a),))
                y += 70
            if s.get('big'):
                a = ease_out((lt - .1) / .9)
                val = s['big']
                if s.get('count'):
                    lo, hi, fmt = s['count']
                    val = fmt.format(lo + (hi - lo) * a).replace('.', ',') if '{:.' in fmt else fmt.format(int(lo + (hi - lo) * a))
                dl.text((80, y), val, font=JB(s.get('bigsize', 190)), fill=OR + (int(255 * min(1, a * 2)),))
                y += int(s.get('bigsize', 190) * 1.1)
            tf = JB(s.get('size', 86))
            for j, ln in enumerate(wrap(dl, s.get('title', ''), tf, W - 160)):
                a = ease_out((lt - .15 - .12 * j) / .5)
                dl.text((80, y + int(50 * (1 - a))), ln, font=tf, fill=(255, 255, 255, int(255 * a)))
                y += int(tf.size * 1.08)
            y += 40
            for j, ln in enumerate(s.get('lines', [])):
                a = ease_out((lt - .6 - .35 * j) / .45)
                if a <= 0:
                    continue
                f = PR(40)
                wl = wrap(dl, ln, f, W - 220)
                bh = len(wl) * 56 + 44
                x0 = 80 + int(60 * (1 - a))
                dl.rounded_rectangle([x0, y, W - 80, y + bh], 26, fill=(255, 255, 255, int(235 * a)))
                dl.rectangle([x0, y + 18, x0 + 8, y + bh - 18], fill=OR + (int(255 * a),))
                yy = y + 22
                for l2 in wl:
                    dl.text((x0 + 40, yy), l2, font=f, fill=INK + (int(255 * a),))
                    yy += 56
                y += bh + 22
            if s.get('foot'):
                a = ease_out((lt - 1.0) / .5)
                text_block(dl, (80, H - 300), s['foot'], PR(30), (220, 220, 220, int(255 * a)), W - 160, 1.35)
            fade = min(1, lt / .25, (s['dur'] - lt) / .25)
            layer.putalpha(layer.getchannel('A').point(lambda v, f=fade: int(v * max(0, f))))
            c.alpha_composite(layer)
            yield c
    return encode(gen(), out, fps, kbps)
