"""Draw the Midnight Workshop with ordinary SVG. Run from any directory."""
from math import cos, sin, pi
from pathlib import Path
from random import Random
import json

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
GOLD, IVORY, MINT, INK = "#e5b874", "#ffeed0", "#80dac5", "#0b151e"
PALE, RUST = "#b9d5cd", "#ec9875"

STYLE = """
@keyframes pulse {0%,100%{opacity:.32}50%{opacity:1}}
@keyframes wheel {to{transform:rotate(360deg)}}
@keyframes flutter {0%,42%,60%,100%{transform:scale(1,1)}48%{transform:scale(.78,.96)}54%{transform:scale(.98,1)}57%{transform:scale(.89,.98)}}
@keyframes float {50%{transform:translateY(-7px)}}
@keyframes seek {0%,100%{transform:rotate(26deg)}35%{transform:rotate(-35deg)}55%{transform:rotate(42deg)}70%{transform:rotate(19deg)}}
@keyframes flash {0%,70%,100%{opacity:0}82%{opacity:1}}
@keyframes flow {to{stroke-dashoffset:-90}}
@keyframes sweep {0%,100%{transform:scaleX(.18)}50%{transform:scaleX(1)}}
.p{animation:pulse 3s ease-in-out infinite}.turn{animation:wheel 80s linear infinite}
.flap{animation:flutter 6s ease-in-out infinite}.hover{animation:float 6s ease-in-out infinite}
.needle{animation:seek 9s ease-in-out infinite}.reel{animation:wheel 6s linear infinite}
.flow{animation:flow 8s linear infinite}.beam{animation:sweep 8s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""
DEFS = """
<radialGradient id="sky" cx="69%" cy="43%" r="82%"><stop stop-color="#173b3d"/><stop offset=".6" stop-color="#0e212a"/><stop offset="1" stop-color="#09131d"/></radialGradient>
<radialGradient id="halo"><stop stop-color="#ffcb71" stop-opacity=".6"/><stop offset="1" stop-color="#ffb44c" stop-opacity="0"/></radialGradient>
<linearGradient id="wing" x2=".7" y2="1"><stop stop-color="#b4e6c8"/><stop offset=".35" stop-color="#469989"/><stop offset=".85" stop-color="#173e40"/><stop offset="1" stop-color="#10202b"/></linearGradient>
<linearGradient id="tail" x2="1" y2=".8"><stop stop-color="#c48b54"/><stop offset=".3" stop-color="#805231"/><stop offset="1" stop-color="#241f27"/></linearGradient>
<pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V4" stroke="#081820" stroke-width="1.8"/></pattern>
<pattern id="dots" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".55" fill="#ffe3b3" opacity=".24"/></pattern>
<path id="spark" d="M0-11Q1-1 8 0Q1 1 0 11Q-1 1-8 0Q-1-1 0-11" fill="currentColor"/>
"""
def group(x, y, art, attr=""):
    return f'<g transform="translate({x} {y})" {attr}>{art}</g>'


def path(d, stroke=GOLD, width=1, fill="none", attr=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" {attr}/>'


def circle(x, y, r, stroke=GOLD, fill="none", attr=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{stroke}" fill="{fill}" {attr}/>'


def label(x, y, size, value, color=IVORY, anchor="middle", attr=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" {attr}>{value}</text>'


def star(x, y, scale=1, color=IVORY):
    return f'<use href="#spark" transform="translate({x} {y}) scale({scale})" color="{color}"/>'


def dust(w, h, n, seed=20):
    rng = Random(seed)
    layers = []
    for j in range(4):
        points = ""
        for i in range(n // 4):
            x,y = rng.randrange(12,w-12), rng.randrange(12,h-12)
            points += f'M{x} {y}h.1'
        layers.append(path(points, [PALE,GOLD,MINT,IVORY][j], 1+j*.35,
                           attr=f'class="p" style="animation-delay:-{j*.77}s" stroke-linecap="round"'))
    return '<g opacity=".65">' + "".join(layers) + '</g>'


def ticks(r, n, major=6, color=GOLD):
    lines = ""
    for i in range(n):
        a = i*2*pi/n
        s = r-(9 if i % major==0 else 3)
        lines += f'M{cos(a)*r:.1f} {sin(a)*r:.1f}L{cos(a)*s:.1f} {sin(a)*s:.1f}'
    return path(lines,color)


def frame(w,h):
    art = f'<rect x="12" y="12" width="{w-24}" height="{h-24}" fill="none" stroke="#b89361" opacity=".52"/>'
    for x in (12,w-12):
        for y in (12,h-12):
            sx, sy = (1 if x==12 else -1), (1 if y==12 else -1)
            corner = path('M0 45V0H45M0 20L20 0M7 7H24M7 7V24') + star(7,7,.54)
            art += group(x,y,f'<g transform="scale({sx} {sy})">{corner}</g>')
    return art


def sheet(name, w,h,title,art,defs=""):
    xml = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" font-family="Georgia, 'Times New Roman', serif" stroke-linejoin="round">
<title>{title}</title>
<defs>{DEFS}{defs}</defs>
<style>{STYLE}</style>
<rect width="{w}" height="{h}" rx="12" fill="url(#sky)"/>
<rect width="{w}" height="{h}" rx="12" fill="url(#dots)" opacity=".42"/>
{art}
{frame(w,h)}
</svg>
"""
    (ASSETS / f"{name}.svg").write_text(xml, encoding="utf-8", newline="\n")


