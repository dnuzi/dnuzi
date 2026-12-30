import json,random,os,sys,datetime,urllib.request
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data.json'))); F=D['font']
SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
def icon(s): return D['icons'][s]
ICONS=[('javascript','#c9a800'),('typescript','#3178C6'),('nodedotjs','#3c8c38'),('react','#0898bd'),('python','#3776AB'),('go','#008fb0'),('mongodb','#3f9b42'),('whatsapp','#1faf54'),('telegram','#229ED9'),('android','#2aa866')]
def an(a,v,d,extra=''): return f'<animate attributeName="{a}" values="{v}" dur="{d}" repeatCount="indefinite" {extra}/>'
def move(v,d,extra=''): return f'<animateTransform attributeName="transform" type="translate" values="{v}" dur="{d}" repeatCount="indefinite" {extra}/>'
def txt(x,y,t,size,fill,extra='',font=SANS): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{t}</text>'
MOODS={
 'dawn':dict(hi='Good morning',sky=('#2b2d63','#b76a8c','#ffc48a'),name='#fff8f0',sub='#ffe6c4',mut='#f1d3da',far='#5d4675',mid='#3b3458',near='#1c1830',br='#6d4a5c',sun=(600,330,'#ffd36b')),
 'day':dict(hi='Good day',sky=('#cfe8f6','#f6ead9','#f7c9a8'),name='#0e2431',sub='#5a3420',mut='#44506a',far='#8fb0a0',mid='#4f7d5c',near='#173621',br='#8a5a44',sun=(740,82,'#faa640')),
 'sunset':dict(hi='Good evening',sky=('#3a1c5c','#c2466a','#ff9a4d'),name='#fff6ee',sub='#ffe0b0',mut='#ffd6cc',far='#6b2f5a',mid='#44203f',near='#1a0b1c',br='#5a2a3c',sun=(250,335,'#ffb347')),
 'night':dict(hi='Good night, still coding',sky=('#050b1f','#1b1040','#4a1f4f'),name='#f4f1ff',sub='#e5c99a',mut='#9a9cc4',far='#2a1a48',mid='#1a1033',near='#08050f',br='#3b2a55',sun=None)}
