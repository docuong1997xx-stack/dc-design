"""Len file vector banner pickleball CEO Group.
Anh nen = JPEG nhung (DeviceRGB, DCTDecode). Logo + chu = duong cong (khong con font).
Mau RGB -> sau do chay sang-cmyk.py + anh-cho-corel.py.
   python lenfile.py ra.pdf cleaned.jpg
"""
import sys, zlib
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.pens.qu2cuPen import Qu2CuPen

FDIR='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro/files/'
def load(w):
    fonts=[]
    for sub in ('latin','latin-ext','vietnamese'):
        f=TTFont(FDIR+f'be-vietnam-pro-{sub}-{w}-normal.woff2')
        fonts.append(f)
    return fonts
F800=load('800'); F700=load('700')
def pick(fonts,ch):
    for f in fonts:
        cmap=f.getBestCmap()
        if ord(ch) in cmap: return f, cmap[ord(ch)]
    return None,None

# banner: khong gian thiet ke 1280x543 -> 3680mm ngang
WD,HD=1280,543
MMW=3680.0; u=(MMW/WD)*(72/25.4)      # pt/don vi
PW=WD*u; PH=HD*u
def MAP(dx,dy): return (dx*u, PH-dy*u)   # design -> PDF (y lat)

class PDFPen(BasePen):
    def __init__(self, glyphSet, cx, by, sc, fx, ops):
        super().__init__(glyphSet); self.cx=cx; self.by=by; self.sc=sc; self.fx=fx; self.ops=ops
    def _pt(self,p):
        Dx=self.cx + p[0]*self.sc*self.fx
        Dy=self.by - p[1]*self.sc
        X,Y=MAP(Dx,Dy); return f'{X:.2f} {Y:.2f}'
    def _moveTo(self,p): self.ops.append(self._pt(p)+' m')
    def _lineTo(self,p): self.ops.append(self._pt(p)+' l')
    def _curveToOne(self,a,b,c): self.ops.append(' '.join([self._pt(a),self._pt(b),self._pt(c)])+' c')
    def _closePath(self): self.ops.append('h')

def line_ops(text, fonts, center_x, baseline, fontsize, target_len, spacing=0.0):
    # do rong tu nhien (fx=1)
    runs=[]
    for ch in text:
        f,gname=pick(fonts,ch)
        if f is None: f,gname=fonts[0], fonts[0].getBestCmap().get(ord(' '),'space')
        upem=f['head'].unitsPerEm; sc=fontsize/upem
        adv=f['hmtx'][gname][0]
        runs.append((f,gname,sc,adv))
    natural=sum(adv*sc for f,g,sc,adv in runs)+spacing*(len(runs)-1 if len(runs)>1 else 0)
    fx = target_len/natural if natural>0 else 1
    cx = center_x - target_len/2
    ops=[]
    for f,gname,sc,adv in runs:
        gs=f.getGlyphSet()
        pen=PDFPen(gs, cx, baseline, sc, fx, ops)
        q=Qu2CuPen(pen, 0.5)
        gs[gname].draw(q)
        cx += adv*sc*fx + spacing*fx
    return ops

def one_glyph_centered(ch, fonts, box_cx, baseline, fontsize):
    f,gname=pick(fonts,ch); upem=f['head'].unitsPerEm; sc=fontsize/upem
    adv=f['hmtx'][gname][0]; w=adv*sc
    cx=box_cx - w/2
    ops=[]; gs=f.getGlyphSet(); pen=PDFPen(gs,cx,baseline,sc,1.0,ops); q=Qu2CuPen(pen,0.5); gs[gname].draw(q)
    return ops

def rectpath(x0,y0,x1,y1):
    (a,b)=MAP(x0,y0);(c,d)=MAP(x1,y0);(e,g)=MAP(x1,y1);(h,i)=MAP(x0,y1)
    return f'{a:.2f} {b:.2f} m {c:.2f} {d:.2f} l {e:.2f} {g:.2f} l {h:.2f} {i:.2f} l h'

def rgb(hx): return ' '.join(f'{int(hx[k:k+2],16)/255:.4f}' for k in (1,3,5))

GREEN='#166A38'; GREY='#6b7075'
out=[]
# 1) anh nen full trang
out.append(f'q {PW:.2f} 0 0 {PH:.2f} 0 0 cm /Im Do Q')
# 3) o logo ceo (tren nen troi da xoa sach)
for x,c in zip((586,625,664),('#3DA935','#E7382B','#F6A81C')):
    out.append(rgb(c)+' rg '+rectpath(x,38,x+35,73)+' f')
# 4) chu c e o trang
cops=[]
for ch,bcx in zip('ceo',(603.5,642.5,681.5)): cops+=one_glyph_centered(ch,F800,bcx,66,30)
out.append(rgb('#ffffff')+' rg '+' '.join(cops)+' f')
# 5) GROUP xam
out.append(rgb(GREY)+' rg '+' '.join(line_ops('GROUP',F700,641,96,14,54,spacing=3.0))+' f')
# 6) ba dong chu xanh
for txt,by,fs,tl in [('GIẢI GIAO LƯU',159,60,320),
                     ('CPICKLEBALL PHÚ QUỐC - CHT PICKLEBALL SUNNY HANOI',221,49,988),
                     ('NĂM 2026',261,41,160)]:
    out.append(rgb(GREEN)+' rg '+' '.join(line_ops(txt,F800,639,by,fs,tl))+' f')

content='\n'.join(out).encode('latin1')
st=zlib.compress(content,9)
# anh JPEG
jpg=open(sys.argv[2],'rb').read()
from PIL import Image; import io
iw,ih=Image.open(io.BytesIO(jpg)).size
objs=[]
objs.append(b'<</Type/Catalog/Pages 2 0 R>>')
objs.append(b'<</Type/Pages/Kids[3 0 R]/Count 1>>')
objs.append(f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {PW:.2f} {PH:.2f}]/TrimBox[0 0 {PW:.2f} {PH:.2f}]/Resources<</XObject<</Im 5 0 R>>>>/Contents 4 0 R>>'.encode())
objs.append(b'<</Filter/FlateDecode/Length %d>>stream\n'%len(st)+st+b'\nendstream')
objs.append(b'<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length %d>>stream\n'%(iw,ih,len(jpg))+jpg+b'\nendstream')
o=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
for i,b in enumerate(objs,1): off.append(len(o)); o+=b'%d 0 obj\n'%i+b+b'\nendobj\n'
xr=len(o); o+=b'xref\n0 %d\n0000000000 65535 f \n'%(len(objs)+1)+b''.join(b'%010d 00000 n \n'%v for v in off)
o+=b'trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%(len(objs)+1,xr)
open(sys.argv[1],'wb').write(o)
print('PDF %.0f x %.0f mm'%(PW/72*25.4,PH/72*25.4),'size %d KB'%(len(o)//1024))
