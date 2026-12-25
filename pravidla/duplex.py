# 2 A5 vedle sebe na A4 na šířku: list 1 = 2x přední strana, list 2 = 2x zadní strana
import os
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
D=os.path.dirname(os.path.abspath(__file__))+'/../release/'
for l in('CZ','EN'):
    r=PdfReader(f'{D}Zajcobrani_{l}.pdf');w=PdfWriter()
    for p in r.pages:
        n=PageObject.create_blank_page(width=841.89,height=595.28)
        for x in(0,420.945):n.merge_transformed_page(p,Transformation().translate(x,0))
        w.add_page(n)
    w.write(f'{D}Zajcobrani_{l}_2xA5_na_A4.pdf')
