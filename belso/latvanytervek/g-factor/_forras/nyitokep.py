"""G-Factor V5 nyitókép: fotóhatású, renderelt íróasztal-csendélet (nem fotó, nem AI-kép).
Világos tölgy asztal, sötétkék bőrmappa arany sarkokkal, rendezett üres iratlapok, arany részletes toll,
sárgaréz iránytű, oldalról érkező természetes fény, meleg árnyékok, mélységélesség.
Kimenet: public/latvanytervek/g-factor/img/nyitokep-{asztali,mobil}.{webp,avif}
"""
import asyncio, io, os
from PIL import Image
from playwright.async_api import async_playwright

W, H = 1600, 1600
import sys
OUT = sys.argv[1] if len(sys.argv)>1 else '/home/claude/daekon/public/latvanytervek/g-factor/img/'

def lines(x, y, w, n, gap, col, op):
    return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w*(0.55+0.4*((i*37)%10)/10):.0f}" height="5" rx="2.5" fill="{col}" opacity="{op}"/>' for i in range(n))

SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <!-- tölgy erezet -->
  <filter id="fa" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.0016 0.06" numOctaves="4" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.62  0 0 0 0 0.47  0 0 0 0 0.32  0 0 0 1.25 -0.38" result="ere"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.0007 0.012" numOctaves="2" seed="3" result="n2"/>
    <feColorMatrix in="n2" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.40  0 0 0 0 0.26  0 0 0 .7 -0.25" result="folt"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="folt"/><feMergeNode in="ere"/></feMerge>
  </filter>
  <!-- bőr szemcse -->
  <filter id="bor" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="11" result="n"/>
    <feDiffuseLighting in="n" surfaceScale="1.4" lighting-color="#ffffff" result="l"><feDistantLight azimuth="200" elevation="58"/></feDiffuseLighting>
    <feColorMatrix in="l" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  .09 0 0 0 -0.06" result="la"/>
    <feComposite in="la" in2="SourceGraphic" operator="in" result="g"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g"/></feMerge>
  </filter>
  <!-- papír szemcse -->
  <filter id="papir" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="5" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.3  0 0 0 0 0.28  0 0 0 0 0.25  0 0 0 .07 0" result="g"/>
    <feComposite in="g" in2="SourceGraphic" operator="in" result="gg"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="gg"/></feMerge>
  </filter>
  <!-- puha, meleg vetett árnyék (fény balról, kissé felülről) -->
  <filter id="arny" x="-20%" y="-20%" width="150%" height="150%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="22"/><feOffset dx="34" dy="26"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.09  0 0 0 0 0.04  0 0 0 .42 0"/>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="arny-k" x="-30%" y="-30%" width="170%" height="170%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="9"/><feOffset dx="16" dy="12"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.09  0 0 0 0 0.04  0 0 0 .45 0"/>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="eletlen" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
  <filter id="eletlen2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>

  <linearGradient id="arany" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4E6C6"/><stop offset=".45" stop-color="#CBAA70"/><stop offset=".7" stop-color="#E9D4A6"/><stop offset="1" stop-color="#8A6A38"/></linearGradient>
  <linearGradient id="arany-h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6EAD0"/><stop offset=".35" stop-color="#D8BA84"/><stop offset=".6" stop-color="#A9844C"/><stop offset="1" stop-color="#E2C894"/></linearGradient>
  <linearGradient id="lakk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B4A73"/><stop offset=".28" stop-color="#4F6E96"/><stop offset=".42" stop-color="#1A3354"/><stop offset="1" stop-color="#0A1627"/></linearGradient>
  <linearGradient id="mappa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1D3A60"/><stop offset=".55" stop-color="#132A47"/><stop offset="1" stop-color="#0A182B"/></linearGradient>
  <linearGradient id="feny" x1="0" y1="0" x2="1" y2=".35">
    <stop offset="0" stop-color="#FFF6E6" stop-opacity=".30"/><stop offset=".45" stop-color="#FFF6E6" stop-opacity=".04"/><stop offset="1" stop-color="#1B1208" stop-opacity=".30"/>
  </linearGradient>
  <linearGradient id="hideg" x1="0" y1="0" x2="1" y2="0"><stop offset=".35" stop-color="#132A45" stop-opacity="0"/><stop offset="1" stop-color="#132A45" stop-opacity=".12"/></linearGradient>
  <radialGradient id="vignetta" cx=".42" cy=".45" r=".8"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#140c04" stop-opacity=".32"/></radialGradient>
  <radialGradient id="csesze" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".8" stop-color="#EDE8E0"/><stop offset="1" stop-color="#CFC7BB"/></radialGradient>
  <radialGradient id="kave" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#6B4429"/><stop offset="1" stop-color="#2E1B0E"/></radialGradient>
  <radialGradient id="rez" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#F3E3C0"/><stop offset=".5" stop-color="#C9A56A"/><stop offset="1" stop-color="#7C5B2C"/></radialGradient>
