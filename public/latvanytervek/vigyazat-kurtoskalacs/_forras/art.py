# generates inline SVG illustrations for the site
CAR='#C98A3D'; CAR2='#9C5A22'; CREAM='#F7EFE2'; RED='#C42B26'; COCOA='#2B1A12'; SAND='#EFE3D0'
def stripes_h(x0,x1,top,bot,period=36,w=17,slant=22,col=CAR2,seam='#F7EFE2'):
    out=[]
    i=0; x=x0-period*3
    while x<x1+period*2:
        out.append(f'<path d="M{x},{top} h{w} l{-slant},{bot-top} h{-w}Z" fill="{col}"/>')
        out.append(f'<path d="M{x+w},{top} l{-slant},{bot-top}" stroke="{seam}" stroke-width="1.6" opacity=".75"/>')
        x+=period
    return ''.join(out)
def hero():
    L,R,T,B=118,402,206,300
    cap=f'M{L+30},{T} H{R-14} Q{R},{T} {R},{T+14} V{B-14} Q{R},{B} {R-14},{B} H{L+30} Q{L},{B} {L},{B-30} V{T+30} Q{L},{T} {L+30},{T}Z'
    sprinkles=''
    import random; random.seed(4)
    cols=['#E0413B','#F2C14E','#5BA4D9','#7BC47F','#F08BB4','#FFFDF8']
    for _ in range(60):
        x=random.uniform(388,452); y=random.uniform(330,470)
        sprinkles+=f'<rect x="{x:.1f}" y="{y:.1f}" width="7" height="2.6" rx="1.3" fill="{random.choice(cols)}" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})"/>'
    s=f'''<svg viewBox="0 0 540 540" role="img" aria-label="Rajzolt illusztráció: nyárson forgó kürtőskalács és egy színes cukorszórásos kürtős">
<defs>
 <radialGradient id="hg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#F29A3A" stop-opacity=".75"/><stop offset=".55" stop-color="#E06A2A" stop-opacity=".25"/><stop offset="1" stop-color="#E06A2A" stop-opacity="0"/></radialGradient>
 <linearGradient id="cyl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".3" stop-color="#fff" stop-opacity=".06"/><stop offset=".7" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient>
 <linearGradient id="cylv" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".35" stop-color="#fff" stop-opacity=".18"/><stop offset=".65" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient>
 <clipPath id="kc"><path d="{cap}"/></clipPath>
 <clipPath id="vc"><path d="M392,334 a28,28 0 0 1 56,0 L452,470 q0,10 -10,10 h-44 q-10,0 -10,-10Z"/></clipPath>
</defs>
<circle cx="270" cy="282" r="236" fill="{SAND}"/>
<circle cx="270" cy="282" r="236" fill="none" stroke="#E2D3BC" stroke-width="1.5" stroke-dasharray="2 9"/>
<!-- hanging sign: nod to their real red sign -->
<g transform="rotate(-4 168 92)">
 <path d="M120,40 L150,70 M214,40 L186,70" stroke="{COCOA}" stroke-width="2" opacity=".5"/>
 <rect x="104" y="68" width="128" height="62" rx="8" fill="#FFFDF8" stroke="#E2D3BC"/>
 <text x="168" y="95" text-anchor="middle" font-family="Young Serif,Georgia,serif" font-size="19" fill="{RED}">Vigyázat!</text>
 <path d="M190,113 H146 M146,113 l8,-6 M146,113 l8,6" stroke="{RED}" stroke-width="2.4" stroke-linecap="round" fill="none"/>
</g>
<ellipse class="glow" cx="262" cy="350" rx="190" ry="54" fill="url(#hg)"/>
<!-- stand -->
<rect x="84" y="236" width="12" height="160" rx="6" fill="{COCOA}"/>
<rect x="432" y="236" width="12" height="70" rx="6" fill="{COCOA}"/>
<rect x="70" y="390" width="40" height="10" rx="5" fill="{COCOA}"/>
<rect x="74" y="247" width="384" height="7" rx="3.5" fill="#6B4A33"/>
<circle cx="462" cy="250" r="11" fill="#6B4A33"/><circle cx="462" cy="250" r="4" fill="{SAND}"/>
<!-- rotating kurtos -->
<path d="{cap}" fill="{CAR}"/>
<g clip-path="url(#kc)"><g class="spin-bands">{stripes_h(L,R,T,B)}</g><rect x="{L}" y="{T}" width="{R-L}" height="{B-T}" fill="url(#cyl)"/>
<g fill="#FFFDF8" opacity=".75"><circle cx="160" cy="226" r="1.6"/><circle cx="214" cy="232" r="1.3"/><circle cx="268" cy="222" r="1.7"/><circle cx="330" cy="230" r="1.3"/><circle cx="372" cy="224" r="1.5"/><circle cx="190" cy="240" r="1.1"/><circle cx="300" cy="244" r="1.2"/></g></g>
<g class="steam" fill="none" stroke="#B79C83" stroke-width="2.4" stroke-linecap="round">
 <path d="M190,190 q-10,-16 0,-30 q10,-14 0,-28"/><path d="M262,184 q-10,-16 0,-30 q10,-14 0,-28"/><path d="M334,190 q-10,-16 0,-30 q10,-14 0,-28"/>
</g>
<!-- served kurtos with sprinkles (as in their photo) -->
<ellipse cx="420" cy="486" rx="60" ry="10" fill="#000" opacity=".12"/>
<path d="M376,478 h88 l-8,12 h-72z" fill="#FFFDF8" stroke="#E2D3BC"/>
<path d="M392,334 a28,28 0 0 1 56,0 L452,470 q0,10 -10,10 h-44 q-10,0 -10,-10Z" fill="#E9B871"/>
<g clip-path="url(#vc)">{sprinkles}<rect x="388" y="300" width="68" height="190" fill="url(#cylv)"/></g>
<rect x="416" y="294" width="8" height="34" rx="4" fill="#6B4A33"/>
</svg>'''
    return s