def wing():
    bottom = "M4 5Q85-2 145 21C153 51 131 76 104 84Q82 93 89 126Q97 153 132 176Q73 164 59 126Q53 110 39 107Q10 99 4 5Z"
    top = "M4-21C74-87 175-108 263-114Q262-91 244-72Q245-55 220-37Q218-16 193-9Q184 22 142 28Q83 44 5 7Z"
    art = ""
    for d, gradient in [(bottom,"tail"),(top,"wing")]:
        art += path(d,IVORY,2,f"url(#{gradient})") + path(d,"none",0,"url(#hatch)",'opacity=".53"')
    veins = """M5-13Q124-95 258-111M8-10Q139-62 244-72M7-8Q120-32 220-37M9-4Q128 3 193-9M8 1Q89 24 149 27
M21-21Q50-3 110-51L138-72M110-51L145-41M138-7L105-18L85-6M191-93Q167-58 157-36Q150-1 158 22
M241-109Q236-90 221-80Q226-62 200-48Q198-29 176-23Q165 4 143 13
M11 15Q56 53 135 56M10 15Q43 69 103 84M12 17Q40 90 71 101Q83 151 132 176M23 49Q34 75 56 79L57 103
M130 30Q132 68 91 76Q65 93 82 134Q93 156 116 167"""
    art += path(veins,INK,4)+path(veins,"#fbd491",1.18)
    for x,y,a,b in [(207,-89,1,-18),(211,-60,.74,-24),(191,-35,.8,-24),(166,-10,.72,-33),(99,55,.66,0)]:
        art += group(x,y,f'<g transform="rotate({b}) scale({a})"><ellipse rx="14" ry="6" fill="#ffdb90" stroke="#182331" stroke-width="3"/><ellipse rx="8" ry="2.4" fill="#fffad9"/></g>')
    for x,y,r in [(120,-26,24),(69,54,17)]:
        art += circle(x,y,r+5,IVORY,"#112329",'stroke-width="2"') + circle(x,y,r,GOLD,"url(#tail)") + circle(x,y,r*.72,GOLD,INK)
        art += star(x,y,r/17) + circle(x,y,r+9,GOLD,attr='stroke-dasharray="1 4" stroke-width="2"')
    for i in range(16):
        art += path(f'M{8+i*2} {2-i*2}l{17+i*2} {-5-i*1.8:.1f}',IVORY,.65)
    return art


def moth():
    art = path('M-6-24Q-17-69-61-94M6-24Q17-69 61-94',GOLD,2)
    for sign in (1,-1):
        art += f'<g transform="scale({sign} 1)"><g class="flap"><use href="#half"/></g>'
        for j in range(13):
            art += path(f'M{15+j*3} {-48-j*3.52:.1f}l1 -12',GOLD,1.5)
        art += circle(61,-94,3,IVORY,GOLD) + '</g>'
    art += path('M-12 3Q-15 62 0 92Q15 62 12 3Z',IVORY,2,"url(#tail)")
    for i in range(8):
        r = 12-i*i//7
        art += path(f'M{-r} {18+i*9}q{r} 7 {2*r} 0',GOLD,2)
    art += circle(0,-25,10,GOLD,INK) + circle(0,-4,17,IVORY,"url(#tail)") + circle(0,-4,12,GOLD,INK)
    return art + star(0,-4,1,MINT)


