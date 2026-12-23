import sys
K='/home/user/branding/.claude/skills/carousel-gravel'
sys.path.insert(0,K+'/scripts'); from gravel_lib import build
S=[
 dict(bg='IMG_4996.jpg',pos='50% 60%',tag='GRAVEL · BANDUNG BARAT',title='50 KM',size=250,title2='BARENG TOTO',size2=110,
      desc='Padalarang – Bandung,<br>balik lagi.',swipe=True,icons=[('sun',930,620,.8)]),
 dict(bg='CF91.jpg',pos='50% 60%',tag='KM 7,18 · GADOBANGKONG',title='AMUNISI',size=170,
      desc='Botol masih kosong.<br>Beli amunisi buat fueling.',icons=[('bolt',950,560,.7)]),
 dict(bg='IMG_4947.jpg',pos='50% 50%',tag='KM 9 · CIMAHI',title='HUJAN',size=200,desc='Baru jalan, langsung hujan.<br>Neduh dulu.',
      photos=[dict(src='IMG_4949.jpg',x=580,y=640,w=360,h=480,rot=5)],icons=[('drops',930,180,.9)]),
 dict(bg='IMG_4951.jpg',pos='50% 50%',tag='ABIS NEDUH',title='GAS LAGI',size=180,desc='Jalanan masih basah.',icons=[('star',930,600,.7)]),
 dict(bg='H.jpg',pos='50% 45%',tag='CIMINDI',title='BANJIR',size=200,desc='Jalanan jadi sungai.<br>Jadi wisata air.',
      photos=[dict(src='I.jpg',x=600,y=560,w=340,h=430,rot=-5)],
      stickers=[dict(text='ABIS ITU BAN KENA KAWAT',x=90,y=1010,rot=-4,style='white',size=40),
                dict(text='−65 RIBU · BAN DALEM',x=330,y=1095,rot=3,style='red',size=40)]),
 dict(bg='IMG_4997.jpg',pos='50% 70%',tag='KM 28,12',title='TOTO',size=230,desc='Berhenti dulu,<br>ada kereta lewat.',icons=[('star',940,240,.7)]),
 dict(bg='IMG_4996.jpg',pos='50% 50%',blur=True,tag='SAMPE LAGI DI PADALARANG',title='50 KILO<br>BULAT',size=170,
      title2='BESOK GOWES<br>KEMANA?',size2=110,desc='Tulis di komen.<br>Siapa tau kita nyasar bareng.',top=150,icons=[('flag',920,980,.8)]),
]
print(build(S,'carousel.html',fonts_dir=K+'/fonts'))
