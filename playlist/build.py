import math, re, sys
import os; root=os.path.dirname(os.path.abspath(__file__))+'/../'
s06=open(root+'songs/06-hunted-in-duskwood/cover.svg').read()
s04=open(root+'songs/04-heave-ho-vancleef/cover.svg').read()
s05=open(root+'songs/05-three-against-the-light/cover.svg').read()
def inner(src, start, end_marker):
    i=src.index(start); j=src.index(end_marker,i); return src[i:j]
# boss bodies (inner content of their translate groups)
stitches=inner(s06,'<path fill="#0a1415" d="\n      M-40 40','  </g></g>')
vancleef=inner(s04,'      <!-- coat flaring -->','    </g>\n    <!-- hull -->')
paladin=inner(s05,'    <!-- smoke wisps rising','  </g></g>')
stitches=stitches.replace('url(#eyeglow)','url(#greenglow)')
paladin=paladin.replace('url(#eyeglow)','url(#goldglow)')
vancleef=vancleef.replace('url(#eyeglow)','url(#redglow)')

cx,cy=500,610
rays=[]
n=36
for k in range(n):
    a0=2*math.pi*k/n; a1=a0+2*math.pi/n*0.45
    R=700
    rays.append(f'<path d="M{cx} {cy} L{cx+R*math.cos(a0):.0f} {cy+R*math.sin(a0):.0f} L{cx+R*math.cos(a1):.0f} {cy+R*math.sin(a1):.0f} Z"/>')
speed=[]
import random; random.seed(3)
for k in range(70):
    a=random.uniform(0,2*math.pi); r0=random.uniform(150,260); r1=r0+random.uniform(60,160)
    w=random.uniform(0.6,1.8)
    speed.append(f'<path d="M{cx+r0*math.cos(a):.0f} {cy+r0*math.sin(a):.0f} L{cx+r1*math.cos(a):.0f} {cy+r1*math.sin(a):.0f}" stroke-width="{w:.1f}"/>')
def star(x,y,r,col,op=1):
    q=r*0.22
    return f'<path fill="{col}" opacity="{op}" d="M{x} {y-r} L{x+q} {y-q} L{x+r} {y} L{x+q} {y+q} L{x} {y+r} L{x-q} {y+q} L{x-r} {y} L{x-q} {y-q} Z"/>'
sparkles=''.join([star(*a) for a in [(300,520,9,'#fff3c8',.9),(690,480,7,'#fff3c8',.8),(410,600,6,'#ffd6f0',.8),(610,600,8,'#fff3c8',.9),(250,640,5,'#ffd6f0',.7),(760,560,6,'#fff3c8',.8),(860,640,5,'#cfe8ff',.8),(130,560,5,'#fff3c8',.6),(560,690,4,'#fff',.8),(370,700,4,'#fff',.7)]])
embers=''.join(f'<circle cx="{random.uniform(60,940):.0f}" cy="{random.uniform(560,940):.0f}" r="{random.uniform(1,2.6):.1f}" opacity="{random.uniform(.4,.9):.2f}"/>' for _ in range(45))

tpl=open(sys.argv[1]).read()
out=(tpl.replace('<!--RAYS-->','\n'.join(rays)).replace('<!--SPEED-->','\n'.join(speed))
     .replace('<!--STITCHES-->',stitches).replace('<!--VANCLEEF-->',vancleef).replace('<!--PALADIN-->',paladin)
     .replace('<!--SPARKLES-->',sparkles).replace('<!--EMBERS-->',embers))
open(sys.argv[2],'w').write(out)
