import json
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('MB','/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'))
M=json.load(open('meta.json'))
by={}
for m in M: by.setdefault(m['t'],[]).append(m)
pick={'P':[4,5,8,14],'L':[36,5,14,17],'D':[5,6,12,19],'S':[3,4,5,12,20,21,22,25],'C':[3,4,8,9,10,15,16,17],'T':[5,6,8],'Z':[3]}
sel={t:[by[t][i]['f'] for i in ix] for t,ix in pick.items()}
NAME={'P':'PRAVÁ','L':'LEVÁ','D':'DOMU','S':'STROM','C':'ČUMÍ','T':'ŤAPŤAP','Z':'ZÁDA'}
s1=['P']*4+['L']*4+['D']*4+['S']*4
s2=['C']*8+['S']*4+['T']*3+['Z']
use={t:0 for t in 'PLDSCTZ'}
def take(t):
    f=sel[t][use[t]];use[t]+=1;return f
sheets=[[(t,take(t)) for t in s1],[(t,take(t)) for t in s2]]
backs=[sorted(by['A'],key=lambda m:(m['sheet'],m['r'],m['c']))[i*16:(i+1)*16] for i in range(2)]
CW,CH=49*mm,69*mm;X0=(210*mm-4*CW)/2;Y0=(297*mm-4*CH)/2
def img(t,f):
    im=Image.open(f).convert('L')
    if t=='T':im=im.rotate(-90,expand=True,fillcolor=255)
    im=im.point(lambda v:int(min(255,max(0,(v-40)*255/110))))
    return im
def place(c,im,cx,cy,bw,bh):
    w,h=im.size;k=min(bw/w,bh/h);c.drawInlineImage(im,cx-w*k/2,cy-h*k/2,w*k,h*k)
def grid(c):
    c.setStrokeColorRGB(.6,.6,.6);c.setLineWidth(.25);c.setDash(1.5,2)
    for i in range(5):
        x=X0+i*CW;c.line(x,Y0-4*mm,x,Y0-1*mm);c.line(x,Y0+4*CH+1*mm,x,Y0+4*CH+4*mm)
        y=Y0+i*CH;c.line(X0-4*mm,y,X0-1*mm,y);c.line(X0+4*CW+1*mm,y,X0+4*CW+4*mm,y)
    c.setDash()
def frame(c,x,y):
    c.setStrokeColorRGB(0,0,0);c.setLineWidth(.8);c.roundRect(x+2.2*mm,y+2.2*mm,CW-4.4*mm,CH-4.4*mm,2.5*mm)
c=canvas.Canvas('Zajcobrani_tisk_2_listy.pdf',pagesize=(210*mm,297*mm))
c.setTitle('Zajcobraní – tisková verze (2 oboustranné listy)')
for si,cards in enumerate(sheets):
    for i,(t,f) in enumerate(cards):
        r,col=divmod(i,4);x=X0+col*CW;y=Y0+(3-r)*CH
        place(c,img(t,'cells/'+f.split('/')[-1]),x+CW/2,y+CH/2,CW-9*mm,CH-12*mm)
    grid(c)
    c.showPage()
    for i in range(16):
        r,col=divmod(i,4);col=3-col;x=X0+col*CW;y=Y0+(3-r)*CH
        place(c,img('A','cells/'+backs[si][i]['f'].split('/')[-1]),x+CW/2,y+CH/2,CW-14*mm,CW-14*mm)
    grid(c)
    c.showPage()
c.save()