def trailer():
    return f'''<svg viewBox="0 0 420 190" role="img" aria-label="Rajzolt büfékocsi">
<rect x="40" y="168" width="350" height="3" rx="1.5" fill="#E2D3BC"/>
<rect x="60" y="40" width="250" height="112" rx="10" fill="#7A4B2E"/>
<g stroke="#6A3F25" stroke-width="2">{''.join(f'<path d="M{60+i*25},44 V148"/>' for i in range(1,10))}</g>
<rect x="84" y="58" width="150" height="56" rx="6" fill="#FFF3DA"/>
<path d="M78,56 h162 l-10,-18 h-142z" fill="{RED}"/>
<g fill="#fff" opacity=".9">{''.join(f'<rect x="{88+i*16}" y="40" width="8" height="16"/>' for i in range(9))}</g>
<rect x="250" y="58" width="44" height="72" rx="4" fill="#FFFDF8"/>
<text x="272" y="82" text-anchor="middle" font-family="Hanken Grotesk,sans-serif" font-weight="700" font-size="10" fill="{RED}">KÁVÉ</text>
<text x="272" y="98" text-anchor="middle" font-family="Hanken Grotesk,sans-serif" font-weight="700" font-size="10" fill="{RED}">TEA</text>
<rect x="84" y="114" width="150" height="8" rx="2" fill="#5A341F"/>
<path d="M310,128 h56 l8,8" stroke="#5A341F" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="120" cy="158" r="17" fill="{COCOA}"/><circle cx="120" cy="158" r="6" fill="#B79C83"/>
<circle cx="250" cy="158" r="17" fill="{COCOA}"/><circle cx="250" cy="158" r="6" fill="#B79C83"/>
<g transform="translate(150 70)"><rect x="0" y="0" width="12" height="40" rx="6" fill="{CAR}"/><path d="M0,10 l12,-4 M0,20 l12,-4 M0,30 l12,-4" stroke="{CAR2}" stroke-width="3"/></g>
<g transform="translate(170 74)"><rect x="0" y="0" width="12" height="36" rx="6" fill="#E9B871"/><path d="M0,10 l12,-4 M0,20 l12,-4" stroke="{CAR2}" stroke-width="3"/></g>
</svg>'''
def chip(kind):
    base={'nat':('#D9A15A','#A8692B',None),'fah':('#B0703A','#6E3F1C','#4A2814'),'dio':('#C48D4A','#8B5523','#6B4A33'),'kak':('#9A5A2E','#5A3018','#2B1A12'),'kok':('#D9A15A','#A8692B','#FFFDF8'),'szor':('#E9B871','#C98A3D','multi')}[kind]
    b,s,top=base
    dots=''
    if top=='multi':
        import random; random.seed(7)
        cols=['#E0413B','#F2C14E','#5BA4D9','#7BC47F','#F08BB4']
        dots=''.join(f'<rect x="{random.uniform(10,26):.1f}" y="{random.uniform(6,30):.1f}" width="5" height="2" rx="1" fill="{random.choice(cols)}" transform="rotate({random.randint(0,180)} 18 18)"/>' for _ in range(16))
    elif top:
        import random; random.seed(len(kind)+ord(kind[0]))
        dots=''.join(f'<circle cx="{random.uniform(11,25):.1f}" cy="{random.uniform(7,30):.1f}" r="{random.uniform(.8,1.6):.1f}" fill="{top}"/>' for _ in range(14))
    return f'<svg viewBox="0 0 36 36" aria-hidden="true"><rect x="10" y="4" width="16" height="29" rx="8" fill="{b}"/><path d="M10,12 l16,-5 M10,19 l16,-5 M10,26 l16,-5" stroke="{s}" stroke-width="3"/>{dots}</svg>'