</defs>

<!-- asztal -->
<rect width="{W}" height="{H}" fill="#C9A47A" filter="url(#fa)"/>
<g stroke="#7A5634" stroke-opacity=".28" stroke-width="2"><line x1="0" y1="430" x2="{W}" y2="430"/><line x1="0" y1="1190" x2="{W}" y2="1190"/></g>

<!-- háttér, életlen: csésze -->
<g filter="url(#eletlen)" opacity=".96">
  <ellipse cx="1345" cy="200" rx="190" ry="185" fill="#000" opacity=".18" transform="translate(30 22)"/>
  <circle cx="1345" cy="200" r="182" fill="url(#csesze)"/>
  <circle cx="1345" cy="200" r="110" fill="#F2EEE8"/>
  <circle cx="1345" cy="200" r="86" fill="url(#kave)"/>
  <rect x="1440" y="186" width="96" height="30" rx="15" fill="#EFEAE2"/>
</g>

<!-- bőrmappa (nyitott), benne iratok -->
<g filter="url(#arny)" transform="translate(250 330) rotate(-4)">
  <rect x="0" y="0" width="1000" height="1040" rx="10" fill="url(#mappa)" filter="url(#bor)"/>
  <rect x="22" y="22" width="956" height="996" rx="6" fill="none" stroke="#C2A578" stroke-opacity=".55" stroke-width="2.4" stroke-dasharray="11 9"/>
  <!-- arany sarokvédők -->
  <path d="M0 60 V10 a10 10 0 0 1 10 -10 H60 L0 60 Z" fill="url(#arany)"/>
  <path d="M1000 60 V10 a10 10 0 0 0 -10 -10 H940 L1000 60 Z" fill="url(#arany)"/>
  <path d="M0 980 V1030 a10 10 0 0 0 10 10 H60 L0 980 Z" fill="url(#arany)"/>
  <path d="M1000 980 V1030 a10 10 0 0 1 -10 10 H940 L1000 980 Z" fill="url(#arany)"/>
  <!-- lapok -->
  <g filter="url(#arny-k)">
    <rect x="120" y="96" width="760" height="900" fill="#F3F0E8" transform="rotate(-1.6 500 540)"/>
    <rect x="110" y="86" width="760" height="900" fill="#FAF8F3" transform="rotate(.9 500 540)"/>
    <g transform="rotate(-.3 500 540)">
      <rect x="116" y="80" width="760" height="900" fill="#FDFCF8" filter="url(#papir)"/>
      <!-- nyomtatott űrlap jellegű lap: finom rácsozat, kitöltetlen sorok, nincs olvasható szöveg -->
      <rect x="176" y="148" width="120" height="7" rx="2" fill="#2B3E58" opacity=".55"/>
      <rect x="176" y="164" width="80" height="5" rx="2" fill="#2B3E58" opacity=".35"/>
      <rect x="712" y="146" width="104" height="26" fill="none" stroke="#B9A274" stroke-width="1.4"/>
      <g stroke="#D4D8DE" stroke-width="1.2">
        <rect x="176" y="214" width="640" height="420" fill="none" stroke="#C9CED6" stroke-width="1.6"/>
        <line x1="176" y1="256" x2="816" y2="256"/><line x1="176" y1="298" x2="816" y2="298"/><line x1="176" y1="340" x2="816" y2="340"/><line x1="176" y1="382" x2="816" y2="382"/><line x1="176" y1="424" x2="816" y2="424"/><line x1="176" y1="466" x2="816" y2="466"/><line x1="176" y1="508" x2="816" y2="508"/><line x1="176" y1="550" x2="816" y2="550"/><line x1="176" y1="592" x2="816" y2="592"/>
        <line x1="236" y1="214" x2="236" y2="634"/><line x1="596" y1="214" x2="596" y2="634"/><line x1="706" y1="214" x2="706" y2="634"/>
      </g>
      <rect x="177" y="215" width="638" height="41" fill="#EEF1F5"/>
      <rect x="252" y="274" width="220" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="316" width="180" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="358" width="250" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="400" width="150" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="442" width="200" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="484" width="170" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="526" width="230" height="4" rx="2" fill="#AEB6C1" opacity=".55"/><rect x="252" y="568" width="120" height="4" rx="2" fill="#AEB6C1" opacity=".55"/>
      <line x1="596" y1="680" x2="816" y2="680" stroke="#132A45" stroke-width="2"/>
      <line x1="596" y1="687" x2="816" y2="687" stroke="#132A45" stroke-width="2"/>
      <rect x="176" y="760" width="220" height="1.6" fill="#9AA4B1"/>
      <rect x="596" y="760" width="220" height="1.6" fill="#9AA4B1"/>
      <path d="M600 748 c14 -18 26 -18 34 -4 s20 10 36 -12 s18 6 30 -2" fill="none" stroke="#1E3A5F" stroke-width="2.4" stroke-linecap="round" opacity=".8"/>
    </g>
  </g>
