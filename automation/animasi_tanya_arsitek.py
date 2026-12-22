"""Animasi Tanya Arsitek #1 (9:16, 30 fps). Tanpa audio: musik jazz ditambahkan di app (SOP)."""
import sys, os, subprocess, math
sys.path.insert(0, '/home/user/dagclienthub/automation')
from render_konten import font as _F, wrap, cover_crop, gradient, LOGO, ORANGE, INK
from PIL import Image, ImageDraw

S = os.path.dirname(os.path.abspath(__file__))
FD = os.environ.get('DAG_FONTS', os.path.join(os.path.dirname(S), 'fonts'))
W, H, FPS, M = 1080, 1920, 30, 90
GREY = (105, 105, 105); LIGHT = (243, 241, 238); GREEN = (22, 150, 80); RED = (210, 50, 40); WHITE = (255, 255, 255)
_fc = {}


def F(name, size):
    k = (name, size)
    if k not in _fc: _fc[k] = _F(FD, name, size)
    return _fc[k]


def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back(t):
    t = max(0, min(1, t)); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def seg(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))


_lg = Image.open(LOGO).convert('RGBA')
def logo(c, w, xy, col):
    lg = _lg.resize((w, round(w * _lg.height / _lg.width)), Image.LANCZOS)
    s = Image.new('RGBA', lg.size, col + (255,)); s.putalpha(lg.split()[3]); c.alpha_composite(s, xy)


def frame_base(dark=False, kick='TANYA ARSITEK #1'):
    c = Image.new('RGBA', (W, H), (INK if dark else WHITE) + (255,))
    d = ImageDraw.Draw(c)
    d.text((M, 150), kick, font=F('Poppins-SemiBold.ttf', 32), fill=ORANGE)
    d.text((M, H - 260), 'dag.design', font=F('Poppins-SemiBold.ttf', 30), fill=(160, 160, 160))
    logo(c, 100, (W - M - 100, H - 275), WHITE if dark else INK)
    return c, d


def txt(c, xy, s, f, fill, alpha=1.0, dy=0):
    """teks dengan fade + geser naik"""
    if alpha <= 0: return
    layer = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(layer).text((xy[0], xy[1] + dy), s, font=f, fill=fill + (int(255 * alpha),))
    c.alpha_composite(layer)


def block(c, x, y, s, f, fill, t, maxw=None, lh=1.12, stagger=0.12):
    d = ImageDraw.Draw(c)
    lines = wrap(d, s, f, maxw or (W - 2 * M))
    for i, ln in enumerate(lines):
        k = ease(seg(t, i * stagger, i * stagger + 0.5))
        txt(c, (x, y), ln, f, fill, k, int(40 * (1 - k)))
        y += int(f.size * lh)
    return y


def title(c, y, s, t, size=78, col=INK):
    d = ImageDraw.Draw(c)
    d.rectangle((M, y, M + int(110 * ease(t * 2)), y + 10), fill=ORANGE)
    return block(c, M, y + 40, s, F('Jost-Bold.ttf', size), col, t) + 20


def rr(c, box, r, fill, alpha=1.0):
    if alpha <= 0: return
    layer = Image.new('RGBA', c.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=r, fill=fill + (int(255 * alpha),))
    c.alpha_composite(layer)


def rp(v):  # juta -> 'Rp762,5 jt'
    return 'Rp' + f'{v:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' jt'


# ---------------- adegan ----------------
COVER = Image.open('/home/user/dagclienthub/assets/00962ae6d81cbad0cbb490d1023fd0ab.jpg').convert('RGB')


