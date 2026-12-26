"""Makes the finished booklet smaller, and a picture of its pages to proofread.
usage: finish.py in.pdf out.pdf pages.png [columns] [dpi]"""
import io, sys, os, pymupdf
from PIL import Image
src,out,sheet=sys.argv[1:4]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 2; dpi=int(sys.argv[5]) if len(sys.argv)>5 else 80
SHARP=220   # dots per inch in print
d=pymupdf.open(src); size={}; mask={}
# The same icon is used on many pages. Find its biggest printed size first, then shrink it once.
# (pymupdf's rewrite_images shrinks a shared picture again on every page, which made icons blurry.)
for p in d:
    for i in p.get_images(full=True): mask[i[0]]=i[1]
    for i in p.get_image_info(xrefs=True): x0,y0,x1,y1=i["bbox"]; size[i["xref"]]=max(size.get(i["xref"],0),(x1-x0)/72*SHARP)
def put(xref,im,**save):
    b=io.BytesIO(); im.save(b,"JPEG",**save); d.update_stream(xref,b.getvalue(),compress=False)
    for k,v in (("Filter","/DCTDecode"),("DecodeParms","null"),("ColorSpace","/DeviceRGB" if im.mode=="RGB" else "/DeviceGray"),("BitsPerComponent","8"),("Width",str(im.width)),("Height",str(im.height))): d.xref_set_key(xref,k,v)
def get(xref,mode):
    m=pymupdf.Pixmap(d,xref); return Image.frombytes(mode,(m.width,m.height),m.samples)
for x,w in size.items():
    a=get(x,"RGB"); k=min(1,w/a.width); wh=(max(1,round(a.width*k)),max(1,round(a.height*k)))
    put(x,a.resize(wh,Image.LANCZOS) if k<1 else a,quality=88,subsampling=0)
    if mask[x]:
        s=get(mask[x],"L"); put(mask[x],s.resize(wh,Image.LANCZOS) if k<1 else s,quality=92)
d.save(out,garbage=4,deflate=True,use_objstms=1); d.close()
I=[]
for p in pymupdf.open(out): m=p.get_pixmap(dpi=dpi); I.append(Image.frombytes("RGB",(m.width,m.height),m.samples))
w,h=I[0].size; s=Image.new("RGB",(cols*(w+6),-(-len(I)//cols)*(h+6)))
for k,i in enumerate(I): s.paste(i,((k%cols)*(w+6),(k//cols)*(h+6)))
s.save(sheet); print(len(I),"pages",os.path.getsize(out),"bytes")
