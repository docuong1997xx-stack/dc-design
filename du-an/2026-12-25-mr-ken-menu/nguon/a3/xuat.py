import pymupdf,json,lam
k=72/25.4; d=pymupdf.open('a.pdf'); p=d[0]; h=p.rect.height; print(len(d),[round(v/k,2) for v in p.rect[2:]],p.get_fonts())
m=(5*k,h-431*k,308*k,h-5*k); S=lambda n,v:d.xref_set_key(p.xref,n,'[%f %f %f %f]'%v); S('MediaBox',m); S('TrimBox',(m[0]+3*k,m[1]+3*k,m[2]-3*k,m[3]-3*k)); d.save('c.pdf')
lam.lam('c.pdf','p.pdf',300,json.load(open('o.json')))
q=pymupdf.open('p.pdf')[0]; print([round(v/k,2) for v in q.rect],[round(v/k,2) for v in q.trimbox],len(q.get_images()),len(q.get_drawings()))
