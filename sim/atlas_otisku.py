# otisky z tiskových listů -> dva atlasy 8x4 (líce 200x280, ruby 128x128), jen alfa
import json,re
from PIL import Image,ImageOps
src=open('build.py').read().split("def place(")[0].split("CW,CH=")[0]
exec(src.replace("pdfmetrics.registerFont","(lambda *a:0)"))
def img(t,f):
    im=Image.open(f).convert('L')
    if t=='T':im=im.rotate(-90,expand=True,fillcolor=255)
    return im.point(lambda v:int(min(255,max(0,(v-40)*255/110))))
def cell(im,w,h,m):
    bb=im.point(lambda v:255 if v<110 else 0).getbbox();im=im.crop(bb);k=min((w-2*m)/im.width,(h-2*m)/im.height)
    im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);o=Image.new('L',(w,h),255);o.paste(im,((w-im.width)//2,(h-im.height)//2));return ImageOps.invert(o)
def atlas(L,w,h,m,out):
    A=Image.new('L',(w*8,h*4),0)
    for i,(t,f) in enumerate(L):A.paste(cell(img(t,'cells/'+f.split('/')[-1]),w,h,m),(i%8*w,i//8*h))
    A=A.point(lambda v:round(v/85)*85)
    z=Image.new('L',A.size,0);Image.merge('RGBA',(z,z,z,A)).save(out,lossless=True,quality=100,method=6,exact=False)
D='/home/claude/zajcobrani-git/src/img/'
atlas([(t,f) for t in 'PLDSCTZ' for f in sel[t]],200,280,6,D+'lice.webp')
atlas([('A',b['f']) for s in backs for b in s],128,128,4,D+'ruby.webp')