def build(mood,rain=False):
    r=random.Random(7)
    c=dict(MOODS[mood]); night=mood=='night'
    if rain:
        c.update(sky=('#111a2b','#2b3a52','#55657c') if night else ('#2f425a','#4c6178','#8295a8'),name='#ffffff',sub='#fff1da',mut='#e6ecf5')
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="480" viewBox="0 0 860 480"><defs><style>@font-face{{font-family:W;src:url(data:font/woff2;base64,{F}) format("woff2")}}</style>',
    '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{p}" stop-color="{s}"/>' for p,s in zip((0,.55,1),c['sky']))+'</linearGradient>',
    f'<radialGradient id="glow"><stop offset="0" stop-color="{"#dfe4ff" if night else c["sun"][2]}" stop-opacity=".5"/><stop offset="1" stop-color="{"#dfe4ff" if night else c["sun"][2]}" stop-opacity="0"/></radialGradient>',
    '<linearGradient id="tail"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>',
    '<filter id="blur" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="18"/></filter>',
    '<mask id="moon"><circle cx="740" cy="76" r="26" fill="#fff"/><circle cx="751" cy="69" r="23" fill="#000"/></mask><clipPath id="f"><rect width="860" height="480" rx="16"/></clipPath></defs><g clip-path="url(#f)"><rect width="860" height="480" fill="url(#sky)"/>']
    if night and not rain:
        for col,y,d in (('#2ee6c5',70,'14s'),('#8b5cf6',105,'19s')):
            o.append(f'<path d="M-80 {y+40}C120 {y-60} 300 {y+70} 480 {y}S780 {y-50} 940 {y+20}" stroke="{col}" stroke-width="38" fill="none" opacity=".22" filter="url(#blur)">{move("-30 0;30 12;-30 0",d)}{an("opacity",".12;.32;.12",d)}</path>')
        for i in range(80):
            tw=an('opacity','1;.15;1',f'{r.uniform(2.5,5):.1f}s',f'begin="{r.uniform(0,3):.1f}s"') if i%3==0 else ''
            o.append(f'<circle cx="{r.uniform(0,860):.0f}" cy="{r.uniform(0,290):.0f}" r="{r.choice((.6,.8,1,1.4))}" fill="#fff" opacity=".75">{tw}</circle>')
        for path,d,b in (('40 250;420 130;420 130','9s','0s'),('420 30;820 170;820 170','13s','4s')):
            ang=-17 if b=='0s' else 19
            o.append(f'<g opacity="0">{an("opacity","0;1;1;0;0",d,f"""keyTimes="0;.04;.2;.26;1" begin="{b}" """)}{move(path,d,f"""keyTimes="0;.26;1" begin="{b}" """)}<g transform="rotate({ang})"><rect x="-100" y="-.8" width="100" height="1.6" fill="url(#tail)"/><circle r="1.8" fill="#fff"/></g></g>')
        o.append('<circle cx="740" cy="76" r="70" fill="url(#glow)"/><circle cx="740" cy="76" r="26" fill="#f1efe6" mask="url(#moon)"/>')
    elif not night and not rain:
        sx,sy,sc=c['sun']
        o.append(f'<g>{move("0 14;0 -10;0 14","20s") if mood!="day" else ""}<circle cx="{sx}" cy="{sy}" r="90" fill="url(#glow)">{an("r","80;100;80","6s")}</circle><circle cx="{sx}" cy="{sy}" r="30" fill="{sc}"/></g>')
        for x,y,s,d in ((120,66,1,'60s'),(230,200,.7,'80s'),(610,44,.6,'95s')):
            o.append(f'<g>{move("0 0;50 0;0 0",d)}<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".85"><ellipse rx="46" ry="14"/><ellipse cx="-18" cy="-9" rx="22" ry="14"/><ellipse cx="14" cy="-12" rx="26" ry="17"/></g></g>')
        for i,(x,y) in enumerate(((0,0),(24,10),(44,-4))):
            o.append(f'<g>{move("-80 130;940 60",f"{26+i}s")}<path transform="translate({x} {y})" fill="none" stroke="#31465a" stroke-width="1.6" d="M-7 0Q-3 -5 0 0Q3 -5 7 0">{an("d","M-7 0Q-3 -5 0 0Q3 -5 7 0;M-7 -2Q-3 1 0 0Q3 1 7 -2;M-7 0Q-3 -5 0 0Q3 -5 7 0",".9s")}</path></g>')
    if rain:
        for x,y,sc,d in ((100,40,2.2,'40s'),(380,20,2.6,'55s'),(700,50,2.3,'48s')):
            o.append(f'<g>{move("-30 0;40 0;-30 0",d)}<g transform="translate({x} {y}) scale({sc})" fill="{"#1c2638" if night else "#90a2b6"}" opacity=".45"><ellipse rx="46" ry="14"/><ellipse cx="-18" cy="-9" rx="22" ry="14"/><ellipse cx="14" cy="-12" rx="26" ry="17"/></g></g>')
    # Adam's Peak (Sri Pada)
    o.append(f'<path fill="{c["far"]}" d="M0 385C80 345 150 365 230 355C330 345 420 362 500 345C560 332 610 300 640 268L668 228Q676 214 684 206L690 202L697 207Q706 218 716 236C745 290 790 335 860 345V480H0Z"/>')
    o.append(f'<path fill="{c["near"]}" d="M682 207L684 201H687L690 194L693 201H697L698 208Z"/>')
    if mood in ('night','dawn'):
        pts=[(628,372),(652,352),(636,333),(668,312),(653,292),(682,270),(668,250),(690,232),(683,218),(690,205)]
        path='M'+' L'.join(f'{x} {y}' for x,y in pts)
        o.append(f'<path d="{path}" fill="none" stroke="#ffd97a" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 8">{an("stroke-opacity","1;.55;1","2.5s")}</path><circle cx="690" cy="199" r="10" fill="#ffd97a" opacity=".35">{an("r","7;13;7","3s")}</circle>')
    for y,d,w in ((300,'30s',150),(345,'44s',220)):
        o.append(f'<ellipse cx="640" cy="{y}" rx="{w}" ry="9" fill="#fff" opacity="{.08 if night else .3}" filter="url(#blur)">{move("-60 0;70 0;-60 0",d)}</ellipse>')
    o.append(f'<path fill="{c["mid"]}" d="M0 385C120 355 200 420 330 405S520 370 640 395S780 370 860 385V480H0Z"/>')
    # train on arched bridge
    car=lambda x:f'<g transform="translate({x} 0)"><rect y="392" width="46" height="18" rx="4" fill="#b33a3a"/>'+''.join(f'<rect x="{5+k*10}" y="396" width="7" height="6" fill="{"#eaf6ff" if mood=="day" else "#ffd97a"}"/>' for k in range(4))+'</g>'
    o.append(f'<g>{move("-220 0;900 0;900 0","18s",""" keyTimes="0;.75;1" """)}{car(0)}{car(49)}{car(98)}{car(147)}</g>')
    arches=''.join(f'M{x} 480V445A30 30 0 0 1 {x+60} 445V480Z' for x in range(14,860,78))
    o.append(f'<path fill="{c["br"]}" fill-rule="evenodd" d="M0 410H860V480H0Z{arches}"/>')
    # palms + foreground
    for x,y,s,d in ((48,430,1.15,'6s'),(112,455,.75,'7s'),(815,440,1,'8s')):
        leaves=''.join(f'<path d="M0 -90Q{a} {b} {e} {g}Q{a*.6:.0f} {b+16} 0 -90Z"/>' for a,b,e,g in ((-30,-115,-62,-82),(-22,-132,-46,-122),(2,-138,16,-132),(30,-120,58,-100),(30,-96,52,-62),(-28,-92,-42,-58)))
        o.append(f'<g transform="translate({x} {y}) scale({s})" fill="{c["near"]}"><path d="M-4 60Q2 -20 -2 -90L4 -90Q12 -20 6 60Z"/><g>{leaves}<animateTransform attributeName="transform" type="rotate" values="-2 0 -90;3 0 -90;-2 0 -90" dur="{d}" repeatCount="indefinite"/></g></g>')
    o.append(f'<path fill="{c["near"]}" d="M0 480V455C160 430 260 475 430 462S700 440 860 462V480Z"/>')
    if night:
        for i in range(18):
            x,y=r.uniform(20,840),r.uniform(350,465); d=f'{r.uniform(5,9):.1f}s'
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="#eaff8f">{an("cx",f"{x:.0f};{x+r.uniform(-25,25):.0f};{x:.0f}",d)}{an("cy",f"{y:.0f};{y-r.uniform(8,28):.0f};{y:.0f}",d)}{an("opacity","0;1;0",f"{r.uniform(2,4):.1f}s")}</circle>')
    if rain:
        drops=''.join(f'M{r.randrange(-40,900)} {r.randrange(0,480)}l-5 16' for _ in range(110))
        o.append(f'<g stroke="#dcebff" stroke-width="1.1" opacity=".45">{move("0 0;-150 480","0.9s")}<path d="{drops}"/><path transform="translate(150 -480)" d="{drops}"/></g>')
    # text
    o.append(txt(430,38,c['hi']+(' · it is raining in Colombo' if rain else ''),13,c['mut'],'letter-spacing="1.5"'))
    o.append(txt(430,96,"Danu'Zz",72,c['name'],font='W,cursive'))
    o.append(txt(430,128,'Danupa Chithsara · student developer from Sri Lanka',15,c['sub']))
    o.append(f'<line x1="394" x2="466" y1="147" y2="147" stroke="{c["mut"]}" stroke-opacity=".6"/>')
    roles=['I build WhatsApp &amp; Telegram bots','I build scraper APIs','I build full-stack web apps','I automate the boring stuff']
    n=len(roles)
    for i,t in enumerate(roles):
        a,b=i/n,(i+1)/n
        if i==0: v,k='1;1;0;0;1',f'0;{b-.03};{b};.97;1'
        elif i==n-1: v,k='0;0;1;1;0',f'0;{a};{a+.03};.97;1'
        else: v,k='0;0;1;1;0;0',f'0;{a};{a+.03};{b-.03};{b};1'
        o.append(f'<g opacity="{1 if i==0 else 0}">{an("opacity",v,"12s",f"""keyTimes="{k}" """)}{txt(430,178,t,19,c["name"],font="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace")}</g>')
    o.append(txt(430,212,'my toolbox',12.5,c['mut'],'letter-spacing="1"'))
    for i,(s,col) in enumerate(ICONS):
        x=187+i*54
        o.append(f'<g>{move("0 0;0 -5;0 0","3.2s",f"""begin="{i*.22:.2f}s" """)}<circle cx="{x}" cy="245" r="20" fill="#fff"/><path transform="translate({x-11} 234) scale(.917)" fill="{col}" d="{icon(s)}"/></g>')
    o.append(txt(430,294,'building  MovaNest  ·  dnuz.top',13,c['sub'],'letter-spacing=".5"'))
    o.append('</g></svg>')
    return ''.join(o)
def current():
    h=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).hour
    mood='dawn' if 5<=h<7 else 'day' if 7<=h<17 else 'sunset' if 17<=h<19 else 'night'
    try:
        u='https://api.open-meteo.com/v1/forecast?latitude=6.93&longitude=79.85&current=precipitation'
        rain=json.load(urllib.request.urlopen(u,timeout=10))['current']['precipitation']>0
    except Exception: rain=False
    return mood,rain
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else 'dist/hero.svg'
    mood,rain=(sys.argv[2],len(sys.argv)>3) if len(sys.argv)>2 else current()
    os.makedirs(os.path.dirname(out) or '.',exist_ok=True)
    open(out,'w').write(build(mood,rain)); print(mood,rain)