def trio():
    import random
    def one(x,body,band,top,uid,h=170):
        y=230-h
        clip=f'M{x-26},{y+26} a26,26 0 0 1 52,0 L{x+30},{y+h-10} q0,10 -10,10 h-40 q-10,0 -10,-10Z'
        bands=''.join(f'<path d="M{x-40},{y+12+i*22} Q{x},{y+20+i*22} {x+40},{y+i*22} L{x+40},{y+11+i*22} Q{x},{y+31+i*22} {x-40},{y+23+i*22}Z" fill="{band}"/>' for i in range(int(h/22)+1))
        random.seed(uid)
        if top=='multi':
            cols=['#E0413B','#F2C14E','#5BA4D9','#7BC47F','#F08BB4','#FFFDF8']
            dots=''.join(f'<rect x="{random.uniform(x-28,x+24):.1f}" y="{random.uniform(y+6,y+h-6):.1f}" width="7" height="2.6" rx="1.3" fill="{random.choice(cols)}" transform="rotate({random.randint(0,180)} {x} {y+h/2})"/>' for _ in range(70))
        elif top:
            dots=''.join(f'<circle cx="{random.uniform(x-28,x+28):.1f}" cy="{random.uniform(y+6,y+h-6):.1f}" r="{random.uniform(1,2.4):.1f}" fill="{top}"/>' for _ in range(90))
        else: dots=''
        return (f'<clipPath id="t{uid}"><path d="{clip}"/></clipPath><path d="{clip}" fill="{body}"/>'
                f'<g clip-path="url(#t{uid})">{bands}{dots}<rect x="{x-32}" y="{y}" width="64" height="{h}" fill="url(#tg)"/></g>'
                f'<rect x="{x-3.5}" y="{y-16}" width="7" height="24" rx="3.5" fill="#6B4A33"/>')
    return (f'<svg class="big" viewBox="0 0 300 250" role="img" aria-label="Rajzolt kürtőskalácsok: natúr, színes szórásos és diós">'
            f'<defs><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".35" stop-color="#fff" stop-opacity=".18"/><stop offset=".65" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></linearGradient></defs>'
            f'<ellipse cx="150" cy="236" rx="128" ry="9" fill="#000" opacity=".1"/>'
            + one(76,'#D9A15A','#A8692B',None,1,150) + one(224,'#C48D4A','#8B5523','#5A3A22',3,140) + one(150,'#E9B871','#C98A3D','multi',2,190) + '</svg>')
