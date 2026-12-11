#!/usr/bin/env python3
"""Gera as 20 ilustrações do Quiz de Prevenção em public/assets/images/quiz/*.svg.
SVG autoral, plano, paleta de DESIGN.md; sem texto, sem gradientes, sem terceiros.
Uso (na raiz do projeto): python3 ferramentas/gerar-quiz-imagens.py
Só escreve a pasta assets/images/quiz/; não toca nas demais imagens."""
import pathlib, re, math
P = pathlib.Path(__file__).resolve().parent.parent / "public"
OUT = P / "assets/images/quiz"; OUT.mkdir(parents=True, exist_ok=True)

# paleta (DESIGN.md: off-white, azul-petróleo, teal, verde discreto; acentos pontuais)
SKY="#DDE9EA"; SKY_D="#B7C8CC"; STORM="#8EA3A9"; STORM_D="#6F878E"; PET="#103B43"; TEAL="#006D77"; TEAL_L="#A9CDCB"
GRN="#738D83"; GRN_D="#566F66"; GRN_L="#A9BDB0"; SAND="#D9D4C5"; SAND_D="#C4BEAC"; WALL="#F3ECDF"; WALL_D="#E3D9C6"
WATER="#7FA9AF"; WATER_D="#5F8F97"; MUD="#B79B7C"; MUD_D="#9A805F"; TERRA="#C75B32"; RED="#B52B30"; YEL="#E6B34A"; WHITE="#FFFFFF"

