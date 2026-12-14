import asyncio, io
from playwright.async_api import async_playwright
from PIL import Image, ImageCms
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import pikepdf
O="/home/claude/qa/nevjegy/"
DPI=1200
FOGRA="/usr/share/texlive/texmf-dist/tex/generic/colorprofiles/FOGRA39L_coated.icc"
async def render():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await b.new_page(viewport={"width":363,"height":424},device_scale_factor=DPI/96)
    await pg.goto("file:///tmp/nj3.html"); await pg.wait_for_timeout(1200)
    out=[]
    for i in range(2):
      bb=await pg.locator(".card").nth(i).bounding_box()
      png=await pg.screenshot(clip={"x":bb["x"],"y":bb["y"],"width":96*96/25.4,"height":56*96/25.4})
      out.append(Image.open(io.BytesIO(png)).convert("RGB"))
    await b.close()
    return out
rgb=asyncio.run(render())
srgb=ImageCms.createProfile("sRGB"); fog=ImageCms.getOpenProfile(FOGRA)
xf=ImageCms.buildTransform(srgb,fog,"RGB","CMYK",renderingIntent=ImageCms.Intent.PERCEPTUAL)
cmyk=[ImageCms.applyTransform(im,xf) for im in rgb]
names=["elolap","hatlap"]
tifs=[]
for im,n in zip(cmyk,names):
    path=f"/tmp/nj-{n}.tif"; im.save(path,compression="tiff_lzw",dpi=(DPI,DPI)); tifs.append(path)
W,H=96*mm,56*mm
def make(path, pages, marks=False):
    pw,ph=(W+20*mm,H+20*mm) if marks else (W,H)
    c=canvas.Canvas(path,pagesize=(pw,ph))
    c.setTitle("HONOSÍTÁS A-tól Z-ig – névjegykártya"); c.setAuthor("DAEKON")
    for t in pages:
        ox,oy=((10*mm,10*mm) if marks else (0,0))
        c.drawImage(t,ox,oy,W,H)
        if marks:
            c.setStrokeColorCMYK(1,1,1,1); c.setLineWidth(0.25)
            tx0,ty0,tx1,ty1=ox+3*mm,oy+3*mm,ox+W-3*mm,oy+H-3*mm
            L=5*mm; g=3.5*mm
            for x in (tx0,tx1):
                c.line(x,ty0-g,x,ty0-g-L); c.line(x,ty1+g,x,ty1+g+L)
            for y in (ty0,ty1):
                c.line(tx0-g,y,tx0-g-L,y); c.line(tx1+g,y,tx1+g+L,y)
        c.showPage()
    c.save()
    # TrimBox / BleedBox
    pdf=pikepdf.open(path,allow_overwriting_input=True)
    for pg in pdf.pages:
        ox,oy=((10*mm,10*mm) if marks else (0,0))
        pg.obj["/TrimBox"]=pikepdf.Array([ox+3*mm,oy+3*mm,ox+W-3*mm,oy+H-3*mm])
        pg.obj["/BleedBox"]=pikepdf.Array([ox,oy,ox+W,oy+H])
    pdf.save(path); pdf.close()
make(O+"HONOSITAS-nevjegy-NYOMDA-CMYK.pdf", tifs)
make(O+"HONOSITAS-nevjegy-NYOMDA-CMYK-vagojelekkel.pdf", tifs, marks=True)
make(O+"HONOSITAS-nevjegy-NYOMDA-elolap.pdf", tifs[:1])
make(O+"HONOSITAS-nevjegy-NYOMDA-hatlap.pdf", tifs[1:])
print("ok", cmyk[0].size)