def s_hook(t, dur):
    z = 1.0 + 0.08 * t
    bg = cover_crop(COVER, int(W * z), int(H * z), 0.5)
    ox, oy = (bg.width - W) // 2, (bg.height - H) // 2
    c = bg.crop((ox, oy, ox + W, oy + H)).convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.putalpha(gradient(W, H, 70, 235, int(H * 0.28))); c.alpha_composite(sh)
    d = ImageDraw.Draw(c)
    d.text((M, 150), 'TANYA ARSITEK #1', font=F('Poppins-SemiBold.ttf', 32), fill=ORANGE)
    fk = F('Poppins-SemiBold.ttf', 28); tg = 'RENDER DESAIN DAG'; tw = d.textlength(tg, font=fk)
    rr(c, (W - M - tw - 40, 140, W - M, 190), 30, (0, 0, 0), 0.5); d.text((W - M - tw - 20, 148), tg, font=fk, fill=WHITE)
    y = title(c, 900, '“Kak, harga bangun rumah per meter itu sudah termasuk apa aja?”', 0 + seg(t, 0.05, 0.6), 84, WHITE)
    block(c, M, y + 20, 'Kami jawab lengkap pakai contoh hitungan asli. Tonton sampai habis.', F('Poppins-Regular.ttf', 40), (230, 230, 230), seg(t, 0.45, 0.9))
    logo(c, 100, (W - M - 100, H - 275), WHITE)
    return c


def s_formula(t, dur):
    c, d = frame_base()
    y = title(c, 330, 'Pertama, apa itu harga per m²?', seg(t, 0, 0.3))
    y = block(c, M, y + 10, 'Total biaya bangun dibagi luas bangunan.', F('Poppins-SemiBold.ttf', 46), INK, seg(t, 0.15, 0.4))
    y += 60
    k = ease(seg(t, 0.3, 0.45))
    rr(c, (M, y + int(60 * (1 - k)), W - M, y + 520 + int(60 * (1 - k))), 34, LIGHT, k)
    fb = F('Jost-Bold.ttf', 84)
    a = seg(t, 0.4, 0.55); txt(c, (M + 60, y + 60), 'Rp762,5 jt', fb, INK, ease(a), int(30 * (1 - ease(a))))
    b = seg(t, 0.5, 0.65); txt(c, (M + 60, y + 170), '÷ 176 m²', fb, INK, ease(b), int(30 * (1 - ease(b))))
    e = seg(t, 0.62, 0.9)
    if e > 0:
        d.line((M + 60, y + 290, M + 60 + int((W - 2 * M - 120) * ease(e * 2)), y + 290), fill=INK, width=5)
        val = 4.33 * ease(e)
        txt(c, (M + 60, y + 320), f'≈ Rp{val:.2f} jt / m²'.replace('.', ','), F('Jost-Bold.ttf', 96), ORANGE, min(1, e * 3))
    block(c, M, y + 600, 'Rumah 2 lantai? Luas lantai 1 + luas lantai 2.', F('Poppins-Regular.ttf', 40), GREY, seg(t, 0.75, 1))
    return c


ITEMS = [('Persiapan', 59.4), ('Pekerjaan tanah', 32.8), ('Struktur bawah (pondasi)', 86.8),
         ('Struktur atas (kolom, balok)', 100.3), ('Atap', 90.9), ('Arsitektur & finishing', 226.8), ('Listrik & air', 38.4)]


def s_bars(t, dur):
    c, d = frame_base()
    y = title(c, 300, 'Uangnya ke mana saja?', seg(t, 0, 0.15))
    y = block(c, M, y, 'Contoh: rumah 1 lantai 176 m², spek standar DAG', F('Poppins-Regular.ttf', 38), GREY, seg(t, 0.05, 0.2)) + 40
    mx = 226.8; fl = F('Poppins-SemiBold.ttf', 38); fv = F('Poppins-Regular.ttf', 38)
    acc = 0
    for i, (n, v) in enumerate(ITEMS):
        k = seg(t, 0.15 + i * 0.08, 0.27 + i * 0.08)
        if k <= 0: break
        txt(c, (M, y), n, fl, INK, ease(min(1, k * 2)))
        vv = v * ease(k); s = rp(vv); tw = d.textlength(s, font=fv)
        txt(c, (W - M - tw, y), s, fv, GREY, ease(min(1, k * 2)))
        rr(c, (M, y + 58, W - M, y + 78), 10, LIGHT)
        bw = int((W - 2 * M) * v / mx * ease(k))
        if bw > 20: rr(c, (M, y + 58, M + bw, y + 78), 10, ORANGE)
        acc += vv; y += 125
    k = seg(t, 0.8, 0.95)
    if k > 0:
        d.line((M, y, M + int((W - 2 * M) * ease(k)), y), fill=INK, width=4)
        ft = F('Jost-Bold.ttf', 66)
        txt(c, (M, y + 25), 'TOTAL', ft, INK, ease(k))
        s = rp(762.5 * ease(k)); txt(c, (W - M - d.textlength(s, font=ft), y + 25), s, ft, ORANGE, ease(k))
    return c


