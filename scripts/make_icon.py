from PIL import Image, ImageDraw
# Draws .claude-plugin/icon.png. Needs Pillow: python3 scripts/make_icon.py .claude-plugin/icon.png 1024
import math, sys
S=4096; OUT=int(sys.argv[2]) if len(sys.argv)>2 else 1024
img=Image.new('RGBA',(S,S),(0,0,0,0))
# gradient background
top=(79,70,229); bot=(30,27,75)
grad=Image.new('RGBA',(S,S))
gd=ImageDraw.Draw(grad)
for y in range(S):
    t=y/(S-1); c=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3))+(255,)
    gd.line([(0,y),(S,y)],fill=c)
mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.22),fill=255)
img.paste(grad,(0,0),mask)
d=ImageDraw.Draw(img)
# speech bubble
bx0,by0,bx1,by1=int(S*0.16),int(S*0.18),int(S*0.84),int(S*0.68)
white=(255,255,255,255)
d.rounded_rectangle([bx0,by0,bx1,by1],radius=int(S*0.12),fill=white)
d.polygon([(int(S*0.26),by1-int(S*0.06)),(int(S*0.44),by1-int(S*0.02)),(int(S*0.24),int(S*0.82))],fill=white)
# growth line: arrow tip at T, line stops at the arrow base so nothing pokes through
ink=(67,56,202,255); w=int(S*0.06)
pts=[(int(S*0.29),int(S*0.55)),(int(S*0.42),int(S*0.44)),(int(S*0.52),int(S*0.51))]
T=(int(S*0.71),int(S*0.30))
ang=math.atan2(T[1]-pts[-1][1],T[0]-pts[-1][0]); L=int(S*0.17); spread=math.radians(30)
base=(T[0]-L*0.75*math.cos(ang), T[1]-L*0.75*math.sin(ang))
line=pts+[base]
d.line(line,fill=ink,width=w,joint='curve')
r=w//2
for p in pts: d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=ink)
a=(T[0]-L*math.cos(ang-spread), T[1]-L*math.sin(ang-spread))
b=(T[0]-L*math.cos(ang+spread), T[1]-L*math.sin(ang+spread))
d.polygon([T,a,b],fill=ink)
img.resize((OUT,OUT),Image.LANCZOS).save(sys.argv[1],optimize=True)