W, H = 480, 540
def svg(body, bg=SKY):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>\n')
def r(x,y,w,h,c,rx=0,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def el(cx,cy,rx,ry,c,extra=""): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def ci(cx,cy,rr,c,extra=""): return f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{c}" {extra}/>'
def po(pts,c,extra=""): return f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{c}" {extra}/>'
def pa(d,c="none",stroke=None,sw=0,extra=""):
    s=f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{c}"{s} {extra}/>'
def ln(x1,y1,x2,y2,c,sw=2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def g(body,tf): return f'<g transform="{tf}">{body}</g>'

def cloud(x,y,s=1,c=WHITE):
    return g(el(0,0,50,16,c)+ci(-16,-10,19,c)+ci(14,-16,24,c)+ci(34,-4,14,c),f"translate({x} {y}) scale({s})")
def rain(x0,y0,x1,y1,c,step=26,sw=2,L=16):
    o=[];j=0
    for y in range(y0,y1,int(step*.9)):
        for x in range(x0+(j%2)*step//2,x1,step):
            o.append(f'<line x1="{x}" y1="{y}" x2="{x-5}" y2="{y+L}"/>')
        j+=1
    return f'<g stroke="{c}" stroke-width="{sw}" stroke-linecap="round" opacity=".75">{"".join(o)}</g>'
def ripples(x0,x1,y0,y1,c,n=7):
    o=[]
    for k in range(n):
        y=y0+(y1-y0)*k/(max(n-1,1)); w=40+k*10; x=x0+((k*83)%(x1-x0-w))
        o.append(pa(f"M{x} {y:.0f}q{w/4:.0f} -6 {w/2:.0f} 0t{w/2:.0f} 0",stroke=c,sw=2))
    return "".join(o)
def tree(x,base,h,leaf=GRN,trunk=MUD_D):
    return (r(x-h*.045,base-h*.45,h*.09,h*.45,trunk)+ci(x,base-h*.62,h*.32,leaf)+ci(x-h*.22,base-h*.5,h*.22,leaf)+ci(x+h*.22,base-h*.5,h*.22,leaf)+ci(x+h*.06,base-h*.8,h*.2,leaf))
def house(x,base,w,h,wall=WALL,roof=TERRA,door=True,win=True):
    o=r(x,base-h,w,h,wall)+po([(x-8,base-h),(x+w/2,base-h-h*.38),(x+w+8,base-h)],roof)
    if door: o+=r(x+w*.12,base-h*.55,w*.2,h*.55,PET,2)
    if win: o+=r(x+w*.52,base-h*.7,w*.3,h*.3,TEAL_L,2)
    return o
def pole(x,base,h,c=PET):
    return r(x-4,base-h,8,h,c)+r(x-26,base-h+14,52,6,c)+r(x-18,base-h+34,36,5,c)
def car(x,y,s=1,c=TEAL,glass=TEAL_L):
    body=pa("M0 0 L8 -26 Q14 -38 30 -38 L88 -38 Q108 -38 118 -22 L132 -14 Q146 -12 146 0 L146 14 L0 14Z",c)
    win=pa("M30 -32 L84 -32 Q98 -32 108 -20 L26 -20Z",glass)
    wh=ci(36,14,15,PET)+ci(36,14,6,SAND)+ci(112,14,15,PET)+ci(112,14,6,SAND)
    return g(body+win+wh,f"translate({x} {y}) scale({s})")
def person(x,y,s=1,shirt=TEAL,pants=PET,skin="#C98F6B",hair=PET,arms=True):
    # x,y = pés; altura ~ 150*s
    o=r(-11,-64,10,64,pants,4)+r(1,-64,10,64,pants,4)+r(-12,-64,24,6,pants)
    o+=r(-15,-118,30,58,shirt,10)+ci(0,-132,13,skin)+pa("M-13 -134a13 13 0 0 1 26 0z",hair)
    if arms: o+=r(-22,-114,9,44,shirt,4)+r(13,-114,9,44,shirt,4)
    return g(o,f"translate({x} {y}) scale({s})")
def mosquito(x,y,s=1):
    o=el(0,0,9,3.5,PET)+ci(-10,0,3,PET)+el(-2,-6,8,3,WHITE,'opacity=".9" transform="rotate(-25 -2 -6)"')+el(4,-6,8,3,WHITE,'opacity=".9" transform="rotate(20 4 -6)"')
    o+=pa("M-3 2l-3 8M2 3l-1 8M6 2l4 7",stroke=PET,sw=1.2)+pa("M-13 0l-7 2",stroke=PET,sw=1.2)
    return g(o,f"translate({x} {y}) scale({s})")
def bolt(x,y,s=1,c=YEL):
    return g(po([(0,0),(-22,40),(-4,40),(-14,78),(22,28),(3,28),(16,0)],c),f"translate({x} {y}) scale({s})")
def warn(x,y,s=1):
    return g(po([(0,-26),(26,20),(-26,20)],YEL)+r(-2.5,-10,5,16,PET,2)+ci(0,12,3,PET),f"translate({x} {y}) scale({s})")
def arrow(x,y,L,c=WHITE,sw=5):
    return pa(f"M{x} {y}h{-L}m10 -9l-10 9l10 9",stroke=c,sw=sw)
def wind(x,y,L,c=WHITE,sw=4):
    return pa(f"M{x} {y}h{L}q14 0 14 -12t-14 -10",stroke=c,sw=sw)
def hand_sheet(x,y,w,h,c=WHITE,lines=3,lc=SKY_D):
    o=r(x,y,w,h,c,4)
    for k in range(lines): o+=r(x+10,y+14+k*14,w-20 if k<lines-1 else (w-20)*.6,5,lc,2)
    return o

S={}
# ---------- ENSO: corte do Pacífico equatorial (oeste à esquerda) ----------
def enso(fase):
    WARM="#E3A276"; COLD="#3E7A86"
    # nuvens/chuva e vento (oeste à esquerda): enfraquecido no El Niño, forte na La Niña
    if fase=="elnino": cl=[(215,206,1.2),(318,196,1.4)]; wl=[(270,150,46)]; chuva=(170,360)
    elif fase=="neutro": cl=[(92,208,1.3),(176,194,1.1)]; wl=[(330,150,90),(380,184,70)]; chuva=(50,230)
    else: cl=[(58,210,1.2),(136,194,1.4)]; wl=[(420,148,150),(440,182,120),(400,216,90)]; chuva=(20,190)
    o=""
    o+="".join(cloud(x,y,s,STORM) for x,y,s in cl)
    o+=rain(chuva[0],226,chuva[1],286,STORM_D,22,2,14)
    for x,y,L in wl: o+=arrow(x,y,L,WHITE,5)
    # oceano frio + lente de água quente (termoclina)
    o+=r(0,290,W,250,COLD)
    if fase=="elnino": warm="M0 290H480V380Q380 392 280 384T120 366Q60 358 0 352Z"
    elif fase=="neutro": warm="M0 290H480V316Q400 322 330 334T180 384Q80 400 0 396Z"
    else: warm="M0 290H230Q250 320 226 356T120 408Q50 420 0 414Z"
    o+=pa(warm,WARM)
    o+=pa(warm.split("Z")[0].split("H0")[0] if False else "M0 0","none")
    # ressurgência de água fria no leste (neutro e La Niña)
    if fase!="elnino":
        xs=[430,452] if fase=="neutro" else [300,340,380,420,454]
        o+="".join(pa(f"M{x} 380V320M{x-7} 332l7 -12l7 12",stroke=WHITE,sw=3,extra='opacity=".8"') for x in xs)
    # terra: oeste (esq.) e América do Sul (dir.)
    o+=pa("M0 252Q34 250 48 276L56 292H0Z",GRN_D)
    o+=pa("M480 214L462 238L452 232L440 266L436 292H480Z",GRN_D)
    o+=pa("M0 290H480",stroke="#FFFFFF",sw=0)
    return svg(o,SKY)
S["elnino"]=enso("elnino"); S["lanina"]=enso("lanina"); S["neutro"]=enso("neutro")

# ---------- mapa do Brasil (malha esquemática do projeto, cor única) ----------
def brasil():
    src=(P/"assets/maps/brasil-regioes.svg").read_text(encoding="utf-8")
    ps=re.findall(r'<path id="svg-(?!sc)[a-z-]+"[^>]* d="([^"]+)"',src)
    o=r(0,0,W,H,SKY)
    reg="".join(f'<path d="{d}"/>' for d in ps)
    o+=g(f'<g fill="{TEAL_L}" stroke="{WHITE}" stroke-width="4" stroke-linejoin="round">{reg}</g>',"translate(108 110) scale(.5)")
    return svg(o,SKY)
S["brasil"]=brasil()

# ---------- celular com mensagem de alerta ----------
def celular():
    o=el(240,280,170,170,"#CFE2E2")
    o+=r(150,120,180,330,PET,26)+r(160,134,160,302,"#F8FAF9",18)+r(200,142,80,8,PET,4)
    o+=r(172,168,136,26,TEAL,6)+r(180,177,60,8,WHITE,4)
    o+=r(172,206,136,92,WHITE,10,'stroke="#C9D6D8" stroke-width="2"')+po([(188,222),(204,250),(172,250)][::1],"none")
    o+=warn(204,252,.62)+r(226,226,70,8,PET,3)+r(226,242,56,6,SKY_D,3)+r(226,256,62,6,SKY_D,3)+r(226,270,36,6,SKY_D,3)
    o+=r(172,312,136,56,WHITE,10,'stroke="#C9D6D8" stroke-width="2"')+ci(192,340,10,TEAL_L)+r(210,328,80,7,PET,3)+r(210,342,60,6,SKY_D,3)
    o+=r(172,378,136,40,WHITE,10,'stroke="#C9D6D8" stroke-width="2"')+r(184,394,100,6,SKY_D,3)
    o+=pa("M342 190q22 -18 8 -44M360 204q36 -30 14 -80",stroke=TEAL,sw=4)
    return svg(o,SKY)
S["celular"]=celular()

# ---------- quintal com água parada ----------
def quintal():
    o=r(0,0,W,H,SKY)+cloud(380,170,1.1,"#EEF4F5")+cloud(90,150,.8,"#EEF4F5")
    o+=r(0,236,W,12,SAND_D)+"".join(r(x,214,14,34,WALL_D) for x in range(8,W,40))+r(0,248,W,300,GRN)
    o+=r(0,420,W,120,GRN_D,0,'opacity=".25"')
    # pneu com água
    o+=el(130,380,78,28,PET)+el(130,376,58,18,WATER)+el(130,374,22,6,WATER_D,'opacity=".6"')
    o+=pa("M72 380q4 24 58 26t58 -26",PET)
    # balde com água
    o+=pa("M268 300h108l-14 120H282z",MUD_D)+el(322,300,54,12,WATER)+el(322,300,54,12,"none",'stroke="#7A6347" stroke-width="5"')+pa("M270 300q52 -64 104 0",stroke=PET,sw=3)
    # vaso com prato cheio
    o+=pa("M200 408h60l-8 -44h-44z",TERRA)+el(230,364,32,7,"#A94A28")+pa("M230 358q-24 -50 -8 -66M230 358q4 -40 26 -52M230 358q-6 -26 -34 -34",stroke=GRN_D,sw=5)
    o+=el(230,414,44,9,WATER)+el(230,411,34,5,WATER_D,'opacity=".5"')
    o+=el(370,440,46,9,WATER)+el(60,470,30,7,WATER)
    o+=mosquito(336,262,1.4)+mosquito(420,330,1)
    return svg(o)
S["quintal"]=quintal()

# ---------- calor ----------
def calor():
    o=ci(380,170,60,"#F2CE7A")+ci(380,170,42,"#F2BE4F")
    o+="".join(ln(380+math.cos(a/8*6.283)*78,170+math.sin(a/8*6.283)*78,380+math.cos(a/8*6.283)*98,170+math.sin(a/8*6.283)*98,"#E6B34A",6) for a in range(8))
    o+=r(0,380,W,160,"#E4DDC8")+el(190,424,150,18,SAND_D,'opacity=".6"')
    o+=tree(120,420,300,GRN,MUD_D)
    # pessoa sentada à sombra com copo
    o+=r(168,372,60,20,PET,6)  # banco
    o+=r(176,392,6,28,PET)+r(214,392,6,28,PET)
    o+=r(172,318,42,56,TEAL,12)+ci(193,298,14,"#C98F6B")+pa("M179 296a14 14 0 0 1 28 -4z",PET)
    o+=r(186,372,44,12,PET,6)+r(220,372,12,40,PET,4)
    o+=r(206,326,34,10,TEAL,5)+r(232,310,18,28,WHITE,3,'opacity=".95"')+r(233,320,16,17,WATER,2)
    o+=pa("M300 300q14 -20 0 -40t0 -40",stroke="#E6B34A",sw=4,extra='opacity=".7"')+pa("M330 320q14 -20 0 -40",stroke="#E6B34A",sw=4,extra='opacity=".7"')
    return svg(o,"#F0EAD8")
S["calor"]=calor()

# ---------- seca: torneira, jarra, panela ----------
def seca():
    o=r(0,0,W,300,WALL)+"".join(r(x,y,58,58,WALL_D,0,'opacity=".5"') for x in range(0,W,60) for y in range(0,300,60))
    o+=r(0,330,W,210,SAND)+r(0,320,W,22,"#EFE9DB")
    # torneira
    o+=pa("M70 130h54q20 0 20 20v26",stroke=SKY_D,sw=14)+r(130,172,28,14,SKY_D,3)+ci(144,206,6,WATER)+pa("M144 196q-7 12 0 18q7 -6 0 -18z",WATER)
    o+=el(130,324,60,10,"#C9D6D8")+r(70,300,120,26,"#E3EAEC",4)
    # jarra
    o+=pa("M214 214h76l8 110h-92z","#E7F1F2",'#9DB8BC',3)+pa("M216 262h72l4 62h-80z",WATER)+pa("M298 236q36 0 28 34t-28 20",stroke="#9DB8BC",sw=8)+r(210,208,86,10,"#9DB8BC",5)
    # panela com vapor
    o+=r(330,266,120,58,"#9BA8AC",8)+r(320,262,140,14,"#7D8B90",6)+r(310,290,20,10,"#7D8B90",5)+r(452,290,20,10,"#7D8B90",5)
    o+=pa("M356 244q-10 -16 0 -30t0 -30M392 244q-10 -16 0 -30t0 -30M428 244q-10 -16 0 -30t0 -30",stroke=WHITE,sw=5,extra='opacity=".9"')
    o+=r(300,324,180,10,PET,3)+r(0,420,W,6,SAND_D,0,'opacity=".6"')
    return svg(o,WALL)
S["seca"]=seca()

# ---------- lanterna no escuro ----------
def lanterna():
    BG="#173F48"
    o=r(0,0,W,H,BG)+r(0,370,W,170,"#0F2D34")
    # feixe de luz
    o+=po([(250,282),(480,150),(480,400),(250,306)],"#F2D98A",'opacity=".22"')+po([(250,290),(480,230),(480,350),(250,300)],"#F2D98A",'opacity=".25"')
    # lanterna (corpo + cabeça)
    o+=r(150,278,70,34,"#26515B",6)+pa("M220 270l42 -16v76l-42 -16z","#3E6E78")+r(255,262,10,62,"#F2D98A",3)+r(160,288,50,6,"#4A7B86",3)
    o+=r(156,312,40,40,"#26515B",6)+ci(176,332,8,YEL)
    # pilhas
    o+=r(120,370,22,52,"#E6B34A",5)+r(125,364,12,8,"#E6B34A",2)+r(150,370,22,52,"#E6B34A",5)+r(155,364,12,8,"#E6B34A",2)
    o+=r(120,390,22,8,PET,0)+r(150,390,22,8,PET,0)
    # rádio
    o+=r(250,356,120,70,"#3E6E78",8)+ci(286,392,22,"#C6D6D8")+ci(286,392,13,"#3E6E78")+r(322,376,36,6,"#C6D6D8",3)+r(322,392,36,6,"#C6D6D8",3)+r(322,408,24,6,"#C6D6D8",3)+ln(350,356,396,310,"#C6D6D8",4)
    o+=r(0,426,W,4,"#0B2228")
    o+="".join(ci(x,y,2,"#F2D98A",'opacity=".5"') for x,y in [(60,90),(400,70),(300,130),(120,170),(430,200),(40,250)])
    return svg(o,BG)
S["lanterna"]=lanterna()

# ---------- alimentos ----------
def alimentos():
    o=r(0,0,W,H,WALL)+r(0,330,W,210,"#C9A97E")+r(0,324,W,14,"#B79566")
    def lata(x,c,band):
        return r(x,230,78,100,c,6)+r(x,252,78,36,band,0)+el(x+39,230,39,9,"#CFD6D8")+el(x+39,330,39,9,c)+r(x+12,263,54,6,WHITE,3)+r(x+22,275,34,5,WHITE,2)
    o+=lata(70,"#8DA698","#6E8C7E")+lata(160,"#C9886A","#B36D4E")+lata(250,"#7FA2AC","#5F8793")
    # barras de cereal
    o+=g(r(0,0,110,34,"#D9B66A",6)+r(0,10,110,14,"#B9893A")+r(10,6,40,6,WHITE,3,'opacity=".8"'),"translate(300 296) rotate(-8)")
    o+=g(r(0,0,110,34,"#8FA877",6)+r(0,10,110,14,"#6E8A58")+r(10,6,40,6,WHITE,3,'opacity=".8"'),"translate(318 346) rotate(6)")
    # abridor
    o+=pa("M70 380l90 20",stroke="#7D8B90",sw=8)+ci(66,379,12,"#7D8B90")+ci(66,379,5,"#C9A97E")+pa("M158 398l14 -10",stroke="#7D8B90",sw=6)
    return svg(o,WALL)
S["alimentos"]=alimentos()

# ---------- documentos em saco plástico ----------
def documentos():
    o=r(0,0,W,H,"#E8EFEE")+r(0,360,W,180,"#C9A97E")+r(0,354,W,12,"#B79566")
    # saco
    o+=r(96,170,288,206,"#FFFFFF",18,'opacity=".55" stroke="#9DB8BC" stroke-width="4"')
    o+=g(hand_sheet(0,0,110,140,WHITE,5),"translate(130 196) rotate(-6)")+g(hand_sheet(0,0,110,140,"#F4F7F7",4),"translate(210 190) rotate(4)")
    o+=r(300,236,70,46,TEAL,6)+ci(318,252,8,WHITE)+r(332,246,28,5,WHITE,2)+r(332,258,22,5,WHITE,2)
    o+=r(104,176,272,24,"#FFFFFF",8,'opacity=".6"')+r(104,196,272,5,TEAL,2)+ci(240,198,9,TEAL)+r(232,198,16,26,TEAL,4)
    o+=r(96,170,288,206,"none",18,'stroke="#9DB8BC" stroke-width="4"')
    # lista de telefones
    o+=g(hand_sheet(0,0,86,110,"#FFF8EF",6,"#C9A97E")+ci(14,12,0,TEAL),"translate(380 330) rotate(10)")
    o+=pa("M395 362l-4 4M396 352l22 0",stroke=SKY_D,sw=0)
    return svg(o,"#E8EFEE")
S["documentos"]=documentos()

# ---------- rua alagada (perspectiva) ----------
def rua():
    VP=(240,296)
    o=r(0,0,W,H,"#D3DEE0")+cloud(110,120,1.3,"#E7EEF0")+cloud(380,100,1.1,"#E7EEF0")
    # colinas ao fundo
    o+=pa("M0 262Q60 232 120 252T240 242T360 250T480 236V300H0Z",GRN_L)
    # casas ao fundo
    o+=house(222,300,34,30,WALL,TERRA)+house(268,302,26,24,"#E9DFCB","#8C6B4F")
    # muros laterais (perspectiva)
    o+=po([(0,150),(206,282),(206,332),(0,470)],WALL)+po([(480,150),(274,282),(274,332),(480,470)],"#EDE3D2")
    o+=po([(0,150),(206,282),(206,276),(0,138)],"#B0654A")+po([(480,150),(274,282),(274,276),(480,138)],"#9A5A44")
    # portões
    o+=po([(30,262),(86,298),(86,372),(30,410)],"#7D8B90")+po([(404,262),(450,296),(450,372),(404,410)],"#6E7C82")
    # água
    o+=po([(0,470),(206,332),(274,332),(480,470),(480,540),(0,540)],WATER)
    o+=po([(206,332),(274,332),(250,316),(230,316)],WATER_D)
    o+=ripples(40,440,350,520,WATER_D,8)
    # reflexo das casas
    o+=po([(0,470),(60,430),(120,470)],WATER_D,'opacity=".25"')
    # postes e fios
    o+=r(66,120,9,300,PET)+r(40,138,62,6,PET)+r(150,214,6,150,PET)+r(136,224,34,5,PET)
    o+=pa("M40 141Q150 150 220 276M102 141Q170 170 230 280M136 226Q190 240 232 286",stroke=PET,sw=1.6)
    # árvore
    o+=tree(400,420,260,GRN,MUD_D)+ci(430,200,70,GRN)
    return svg(o,"#D3DEE0")
S["rua"]=rua()

# ---------- resgate ----------
def resgate():
    o=r(0,0,W,H,"#D3DEE0")+cloud(100,150,1.2,"#E7EEF0")+cloud(390,130,1,"#E7EEF0")+pa("M0 290Q70 262 150 282T300 270T480 286V330H0Z",GRN_L)
    o+=r(0,320,W,220,WATER)
    # casa quase submersa
    o+=r(80,300,160,60,WALL)+po([(60,300),(160,226),(260,300)],TERRA)+r(130,310,34,50,PET,3)
    o+=r(0,352,W,188,WATER,0,'opacity=".92"')+ripples(20,460,370,520,WATER_D,8)
    # pessoa no telhado acenando
    o+=person(160,262,.46,RED,PET,"#C98F6B",PET,False)+pa("M168 214l8 -30",stroke="#C98F6B",sw=5)+pa("M152 214l-10 -26",stroke="#C98F6B",sw=5)
    # barco
    o+=pa("M270 372h170l-20 34h-130z",TERRA)+pa("M270 372h170l-4 8h-162z","#9A3E20")+r(300,356,40,16,SAND,3)
    o+=person(380,372,.46,"#E6B34A",PET,"#C98F6B",PET,True)+person(330,372,.4,"#E6B34A",PET,"#C98F6B",PET,True)
    o+=pa("M230 420q40 -10 80 0",stroke=WATER_D,sw=3)+ripples(240,470,410,440,WHITE,3)
    return svg(o,"#D3DEE0")
S["resgate"]=resgate()

# ---------- tomada e aparelho com água entrando ----------
def tomada():
    o=r(0,0,W,H,WALL)+r(0,330,W,16,WALL_D)+r(0,346,W,194,SAND)
    o+=r(0,0,W,20,WALL_D,0,'opacity=".4"')
    # tomada na parede
    o+=r(98,280,56,56,"#FFFFFF",8,'stroke="#C9D6D8" stroke-width="3"')+r(112,298,8,18,PET,2)+r(132,298,8,18,PET,2)
    # plugue e cabo
    o+=r(100,332,52,24,PET,6)+pa("M126 356q-10 40 40 56t80 18",stroke=PET,sw=6)
    # ventilador
    o+=r(318,384,12,36,GRN_D)+el(324,424,34,8,GRN_D)+ci(324,346,46,"#EEF4F5")+ci(324,346,46,"none",'stroke="#9DB8BC" stroke-width="5"')+ci(324,346,10,GRN_D)
    o+="".join(po([(324,346),(324+math.cos(a)*36-math.sin(a)*12,346+math.sin(a)*36+math.cos(a)*12),(324+math.cos(a)*36+math.sin(a)*12,346+math.sin(a)*36-math.cos(a)*12)],TEAL_L) for a in (0.4,2.5,4.6))
    o+=pa("M246 430q40 14 78 -8",stroke=PET,sw=6)
    # água entrando
    o+=pa("M0 440Q120 422 240 440T480 436V540H0Z",WATER)+ripples(30,440,455,525,WATER_D,6)
    o+=warn(240,228,1.0)+pa("M215 262l-18 18",stroke=SKY_D,sw=0)
    return svg(o,WALL)
S["tomada"]=tomada()

# ---------- encosta com rachaduras ----------
def encosta():
    o=r(0,0,W,H,"#BFCDD0")+cloud(110,130,1.4,STORM)+cloud(360,110,1.3,STORM)+cloud(260,160,1.2,STORM_D)
    o+=rain(0,170,W,300,"#6F878E",30)
    o+=pa("M0 250Q120 230 230 300T480 400V540H0Z",GRN)+pa("M0 340Q140 330 250 390T480 470V540H0Z",GRN_D)
    # barro escorrendo
    o+=pa("M318 372Q360 392 380 430Q396 452 430 470H292Q300 420 318 372Z",MUD)
    # árvore inclinada
    o+=g(tree(0,0,170,GRN_D,MUD_D),"translate(110 346) rotate(-16)")
    # casa com rachaduras
    o+=po([(208,392),(208,314),(300,314),(300,392)],WALL)+po([(198,314),(254,270),(310,314)],TERRA)+r(222,346,26,46,PET,3)+r(262,332,24,24,TEAL_L,3)
    o+=pa("M270 316l-8 20l10 14l-8 22l8 20",stroke=PET,sw=3)+pa("M218 318l8 14l-6 12",stroke=PET,sw=2)
    o+=po([(196,392),(312,392),(330,404),(180,404)],MUD_D)
    return svg(o,"#BFCDD0")
S["encosta"]=encosta()

# ---------- vento forte ----------
def vento():
    o=r(0,0,W,H,"#D7E3E5")+"".join(wind(x,y,L) for x,y,L in [(40,170,120),(220,210,140),(90,260,150),(300,140,100)])
    o+=r(0,400,W,140,SAND)+r(0,392,W,16,SAND_D)
    # prédio firme
    o+=r(290,200,150,200,"#EDE3D2")+r(284,192,162,12,"#9A5A44")
    for yy in (222,278,334):
        for xx in (308,370): o+=r(xx,yy,44,34,TEAL_L,3)+ln(xx+22,yy,xx+22,yy+34,WHITE,2)
    o+=r(350,350,38,50,PET,3)
    # árvores inclinadas
    for x,h,rot in [(70,210,22),(190,170,28)]:
        o+=g(r(-6,-h*.5,12,h*.5,MUD_D)+ci(0,-h*.62,h*.34,GRN)+ci(-h*.22,-h*.46,h*.22,GRN)+ci(h*.22,-h*.5,h*.22,GRN),f"translate({x} 404) rotate({rot})")
    # placa inclinada
    o+=g(r(-3,-90,6,90,PET)+r(-26,-120,52,34,YEL,4),"translate(250 404) rotate(14)")
    # folhas voando
    o+="".join(g(el(0,0,9,4,GRN),f"translate({x} {y}) rotate({a})") for x,y,a in [(120,120,30),(200,100,-20),(280,300,40),(40,330,10),(160,330,-35)])
    return svg(o,"#D7E3E5")
S["vento"]=vento()

# ---------- raios ----------
def raios():
    o=r(0,0,W,H,"#9DB0B6")+cloud(110,120,1.9,STORM_D)+cloud(290,100,2.1,"#55696F")+cloud(430,150,1.4,STORM_D)
    o+=rain(0,190,W,420,"#E7EEF0",32,2,18)
    o+=bolt(230,160,2.2)
    o+=pa("M0 400Q140 380 260 396T480 388V540H0Z",GRN)+r(0,440,W,100,GRN_D)
    o+=tree(170,420,230,GRN_D,MUD_D)
    o+=house(380,412,60,46,WALL,TERRA)+r(402,386,16,16,YEL,2)
    return svg(o,"#9DB0B6")
S["raios"]=raios()

# ---------- fio caído ----------
def fios():
    o=r(0,0,W,H,"#DCE7E8")+cloud(100,130,1.2,"#EEF4F5")+cloud(400,110,1,"#EEF4F5")
    o+=pa("M0 300Q100 280 200 296T480 290V400H0Z",GRN_L)+house(40,350,100,70,WALL,TERRA)+house(350,350,90,64,"#E9DFCB","#8C6B4F")
    o+=r(0,400,W,140,"#B9B6AA")+r(0,396,W,10,"#CFCCC0")+r(0,470,W,5,"#A5A296",0,'opacity=".6"')
    # poste inclinado
    o+=g(pole(0,0,260),"translate(330 404) rotate(-9)")
    # fio intacto até a direita + fio caído
    o+=pa("M300 168Q380 190 480 176",stroke=PET,sw=2.4)+pa("M300 184Q250 260 226 340T180 440q-14 14 -4 22",stroke=PET,sw=3.5)
    o+=pa("M300 196Q252 250 222 330",stroke=PET,sw=0)
    # árvore caída/galhos
    o+=g(r(0,0,170,18,MUD_D,8)+ci(40,-6,26,GRN)+ci(80,-14,20,GRN)+ci(10,10,22,GRN),"translate(40 456) rotate(-4)")
    o+=warn(160,420,.75)+bolt(176,446,.16,"#E6B34A")
    return svg(o,"#DCE7E8")
S["fios"]=fios()

# ---------- carro fechado ao sol ----------
def carro():
    o=r(0,0,W,H,"#F0EAD8")+ci(400,150,52,"#F2CE7A")+ci(400,150,36,"#F2BE4F")
    o+="".join(ln(400+math.cos(a/8*6.283)*66,150+math.sin(a/8*6.283)*66,400+math.cos(a/8*6.283)*84,150+math.sin(a/8*6.283)*84,YEL,6) for a in range(8))
    o+=r(0,400,W,140,"#CFCCC0")+r(0,394,W,10,"#E1DED2")+el(240,452,200,20,"#B6B3A6",'opacity=".6"')+r(40,500,110,8,WHITE,2,'opacity=".7"')+r(190,500,110,8,WHITE,2,'opacity=".7"')
    o+=car(110,430,2.2,TEAL,"#C5DADA")
    # criança no banco de trás
    o+=ci(204,330,15,"#C98F6B")+pa("M189 326a15 15 0 0 1 30 -4z",PET)+r(190,346,28,26,RED,8)
    o+=pa("M150 372q10 -10 24 -10",stroke="#8DB0B3",sw=0)
    # ondas de calor sobre o teto
    o+=pa("M150 270q14 -16 0 -32t0 -32M210 270q14 -16 0 -32t0 -32M270 270q14 -16 0 -32t0 -32",stroke=TERRA,sw=4,extra='opacity=".6"')
    return svg(o,"#F0EAD8")
S["carro"]=carro()

# ---------- limpeza depois da enchente ----------
def limpeza():
    o=r(0,0,W,H,WALL)+r(0,0,W,20,WALL_D,0,'opacity=".4"')
    o+=r(0,290,W,60,MUD,0,'opacity=".55"')+pa("M0 292q40 12 80 0t80 0t80 0t80 0t80 0t80 0",stroke=MUD_D,sw=3)
    o+=r(0,430,W,110,MUD)+el(150,520,120,12,MUD_D,'opacity=".6"')+el(380,490,90,10,MUD_D,'opacity=".5"')
    # janela
    o+=r(60,110,110,110,"#CFE2E2",4)+r(60,110,110,110,"none",4,'stroke="#EFE9DB" stroke-width="8"')+ln(115,110,115,220,"#EFE9DB",6)+ln(60,165,170,165,"#EFE9DB",6)
    # balde
    o+=pa("M380 400h70l-8 60h-54z","#7D8B90")+el(415,400,35,8,"#5C6A6F")+pa("M382 402q33 -44 66 0",stroke=PET,sw=3)
    # pessoa de botas e luvas com rodo
    o+=ln(300,260,196,440,MUD_D,7)+r(176,436,48,10,"#7D8B90",3)
    o+=r(262,392,18,48,"#1F5C64",4)+r(284,392,18,48,"#1F5C64",4)+r(256,436,30,22,"#1B2F33",6)+r(284,436,30,22,"#1B2F33",6)
    o+=r(256,310,48,88,TEAL,12)+ci(280,290,17,"#C98F6B")+pa("M262 286a18 18 0 0 1 36 -2z",TERRA)
    o+=pa("M262 330l-34 36",stroke=TEAL,sw=16)+pa("M298 330l-18 48",stroke=TEAL,sw=16)
    o+=ci(226,368,10,YEL)+ci(270,386,10,YEL)
    return svg(o,WALL)
S["limpeza"]=limpeza()

for k,v in S.items(): (OUT/f"{k}.svg").write_text(v,encoding="utf-8")
print(len(S),"ilustrações em",OUT)