def cover():
    ring = circle(0,0,188,GOLD) + circle(0,0,177,GOLD) + circle(0,0,142,MINT,attr='stroke-dasharray="2 6"')
    ring += path("M-324 0H324M0-201V201M-180-180L180 180M180-180L-180 180",GOLD,.65)
    ring += '<g class="turn">' + ticks(183,144)
    for a in range(0,360,45):
        ring += f'<g transform="rotate({a})">'+circle(0,-188,6,GOLD,INK) + circle(0,-188,3,INK,IVORY)+'</g>'
    ring += '</g>'
    art = dust(1200,432,254) + group(876,216,'<g opacity=".57">'+ring+'</g>')
    art += group(876,216,'<g class="hover">'+moth()+'</g>')
    art += path("M64 99H110M472 99H555M64 321H555",GOLD,1)
    art += star(64,99,.95,GOLD) + star(555,99,.95,GOLD)
    art += label(290,106,20,"THE MIDNIGHT WORKSHOP",GOLD,attr='textLength="321" lengthAdjust="spacing"')
    art += label(58,230,106,"primevishnu",IVORY,"start",'font-style="italic" textLength="503" lengthAdjust="spacingAndGlyphs"')
    art += label(65,286,29,"I make little things that I wish existed.",PALE,"start", 'font-style="italic" textLength="493" lengthAdjust="spacingAndGlyphs"')
    art += label(65,367,18,"ANDROID    /    THE WEB    /    LINUX",GOLD,"start",'letter-spacing="3"')
    for x,y,k in [(580,179,1),(1060,65,1.3),(628,314,.7),(1110,285,.86),(760,357,.65),(686,49,.6),(876,79,1.1)]:
        art += group(x,y,'<g class="p">'+star(0,0,k)+'</g>')
    sheet("workshop",1200,432,"primevishnu — The Midnight Workshop",art,'<g id="half">'+wing()+'</g>')
    mobile = dust(600,596,132)
    mobile += group(300,202,'<g transform="scale(.86)"><g opacity=".55">'+ring+'</g><g class="hover">'+moth()+'</g></g>')
    mobile += label(300,421,23,"THE MIDNIGHT WORKSHOP",GOLD,attr='textLength="374" lengthAdjust="spacing"')
    mobile += star(78,413)+star(522,413)
    mobile += label(300,507,94,"primevishnu",attr='font-style="italic" textLength="459" lengthAdjust="spacingAndGlyphs"')
    mobile += label(300,553,27,"I make little things that I wish existed.",PALE,attr='font-style="italic" textLength="461" lengthAdjust="spacingAndGlyphs"')
    sheet("small",600,596,"primevishnu — The Midnight Workshop",mobile,'<g id="half">'+wing()+'</g>')


def compass():
    art = circle(0,-88,18,IVORY,INK,'stroke-width="3"')+circle(0,-88,12,GOLD)
    art += path("M-13-66V-81H13V-66",IVORY,2,"url(#tail)")
    for r,fill in [(81,"url(#tail)"),(76,INK),(60,"url(#wing)"),(54,INK)]:
        art += circle(0,0,r,GOLD,fill,'stroke-width="2"')
    art += ticks(72,72)
    for i in range(8):
        l = 54 if i%2==0 else 34
        art += f'<g transform="rotate({45*i})">'+path(f'M-8 0L0-{l}L8 0',GOLD,1,"url(#wing)")+path(f'M0 0V-{l}L8 0',GOLD,1,GOLD)+'</g>'
    art += '<g class="needle">'+path('M-9 0L0-72L9 0L0 72Z',IVORY,2,RUST)+path("M-9 0L0 72L9 0",IVORY,1,MINT)+'</g>'
    return art + circle(0,0,10,IVORY,INK)+circle(0,0,5,GOLD,GOLD)


def tape():
    art = """<rect x="-126" y="-80" width="252" height="160" rx="12" stroke="#ffe8b6" stroke-width="3" fill="url(#tail)"/>
    <rect x="-118" y="-71" width="236" height="140" rx="7" stroke="#e9b782" fill="#11242c"/>
    <rect x="-106" y="-58" width="212" height="89" rx="10" fill="#edc497"/>"""
    for i,col in enumerate([RUST,"#c37253","#953e38",INK]):
        art += path(f"M-106 {1+i*9}h212",col,9)
    art += path("M-56 0H56",INK,60,attr='stroke-linecap="round"')
    for x in [-57,57]:
        art += circle(x,0,25,IVORY,"url(#wing)",'stroke-width="2"')
        wheel = circle(0,0,16,INK,INK)
        for a in range(0,360,60):
            wheel += path("M0-19V-11",IVORY,6,attr=f'transform="rotate({a})"')
        art += group(x,0,f'<g class="reel">{wheel}</g>')
    art += path('M-87 80L-74 44H74L87 80Z',GOLD,2,"url(#hatch)")
    for x in [-60,-34,34,60]:
        art += circle(x,65,5,GOLD,INK)
    art += label(0,-36,20,"Side A",INK,attr='font-style="italic"')
    art += path("M-90-42H-44M44-42H90",INK,2)
    for i in range(-3,4):
        h = 14-abs(i)*3
        art += path(f'M{i*6} -{h}V{h}',MINT,3,attr=f'class="p" style="animation-delay:{i*.35}s"')
    return f'<g transform="rotate(-9)">{art}</g>'


