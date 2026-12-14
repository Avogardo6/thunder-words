from PIL import Image,ImageDraw,ImageFilter
import random
O='#24204d';Y='#ffda36'; W='#fffef9';P='#9788fa';B='#604ed0';S='#c5c5ff'
def ink(img,depth=1,offset=0):
 a=img.getchannel('A').filter(ImageFilter.MaxFilter(1+depth*2))
 out=Image.new('RGBA',img.size,O);out.putalpha(a)
 for i in range(offset,0,-1):out.alpha_composite(out,(0,i))
 out.alpha_composite(img)
 return out
def glyph(i):
 m=Image.new('L',(21,22));d=ImageDraw.Draw(m)
 def r(x,y,w,h=2):d.rectangle((x,y,x+w-1,y+h-1),255)
 def stair(x,y,v,n):
  for j in range(n): r(x+j*v,y+j,3)
 def mouth(x,y,w,h):
  r(x,y,w);r(x,y,2,h);r(x+w-2,y,2,h);r(x,y+h-2,w)
 if i<2:
  r(2,0,17);r(0,3,21);r(0,3,2,5);r(19,3,2,5);r(9,1,3,9)
  for x in [4,14]:
   for y in [6,9]:r(x,y,3,1)
  if i==0:
   mouth(2,11,17,10);r(9,12,3,9);r(3,15,14)
  else:
   r(0,11,6);r(3,12,2);r(1,14,5);stair(3,15,-1,4);r(0,19,3);stair(3,17,1,3);r(6,19,15)
   r(9,11,10);r(13,12,3,6);r(7,14,14);r(9,15,2,3);r(8,17,12,1)
 elif i in [2,3]:
  stair(1,0,1,4);r(0,7,5,3);r(2,7,3,13);stair(3,18,-1,1);r(4,16,2,3);r(5,15,2,2)
  if i==2:
   r(7,0,14,3);r(18,0,3,21);r(14,19,6);r(7,5,10);mouth(8,9,8,8)
  else:
   r(7,0,14);r(8,4,11);r(10,2,3,4);r(9,6,3,4);r(16,5,3,5);r(6,9,15);mouth(8,13,12,8)
 elif i==4:
  r(9,0,3,20);r(4,4,16,3);r(3,1,3,6);stair(3,6,-1,4);r(2,11,17,3);r(0,18,21,3)
 elif i==5:
  r(2,4,19,3);r(2,5,3,12);r(1,16,3,3);r(0,19,3)
  r(3,10,8);r(8,10,3,8);r(6,17,4)
  r(11,0,3,10);r(12,8,3,6);r(13,14,3,3);stair(14,16,1,4);r(19,16,2,5);stair(16,0,1,3)
  r(17,9,3,4);stair(16,12,-1,8);r(8,20,3,1)
 else:
  for x in [1,12]:
   for y in [0,14]:mouth(x,y,8,7)
  r(0,9,21);r(9,7,3,4);r(15,7,3,2)
  for j in range(3):
   r(8-j*3,10+j,4);r(10+j*3,10+j,4)
 return m
title=Image.new('RGBA',(169,31))
for i in range(7):
 a=glyph(i);f=Image.new("RGBA",a.size,Y if i<2 else W)
 ImageDraw.Draw(f).rectangle([0,17,20,21],fill='#ffa62c' if i<2 else '#c5c9ff')
 title.paste(f,(2+i*24,2),a)
