"""Render konten DAG (carousel 4:5, story 9:16, Reels 9:16) sesuai SOP v1.0.

Brand: putih/hitam/oranye #FF6A00, tipografi Jost (alternatif Futura berlisensi terbuka), logo resmi DAG.
Pemakaian: python3 render_konten.py <spec.json> <out_dir> <fonts_dir>
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ORANGE = (255, 106, 0)
INK = (20, 20, 20)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, 'assets', 'f0354482a185a020b921a155b5ed580e.png')  # mark DAG putih


def font(d, name, size):
    return ImageFont.truetype(os.path.join(d, name), size)


def cover_crop(img, w, h, pos=0.5):
    s = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * pos)
    return im.crop((x, y, x + w, y + h))


def wrap(draw, text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if draw.textlength(t, font=f) > maxw and line:
                out.append(line); line = w
            else:
                line = t
        out.append(line)
    return out


def gradient(w, h, top_alpha, bottom_alpha, start):
    g = Image.new('L', (1, h))
    for y in range(h):
        k = 0 if y < start else (y - start) / max(1, h - start)
        g.putpixel((0, y), int(top_alpha + (bottom_alpha - top_alpha) * k))
    return g.resize((w, h))


def logo(canvas, width, xy):
    lg = Image.open(LOGO).convert('RGBA')
    lg = lg.resize((width, round(width * lg.height / lg.width)), Image.LANCZOS)
    sh = Image.new('RGBA', lg.size, (0, 0, 0, 0)); sh.putalpha(lg.split()[3].point(lambda a: a * 0.45))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    canvas.alpha_composite(sh, (xy[0] + 2, xy[1] + 3)); canvas.alpha_composite(lg, xy)
    return lg.size


def slide(spec, fonts, W, H, overlay_only=False):
    """spec: bg, pos, kicker, title, body, step, tag, kind(photo|cta|question).
    overlay_only=True: latar transparan (untuk video: foto digerakkan terpisah, teks tetap diam)."""
    kind = spec.get('kind', 'photo')
    if kind == 'cta':
        c = Image.new('RGBA', (W, H), INK + (255,))
    elif overlay_only:
        c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    else:
        c = cover_crop(Image.open(spec['bg']).convert('RGB'), W, H, spec.get('pos', 0.5)).convert('RGBA')
        shade = Image.new('RGBA', (W, H), (0, 0, 0, 255))
        shade.putalpha(gradient(W, H, 40, 225, int(H * spec.get('fade', 0.38))))
        c = Image.alpha_composite(c, shade) if overlay_only else (c.alpha_composite(shade) or c)
    d = ImageDraw.Draw(c)
    m = int(W * 0.075)
    fk = font(fonts, 'Poppins-SemiBold.ttf', int(W * 0.026))
    ft = font(fonts, 'Jost-Bold.ttf', int(W * spec.get('title_scale', 0.082)))
    fb = font(fonts, 'Poppins-Regular.ttf', int(W * 0.033))
    # header: kicker kiri atas
    if spec.get('kicker'):
        d.text((m, m), spec['kicker'].upper(), font=fk, fill=(255, 255, 255, 230))
    # label jenis visual (SOP: bedakan render / dokumentasi / simulasi AI)
    if spec.get('tag') and kind != 'cta':
        tw = d.textlength(spec['tag'], font=fk)
        d.rounded_rectangle((W - m - tw - 28, m - 8, W - m, m + fk.size + 10), radius=40, fill=(0, 0, 0, 120))
        d.text((W - m - tw - 14, m), spec['tag'], font=fk, fill=(255, 255, 255, 235))
    lines_t = wrap(d, spec.get('title', ''), ft, W - 2 * m)
    lines_b = wrap(d, spec.get('body', ''), fb, W - 2 * m) if spec.get('body') else []
    lh_t, lh_b = int(ft.size * 1.08), int(fb.size * 1.5)
    bottom = H - int(m * (2.4 if kind != 'cta' else 3.2))
    y = bottom - len(lines_b) * lh_b - (int(fb.size * 0.9) if lines_b else 0) - len(lines_t) * lh_t
    if kind == 'cta':
        y = int(H * 0.36)
    if spec.get('step'):
        fs = font(fonts, 'Jost-Bold.ttf', int(W * 0.03))
        txt = spec['step']; tw = d.textlength(txt, font=fs)
        d.rounded_rectangle((m, y - fs.size - 34, m + tw + 36, y - 14), radius=40, fill=ORANGE + (255,))
        d.text((m + 18, y - fs.size - 26), txt, font=fs, fill=(255, 255, 255))
    else:
        d.rectangle((m, y - 26, m + int(W * 0.09), y - 18), fill=ORANGE + (255,))
    for ln in lines_t:
        d.text((m, y), ln, font=ft, fill=(255, 255, 255)); y += lh_t
    y += int(fb.size * 0.9)
    for ln in lines_b:
        d.text((m, y), ln, font=fb, fill=(235, 235, 235)); y += lh_b
    if kind == 'cta':
        fbtn = font(fonts, 'Poppins-SemiBold.ttf', int(W * 0.034))
        btn = spec.get('button', 'Konsultasi via WhatsApp')
        bw = d.textlength(btn, font=fbtn) + 80
        y += 30
        d.rounded_rectangle((m, y, m + bw, y + fbtn.size + 44), radius=60, fill=ORANGE + (255,))
        d.text((m + 40, y + 20), btn, font=fbtn, fill=(255, 255, 255))
        lw = int(W * 0.2)
        logo(c, lw, (m, int(H * 0.12)))
        d.text((m, H - m - fk.size), 'dag.design  ·  Shaping Spaces, Building Futures', font=fk, fill=(170, 170, 170))
    else:
        lw = int(W * 0.1)
        lsz = Image.open(LOGO).size
        logo(c, lw, (W - m - lw, H - m - round(lw * lsz[1] / lsz[0])))
        d.text((m, H - m - fk.size), 'dag.design', font=fk, fill=(255, 255, 255, 220))
    if kind == 'question':
        # area kosong untuk stiker polling IG (ditempel manual)
        top = int(H * 0.40); d.rounded_rectangle((m, top, W - m, top + int(H * 0.16)), radius=28,
                                                  outline=(255, 255, 255, 200), width=4)
        d.text((m + 30, top + 30), 'tempel stiker ' + spec.get('sticker', 'polling') + ' di sini', font=fk, fill=(255, 255, 255, 200))
    return c if overlay_only else c.convert('RGB')


def _ease(t):
    return t * t * (3 - 2 * t)  # smoothstep: mulai & berhenti halus


def reel(frames, fonts, out, hold=5.0, fade=0.8, fps=30, zoom=0.06, crf=16):
    """Video 9:16 1080x1920: foto latar di-zoom halus sub-piksel (tanpa getar),
    teks & logo statis tajam di atasnya, crossfade antar adegan, bitrate tinggi (HD)."""
    W, H = 1080, 1920
    n, nf = int(round(hold * fps)), int(round(fade * fps))
    scenes = []
    for sp in frames:
        if sp.get('kind') == 'cta':
            scenes.append(('static', slide(sp, fonts, W, H).convert('RGB')))
            continue
        img = Image.open(sp['bg']).convert('RGB')
        s = max(W / img.width, H / img.height)
        cw, ch = W / s, H / s
        cx = img.width / 2
        cy = ch / 2 + (img.height - ch) * sp.get('pos', 0.5)
        scenes.append(('zoom', (img, cx, cy, cw, ch, slide(sp, fonts, W, H, overlay_only=True))))

    def frame(scene, k):
        kind, d = scene
        if kind == 'static':
            return d
        img, cx, cy, cw, ch, ov = d
        z = 1 + zoom * _ease(min(1.0, k / max(1, n - 1)))
        w, h = cw / z, ch / z
        x0 = min(max(0.0, cx - w / 2), img.width - w)
        y0 = min(max(0.0, cy - h / 2), img.height - h)
        bg = img.resize((W, H), Image.BICUBIC, box=(max(0.0, x0), max(0.0, y0), min(img.width, x0 + w), min(img.height, y0 + h))).convert('RGBA')
        return Image.alpha_composite(bg, ov).convert('RGB')

    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps),
           '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-profile:v', 'high', '-level', '4.2',
           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i, sc in enumerate(scenes):
        start = nf if i else 0          # frame awal adegan ini sudah dipakai di crossfade sebelumnya
        end = n - nf if i < len(scenes) - 1 else n
        for k in range(start, end):
            p.stdin.write(frame(sc, k).tobytes())
        if i < len(scenes) - 1:
            for m in range(nf):
                a = frame(sc, n - nf + m)
                b = frame(scenes[i + 1], m)
                p.stdin.write(Image.blend(a, b, (m + 1) / (nf + 1)).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg gagal')


if __name__ == '__main__':
    spec, outdir, fonts = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    for item in spec:
        path = os.path.join(outdir, item['name'])
        if item['type'] == 'reel':
            reel(item['frames'], fonts, path, item.get('hold', 6.0))
        else:
            W, H = (1080, 1350) if item['type'] == 'feed' else (1080, 1920)
            slide(item, fonts, W, H).save(path, quality=95, subsampling=0)
        print(path)
