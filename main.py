import os
if os.path.exists('excuse.txt'):
    print(open('excuse.txt').read().strip())
from PIL import Image, ImageDraw
W=H=1024
img=Image.new('RGB',(W,H),(245,238,225)); d=ImageDraw.Draw(img)
# sofa torn
d.rounded_rectangle([150,420,874,780],60,fill=(120,150,190))
d.rounded_rectangle([120,560,904,800],60,fill=(100,130,170))
d.polygon([(300,500),(430,560),(340,640),(470,600),(380,700),(280,620)],fill=(250,245,230))
for x,y in [(350,580),(420,630),(300,660)]: d.ellipse([x,y,x+70,y+40],fill=(255,255,255))
# cat innocent
d.ellipse([560,300,860,620],fill=(240,170,90))
d.polygon([(590,340),(630,220),(690,320)],fill=(240,170,90))
d.polygon([(760,320),(820,220),(850,350)],fill=(240,170,90))
d.ellipse([640,420,690,470],fill='white'); d.ellipse([740,420,790,470],fill='white')
d.ellipse([658,438,674,454],fill='black'); d.ellipse([758,438,774,454],fill='black')
d.arc([680,480,760,560],0,180,fill='black',width=6)
d.ellipse([700,480,740,510],fill=(230,120,130))
# raised paw with stuffing
d.line([(600,560),(470,420)],fill=(240,170,90),width=55)
d.ellipse([420,360,530,470],fill=(240,170,90))
for x,y in [(440,380),(480,400),(455,425)]: d.ellipse([x,y,x+45,y+28],fill='white')
img.save('cat.png'); print('cat.png saved')