</g>

<!-- toll a mappán, átlósan -->
<g filter="url(#arny-k)" transform="translate(905 1045) rotate(-38)">
  <rect x="0" y="0" width="560" height="44" rx="22" fill="url(#lakk)"/>
  <rect x="360" y="0" width="200" height="44" rx="22" fill="url(#lakk)"/>
  <rect x="344" y="0" width="16" height="44" fill="url(#arany-h)"/>
  <rect x="386" y="-12" width="150" height="12" rx="6" fill="url(#arany-h)"/>
  <circle cx="530" cy="-6" r="9" fill="url(#arany-h)"/>
  <rect x="548" y="6" width="14" height="32" rx="7" fill="url(#arany-h)"/>
  <path d="M0 4 L-26 8 L-26 36 L0 40 Z" fill="#0C1A2E"/>
  <path d="M-26 8 L-112 22 L-26 36 Z" fill="url(#arany)"/>
  <line x1="-104" y1="22" x2="-40" y2="22" stroke="#6E522A" stroke-width="2"/>
  <circle cx="-44" cy="22" r="3.4" fill="#6E522A"/>
  <rect x="10" y="7" width="540" height="6" rx="3" fill="#FFFFFF" opacity=".22"/>
</g>

<!-- sárgaréz iránytű, enyhén életlen előtér -->
<g filter="url(#eletlen2)">
  <circle cx="232" cy="1330" r="150" fill="#000" opacity=".25" transform="translate(26 20)"/>
  <circle cx="232" cy="1330" r="150" fill="url(#rez)"/>
  <circle cx="232" cy="1330" r="124" fill="#F8F4EA"/>
  <circle cx="232" cy="1330" r="124" fill="none" stroke="#8C6B3A" stroke-width="3"/>
  <g stroke="#132A45" stroke-width="4"><line x1="232" y1="1216" x2="232" y2="1238"/><line x1="232" y1="1422" x2="232" y2="1444"/><line x1="118" y1="1330" x2="140" y2="1330"/><line x1="324" y1="1330" x2="346" y2="1330"/></g>
  <path d="M232 1330 L310 1252 L240 1338 Z" fill="#C2A578"/><path d="M232 1330 L310 1252 L224 1322 Z" fill="#E9D6AE"/>
  <path d="M232 1330 L154 1408 L224 1322 Z" fill="#132A45"/><path d="M232 1330 L154 1408 L240 1338 Z" fill="#1E3A5F"/>
  <circle cx="232" cy="1330" r="11" fill="url(#rez)"/>
</g>

<!-- ablakfény: puha átlós sávok, meleg fény balról -->
<g opacity=".11" filter="url(#eletlen)">
  <path d="M-200 0 L260 0 L-200 900 Z" fill="#FFF3DC"/>
  <path d="M380 0 L560 0 L-200 1500 L-200 1150 Z" fill="#FFF3DC"/>
</g>
<rect width="{W}" height="{H}" fill="url(#feny)"/>
<rect width="{W}" height="{H}" fill="url(#vignetta)"/>
<!-- arculati színkorrekció: enyhe kékes árnyék a jobb oldalon -->
<rect width="{W}" height="{H}" fill="url(#hideg)"/>
</svg>'''

async def main():
    os.makedirs(OUT, exist_ok=True)
    open('/tmp/nyitokep.svg','w').write(SVG)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': W, 'height': H})
        await pg.goto('file:///tmp/nyitokep.svg'); await pg.wait_for_timeout(800)
        png = await pg.screenshot(type='png')
        await b.close()
    import numpy as np
    from PIL import ImageFilter
    im = Image.open(io.BytesIO(png)).convert('RGB').filter(ImageFilter.GaussianBlur(0.7))
    a = np.asarray(im).astype(np.int16)
    rng = np.random.default_rng(4)
    g = rng.normal(0, 4.2, a.shape[:2])[..., None]
    im = Image.fromarray(np.clip(a + g, 0, 255).astype(np.uint8))
    im.save('/tmp/nyitokep-teljes.png')
    # asztali kivágás 4:5 (álló), mobil 4:3 (fekvő)
    crops = {
        'asztali': ((160, 110, 1360, 1610), (880, 1100)),
        'mobil':   ((60, 250, 1540, 1360), (960, 720)),
    }
    for name, (box, size) in crops.items():
        x0, y0, x1, y1 = box; y1 = min(y1, H)
        c = im.crop((x0, y0, x1, y1)).resize(size, Image.LANCZOS)
        c.save(f'{OUT}nyitokep-{name}.webp', 'WEBP', quality=80, method=6)
        c.save(f'{OUT}nyitokep-{name}.avif', 'AVIF', quality=58)
        print(name, c.size, os.path.getsize(f'{OUT}nyitokep-{name}.webp'), os.path.getsize(f'{OUT}nyitokep-{name}.avif'))

asyncio.run(main())
