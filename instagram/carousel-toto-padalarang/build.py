import sys
K='/home/user/branding/.claude/skills/carousel-gravel'
sys.path.insert(0,K+'/scripts'); from gravel_lib import build
S=[
 dict(bg='M.jpg',pos='50% 40%',tag='GRAVEL · BANDUNG BARAT',title='50 KM',size=250,title2='BARENG TOTO',size2=110,
      desc='Padalarang – Bandung,<br>balik lagi.',swipe=True,icons=[('sun',930,560,.8)]),
 dict(bg='B.jpg',pos='50% 60%',tag='KM 7,18 · GADOBANGKONG',title='AMUNISI',size=170,
      desc='Botol masih kosong.<br>Beli amunisi buat fueling.',
      cuts=[dict(src='choc.png',x=80,y=640,w=500,rot=-8),dict(src='bottle.png',x=640,y=560,w=250,rot=7)],
      icons=[('bolt',960,470,.7)]),
 dict(bg='D.jpg',pos='50% 50%',tag='KM 9 · CIMAHI',title='HUJAN',size=200,desc='Baru jalan, langsung hujan.<br>Neduh dulu.',
      photos=[dict(src='C.jpg',x=560,y=640,w=380,h=480,rot=5)],icons=[('drops',930,180,.9)]),
 dict(bg='H.jpg',pos='50% 45%',tag='CIMINDI',title='BANJIR',size=200,desc='Jalanan jadi sungai.<br>Jadi wisata air.',
      photos=[dict(src='I.jpg',x=600,y=700,w=340,h=430,rot=-5)],icons=[('star',140,1080,.7)]),
 dict(bg='J.jpg',pos='50% 50%',tag='KENA KAWAT',title='BAN<br>BOCOR',size=190,desc='Untung bengkelnya deket.',
      photos=[dict(src='K.jpg',x=560,y=690,w=360,h=440,rot=4)],
      stickers=[dict(text='−65 RIBU · BAN DALEM',x=110,y=900,rot=-5,style='red',size=46)],icons=[('bolt',950,260,.7)]),
 dict(bg='A.jpg',pos='50% 70%',tag='KM 28,12',title='TOTO',size=230,desc='Berhenti dulu,<br>ada kereta lewat.',icons=[('star',940,240,.7)]),
 dict(bg='N.jpg',pos='50% 40%',blur=True,tag='SAMPE LAGI DI PADALARANG',title='50 KILO<br>BULAT',size=170,
      title2='BESOK GOWES<br>KEMANA?',size2=110,desc='Tulis di komen.<br>Siapa tau kita nyasar bareng.',top=150,icons=[('flag',920,980,.8)]),
]
n=build(S,'carousel.html',fonts_dir=K+'/fonts'); print(n)
