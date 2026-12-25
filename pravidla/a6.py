from reportlab.lib.pagesizes import A6
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Spacer, Image, Table, TableStyle, KeepInFrame
from reportlab.lib.styles import ParagraphStyle
pdfmetrics.registerFont(TTFont('M','/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Mr','/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf'))
import sys
LANG=sys.argv[1]
W,H=A6;M=18
FS=9.9;LD=12.2
body=ParagraphStyle('b',fontName='Mr',fontSize=7.3,leading=8.7,spaceAfter=3.2,leftIndent=11,firstLineIndent=-11)
sub=ParagraphStyle('s',parent=body,fontName='Mr',leftIndent=11,firstLineIndent=0,spaceAfter=2)
import re
def B(t):
    m=re.match(r'<u>(.*?)</u> (.*)',t)
    if m:t='<font name="M" size="8.6">'+m.group(1)+'</font><br/>'+m.group(2)
    return Paragraph('<font name="M">▓</font>&nbsp;'+t,body)

import os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);from texty import T
L=T[LANG];out=D+'/../release/'+L['out'].replace('.pdf','_A6.pdf')
c=canvas.Canvas(out,pagesize=A6);c.setTitle(L['title']);c.setAuthor('Tygr Liška')
c.setFont('M',25);c.drawString(M,H-M-18,'ZAJCOBRANÍ')
c.drawImage(D+'/img/qr.png',W-M-38,H-M-38,38,38)
c.setFont('M',9);c.drawString(M,H-M-32,L['ver'])
st=ParagraphStyle('t',fontName='M',fontSize=9,leading=11)
f=Frame(M,M,W-2*M,H-2*M-46,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
bul=ParagraphStyle('bu',parent=body,leftIndent=22,firstLineIndent=-9,spaceAfter=2)
def BL(t):return Paragraph('•&nbsp;'+t,bul)
S=[Paragraph(L['intro'],st),Spacer(1,7),
Paragraph('<font name="M">▓</font>&nbsp;<font name="M" size="8.6">'+L['prep']+'</font>',ParagraphStyle('h',parent=body,spaceAfter=2))]
S+=[BL(t) for t in L['p1']]
S+=[Paragraph('•&nbsp;'+L['p2'],ParagraphStyle('bl',parent=bul,spaceAfter=5))]
S+=[B(t) for t in L['rules']]
def foot():c.setFont('Mr',6.5);c.drawRightString(W-M,M-9,'ZAJCOBRANÍ  1.0  A6  ·  '+str(c.getPageNumber()))
f.addFromList(S,c);foot()
while S:
    c.showPage();f=Frame(M,M,W-2*M,H-2*M,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0);f.addFromList(S,c);foot()
c.showPage()
c.setFont('M',9);c.drawString(M,H-M-6,L['set'])
y=H-M-20;IW=34;tx=M+IW+12;tw=W-M-tx
nameS=ParagraphStyle('n',fontName='M',fontSize=8.8,leading=10.5,spaceAfter=2)
txtS=ParagraphStyle('x',fontName='Mr',fontSize=7.8,leading=9.4)
for k,n,t in L['cards']:
    p1=Paragraph('▓&nbsp;'+n,nameS);p2=Paragraph(t,txtS)
    w1,h1=p1.wrap(tw,200);w2,h2=p2.wrap(tw,200);hh=max(h1+h2+1.5,IW*1.25)
    if y-hh<M or k=='cumi':
        foot();c.showPage();y=H-M-6
    c.drawImage(f'{D}/img/{k}.png',M,y-hh+(hh-IW*1.25)/2,IW,IW*1.25,mask='auto',preserveAspectRatio=True)
    p1.drawOn(c,tx,y-h1);p2.drawOn(c,tx,y-h1-1.5-h2)
    y-=hh+7
foot();print(LANG,'pages',c.getPageNumber())
c.showPage();c.save()