def check(c, x, y, ok, k):
    if k <= 0: return
    r = int(26 * back(k)); cx, cy = x + 26, y + 30
    rr(c, (cx - r, cy - r, cx + r, cy + r), r, GREEN if ok else RED)
    if k > 0.6:
        d = ImageDraw.Draw(c)
        if ok: d.line((cx - 12, cy, cx - 3, cy + 10, cx + 13, cy - 10), fill=WHITE, width=6)
        else:
            d.line((cx - 10, cy - 10, cx + 10, cy + 10), fill=WHITE, width=6); d.line((cx + 10, cy - 10, cx - 10, cy + 10), fill=WHITE, width=6)


def s_incl(t, dur):
    c, d = frame_base()
    y = title(c, 300, 'Sudah termasuk & belum termasuk', seg(t, 0, 0.15), 74) + 20
    fh = F('Poppins-SemiBold.ttf', 40); fi = F('Poppins-Regular.ttf', 42)
    txt(c, (M, y), 'SUDAH TERMASUK (spek standar)', fh, GREEN, ease(seg(t, 0.1, 0.2))); y += 80
    ok = ['Persiapan & pekerjaan tanah', 'Struktur bawah, atas, & atap', 'Finishing lantai & cat standar', 'Plafon', 'Kitchen set', 'Instalasi listrik & air']
    for i, s in enumerate(ok):
        k = seg(t, 0.15 + i * 0.06, 0.24 + i * 0.06); check(c, M, y, True, k)
        txt(c, (M + 76, y + 4), s, fi, INK, ease(k), int(20 * (1 - ease(k)))); y += 82
    y += 40
    txt(c, (M, y), 'BELUM TERMASUK', fh, RED, ease(seg(t, 0.55, 0.62))); y += 80
    no = ['Biaya desain (terpisah)', 'Variasi dinding: panel kayu, batu', 'Upgrade material di atas standar']
    for i, s in enumerate(no):
        k = seg(t, 0.6 + i * 0.08, 0.7 + i * 0.08); check(c, M, y, False, k)
        txt(c, (M + 76, y + 4), s, fi, INK, ease(k), int(20 * (1 - ease(k)))); y += 82
    return c


TIERS = [('Rp3,85 jt/m²', 'MINIMUM', 'Spek diturunkan sesuai budget.'),
         ('±Rp4,33 jt/m²', 'SPEK STANDAR DAG', 'Contoh rumah 1 lantai 176 m² tadi.'),
         ('±Rp5,4 jt/m²', 'STRUKTUR LEBIH BERAT', '2 lantai, banyak bagian melayang (kantilever), granit 80×80.')]


def s_tiers(t, dur):
    c, d = frame_base()
    y = title(c, 300, 'Kok harganya bisa beda-beda?', seg(t, 0, 0.15), 76)
    y = block(c, M, y, 'Penentunya: spesifikasi material & beratnya struktur.', F('Poppins-Regular.ttf', 40), GREY, seg(t, 0.05, 0.2)) + 40
    for i, (p, lab, desc) in enumerate(TIERS):
        k = seg(t, 0.2 + i * 0.17, 0.38 + i * 0.17)
        if k <= 0: continue
        dx = int(W * (1 - ease(k)))
        hi = i == 1
        rr(c, (M + dx, y, W - M + dx, y + 265), 30, ORANGE if hi else LIGHT)
        tc = WHITE if hi else INK; sc = (255, 235, 215) if hi else GREY
        d.text((M + 50 + dx, y + 34), lab, font=F('Poppins-SemiBold.ttf', 30), fill=sc)
        d.text((M + 50 + dx, y + 78), p, font=F('Jost-Bold.ttf', 74), fill=tc)
        yy = y + 172
        for ln in wrap(d, desc, F('Poppins-Regular.ttf', 32), W - 2 * M - 100):
            d.text((M + 50 + dx, yy), ln, font=F('Poppins-Regular.ttf', 32), fill=tc); yy += 44
        y += 290
    block(c, M, y + 10, 'Spek bisa dinaikkan atau diturunkan per bagian.', F('Poppins-SemiBold.ttf', 40), INK, seg(t, 0.8, 1))
    return c


