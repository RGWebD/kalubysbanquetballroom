import os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg
F='/workspace/lead10/fonts/'
def inst(fn,**ax):
    f=TTFont(F+fn)
    if 'fvar' in f: f=instancer.instantiateVariableFont(f,ax)
    return f
BOD=inst('BodoniModa%5Bopsz,wght%5D.ttf',opsz=18,wght=560)
BODI=inst('BodoniModa-Italic%5Bopsz,wght%5D.ttf',opsz=28,wght=600)
PIN=inst('PinyonScript-Regular.ttf')
def text_path(font,s,size,x=0,y=0,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; sc=size/upm
    pen=SVGPathPen(gs); cx=x; prev=None
    kern={}
    for ch in s:
        g=cmap.get(ord(ch))
        if g is None: cx+=size*0.3; continue
        tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        cx+=gs[g].width*sc+track
    return pen.getCommands(), cx-track-x
def bounds(font,s,size):
    d,w=text_path(font,s,size); return w
GOLD='#E2C38B'; INK='#0E1330'
def emblem(fg=GOLD,bg=INK,ring=True):
    kd,kw=text_path(BODI,'K',300,0,0)
    # center K: approximate advance; compute bounds
    gs=BODI.getGlyphSet(); bp=BoundsPen(gs); g=BODI.getBestCmap()[ord('K')]; gs[g].draw(bp)
    x0,y0,x1,y1=[v*300/BODI['head'].unitsPerEm for v in bp.bounds]
    tx=256-(x0+x1)/2; ty=256+(y0+y1)/2
    kd,_=text_path(BODI,'K',300,tx,ty)
    spark='M0,-34 C4,-6 6,-4 34,0 C6,4 4,6 0,34 C-4,6 -6,4 -34,0 C-6,-4 -4,-6 0,-34Z'
    s=f'<circle cx="256" cy="256" r="250" fill="{bg}"/>' if bg else ''
    if ring: s+=f'<circle cx="256" cy="256" r="226" fill="none" stroke="{fg}" stroke-width="10"/><circle cx="256" cy="256" r="206" fill="none" stroke="{fg}" stroke-width="3"/>'
    # parquet chevrons at bottom
    s+=f'<g fill="none" stroke="{fg}" stroke-width="5" opacity=".75"><path d="M178 424 l20 -14 l26 18 l26 -18 l26 18 l26 -18 l26 18 l26 -18 l26 18"/></g>'
    s+=f'<path d="{kd}" fill="{fg}"/>'
    s+=f'<path transform="translate(352 150)" d="{spark}" fill="{fg}"/>'
    return s
def emblem_svg(**k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{emblem(**k)}</svg>'
def wordmark(fg=GOLD,sub=None):
    sub=sub or fg
    nd,nw=text_path(PIN,"Kaluby's",150,0,0)
    sd,sw=text_path(BOD,'BANQUET BALLROOM',44,0,0,track=11)
    W=max(nw,sw)+20
    nd,_=text_path(PIN,"Kaluby's",150,(W-nw)/2,128)
    sd,_=text_path(BOD,'BANQUET BALLROOM',44,(W-sw)/2,212,track=11)
    rule=f'<path d="M{(W-sw)/2} 160 H{(W+sw)/2}" stroke="{sub}" stroke-width="2.5"/>'
    return W,230,f'<path d="{nd}" fill="{fg}"/>{rule}<path d="{sd}" fill="{sub}"/>'
def horiz(fg=GOLD,bg=INK,sub=None):
    W,H,wm=wordmark(fg,sub)
    sc=230/512
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(W+260)} 240"><g transform="translate(0 5) scale({sc})">{emblem(fg,bg)}</g><g transform="translate(255 0)">{wm}</g></svg>'
def stacked(fg=GOLD,bg=INK):
    W,H,wm=wordmark(fg)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(max(W,300))} 560"><g transform="translate({(max(W,300)-300)/2} 0) scale({300/512})">{emblem(fg,bg)}</g><g transform="translate({(max(W,300)-W)/2} 320)">{wm}</g></svg>'
os.makedirs('site/brand',exist_ok=True)
files={
 'logo-h-dark.svg':horiz(),                       # for dark backgrounds
 'logo-h-light.svg':horiz('#0E1330','#F7F0E1','#8A5A2B'),
 'logo-stacked.svg':stacked(),
 'emblem.svg':emblem_svg(),
 'emblem-mono.svg':emblem_svg(fg='#0E1330',bg=None),
}
for n,s in files.items(): open('site/brand/'+n,'w').write(s)
fav=emblem_svg()
for sz in (16,32,180,512):
    cairosvg.svg2png(bytestring=fav.encode(),write_to=f'site/brand/favicon-{sz}.png',output_width=sz,output_height=sz)
from PIL import Image
Image.open('site/brand/favicon-512.png').save('site/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
cairosvg.svg2png(bytestring=files['logo-h-dark.svg'].encode(),write_to='/workspace/lead10/logo_prev.png',output_width=1000,background_color='#0E1330')
print('ok')
