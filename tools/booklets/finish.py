"""Makes the finished booklet smaller, and a picture of its pages to proofread.
usage: finish.py in.pdf out.pdf pages.png [columns] [dpi]"""
import sys, os, pymupdf
from PIL import Image
src,out,sheet=sys.argv[1:4]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 2; dpi=int(sys.argv[5]) if len(sys.argv)>5 else 80
d=pymupdf.open(src); d.rewrite_images(dpi_threshold=230,dpi_target=200,quality=88); d.save(out,garbage=4,deflate=True,use_objstms=1); d.close()
I=[]
for p in pymupdf.open(out): m=p.get_pixmap(dpi=dpi); I.append(Image.frombytes("RGB",(m.width,m.height),m.samples))
w,h=I[0].size; s=Image.new("RGB",(cols*(w+6),-(-len(I)//cols)*(h+6)))
for k,i in enumerate(I): s.paste(i,((k%cols)*(w+6),(k//cols)*(h+6)))
s.save(sheet); print(len(I),"pages",os.path.getsize(out),"bytes")
