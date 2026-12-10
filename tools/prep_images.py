"""Converts the original WhatsApp photos into optimised WebP files for the site.
Run from anywhere:  python site/tools/prep_images.py"""
import os
from PIL import Image, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'site', 'assets', 'img')
AC = 'aire acondicionados si servicio técnico'
GR = 'grúa transporte asistencia'
P = 'WhatsApp Image 2026-12-10 at '

# (folder, file suffix, output name, optional crop box as fractions l,t,r,b)
IMAGES = [
    # --- climatización (Frigo Dani)
    (AC, '14.35.03 (1)', 'aire-acondicionado-cassette-tienda-barcelona', None),
    (AC, '14.35.03 (2)', 'aire-acondicionado-trabajo-altura', None),
    (AC, '14.35.03 (3)', 'instalacion-aire-acondicionado-techo', None),
    (AC, '14.35.03 (4)', 'instalacion-climatizacion-local', None),
    (AC, '14.35.03 (6)', 'carga-gas-aire-acondicionado', None),
    (AC, '14.35.03 (8)', 'unidad-exterior-aire-acondicionado', None),
    (AC, '14.35.03 (9)', 'diagnostico-averia-aire-acondicionado', None),
    (AC, '14.35.03', 'instalacion-aire-acondicionado-terraza', None),
    (AC, '14.35.04 (10)', 'aire-acondicionado-cubierta', (0.06, 0.20, 0.94, 0.78)),
    (AC, '14.35.04 (12)', 'reparacion-placa-aire-acondicionado', None),
    (AC, '14.35.04 (2)', 'mantenimiento-vrf-cubierta', None),
    (AC, '14.35.04 (3)', 'cassette-aire-acondicionado-comercio', None),
    (AC, '14.35.04 (4)', 'split-aire-acondicionado-instalado', None),
    (AC, '14.35.04 (7)', 'instalacion-conductos-climatizacion', None),
    (AC, '14.35.04 (8)', 'mantenimiento-aire-acondicionado', None),
    (AC, '14.35.04 (9)', 'cuadro-electrico-climatizacion', None),
    (AC, '14.35.04', 'revision-aire-acondicionado', None),
    (AC, '14.35.03 (7)', 'carga-gas-balcon', None),
    # --- grúa / transporte (Inter-Car)
    (GR, '14.26.11', 'grua-coche-barcelona', None),
    (GR, '14.29.15', 'grua-inter-car', None),
    (GR, '14.29.32', 'transporte-plataforma-elevadora-ciudad', None),
    (GR, '14.30.02', 'transporte-plataforma-elevadora-barcelona', None),
    (GR, '14.37.25 (1)', 'grua-furgoneta', None),
    (GR, '14.37.25 (2)', 'grua-coche-24h', None),
    (GR, '14.37.25 (3)', 'grua-coche-plata', None),
    (GR, '14.37.25 (4)', 'grua-suv', None),
    (GR, '14.37.25 (5)', 'grua-inter-car-skyline', None),
    (GR, '14.37.25 (6)', 'grua-coche-gasolinera', None),
    (GR, '14.39.13 (1)', 'carga-plataforma-elevadora', None),
    (GR, '14.39.13 (10)', 'plataforma-tijera-roja', None),
    (GR, '14.39.13 (11)', 'trabajo-altura-plataforma', None),
    (GR, '14.39.13 (12)', 'trabajo-altura-climatizacion', None),
    (GR, '14.39.13 (2)', 'plataforma-tijera-parking', None),
    (GR, '14.39.13 (3)', 'trabajo-altura-tienda', None),
    (GR, '14.39.13 (6)', 'transporte-plataforma-tijera', None),
    (GR, '14.39.13 (7)', 'plataforma-tijera-tienda', None),
    (GR, '14.39.13 (9)', 'plataformas-tijera', None),
    (GR, '14.39.13', 'plataforma-tijera-exterior', None),
    (GR, '14.39.14 (1)', 'plataformas-elevadoras', None),
    (GR, '14.39.14', 'transporte-plataforma-elevadora-azul', None),
]

def load(folder, suf, crop):
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, folder, P + suf + '.jpeg'))).convert('RGB')
    if crop:
        w, h = im.size
        im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    return im

if __name__ == '__main__':
    for f in os.listdir(OUT) if os.path.isdir(OUT) else []:
        p = os.path.join(OUT, f)
        if os.path.isfile(p) and f.endswith('.webp'): os.remove(p)
    if os.path.isdir(os.path.join(OUT, 'thumb')):
        for f in os.listdir(os.path.join(OUT, 'thumb')): os.remove(os.path.join(OUT, 'thumb', f))
    os.makedirs(os.path.join(OUT, 'thumb'), exist_ok=True)
    sizes = {}
    for folder, suf, name, crop in IMAGES:
        im = load(folder, suf, crop)
        big = im.copy(); big.thumbnail((1400, 1400), Image.LANCZOS)
        big.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=78, method=6)
        th = im.copy(); th.thumbnail((640, 640), Image.LANCZOS)
        th.save(os.path.join(OUT, 'thumb', name + '.webp'), 'WEBP', quality=72, method=6)
        sizes[name] = th.size
        print(name, big.size, th.size)
    # Open Graph image 1200x630
    im = load(GR, '14.37.25 (4)', None)
    w, h = im.size; ch = int(w * 630 / 1200); top = int(h * 0.42) - ch // 2
    im.crop((0, top, w, top + ch)).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, 'og-image.jpg'), 'JPEG', quality=82)
    # Daniel portrait for the contact block
    im = load(AC, '14.35.04 (4)', None)
    w, h = im.size
    face = im.crop((int(w*0.50), int(h*0.22), int(w*0.98), int(h*0.70))).resize((240, 240), Image.LANCZOS)
    face.save(os.path.join(OUT, 'daniel-bota.webp'), 'WEBP', quality=80)
    import json
    with open(os.path.join(OUT, 'sizes.json'), 'w') as fh: json.dump(sizes, fh)
