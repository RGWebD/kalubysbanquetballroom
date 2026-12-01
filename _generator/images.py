# Prepare WebP images. key: (source, crop box fraction or None, max width)
import os
from PIL import Image, ImageFilter
G='/workspace/lead10/gphotos/'; O='/workspace/lead10/oldimg/'
OUT='site/img'
PLAN={
 'hero-floor':(G+'g39.jpg',None),          # empty ballroom, draped ceiling, hardwood
 'ballroom-teal':(G+'g02.jpg',None),
 'ballroom-burgundy':(G+'g40.jpg',None),
 'ballroom-blue':(G+'g34.jpg',None),
 'reception-teal':(G+'g35.jpg',None),
 'ceremony-white':(G+'g29.jpg',None),
 'ceremony-peach':(G+'g14.jpg',None),
 'aisle':(G+'g28.jpg',None),
 'dancers':(G+'g36.jpg',None),
 'dance-floor':(G+'g31.jpg',None),
 'first-dance':(G+'g15.jpg',None),
 'mr-mrs':(G+'g07.jpg',None),
 'head-table':(G+'g08.jpg',None),
 'sweetheart':(G+'g05.jpg',None),
 'candy-buffet':(G+'g09.jpg',None),
 'place-setting':(G+'g10.jpg',None),
 'long-table':(G+'g11.jpg',None),
 'cake-blue':(G+'g13.jpg',None),
 'dessert-buffet':(G+'g16.jpg',None),
 'burgundy-setting':(G+'g17.jpg',None),
 'teal-table':(G+'g03.jpg',None),
 'buffet-pastries':(G+'g06.jpg',(0,0.45,1,1)),
 'catering-chef':(G+'g12.jpg',None),
 'catering-team':(G+'g18.jpg',None),
 'laser-floor':(O+'20140524_202624_LLS.jpg',None),
 'cake-pink':(O+'20140524_185149b.jpg',None),
}
os.makedirs(OUT,exist_ok=True)
for k,(src,crop) in PLAN.items():
    im=Image.open(src).convert('RGB')
    if crop:
        W,H=im.size; im=im.crop((int(crop[0]*W),int(crop[1]*H),int(crop[2]*W),int(crop[3]*H)))
    for w,suf in ((1800,''),(820,'-s')):
        c=im.copy()
        if c.width>w: c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS)
        c.save(f'{OUT}/{k}{suf}.webp','WEBP',quality=80,method=5)
    print(k,im.size)