def mirror():
    art = ""
    for s in [-1,1]:
        glass = path("M-16 54L-9 105Q0 118 9 105L16 54",GOLD,3,"url(#tail)")
        glass += '<ellipse rx="54" ry="72" fill="url(#tail)" stroke="#ffe8bc" stroke-width="3"/>'
        glass += '<ellipse rx="47" ry="65" fill="url(#wing)" stroke="#ffe8bc" stroke-width="2"/>'
        glass += '<ellipse rx="41" ry="58" fill="url(#hatch)" stroke="#192b32" stroke-width="3"/>'
        glass += path("M-29-8L9-46M-29 9L23-43",IVORY,3)
        glass += '<g class="p">'+star(12,10,2.3,IVORY)+'</g>'+star(-13,22,.8,GOLD)
        glass += circle(0,96,6,IVORY,INK)
        art += f'<g transform="scale({s} 1) translate(67 -18) rotate(18)">{glass}</g>'
    return art + star(0,-72,1.3)+star(0,0,.8)


def plates():
    projects = [
        ("mirror", "I", "MirrorCall", "VIDEO FOR TWO", mirror(), MINT),
        ("compass", "II", "Wayfarer", "A PRIVATE ATLAS", compass(), GOLD),
        ("tape", "III", "Playlist Analyzer", "OFFLINE PLAYER", tape(), RUST)
    ]
    for name, num, title, sub, icon, color in projects:
        art = dust(400,256,75,len(title))
        art += label(42,51,21,num,color,attr='font-style="italic"')
        art += path("M343 56L365 34M348 34H365V51",color,2.5)
        art += group(200,147,circle(0,0,115,color,attr='stroke-dasharray="2 6"')+
                     circle(0,0,103,color,attr='opacity=".3"')+
                     path("M-169 0H169M0-122V122",color,attr='opacity=".4"')+
                     star(-155,0,.8,color)+star(155,0,.8,color)+f'<g class="hover">{icon}</g>')
        art += label(200,311,39,title,attr='font-style="italic"')
        art += label(200,350,18,sub,color,attr='letter-spacing="3"')
        sheet(name,400,388,title,art)


STOPS = {"lighthouse": (180,105), "cabin": (617,160), "observatory": (1002,122)}


def windows(x, y, count, lit):
    color = "#ffda82" if lit else "#44646a"
    return "".join(path(f"M{x+i*15} {y}v17",color,9) for i in range(count))


def building(name, lit):
    light = "#ffdd91" if lit else "#5c827d"
    if name == "lighthouse":
        art = path("M-21 96L-13 14H13L21 96Z",GOLD,2,"url(#tail)")
        art += path("M-16 43L15 22L17 45L-18 68Z",INK,1,INK)
        art += path("M-20 13H20M-16-11H16V11H-16Z",GOLD,3,light)
        art += path("M-23-12L0-30L23-12ZM0-30V-41M-7-12V12M7-12V12",GOLD,2,INK)
        art += path("M-8 95V72H6V95",INK,2,INK)
        if lit:
            art += '<g class="beam">'+path('M13 0L330-58V34Z','none',0,IVORY,'opacity=".25"')+'</g>'
    elif name == "cabin":
        art = path("M-62 47V-5L-32-39H32L62-6V47Z",GOLD,2,"url(#tail)")
        art += path("M-61 48V-7L-31-36L-3-7V47Z",GOLD,2,INK)
        art += path("M12-27V-56H26V-27",GOLD,2,INK)
        art += path("M-70-4L-33-42H39L74-4H-3L-32-33L-60-4Z",GOLD,2,INK)
        art += path("M-33-42L-3-4H74L39-42Z",GOLD,1,"url(#tail)")
        art += path("M-42 47V10H-22V47",GOLD,2,"url(#tail)")
        art += windows(10,8,3,lit) + circle(-32,-9,7,GOLD,light)
        art += path("M21-58C53-78-30-76 17-99S3-109 11-126",PALE,3,
                    attr='opacity=".6" stroke-dasharray="12 18" class="flow"')
    else:
        art = path("M-64 73V15H64V73Z",GOLD,2,"url(#tail)")
        art += path("M-61 11A61 61 0 0 1 61 11Z",GOLD,2,"url(#wing)")
        art += path("M-65 13H65M-41 10Q-39-40 0-50Q35-41 42 10M0-50V10",INK,4)
        art += path("M-66 13H66M-66 22H66",GOLD,3)
        art += path("M-27-15L-85-66L-96-49L-38 0ZM-101-51L-86-73",GOLD,4,INK)
        art += windows(-45,35,7,lit)
        if lit:
            art += path("M-90-58L-247-95",GOLD,2,attr='class="flow" stroke-dasharray="3 7"')+star(-247,-95,1.35)
    if lit:
        art += circle(0,8,91,"none","url(#halo)",'class="p"')
    return group(*STOPS[name],art)


