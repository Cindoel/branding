import sys
K='/home/user/branding/.claude/skills/carousel-gravel'
sys.path.insert(0,K+'/scripts'); from gravel_lib import build, load_gpx
R=load_gpx('/tmp/claude-0/s/949370722195/scratchpad/gpx/ride.gpx')
S=[
 dict(bg='IMG_4997.jpg',pos='50% 60%',
      route=dict(points=R,x=110,y=470,w=860,h=290,rot=-20),
      html='<div class="big" style="position:absolute;left:0;width:1080px;top:170px;text-align:center;font-size:190px">SENIN</div>'
           '<div class="big" style="position:absolute;left:0;width:1080px;top:370px;text-align:center;font-size:58px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">21/12/2026</div>'
           '<div style="position:absolute;left:110px;top:800px;width:880px;display:flex;flex-wrap:wrap;row-gap:24px"><div class="big" style="width:430px;font-size:40px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">JARAK<br><span style="color:#C8F031;font-size:80px">49,6 KM</span></div><div class="big" style="width:430px;font-size:40px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">WAKTU GERAK<br><span style="color:#C8F031;font-size:80px">3J 9M</span></div><div class="big" style="width:430px;font-size:40px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">AVG SPEED<br><span style="color:#C8F031;font-size:80px">15,7 KM/J</span></div><div class="big" style="width:430px;font-size:40px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">AVG HR<br><span style="color:#C8F031;font-size:80px">116 BPM</span></div></div>'),
 dict(bg='T4945.jpg',pos='50% 65%',tag='KM 9 · CIMAHI',title='HUJAN',size=200,desc='Baru jalan, langsung hujan.<br>TOTO neduh dulu.',
      photos=[dict(src='IMG_4947.jpg',x=740,y=740,w=260,h=350,rot=5)],icons=[('drops',930,180,.9)]),
 dict(bg='IMG_4951.jpg',pos='50% 50%',tag='ABIS NEDUH',title='GAS LAGI',size=180,desc='Jalanan masih basah.',icons=[('star',930,600,.7)]),
 dict(bg='H.jpg',pos='50% 45%',tag='CIMINDI',title='BANJIR',size=200,desc='Jalanan jadi sungai.<br>Jadi wisata air.',
      photos=[dict(src='I.jpg',x=600,y=600,w=340,h=430,rot=-5)]),
 dict(bg='IMG_4996.jpg',pos='50% 70%',tag='KM 28,12',title='TOTO',size=230,desc='Berhenti dulu,<br>ada kereta lewat.',icons=[('star',940,240,.7)]),
 dict(bg='IMG_4996.jpg',pos='50% 50%',blur=True,tag='SAMPE LAGI DI PADALARANG',title='50 KILO<br>BULAT',size=170,
      title2='BESOK GOWES<br>KEMANA?',size2=110,desc='Tulis di komen.<br>Siapa tau kita nyasar bareng.',top=150,icons=[('flag',920,980,.8)]),
]
print(build(S,'carousel.html',fonts_dir=K+'/fonts'))
