from pathlib import Path
from html import escape
import subprocess
P=Path('assets');P.mkdir(exist_ok=True)
def svg(w,h,inner): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
def S(name,w,h,body): (Path('design')/f'{name}.svg').write_text(svg(w,h,body))
def r(x,y,w,h,rr,c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rr}" fill="{c}"/>'
def t(x,y,txt,size,c,b=500,tracking=0): return f'<text x="{x}" y="{y}" font-family="Inter,DejaVu Sans" font-size="{size}" font-weight="{b}" letter-spacing="{tracking}" fill="{c}">{escape(txt)}</text>'
def path(d,c): return f'<path d="{d}" fill="{c}"/>'
def line(d,c,w=5): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def dot(x,y,s,c): return f'<circle cx="{x}" cy="{y}" r="{s}" fill="{c}"/>'
ink='#221b2e'; cream='#fff4f1'; lil='#dcc7ff'; pink='#ffb7cd'; lime='#dbebac'; blue='#bddefa'; peach='#ffd6a9'; mint='#bcebd7'
def mark(): return (path('M42 14H83C96 14 106 26 104 39C102 48 94 52 87 58C78 66 77 76 74 94C72 107 61 114 47 114H38C22 114 12 103 12 87V44C12 28 25 14 42 14Z',lil)+path('M97 63C107 63 116 71 116 81V91C116 104 107 114 94 114H86C82 114 79 110 81 105C85 96 87 87 87 79C88 70 91 63 97 63Z',mint)+line('M39 52L29 62L39 72M49 73H63',ink,6))
S('avatar',640,640,r(0,0,640,640,0,ink)+dot(320,320,246,'#302543')+f'<g transform="translate(96 96) scale(3.5)">{mark()}</g>')
hero=r(0,0,840,278,32,'#21192e')+path('M595 0H808Q840 0 840 32V246Q840 278 808 278H642C613 278 591 256 591 226V188C591 144 524 158 524 101V66C524 30 556 0 595 0Z','#382952')+path('M755 0H808Q840 0 840 32V246Q840 278 808 278H781C751 278 723 255 723 224V190C723 153 767 140 767 100C767 72 746 60 746 30C746 19 749 8 755 0Z','#482f64')+f'<g transform="translate(568 46) scale(1.40)">{mark()}</g>'
hero+=t(40,54,'ЛАБОРАТОРИЯ РАБОЧЕГО СТОЛА',15,lil,700,2)+t(37,131,'Kostr2007',72,cream,750,-3)+t(41,174,'От загрузки до курсора',26,'#e6d8f6',550,-.4)
for x,w,l,c in [(40,97,'NixOS',lil),(146,134,'Material You',pink),(289,98,'Forma',mint)]:
    hero+=r(x,208,w,34,17,c)+t(x+15,230,l,15,ink,700)
hero+=dot(790,220,3,lil)+dot(803,220,3,lil)+dot(816,220,3,lil)
S('cover',840,278,hero)
cards=[
('wallpaper','01 / ОБОИ','Wallpaper MY','Пейзаж задаёт палитру',lime,'M0 102C35 89 53 24 95 36S149 105 185 70S228 11 270 24V112H0Z','M0 104C58 43 90 84 127 79S211 20 270 65V112H0Z'),
('rofi','02 / ЛАУНЧЕР','Rofi MY','Пружинный поиск',lil,'',''),
('kitty','03 / ТЕРМИНАЛ','Kitty MY','Вкладки живут в цвете',blue,'',''),
('grub','04 / ЗАГРУЗКА','Grub MY','Один стиль с включения',peach,'',''),
('terminal','05 / ПАЛИТРА','Terminal MY','Общий цвет для shell',pink,'',''),
('forge','06 / ЗВУК','ForgeSound','Лаборатория звука',mint,'','')]
for key,kicker,name,desc,col,p1,p2 in cards:
    body=r(0,0,270,175,25,col)+t(15,21,kicker,11,ink,750,1.3)+t(15,138,name,23,ink,750,-.5)+t(15,158,desc,13,ink,550)+line('M239 138l10-10m-9 0h9v9',ink,2)
    if key=='wallpaper':
        art=r(0,0,242,80,12,'#293331')+dot(192,24,16,'#f8eab2')+f'<g transform="scale(.9 .71)">{path(p1,"#517351")}{path(p2,"#a4bf78")}</g>'
    elif key=='rofi': art=r(0,0,242,80,12,'#443562')+r(35,12,172,56,18,'#21192e')+r(48,21,145,14,7,lil)+line('M61 27l3 3m-7-5a3 3 0 1 1 6 0a3 3 0 1 1-6 0',ink,1.4)+r(48,41,95,8,4,'#a695bd')+r(48,54, 70,6,3,'#635177')
    elif key=='kitty': art=r(0,0,242,80,12,'#193247')+r(28,11,186,59,13,'#0e202e')+r(36,18,65,11,5,blue)+r(107,18,41,11,5,'#506c80')+line('M45 42l6 5-6 5m13 0h16',mint,2.6)+r(81,46,16,6,3,'#e9b5ed')+r(104,46,42,6,3,'#506c80')
    elif key=='grub': art=r(0,0,242,80,12,'#4e342e')+dot(121,33,23,'#714b3d')+dot(121,33,15,peach)+line('M114 34l5 5 9-11','#4e342e',2.4)+r(94,59,54,4,2,'#947064')+r(94,59,33,4,2,peach)
    elif key=='terminal': art=r(0,0,242,80,12,'#482335')+''.join(r(28+i*40,18,34,44,12,c) for i,c in enumerate([pink,lil,blue,mint,lime]))
    else: art=r(0,0,242,80,12,'#203d36')+''.join(r(24+i*12,40-h/2,4,h,2,mint if i%3 else '#7cba9e') for i,h in enumerate([10,14,24,46,34,18,10,26,48,57,38,19,10,24,38,24,12]))
    body+=f'<svg x="14" y="34" width="242" height="80" overflow="hidden"><defs><clipPath id="crop"><rect width="242" height="80" rx="12"/></clipPath></defs><g clip-path="url(#crop)">{art}</g></svg>'
    S(key,270,175,body)
for f in Path('design').glob('*.svg'):
    scale='96' if f.stem=='avatar' else '144'
    subprocess.run(['inkscape',str(f),'--export-filename='+str(P/(f.stem+'.png')),'--export-dpi='+scale],check=True)

