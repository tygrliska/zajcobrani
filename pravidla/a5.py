from reportlab.lib.pagesizes import A5
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, Spacer, Image, Table, TableStyle, KeepInFrame
from reportlab.lib.styles import ParagraphStyle
pdfmetrics.registerFont(TTFont('M','/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Mr','/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf'))
import sys
LANG=sys.argv[1]
W,H=A5;M=26
FS=9.9;LD=12.2
body=ParagraphStyle('b',fontName='Mr',fontSize=8.4,leading=9.9,spaceAfter=4,leftIndent=11,firstLineIndent=-11)
sub=ParagraphStyle('s',parent=body,fontName='Mr',leftIndent=11,firstLineIndent=0,spaceAfter=2)
import re
def B(t):
    m=re.match(r'<u>(.*?)</u> (.*)',t)
    if m:t='<font name="M" size="10">'+m.group(1)+'</font><br/>'+m.group(2)
    return Paragraph('<font name="M">▓</font>&nbsp;'+t,body)

import os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);from texty import T
L=T[LANG];out=D+'/../release/'+L['out']
c=canvas.Canvas(out,pagesize=A5);c.setTitle(L['title']);c.setAuthor('Tygr Liška')
c.setFont('M',31);c.drawString(M,H-M-26,'ZAJCOBRANÍ')
c.drawImage(D+'/img/qr.png',W-M-50,H-M-50,50,50)
c.setFont('M',11);c.drawString(M,H-M-42,L['ver'])
st=ParagraphStyle('t',fontName='M',fontSize=10.5,leading=13)
f=Frame(M,M,W-2*M,H-2*M-56,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
bul=ParagraphStyle('bu',parent=body,leftIndent=22,firstLineIndent=-9,spaceAfter=2)
def BL(t):return Paragraph('•&nbsp;'+t,bul)
S=[Paragraph(L['intro'],st),Spacer(1,7),
Paragraph('<font name="M">▓</font>&nbsp;<font name="M" size="10">'+L['prep']+'</font>',ParagraphStyle('h',parent=body,spaceAfter=2))]
S+=[BL(t) for t in L['p1']]
S+=[Paragraph('•&nbsp;'+L['p2'],ParagraphStyle('bl',parent=bul,spaceAfter=5))]
S+=[B(t) for t in L['rules']]
f.addFromList(S,c)
if S:print('page1 overflow',len(S))
c.showPage()
c.setFont('M',11);c.drawString(M,H-M-8,L['set'])
y=H-M-28;IW=44;tx=M+IW+16;tw=W-M-tx
nameS=ParagraphStyle('n',fontName='M',fontSize=10.5,leading=12.5,spaceAfter=2)
txtS=ParagraphStyle('x',fontName='Mr',fontSize=9.3,leading=11.2)
for k,n,t in L['cards']:
    p1=Paragraph('▓&nbsp;'+n,nameS);p2=Paragraph(t,txtS)
    w1,h1=p1.wrap(tw,200);w2,h2=p2.wrap(tw,200);hh=max(h1+h2+1.5,IW*1.25)
    c.drawImage(f'{D}/img/{k}.png',M,y-hh+(hh-IW*1.25)/2,IW,IW*1.25,mask='auto',preserveAspectRatio=True)
    p1.drawOn(c,tx,y-h1);p2.drawOn(c,tx,y-h1-1.5-h2)
    y-=hh+9
c.setFont('Mr',8);c.drawRightString(W-M,M-8,'ZAJCOBRANÍ  1.0');print(LANG,'bottom y',round(y),'min',M)
c.showPage();c.save()
