"""Gan bang mau FOGRA39 vao file PDF CMYK de Corel doc dung mau, khong tu doan. So muc giu nguyen.
python gan-bang-mau.py vao.pdf ra.pdf   (bien ICC tro toi FOGRA39L_coated.icc)"""
import sys,os,re,pymupdf
def gan(vao,ra):
    d=pymupdf.open(vao); x=d.get_new_xref(); d.update_object(x,'<</N 4/Alternate/DeviceCMYK>>'); d.update_stream(x,open(os.environ['ICC'],'rb').read())
    cs=f'[/ICCBased {x} 0 R]'; n=0; so=rb'((?:[\d.]+\s+){4})'
    for p in d:
        t=b''.join(d.xref_stream(c) for c in p.get_contents()); assert not re.search(rb'(?<![\w/])(rg|RG)\b',t),'con mau RGB, chay sang-cmyk.py truoc'
        if d.xref_get_key(p.xref,'Resources')[0]=='null': d.xref_set_key(p.xref,'Resources','<<>>')
        d.xref_set_key(p.xref,'Resources/ColorSpace/FG',cs); d.xref_set_key(p.xref,'Resources/ColorSpace/DefaultCMYK',cs)
        for c in p.get_contents():
            s=d.xref_stream(c); s,a=re.subn(so+rb'k\b',rb'/FG cs \1scn',s); s,b=re.subn(so+rb'K\b',rb'/FG CS \1SCN',s); n+=a+b; d.update_stream(c,s)
        for q in p.get_images(full=True):
            if d.xref_get_key(q[0],'ColorSpace')[1]=='/DeviceCMYK': d.xref_set_key(q[0],'ColorSpace',cs); n+=1
    d.xref_set_key(d.pdf_catalog(),'OutputIntents',f'[<</Type/OutputIntent/S/GTS_PDFX/OutputConditionIdentifier(FOGRA39)/RegistryName(http://www.color.org)/Info(Coated FOGRA39)/DestOutputProfile {x} 0 R>>]')
    d.save(ra,garbage=4,deflate=True); print(os.path.basename(ra),n,'cho mau da gan bang mau',os.path.getsize(ra)//1024,'KB')
if __name__=='__main__': gan(*sys.argv[1:3])
