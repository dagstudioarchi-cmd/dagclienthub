"""Posting konten DAG ke Facebook & Instagram via Meta Graph API resmi (dijalankan Claude di cloud).

Token TIDAK disimpan di sini: proxy sesi menyuntikkan header Authorization ke graph.facebook.com.
Pemakaian:
  python3 meta_publish.py whoami
  python3 meta_publish.py fb_album  <caption_file> <waktu_wib|now> <foto1> [foto2 ...]
  python3 meta_publish.py fb_video  <caption_file> <waktu_wib|now> <video>
  python3 meta_publish.py fb_story  <foto>
  python3 meta_publish.py ig_feed   <caption_file> <foto1> [foto2 ...]      (posting sekarang)
  python3 meta_publish.py ig_reel   <caption_file> <video>                  (posting sekarang)
  python3 meta_publish.py ig_story  <foto>                                  (posting sekarang)
Waktu WIB format "YYYY-MM-DD HH:MM". Facebook memakai penjadwalan native (muncul di Meta Business Suite).
Instagram API tidak mendukung penjadwalan, jadi diposting tepat di jamnya oleh jadwal Claude.
"""
import datetime as dt, json, sys, time
import requests

V = 'v21.0'
G = f'https://graph.facebook.com/{V}'
S = requests.Session()


def call(method, path, **kw):
    url = path if path.startswith('http') else f'{G}/{path}'
    r = S.request(method, url, timeout=300, **kw)
    try:
        j = r.json()
    except ValueError:
        j = {'raw': r.text[:300]}
    if r.status_code >= 400 or 'error' in j:
        raise SystemExit(f'GAGAL {r.status_code}: {json.dumps(j)[:500]}')
    return j


def ids():
    me = call('get', 'me', params={'fields': 'id,name,instagram_business_account{id,username}'})
    page = me['id']
    ig = (me.get('instagram_business_account') or {}).get('id')
    return page, ig, me


def wib_to_unix(s):
    return int(dt.datetime.strptime(s, '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone(dt.timedelta(hours=7))).timestamp())


def caption(path):
    return open(path, encoding='utf-8').read().strip()


def photo_unpublished(page, path):
    with open(path, 'rb') as f:
        return call('post', f'{page}/photos', data={'published': 'false'}, files={'source': f})['id']


def photo_url(photo_id):
    return call('get', photo_id, params={'fields': 'images'})['images'][0]['source']


def wait_container(cid, limit=300):
    end = time.time() + limit
    while time.time() < end:
        s = call('get', cid, params={'fields': 'status_code,status'})
        if s.get('status_code') == 'FINISHED':
            return
        if s.get('status_code') in ('ERROR', 'EXPIRED'):
            raise SystemExit(f'GAGAL container {s}')
        time.sleep(5)
    raise SystemExit('GAGAL: container belum selesai diproses')


def out(**d):
    print(json.dumps(d, ensure_ascii=False))


def main():
    cmd, a = sys.argv[1], sys.argv[2:]
    page, ig, me = ids()
    if cmd == 'whoami':
        return out(page_id=page, page_name=me.get('name'), ig=me.get('instagram_business_account'))
    if cmd == 'fb_album':
        cap, when, files = caption(a[0]), a[1], a[2:]
        data = {'message': cap}
        for i, f in enumerate(files[:10]):
            data[f'attached_media[{i}]'] = json.dumps({'media_fbid': photo_unpublished(page, f)})
        if when != 'now':
            data.update(published='false', scheduled_publish_time=str(wib_to_unix(when)))
        r = call('post', f'{page}/feed', data=data)
        return out(platform='facebook', id=r['id'], scheduled=when)
    if cmd == 'fb_video':
        cap, when, f = caption(a[0]), a[1], a[2]
        data = {'description': cap}
        if when != 'now':
            data.update(published='false', scheduled_publish_time=str(wib_to_unix(when)))
        with open(f, 'rb') as fh:
            r = call('post', f'https://graph-video.facebook.com/{V}/{page}/videos', data=data, files={'source': fh})
        return out(platform='facebook', id=r['id'], scheduled=when)
    if cmd == 'fb_story':
        pid = photo_unpublished(page, a[0])
        r = call('post', f'{page}/photo_stories', data={'photo_id': pid})
        return out(platform='facebook', id=r.get('post_id', pid))
    if not ig:
        raise SystemExit('GAGAL: token tidak terhubung ke akun Instagram Bisnis')
    if cmd == 'ig_feed':
        cap, files = caption(a[0]), a[1:]
        urls = [photo_url(photo_unpublished(page, f)) for f in files[:10]]
        if len(urls) == 1:
            cid = call('post', f'{ig}/media', data={'image_url': urls[0], 'caption': cap})['id']
        else:
            kids = [call('post', f'{ig}/media', data={'image_url': u, 'is_carousel_item': 'true'})['id'] for u in urls]
            cid = call('post', f'{ig}/media', data={'media_type': 'CAROUSEL', 'children': ','.join(kids), 'caption': cap})['id']
        wait_container(cid)
    elif cmd == 'ig_story':
        url = photo_url(photo_unpublished(page, a[0]))
        cid = call('post', f'{ig}/media', data={'media_type': 'STORIES', 'image_url': url})['id']
        wait_container(cid)
    elif cmd == 'ig_reel':
        cap, f = caption(a[0]), a[1]
        # video_url publik sementara: unggah sebagai video tak-terbit di Halaman lalu ambil URL sumbernya
        with open(f, 'rb') as fh:
            vid = call('post', f'https://graph-video.facebook.com/{V}/{page}/videos', data={'published': 'false'}, files={'source': fh})['id']
        src = None
        for _ in range(30):
            src = call('get', vid, params={'fields': 'source'}).get('source')
            if src:
                break
            time.sleep(5)
        if not src:
            raise SystemExit('GAGAL: URL sumber video belum tersedia')
        cid = call('post', f'{ig}/media', data={'media_type': 'REELS', 'video_url': src, 'caption': cap, 'share_to_feed': 'true'})['id']
        wait_container(cid, 600)
    else:
        raise SystemExit(f'perintah tidak dikenal: {cmd}')
    pub = call('post', f'{ig}/media_publish', data={'creation_id': cid})
    link = call('get', pub['id'], params={'fields': 'permalink'}).get('permalink', '')
    out(platform='instagram', id=pub['id'], permalink=link)


if __name__ == '__main__':
    main()
