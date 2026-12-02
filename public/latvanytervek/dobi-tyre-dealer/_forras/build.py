#!/usr/bin/env python3
"""Aloldalak összeállítása: a fejléc, lábléc, ikonkészlet és nagyító az index.html-ből jön,
így minden oldal ugyanazt használja. Futtatás: python3 _forras/build.py (a mappa gyökeréből)."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
idx = (root / 'index.html').read_text()

def cut(a, b):
    i = idx.index(a); j = idx.index(b, i) + len(b); return idx[i:j]

sprite = cut('<svg width="0" height="0"', '</svg>\n')
header = cut('<div class="demo-szalag">', '</nav>\n\n<main') [:-len('\n\n<main')]
footer = cut('<footer class="lab">', '</footer>')
mcta = cut('<div class="mcta"', '</div>')
nagy = cut('<div class="nagyito"', '<svg><use href="#i-jobb"/></svg></button></div>\n</div>')

def sub_nav(h, aktiv):
    h = re.sub(r'href="#(termekek|vizsgalatok|rolunk|galeria|ajanlat)"', r'href="./#\1"', h)
    h = h.replace('href="termekek.html">Részletes kínálat', 'href="termekek.html"' + (' aria-current="page"' if aktiv == 'termekek' else '') + '>Részletes kínálat')
    return h

def page(fn, title, desc, body, aktiv='', extra_head=''):
    h = sub_nav(header, aktiv)
    m = mcta.replace('href="#ajanlat"', 'href="./#ajanlat"')
    html = f'''<!doctype html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<!-- <link rel="canonical" href="https://VEGLEGES-DOMAIN.hu/{fn}"> -->
<meta name="theme-color" content="#0B5EAC">
<meta property="og:type" content="website">
<meta property="og:locale" content="hu_HU">
<meta property="og:site_name" content="Dobi Tyre Dealer Kft.">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/og-dobi-tyre-dealer.jpg">
<link rel="icon" href="img/logo-dobi-tyre-dealer-480.png">
<link rel="stylesheet" href="css/dobi.css">
<script>
  (function(d){{ if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {{ d.classList.add('anim'); setTimeout(function(){{ if (!window.Motion) d.classList.remove('anim'); }}, 2500); }} }})(document.documentElement);
</script>{extra_head}
</head>
<body>
{sprite}
<a class="skip" href="#tartalom">Ugrás a tartalomra</a>
{h}

{body}

{footer}

{m}

{nagy}

<script src="js/vendor/motion-11.18.2.min.js" defer></script>
<script src="js/dobi.js" defer></script>
</body>
</html>
'''
    (root / fn).write_text(html)
    print('kész:', fn)

for fn, title, desc, aktiv in [
    ('termekek.html', 'Targoncagumi, targoncaülés, targoncavilla, vizsgálatok | Dobi Tyre Dealer Kft.',
     'Targoncagumik, targoncaülések és targoncavillák értékesítése, biztonságtechnikai, szerkezeti és fővizsgálatok intézése Debrecenből. Írja meg, milyen targoncához keres alkatrészt.', 'termekek'),
    ('impresszum.html', 'Impresszum | Dobi Tyre Dealer Kft.', 'A Dobi Tyre Dealer Kft. weboldalának impresszuma: cégadatok, elérhetőség, tárhelyszolgáltató.', ''),
    ('adatkezeles.html', 'Adatkezelési tájékoztató | Dobi Tyre Dealer Kft.', 'A Dobi Tyre Dealer Kft. adatkezelési tájékoztatója a telefonos, e-mailes és űrlapos megkeresésekhez.', ''),
]:
    body = (root / '_forras' / ('test-' + fn)).read_text()
    page(fn, title, desc, body, aktiv)
