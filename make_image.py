from PIL import Image, ImageDraw, ImageFont
W,H=1600,900
img=Image.new('RGB',(W,H),(8,20,16)); d=ImageDraw.Draw(img)
for i in range(9):
    x=120+i*170; d.line([(x,760),(x,180)],fill=(24,60,45),width=2)
pts=[(120,700),(350,620),(560,650),(780,470),(1000,520),(1220,330),(1460,190)]
d.line(pts,fill=(0,230,140),width=14,joint='curve')
for x,y in pts: d.ellipse([x-16,y-16,x+16,y+16],fill=(190,255,220))
d.polygon([(1460,190),(1390,205),(1445,260)],fill=(0,230,140))
try:
    big=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',110)
    med=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',54)
    small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',40)
except: big=med=small=ImageFont.load_default()
d.text((110,70),'EARLY BULLS',font=big,fill=(255,255,255))
d.text((110,195),'GET IN FIRST',font=big,fill=(0,230,140))
d.text((115,800),'GoBull.ai waitlist  ·  gobull.ai',font=med,fill=(255,255,255))
img.save('gobull-waitlist.jpg',quality=90)
print('saved')