def landscape():
    rng = Random(71)
    art = dust(1200,190,216)+circle(395,82,94,"none","url(#halo)")
    art += circle(395,82,48,GOLD,attr='stroke-dasharray="1 5"')
    art += path("M413 51A36 36 0 1 0 427 100A32 32 0 0 1 413 51Z",IVORY,1,IVORY)
    art += star(413,76,.96)
    for i in range(2):
        d = "M12 219"
        for x in range(12,1189,7):
            y = 138+i*30+sin(x/44+i*6)*12 + sin(x/24)*9 + rng.randrange(8)
            d += f"L{x} {int(y)}"
        art += path(d+"V223H12Z",["#587477","#41716b"][i],1,["#285052","#143339"][i])
    art += path("M12 214H1188V308H12Z","none",0,"#112634")
    for i in range(115):
        x,y = rng.randrange(16,1115),rng.randrange(214,306)
        art += path(f"M{x} {y}h{rng.randrange(5,70)}",MINT,1,attr='opacity=".24"')
    for x in [395,630,180,1002]:
        for i in range(20):
            art += path(f"M{x+rng.randrange(-36,30)} {219+i*4}h{rng.randrange(4,45)}",
                        GOLD if x==395 else PALE,1.6,attr='opacity=".52"')
    for x,y,w in [(180,189,146),(617,197,124),(1002,182,168)]:
        for sign in (-1,1):
            for i in range(14):
                s = rng.randint(17,94)/90
                art += group(x+sign*rng.randint(73,w-8),y+rng.randint(4,23),
                             f'<use href="#fir" transform="scale({s:.2f})"/>')
        art += group(x,y,path(f"M-{w} 29L-89 10L-60 0H62L{w-28} 19L{w} 38H-{w}Z",
                              "#496560",1,INK))
    return art


FIR = '<g id="fir">'+path("M0 0V-86M-22-9L-10-36L-17-33L-7-58L-11-57L0-92L11-57L7-58L17-33L10-36L22-9Z","#244748",1,INK)+'</g>'


def valley(stop, flights):
    art = landscape()
    for name in STOPS:
        art += building(name, name==stop)
    rng = Random(29)
    for i in range(min(flights,75)):
        art += star(rng.randrange(40,1160),rng.randrange(32,110),rng.choice([.5,.7,.85]),GOLD)
    x,y = STOPS[stop]
    x += 93 if stop!="observatory" else 109
    y -= 64
    art += group(x,y,circle(0,0,55,"none","url(#halo)")+
                 '<g class="hover"><g class="flap">'+
                 path("M0 0Q-39-22-29-3L-19 5Q-27 21-12 16L0 4L12 16Q27 21 19 5L29-3Q39-22 0 0Z",INK,2,IVORY)+
                 path("M0 12V-5M0 0L-6-12M0 0L6-12",GOLD,3)+'</g></g>')
    sheet("valley",1200,320,f"The moth visits the {stop} after {flights} flights",art,FIR)


def wallpaper(phone=False):
    w,h = (600,1300) if phone else (1200,675)
    art = dust(w,h,370)
    night = landscape()+"".join(building(stop,True) for stop in (["cabin"] if phone else STOPS))
    art += group(0,h-320,night) if not phone else group(-300,h-320,night)
    dial = circle(0,0,208,MINT,attr='opacity=".5"') + circle(0,0,191,GOLD)
    dial += '<g class="turn">'+ticks(204,180)+'</g>'
    for i in range(12):
        dial += f'<g transform="rotate({i*30})">'+star(0,-224,1 if i%3 else 1.8,GOLD)+'</g>'
    dial += '<g class="hover">'+moth()+'</g>'
    art += group(w//2,610 if phone else 253,dial)
    sheet("pocket" if phone else "moonrise",w,h,"Moonrise",art,FIR+'<g id="half">'+wing()+'</g>')


if __name__ == "__main__":
    cover()
    plates()
    wallpaper()
    wallpaper(True)
    state = json.loads((ROOT / "flight.json").read_text())
    valley(state["stop"], state["flights"])