def s_design(t, dur):
    c, d = frame_base()
    y = title(c, 360, 'Lalu biaya desainnya?', seg(t, 0, 0.2))
    y = block(c, M, y + 10, 'Dihitung terpisah dari biaya bangun. Tapi...', F('Poppins-SemiBold.ttf', 46), INK, seg(t, 0.1, 0.35)) + 70
    k = seg(t, 0.35, 0.6)
    if k > 0:
        s = back(k); bw, bh = int((W - 2 * M) * s), int(380 * s); cx = W // 2; cy = y + 190
        rr(c, (cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2), 36, INK)
        if k > 0.5:
            d.text((M + 60, y + 60), 'BANGUN BERSAMA DAG', font=F('Poppins-SemiBold.ttf', 36), fill=ORANGE)
            d.text((M + 60, y + 120), 'Desain −50%', font=F('Jost-Bold.ttf', 120), fill=WHITE)
    y += 450
    y = block(c, M, y, 'Cek estimasi desainmu sendiri di kalkulator online kami:', F('Poppins-Regular.ttf', 40), GREY, seg(t, 0.6, 0.8))
    block(c, M, y + 10, 'dagstudioarchi-cmd.github.io/dagclienthub', F('Poppins-SemiBold.ttf', 38), ORANGE, seg(t, 0.7, 0.9))
    return c


STEPS = [('Estimasi awal', 'Seperti video ini. Gratis, tidak mengikat.'),
         ('Desain final', 'Denah, tampak, dan detail disepakati bersama.'),
         ('RAB final + laporan spek', 'Merek & ukuran semen, besi, bata dirinci. Sampel fisik keramik, HPL, kayu, saklar, lampu bisa dilihat langsung.')]


def s_steps(t, dur):
    c, d = frame_base()
    y = title(c, 300, 'Spek semen, besi, bata dijelaskan kapan?', seg(t, 0, 0.15), 74) + 30
    y0 = y; fn = F('Jost-Bold.ttf', 52)
    pos = []
    for i, (h, s) in enumerate(STEPS):
        k = seg(t, 0.15 + i * 0.22, 0.32 + i * 0.22)
        pos.append(y)
        if k > 0:
            r = int(46 * back(k)); cx, cy = M + 46, y + 46
            rr(c, (cx - r, cy - r, cx + r, cy + r), r, ORANGE)
            if k > 0.5: d.text((cx - d.textlength(str(i + 1), font=fn) / 2, cy - 34), str(i + 1), font=fn, fill=WHITE)
            yy = block(c, M + 130, y + 8, h, F('Poppins-SemiBold.ttf', 46), INK, k, W - 2 * M - 130)
            yy = block(c, M + 130, yy + 5, s, F('Poppins-Regular.ttf', 38), GREY, seg(k, 0.3, 1), W - 2 * M - 130, 1.4)
        else:
            yy = y + 260
        y = max(yy, y + 150) + 60
    # garis penghubung
    for i in range(len(pos) - 1):
        k = seg(t, 0.28 + i * 0.22, 0.4 + i * 0.22)
        if k > 0: d.line((M + 46, pos[i] + 100, M + 46, pos[i] + 100 + int((pos[i + 1] - pos[i] - 110) * ease(k))), fill=ORANGE, width=6)
    k = seg(t, 0.82, 0.95); rr(c, (M, y, W - M, y + 150), 26, LIGHT, ease(k))
    block(c, M + 40, y + 30, 'Harga final mengikuti desain final.', F('Poppins-SemiBold.ttf', 40), INK, seg(t, 0.85, 1), W - 2 * M - 80)
    return c


