exec(open('/home/claude/scripts/logo8.py').read().split('for f in os.listdir(OUT)')[0])
G='/home/claude/google/fonts/ofl/'
FT=[('bevan','Bevan',BEV,64),('bagel','Bagel Fat One',F('bagelfatone/BagelFatOne-Regular.ttf'),62),('alfa','Alfa Slab One',F('alfaslabone/AlfaSlabOne-Regular.ttf'),66),
('rye','Rye',F('rye/Rye-Regular.ttf'),60),('shrikhand','Shrikhand',F('shrikhand/Shrikhand-Regular.ttf'),66),('rammetto','Rammetto One',F('rammettoone/RammettoOne-Regular.ttf'),58),
('calistoga','Calistoga',CAL,70),('chango','Chango',F('chango/Chango-Regular.ttf'),54),('coustard','Coustard Black',F('coustard/Coustard-Black.ttf'),66),('rozha','Rozha One',F('rozhaone/RozhaOne-Regular.ttf'),76),
('lilita','Lilita One',F('lilitaone/LilitaOne-Regular.ttf'),72),('yeseva','Yeseva One',F('yesevaone/YesevaOne-Regular.ttf'),72)]
import os
os.makedirs(OUT+'betuk/',exist_ok=True)
for f in os.listdir(OUT+'betuk/'):
    if f.endswith(('.svg','.png')): os.remove(OUT+'betuk/'+f)
OUT0=OUT
for i,(slug,name,fnt,ts) in enumerate(FT,1):
    OUT=OUT0+'betuk/'
    v3(f'{i:02d}-{slug}',font=fnt,tsize=ts,strip=False)
print([x for x in sorted(os.listdir(OUT0+'betuk/'))])
open('/tmp/ftnames','w').write('\n'.join(f'{i:02d}-{s}|{n}' for i,(s,n,_,__) in enumerate(FT,1)))