title=ink(title,2,2)
title.save('work/title.png')
def sprite(kind):
 m=Image.new('RGBA',(48,44));d=ImageDraw.Draw(m)
 def r(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),c)
 def oval(x,y,w,h,c):d.ellipse((x,y,x+w-1,y+h-1),c)
 if kind=='cloud':
  for x,y,w,h in [(3,15,17,16),(8,8,15,17),(15,4,20,21),(26,10,14,17),(32,17,13,14)]:
   oval(x,y,w,h,B)
  r(10,23,30,8,B)
  for x,y,w,h in [(3,15,17,13),(8,8,15,17),(15,4,20,19),(26,10,14,16),(32,17,13,10)]:oval(x,y,w,h,P)
  r(10,18,28,10,P)
  for x,y,w,h in [(6,17,4,2),(10,12,3,3),(12,10,6,2),(18,8,4,2),(21,6,8,2),(28,8,3,2),(35,14,2,2)]:r(x,y,w,h,S)
  for x in [11,31]:r(x,23,5,2,'#ff8dac')
  for i in range(4):
   r(12+i*2,15+i,2,2,O);r(33-i*2,15+i,2,2,O)
  for x in [16,28]:r(x,18,3,4,O)
  r(21,23,2,2,O);r(25,23,2,2,O);r(23,22,2,2,O)
  m=ink(m)
  for x,y in [(8,26),(25,27)]:
   bolt=Image.new('RGBA',(17,18));bd=ImageDraw.Draw(bolt)
   bd.polygon([(7,2),(13,2),(9,7),(14,7),(3,15),(6,10),(2,10)],Y);bd.line([(8,3),(10,3)],W)
   m.alpha_composite(ink(bolt),(x,y))
 return m
sprite('cloud').save('work/cloud.png')
# Layered banks of pixel clouds. Work in logical sky pixels.
random.seed(23)
w,h=480,288
sky=Image.new('RGB',(w,h))
d=ImageDraw.Draw(sky)
for y in range(h):
 t=round(min(1,y/245)*24)/24
 d.line((0,y,w,y),tuple(int(a+(b-a)*t) for a,b in zip((135,163,255),(219,242,255))))
for k in range(85):
 x=random.randrange(w);y=random.randrange(12,245)
 d.rectangle((x,y,x+random.randint(0,1),y+1),'#ddedff')
def bank(x,y,rx,ry,seed,colors):
 rng=random.Random(seed)
 lobes=[(-.82,.14,.19),(-.61,-.09,.26),(-.25,-.34,.32),(.04,-.53,.44),(.38,-.15,.32),(.67,.02,.22),(.85,.20,.145)]
 if seed%2:lobes=[(-a,b,c) for a,b,c in lobes]
 shapes=[(x+rx*a,y+ry*b,rx*c,ry*c*1.26) for a,b,c in lobes]
 for delta,c in [(0,colors[0]),(-ry*.13,colors[1]),(-ry*.32,colors[2])]:
  for a,b,l,m in shapes:
   d.ellipse((round(a-l),round(b-m+delta),round(a+l),round(b+m+delta)),c)
  d.rectangle((x-rx*.8,y-ry*.1+delta,x+rx*.8,y+ry*.32+delta),c)
 for i in range(14):
  u=rng.randrange(x-rx,x+rx);v=rng.randint(y+int(ry*.38),y+int(ry*.53))
  d.line((u,v,u+rng.randint(2,rx//4),v),colors[i%2],1)
far=['#b1caff','#ccdeff','#e1efff']; mid=['#a3b4fb','#c5daff','#fcffff']
for coords in [(16,55,54,20,6),(119,17,19,6,8),(460,89,68,24,1),(391,31,24,9,3),(78,123,20,7,7),(378,152,27,10,2)]:bank(*coords,far)
for coords in [(0,149,61,26,4),(481,175,80,31,8),(82,242,87,39,3),(390,242,89,45,5),(235,292,141,54,2)]:bank(*coords,far)
for coords in [(-12,215,100,60,2),(454,253,114,63,7),(61,287,105,47,8),(325,308,120,44,2)]:bank(*coords,mid)
for coords in [(-14,281,117,52,3),(484,309,106,56,8)]:bank(*coords,['#c4d4ff','#e1efff','#ffffff'])
sky.save('work/sky.png')
mobile=Image.new('RGB',(162,288))
mobile.paste(sky.crop((155,0,317,288)))
d=ImageDraw.Draw(mobile)
for cfg in [(-4,30,33,12,1),(166,56,23,9,6),(150,14,15,6,6),(-1,151,26,14,3),(158,243,37,15,4)]:bank(*cfg,far)
for cfg in [(0,275,55,25,3),(145,294,68,33,5),(42,295,51,18,4)]:bank(*cfg,mid)
mobile.save('work/mobile.png')
app=Image.new('RGB',(192,192),'#b6d4ff')
cloud=sprite('cloud').resize((192,176),0);app.paste(cloud,(0,8),cloud)
app.save('work/icon.png')