def s_bongkar(t, dur):
    c, d = frame_base()
    y = title(c, 400, 'Renovasi total, biaya bongkarnya gimana?', seg(t, 0, 0.2))
    y = block(c, M, y + 10, 'Biasanya satu paket bongkaran, bisa dipaketkan bersama pekerjaan bangun.', F('Poppins-SemiBold.ttf', 46), INK, seg(t, 0.15, 0.45)) + 60
    k = seg(t, 0.45, 0.6); rr(c, (M, y + int(40 * (1 - ease(k))), W - M, y + 330), 30, LIGHT, ease(k))
    block(c, M + 50, y + 45, 'Kenapa tidak per item?', F('Poppins-SemiBold.ttf', 40), ORANGE, seg(t, 0.55, 0.7))
    block(c, M + 50, y + 115, 'Bongkar atap, plafon, dinding, dan beton satu per satu justru cenderung lebih mahal.', F('Poppins-Regular.ttf', 40), INK, seg(t, 0.6, 0.9), W - 2 * M - 100, 1.4)
    return c


def s_cta(t, dur):
    c, d = frame_base(dark=True)
    k = back(seg(t, 0, 0.25)); w = int(220 * k)
    if w >= 8: logo(c, w, (M, 380), WHITE)
    y = title(c, 700, 'Mau tahu estimasi rumahmu?', seg(t, 0.1, 0.35), 88, WHITE)
    y = block(c, M, y + 10, 'Kirim ukuran lahan & daftar ruang. Gratis, tanpa ikatan. Malu nanya lewat WA? Santai, itu memang kerjaan kami.', F('Poppins-Regular.ttf', 40), (215, 215, 215), seg(t, 0.25, 0.55), lh=1.45) + 50
    k = seg(t, 0.5, 0.7)
    if k > 0:
        fb = F('Poppins-SemiBold.ttf', 44); bt = 'WhatsApp 0852 2089 0007'; bw = d.textlength(bt, font=fb) + 100
        s = back(k); rr(c, (M, y, M + int(bw * s), y + int(110 * s)), 60, ORANGE)
        if k > 0.6: d.text((M + 50, y + 26), bt, font=fb, fill=WHITE)
        pulse = 0.5 + 0.5 * math.sin(t * dur * 4)
        if k >= 1: rr(c, (M - 8, y - 8, M + bw + 8, y + 118), 66, ORANGE, 0.18 * pulse)
    block(c, M, H - 420, 'Angka di video ini contoh estimasi Desember 2026, tidak mengikat.', F('Poppins-Regular.ttf', 28), (140, 140, 140), seg(t, 0.6, 0.8))
    return c


SCENES = [(s_hook, 4.5), (s_formula, 6.5), (s_bars, 10.0), (s_incl, 8.0), (s_tiers, 8.5),
          (s_design, 5.5), (s_steps, 8.5), (s_bongkar, 6.0), (s_cta, 6.0)]
XF = 0.35  # crossfade detik

if __name__ == '__main__':
    out = sys.argv[1]
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    prev_last = None
    for si, (fn, dur) in enumerate(SCENES):
        n = int(dur * FPS)
        for i in range(n):
            t = i / (n - 1)
            # tahan frame akhir ~ 25% durasi agar sempat dibaca
            tt = min(1.0, t / 0.78)
            img = fn(tt, dur).convert('RGB')
            if prev_last is not None and i < XF * FPS:
                img = Image.blend(prev_last, img, i / (XF * FPS))
            p.stdin.write(img.tobytes())
        prev_last = fn(1.0, dur).convert('RGB')
        if len(sys.argv) > 2:
            prev_last.save(os.path.join(sys.argv[2], f'akhir_{si + 1:02d}.jpg'), quality=85)
    p.stdin.close(); p.wait()
    print('selesai', out)
