#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Evolution Kids — gerador original do PDF (reportlab)."""
import math, os, random
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

random.seed(42)
W, H = A4
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evolution-kids.pdf")
pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

INK = HexColor("#263238"); GRAY = HexColor("#90A4AE"); LIGHT = HexColor("#ECEFF1")
TRACKS = {
 "motora":   ("Coordenação Motora", HexColor("#EF6C00")),
 "fonologica":("Consciência Fonológica", HexColor("#6A1B9A")),
 "vogais":   ("Vogais", HexColor("#C62828")),
 "alfabeto": ("Alfabeto", HexColor("#1565C0")),
 "silabas":  ("Sílabas", HexColor("#2E7D32")),
 "palavras": ("Primeiras Palavras", HexColor("#00838F")),
 "numeros":  ("Números Iniciais", HexColor("#4527A0")),
}
page_no = 0; activity_no = 0

def footer(c, track=None):
    c.setFont("Sans", 8); c.setFillColor(GRAY)
    c.drawString(15*mm, 10*mm, "Evolution Kids — uso familiar, imprimir quantas vezes quiser")
    c.drawRightString(W-15*mm, 10*mm, str(page_no))

def header(c, track, title, instruction):
    global activity_no
    activity_no += 1
    name, color = TRACKS[track]
    c.setFillColor(color); c.roundRect(12*mm, H-30*mm, W-24*mm, 18*mm, 4*mm, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("Sans-Bold", 10)
    c.drawString(17*mm, H-19*mm, f"{name.upper()}  •  ATIVIDADE {activity_no}")
    c.setFont("Sans-Bold", 17); c.drawString(17*mm, H-26.5*mm, title)
    c.setFillColor(INK); c.setFont("Sans", 11.5)
    c.drawString(15*mm, H-38*mm, instruction)
    c.setStrokeColor(LIGHT); c.setLineWidth(1); c.line(15*mm, H-41*mm, W-15*mm, H-41*mm)

def new_page(c, track, title, instruction):
    global page_no
    if page_no: c.showPage()
    page_no += 1
    header(c, track, title, instruction); footer(c, track)

def wrap(c, text, x, y, width, font="Sans", size=11, leading=15):
    c.setFont(font, size); words = text.split(); line = ""
    for w in words:
        if c.stringWidth(line+" "+w, font, size) > width and line:
            c.drawString(x, y, line); y -= leading; line = w
        else: line = (line+" "+w).strip()
    if line: c.drawString(x, y, line); y -= leading
    return y

def dotted_letter(c, ch, x, y, size=54):
    c.setFont("Sans-Bold", size); c.setFillColor(HexColor("#CFD8DC"))
    c.drawCentredString(x, y, ch)
    c.setFillColor(INK)

def box(c, x, y, w, h, r=3*mm):
    c.setStrokeColor(GRAY); c.setLineWidth(1.2); c.setFillColor(white)
    c.roundRect(x, y, w, h, r, stroke=1, fill=1)

def star(c, cx, cy, r=7*mm):
    c.setStrokeColor(HexColor("#F9A825")); c.setFillColor(HexColor("#FFF8E1")); c.setLineWidth(1.4)
    p = c.beginPath()
    for i in range(10):
        ang = math.pi/2 + i*math.pi/5; rad = r if i % 2 == 0 else r*0.45
        x, y = cx+rad*math.cos(ang), cy+rad*math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close(); c.drawPath(p, stroke=1, fill=1)

def shape(c, kind, cx, cy, r=13*mm, fill=None):
    c.setStrokeColor(INK); c.setLineWidth(1.6)
    if fill: c.setFillColor(fill)
    if kind == "circulo": c.circle(cx, cy, r, stroke=1, fill=1 if fill else 0)
    elif kind == "quadrado": c.rect(cx-r, cy-r, 2*r, 2*r, stroke=1, fill=1 if fill else 0)
    elif kind == "triangulo":
        p=c.beginPath(); p.moveTo(cx,cy+r); p.lineTo(cx-r,cy-r); p.lineTo(cx+r,cy-r); p.close()
        c.drawPath(p, stroke=1, fill=1 if fill else 0)
    elif kind == "estrela": star(c, cx, cy, r)
    elif kind == "coracao":
        p=c.beginPath(); p.moveTo(cx,cy-r)
        p.curveTo(cx-1.6*r,cy+0.1*r,cx-0.8*r,cy+1.3*r,cx,cy+0.45*r)
        p.curveTo(cx+0.8*r,cy+1.3*r,cx+1.6*r,cy+0.1*r,cx,cy-r)
        c.drawPath(p, stroke=1, fill=1 if fill else 0)
    elif kind == "sol":
        c.circle(cx,cy,r*0.55,stroke=1,fill=1 if fill else 0)
        for i in range(8):
            a=i*math.pi/4; c.line(cx+r*0.7*math.cos(a),cy+r*0.7*math.sin(a),cx+r*math.cos(a),cy+r*math.sin(a))
    elif kind == "lua":
        p=c.beginPath(); p.arc(cx-r,cy-r,cx+r,cy+r,startAng=60,extent=240); c.drawPath(p,stroke=1,fill=0)
        p=c.beginPath(); p.arc(cx-r*0.2,cy-r,cx+r*1.4,cy+r,startAng=110,extent=140); c.drawPath(p,stroke=1,fill=0)
    elif kind == "flor":
        for i in range(6):
            a=i*math.pi/3; c.circle(cx+r*0.55*math.cos(a),cy+r*0.55*math.sin(a),r*0.42,stroke=1,fill=1 if fill else 0)
        c.circle(cx,cy,r*0.32,stroke=1,fill=0)
    elif kind == "casa":
        c.rect(cx-r*0.8,cy-r,cx*0+1.6*r,1.3*r,stroke=1,fill=1 if fill else 0)
        p=c.beginPath(); p.moveTo(cx-r,cy+0.3*r); p.lineTo(cx,cy+r); p.lineTo(cx+r,cy+0.3*r); p.close(); c.drawPath(p,stroke=1,fill=0)
        c.rect(cx-r*0.25,cy-r,0.5*r,0.8*r,stroke=1,fill=0)
    elif kind == "arvore":
        c.rect(cx-r*0.15,cy-r,0.3*r,0.9*r,stroke=1,fill=0)
        c.circle(cx,cy+r*0.35,r*0.7,stroke=1,fill=1 if fill else 0)
    elif kind == "peixe":
        p=c.beginPath(); p.moveTo(cx-r,cy); p.curveTo(cx-r*0.3,cy+r*0.8,cx+r*0.5,cy+r*0.8,cx+r*0.7,cy)
        p.curveTo(cx+r*0.5,cy-r*0.8,cx-r*0.3,cy-r*0.8,cx-r,cy); c.drawPath(p,stroke=1,fill=1 if fill else 0)
        p=c.beginPath(); p.moveTo(cx+r*0.7,cy); p.lineTo(cx+r,cy+r*0.6); p.lineTo(cx+r,cy-r*0.6); p.close(); c.drawPath(p,stroke=1,fill=0)
        c.circle(cx-r*0.45,cy+r*0.15,1.2*mm,stroke=1,fill=1)
    elif kind == "borboleta":
        c.ellipse(cx-r,cy,cx,cy+r,stroke=1,fill=1 if fill else 0)
        c.ellipse(cx,cy,cx+r,cy+r,stroke=1,fill=1 if fill else 0)
        c.ellipse(cx-r*0.8,cy-r,cx,cy,stroke=1,fill=0)
        c.ellipse(cx,cy-r,cx+r*0.8,cy,stroke=1,fill=0)
        c.line(cx,cy+r*0.9,cx,cy-r*0.9)
    c.setFillColor(INK)

# ---------------- front matter ----------------
def front(c):
    global page_no
    page_no += 1
    c.setFillColor(HexColor("#FFF3E0")); c.rect(0,0,W,H,stroke=0,fill=1)
    for i,(k,x,y,col) in enumerate([("sol",35,245,HexColor("#FFE082")),("estrela",175,250,HexColor("#FFF59D")),
        ("flor",30,60,HexColor("#F8BBD0")),("borboleta",178,62,HexColor("#B3E5FC")),("coracao",105,38,HexColor("#FFCDD2"))]):
        shape(c,k,x*mm,y*mm,14*mm,fill=col)
    c.setFillColor(HexColor("#6A1B9A")); c.setFont("Sans-Bold", 34)
    c.drawCentredString(W/2, H-75*mm, "Evolution Kids")
    c.drawCentredString(W/2, H-90*mm, "Alfabetização em Casa")
    c.setFillColor(INK); c.setFont("Sans", 15)
    c.drawCentredString(W/2, H-105*mm, "180 atividades imprimíveis para crianças de 4 a 7 anos")
    c.setFont("Sans", 12)
    c.drawCentredString(W/2, H-118*mm, "Letras • sons • sílabas • primeiras palavras • traçado • números")
    box(c, 45*mm, H-155*mm, W-90*mm, 24*mm)
    c.setFillColor(INK); c.setFont("Sans", 12)
    c.drawCentredString(W/2, H-140*mm, "Nome da criança: ___________________________")
    c.drawCentredString(W/2, H-149*mm, "Começamos em: ____ / ____ / ________")
    c.setFont("Sans", 10); c.setFillColor(GRAY)
    c.drawCentredString(W/2, 18*mm, "Material de prática para fazer junto com um adulto. Imprima em A4, colorido ou preto e branco.")
    # guia
    c.showPage(); page_no += 1; footer(c)
    c.setFillColor(HexColor("#6A1B9A")); c.setFont("Sans-Bold", 22)
    c.drawString(15*mm, H-25*mm, "Guia rápido para o adulto")
    y = H-38*mm; c.setFillColor(INK)
    paras = [
      ("Como usar", "Escolha 1 a 3 atividades por vez, em sessões curtas de 10 a 20 minutos. Leia a instrução em voz alta, faça o primeiro exemplo junto e deixe a criança tentar. Elogie o esforço, não só o acerto."),
      ("Ordem sugerida", "Comece pela Coordenação Motora e pela Consciência Fonológica, avance para Vogais e Alfabeto, depois Sílabas e Primeiras Palavras. Os Números Iniciais podem entrar em qualquer semana, como pausa divertida."),
      ("Sem pressa e sem comparação", "Cada criança tem seu ritmo. Este kit é material de prática e brincadeira com letras e sons; ele não promete alfabetização em prazo determinado e não substitui a escola nem a avaliação de profissionais de educação ou saúde."),
      ("Materiais", "Lápis grosso ou giz de cera, borracha, tesoura sem ponta (com supervisão) nas páginas de recorte e, se quiser, canetinhas para colorir. Imprima de novo as páginas favoritas: repetir faz parte do aprendizado."),
      ("Sinais de progresso", "Reconhecer o som inicial das palavras, nomear vogais, tentar escrever o próprio nome, separar palavras em sílabas batendo palmas e ler sílabas simples são conquistas para comemorar — anote a data no calendário de prática."),
    ]
    for t, txt in paras:
        c.setFont("Sans-Bold", 13); c.setFillColor(HexColor("#6A1B9A")); c.drawString(15*mm, y, t); y -= 6*mm
        c.setFillColor(INK); y = wrap(c, txt, 15*mm, y, W-30*mm, size=11.5, leading=16); y -= 5*mm
    # plano 30 dias (2 páginas)
    plan = [
      "Motora 1–3 + Fonológica 1–2","Motora 4–6 + Fonológica 3–4","Motora 7–9 + Vogais A","Motora 10–12 + Vogais E",
      "Fonológica 5–7 + Vogais I","Motora 13–15 + Vogais O","Fonológica 8–10 + Vogais U","Revisão: vogais + Números 1",
      "Alfabeto B e C","Alfabeto D e F","Fonológica 11–13 + Números 2","Alfabeto G e H","Alfabeto J e L",
      "Motora 16–18 + Fonológica 14–15","Alfabeto M e N","Alfabeto P e Q","Sílabas BA–BE–BI–BO–BU","Sílabas CA–CE–CI–CO–CU",
      "Alfabeto R e S","Alfabeto T e V","Sílabas DA–DE–DI–DO–DU + Números 3","Sílabas FA–FE–FI–FO–FU",
      "Alfabeto X, Y, Z, K, W","Sílabas GA/GE e JA/JE","Sílabas LA/LE e MA/ME","Sílabas NA/NE e PA/PE",
      "Sílabas RA/RE e SA/SE","Sílabas TA/TE e VA/VE","Primeiras Palavras 1–4","Primeiras Palavras 5–8 + certificado"]
    for part in range(2):
        c.showPage(); page_no += 1; footer(c)
        c.setFillColor(HexColor("#6A1B9A")); c.setFont("Sans-Bold", 22)
        c.drawString(15*mm, H-25*mm, f"Plano de uso de 30 dias ({part+1}/2)")
        c.setFillColor(INK); c.setFont("Sans", 11)
        c.drawString(15*mm, H-33*mm, "Um roteiro leve: 10 a 20 minutos por dia. Marque o dia feito e celebre cada estrela.")
        y = H-45*mm
        for i in range(15):
            d = part*15+i+1
            box(c, 15*mm, y-11*mm, W-30*mm, 13*mm)
            c.setFont("Sans-Bold", 12); c.drawString(19*mm, y-6.5*mm, f"Dia {d}")
            c.setFont("Sans", 11.5); c.drawString(42*mm, y-6.5*mm, plan[d-1])
            star(c, W-24*mm, y-4.5*mm, 5*mm)
            y -= 15.5*mm
    # sumário
    c.showPage(); page_no += 1; footer(c)
    c.setFillColor(HexColor("#6A1B9A")); c.setFont("Sans-Bold", 22)
    c.drawString(15*mm, H-25*mm, "O que tem no kit")
    rows = [("Coordenação Motora","30 atividades","traçados, formas, labirintos e recorte"),
      ("Consciência Fonológica","30 atividades","rimas, sons iniciais e sílabas com palmas"),
      ("Vogais","25 atividades","A, E, I, O, U com palavras e traçado"),
      ("Alfabeto","42 atividades","as 21 consoantes, 2 páginas cada"),
      ("Sílabas","30 atividades","famílias silábicas e leitura de sílabas"),
      ("Primeiras Palavras","15 atividades","completar, ligar e ler palavras e frases"),
      ("Números Iniciais","8 atividades","números de 1 a 10, contar e comparar")]
    y = H-42*mm
    for (name, qty, desc), (_, col) in zip(rows, TRACKS.values()):
        c.setFillColor(col); c.roundRect(15*mm, y-16*mm, W-30*mm, 20*mm, 3*mm, stroke=0, fill=1)
        c.setFillColor(white); c.setFont("Sans-Bold", 14); c.drawString(20*mm, y-4*mm, name)
        c.setFont("Sans", 11); c.drawString(20*mm, y-11*mm, f"{qty} — {desc}")
        y -= 25*mm
    c.setFillColor(INK); c.setFont("Sans-Bold", 13)
    c.drawCentredString(W/2, y-2*mm, "Total: 180 atividades + guia do adulto + plano de 30 dias")

# ---------------- data ----------------
LETTER_WORDS = {
 "B":[("bola","circulo"),("banana","lua"),("borboleta","borboleta")],
 "C":[("casa","casa"),("coração","coracao"),("cachorro","circulo")],
 "D":[("dado","quadrado"),("dedo","coracao"),("doce","estrela")],
 "F":[("flor","flor"),("foca","peixe"),("fogo","sol")],
 "G":[("gato","circulo"),("galinha","flor"),("girafa","arvore")],
 "H":[("hoje","sol"),("hora","circulo"),("hipopótamo","peixe")],
 "J":[("janela","quadrado"),("jacaré","peixe"),("jarra","flor")],
 "K":[("kiwi","circulo"),("kart","estrela"),("ketchup","coracao")],
 "L":[("lua","lua"),("livro","quadrado"),("laranja","circulo")],
 "M":[("maçã","coracao"),("macaco","arvore"),("mão","estrela")],
 "N":[("navio","triangulo"),("nuvem","circulo"),("nariz","coracao")],
 "P":[("pato","peixe"),("peixe","peixe"),("pipoca","flor")],
 "Q":[("queijo","triangulo"),("quarto","casa"),("quibe","circulo")],
 "R":[("rato","circulo"),("rosa","flor"),("roda","circulo")],
 "S":[("sol","sol"),("sapo","flor"),("sapato","estrela")],
 "T":[("tigre","circulo"),("tartaruga","circulo"),("trem","quadrado")],
 "V":[("vaca","flor"),("vela","estrela"),("violão","coracao")],
 "W":[("waffle","quadrado"),("web","circulo"),("windsurf","triangulo")],
 "X":[("xícara","coracao"),("xadrez","quadrado"),("xilofone","estrela")],
 "Y":[("yak","circulo"),("yoga","flor"),("yoyo","circulo")],
 "Z":[("zebra","quadrado"),("zero","circulo"),("zoológico","arvore")],
}
VOWELS = {"A":[("abelha","flor"),("avião","triangulo"),("árvore","arvore")],
 "E":[("elefante","circulo"),("estrela","estrela"),("escola","casa")],
 "I":[("igreja","casa"),("ilha","sol"),("índio","triangulo")],
 "O":[("ovo","circulo"),("olho","circulo"),("ônibus","quadrado")],
 "U":[("uva","circulo"),("urso","circulo"),("unicórnio","estrela")]}
RHYMES = [("gato","pato","sol"),("bola","cola","lua"),("flor","amor","casa"),("pão","mão","peixe"),
 ("lua","rua","bola"),("casa","asa","sol"),("dedo","medo","flor"),("rato","sapato","nuvem"),
 ("mel","papel","gato"),("luz","cruz","bola")]
INITIALS = [("B","bola","casa","sol"),("M","maçã","peixe","lua"),("P","pato","flor","trem"),
 ("S","sapo","bola","casa"),("L","lua","gato","dedo"),("F","flor","rato","sol"),
 ("C","casa","mel","pão"),("T","tigre","lua","bola"),("V","vaca","sol","casa"),("R","rosa","pato","mel")]
SYLLABLE_WORDS = {"BA":"banana","BE":"bebê","BI":"bico","BO":"bola","BU":"burro","CA":"casa","CE":"cenoura",
 "CI":"cidade","CO":"copo","CU":"cuia","DA":"dado","DE":"dedo","DI":"dia","DO":"doce","DU":"ducha",
 "FA":"faca","FE":"festa","FI":"fita","FO":"foca","FU":"funil","GA":"gato","GE":"gelo","GI":"girafa",
 "GO":"gola","GU":"gula","JA":"jarra","JE":"jeito","JI":"jiló","JO":"jogo","JU":"juba","LA":"lata",
 "LE":"leite","LI":"livro","LO":"lobo","LU":"lua","MA":"maçã","ME":"mel","MI":"milho","MO":"moto",
 "MU":"muro","NA":"navio","NE":"neve","NI":"ninho","NO":"nome","NU":"nuvem","PA":"pato","PE":"peixe",
 "PI":"pipoca","PO":"pote","PU":"pulo","RA":"rato","RE":"rede","RI":"rio","RO":"roda","RU":"rua",
 "SA":"sapo","SE":"semente","SI":"sino","SO":"sol","SU":"suco","TA":"tatu","TE":"telefone","TI":"tigre",
 "TO":"tomate","TU":"tucano","VA":"vaca","VE":"vela","VI":"violão","VO":"vovó","VU":"vulcão"}

# ---------------- tracks ----------------
def motora(c):
    kinds = ["linhas","curvas","ziguezague","ondas","espiral","formas","ligar","labirinto","recorte","desenho"]
    titles = {"linhas":"Siga as linhas retas","curvas":"Siga as curvas","ziguezague":"Zigue-zague divertido",
      "ondas":"Ondas do mar","espiral":"Espirais","formas":"Contorne as formas","ligar":"Ligue os pontos",
      "labirinto":"Labirinto fácil","recorte":"Recorte na linha","desenho":"Complete o desenho"}
    for i in range(30):
        kind = kinds[i % 10]
        instr = {"linhas":"Passe o lápis sobre as linhas tracejadas, da esquerda para a direita.",
          "curvas":"Siga o caminho curvo devagar, sem tirar o lápis do papel.",
          "ziguezague":"Suba e desça seguindo o zigue-zague até o fim da linha.",
          "ondas":"Faça ondas suaves seguindo o tracejado.",
          "espiral":"Comece no centro e siga a espiral até sair dela.",
          "formas":"Contorne cada forma e depois pinte do seu jeito.",
          "ligar":"Ligue os pontos na ordem dos números e descubra a figura.",
          "labirinto":"Ajude a estrela a chegar ao coração sem atravessar as paredes.",
          "recorte":"Com ajuda de um adulto, recorte sobre as linhas tracejadas.",
          "desenho":"Complete a metade que falta e pinte o desenho."}[kind]
        new_page(c, "motora", titles[kind], instr)
        c.setStrokeColor(GRAY); c.setLineWidth(1.6); c.setDash(4,4)
        if kind in ("linhas","curvas","ziguezague","ondas"):
            for row in range(5):
                y = H-65*mm-row*38*mm
                star(c, 22*mm, y, 5*mm); shape(c,"coracao",W-22*mm,y,6*mm)
                p=c.beginPath(); p.moveTo(32*mm,y)
                for x in range(32,179,3):
                    t=(x-32)/147
                    if kind=="linhas": yy=y
                    elif kind=="curvas": yy=y+14*mm*math.sin(t*math.pi*2)
                    elif kind=="ziguezague": yy=y+ (12*mm if (x//12)%2 else -12*mm)
                    else: yy=y+8*mm*math.sin(t*math.pi*6)
                    p.lineTo(x*mm,yy)
                c.drawPath(p,stroke=1,fill=0)
        elif kind=="espiral":
            for cx in (60*mm,150*mm):
                for cy in (H-95*mm,H-185*mm):
                    p=c.beginPath()
                    for a in range(0,720,6):
                        r=2+ a/720*26; x=cx+r*mm*math.cos(math.radians(a)); y=cy+r*mm*math.sin(math.radians(a))
                        p.moveTo(x,y) if a==0 else p.lineTo(x,y)
                    c.drawPath(p,stroke=1,fill=0)
        elif kind=="formas":
            shapes=["circulo","quadrado","triangulo","estrela","coracao","flor","sol","lua","casa"]
            for idx,s in enumerate(shapes):
                cx=(45+idx%3*60)*mm; cy=H-(80+idx//3*62)*mm
                shape(c,s,cx,cy,20*mm)
        elif kind=="ligar":
            pts=[(105,240),(125,205),(160,205),(132,182),(142,145),(105,168),(68,145),(78,182),(50,205),(85,205)]
            c.setDash()
            for idx,(x,y) in enumerate(pts,1):
                c.setFillColor(INK); c.circle(x*mm,y*mm,1.6*mm,stroke=0,fill=1)
                c.setFont("Sans-Bold",13); c.drawString((x+3)*mm,(y+2)*mm,str(idx))
            c.setFont("Sans",12); c.drawCentredString(W/2,105*mm,"Depois de ligar, pinte a estrela bem bonita!")
            star(c,W/2,75*mm,18*mm)
        elif kind=="labirinto":
            c.setDash(); c.setStrokeColor(INK); c.setLineWidth(2.4)
            x0,y0,x1,y1=30*mm,55*mm,W-30*mm,H-60*mm
            c.rect(x0,y0,x1-x0,y1-y0,stroke=1,fill=0)
            walls=[(30,210,130,210),(80,165,180,165),(30,120,130,120),(80,80,180,80)]
            for a,b,cc,d in walls: c.line(a*mm,b*mm,cc*mm,d*mm)
            star(c,45*mm,H-72*mm,8*mm); shape(c,"coracao",W-45*mm,68*mm,9*mm)
        elif kind=="recorte":
            for row in range(4):
                y=H-75*mm-row*45*mm
                c.line(20*mm,y,W-20*mm,y)
                c.setDash(); c.setFont("Sans",14); c.setFillColor(INK)
                c.drawString(20*mm,y+4*mm,"✂")
                c.setDash(4,4)
            c.setDash(); c.setFont("Sans",12); c.setFillColor(INK)
            c.drawCentredString(W/2,45*mm,"Cole as tirinhas numa folha e faça uma colagem!")
        elif kind=="desenho":
            c.setDash(); c.setStrokeColor(GRAY); c.line(W/2,H-55*mm,W/2,70*mm)
            shape(c,"borboleta",W/2-38*mm,H-105*mm,30*mm)
            shape(c,"flor",W/2-38*mm,H-185*mm,26*mm)
            c.setFillColor(INK); c.setFont("Sans",12)
            c.drawCentredString(W/2,55*mm,"Desenhe o outro lado igualzinho — ou do seu jeito!")
        c.setDash()

def fonologica(c):
    for i in range(30):
        mode = i % 3
        if mode == 0:
            a,b,odd = RHYMES[(i//3) % len(RHYMES)]
            new_page(c,"fonologica","Quem rima com quem?","Fale as palavras em voz alta e circule a que rima com a primeira.")
            words=[a,b,odd]; random.shuffle(words)
            c.setFont("Sans-Bold",30); c.setFillColor(HexColor("#6A1B9A"))
            box(c,65*mm,H-85*mm,80*mm,26*mm); c.drawCentredString(W/2,H-76*mm,a)
            for idx,w in enumerate(words):
                y=H-(125+idx*42)*mm; box(c,55*mm,y-16*mm,100*mm,26*mm)
                c.setFillColor(INK); c.setFont("Sans-Bold",26); c.drawCentredString(W/2,y-7*mm,w)
            # segunda rodada
            a2,b2,odd2 = RHYMES[((i//3)+5) % len(RHYMES)]
            c.setFont("Sans",12); c.drawCentredString(W/2,52*mm,f"Desafio oral: o que rima com “{a2}”?  ({b2} ou {odd2}?)")
        elif mode == 1:
            letter,w1,w2,w3 = INITIALS[(i//3) % len(INITIALS)]
            new_page(c,"fonologica",f"Som inicial: {letter}","Circule a palavra que começa com o som da letra em destaque.")
            c.setFont("Sans-Bold",64); c.setFillColor(HexColor("#6A1B9A")); c.drawCentredString(W/2,H-82*mm,letter)
            words=[w1,w2,w3]; random.shuffle(words)
            for idx,w in enumerate(words):
                y=H-(120+idx*42)*mm; box(c,55*mm,y-16*mm,100*mm,26*mm)
                c.setFillColor(INK); c.setFont("Sans-Bold",26); c.drawCentredString(W/2,y-7*mm,w)
        else:
            sets=[["bola","banana","sol"],["casa","cachorro","lua"],["peixe","pato","flor"],
                  ["maçã","macaco","trem"],["lua","livro","gato"],["sapo","sol","bola"],
                  ["flor","foca","rato"],["tigre","tomate","mel"],["vaca","vela","casa"],["rosa","roda","pão"]]
            words=sets[(i//3)%len(sets)]
            new_page(c,"fonologica","Palmas nas sílabas","Fale cada palavra batendo palmas e pinte uma bolinha para cada sílaba.")
            for idx,w in enumerate(words):
                y=H-(80+idx*55)*mm
                c.setFillColor(INK); c.setFont("Sans-Bold",28); c.drawString(25*mm,y,w)
                for k in range(4):
                    c.setStrokeColor(GRAY); c.setLineWidth(1.4)
                    c.circle((105+k*22)*mm,y+3*mm,8*mm,stroke=1,fill=0)
            c.setFont("Sans",12); c.drawCentredString(W/2,45*mm,"Exemplo: bo-la = 2 palmas, 2 bolinhas pintadas.")

def trace_rows(c, ch, rows=3):
    for r in range(rows):
        y=H-(150+r*38)*mm
        c.setStrokeColor(LIGHT); c.setLineWidth(1)
        c.line(18*mm,y-4*mm,W-18*mm,y-4*mm); c.line(18*mm,y+16*mm,W-18*mm,y+16*mm)
        for k in range(4):
            dotted_letter(c,ch,(38+k*42)*mm,y,52)

def vogais(c):
    for v, words in VOWELS.items():
        # 1 reconhecer
        new_page(c,"vogais",f"Conheça a vogal {v}",f"Circule todas as letras {v} e {v.lower()} que encontrar.")
        grid=[v,"B","M",v.lower(),"S",v,"P",v.lower(),"L",v,"T",v.lower(),v,"R","C",v.lower()]
        random.shuffle(grid)
        for idx,ch in enumerate(grid):
            cx=(42+idx%4*42)*mm; cy=H-(85+idx//4*42)*mm
            box(c,cx-17*mm,cy-17*mm,34*mm,34*mm)
            c.setFont("Sans-Bold",36); c.setFillColor(INK); c.drawCentredString(cx,cy-12*mm,ch)
        # 2 traçar maiúscula
        new_page(c,"vogais",f"Trace a letra {v}","Passe o lápis sobre as letras clarinhas e depois tente sozinho nos quadrados.")
        c.setFont("Sans-Bold",90); c.setFillColor(HexColor("#C62828")); c.drawCentredString(W/2,H-95*mm,v)
        trace_rows(c,v,2)
        for k in range(4): box(c,(24+k*42)*mm,42*mm,34*mm,34*mm)
        # 3 traçar minúscula
        new_page(c,"vogais",f"Trace a letra {v.lower()}","Agora a vogal pequenininha: contorne e tente escrever sozinho.")
        c.setFont("Sans-Bold",90); c.setFillColor(HexColor("#C62828")); c.drawCentredString(W/2,H-95*mm,v.lower())
        trace_rows(c,v.lower(),2)
        for k in range(4): box(c,(24+k*42)*mm,42*mm,34*mm,34*mm)
        # 4 palavras
        new_page(c,"vogais",f"Palavras com {v}","Leia junto com o adulto, circule a vogal nas palavras e pinte os desenhos.")
        for idx,(w,s) in enumerate(words):
            y=H-(85+idx*58)*mm
            shape(c,s,42*mm,y,17*mm)
            c.setFont("Sans-Bold",30); c.setFillColor(INK); c.drawString(75*mm,y-10*mm,w)
        # 5 completar
        new_page(c,"vogais",f"Complete com {v}",f"Escreva a vogal {v} ou {v.lower()} que falta em cada palavra.")
        for idx,(w,s) in enumerate(words):
            masked = w[0].lower() if w[0].upper()==v else w
            disp = "_"+w[1:] if w[0].upper()==v else w.replace(v.lower(),"_",1)
            y=H-(90+idx*55)*mm
            shape(c,s,42*mm,y,16*mm)
            c.setFont("Sans-Bold",32); c.setFillColor(INK); c.drawString(75*mm,y-11*mm,disp)

def alfabeto(c):
    for letter, words in LETTER_WORDS.items():
        w0,s0 = words[0]
        new_page(c,"alfabeto",f"Letra {letter} de {w0}",f"Ouça o som da letra {letter}, contorne as letras e pinte o desenho.")
        c.setFont("Sans-Bold",84); c.setFillColor(HexColor("#1565C0"))
        c.drawString(25*mm,H-100*mm,letter); c.setFillColor(INK)
        c.setFont("Sans-Bold",54); c.drawString(70*mm,H-100*mm,letter.lower())
        shape(c,s0,165*mm,H-88*mm,20*mm)
        c.setFont("Sans-Bold",26); c.drawCentredString(W/2,H-122*mm,"  •  ".join(w for w,_ in words))
        trace_rows(c,letter,2)
        for k in range(4): box(c,(24+k*42)*mm,42*mm,34*mm,34*mm)
        new_page(c,"alfabeto",f"Caça à letra {letter}",f"Circule as palavras que começam com {letter} e escreva a letra nos quadrados.")
        pool=[w for w,_ in words]+["sol","bola","casa","lua","flor","peixe"]
        pool=list(dict.fromkeys(pool))[:6]; random.shuffle(pool)
        for idx,w in enumerate(pool):
            cx=(52+idx%2*105)*mm; cy=H-(85+idx//2*45)*mm
            box(c,cx-42*mm,cy-16*mm,84*mm,28*mm)
            c.setFont("Sans-Bold",24); c.setFillColor(INK); c.drawCentredString(cx,cy-8*mm,w)
        for k in range(4):
            box(c,(24+k*42)*mm,48*mm,34*mm,34*mm); dotted_letter(c,letter,(41+k*42)*mm,58*mm,44)

def silabas(c):
    families=[("B","BA BE BI BO BU"),("C","CA CE CI CO CU"),("D","DA DE DI DO DU"),("F","FA FE FI FO FU"),
      ("G","GA GE GI GO GU"),("J","JA JE JI JO JU"),("L","LA LE LI LO LU"),("M","MA ME MI MO MU"),
      ("N","NA NE NI NO NU"),("P","PA PE PI PO PU"),("R","RA RE RI RO RU"),("S","SA SE SI SO SU"),
      ("T","TA TE TI TO TU"),("V","VA VE VI VO VU")]
    for letter, fam in families:
        syl=fam.split()
        new_page(c,"silabas",f"Família do {letter}","Leia as sílabas em voz alta e contorne cada uma.")
        for idx,s in enumerate(syl):
            cx=(35+idx*35)*mm
            box(c,cx-15*mm,H-105*mm,30*mm,34*mm)
            c.setFont("Sans-Bold",28); c.setFillColor(HexColor("#2E7D32")); c.drawCentredString(cx,H-93*mm,s)
            dotted_letter(c,s,cx,H-140*mm,34)
        c.setFillColor(INK); c.setFont("Sans",12)
        c.drawCentredString(W/2,H-165*mm,"Palavras para ler junto:")
        c.setFont("Sans-Bold",20)
        c.drawCentredString(W/2,H-178*mm,"   •   ".join(SYLLABLE_WORDS[s] for s in syl[:3]))
        for k in range(3): box(c,(30+k*52)*mm,55*mm,42*mm,42*mm)
        c.setFont("Sans",11); c.drawCentredString(W/2,45*mm,"Escreva nos quadrados as sílabas que o adulto ditar.")
    # 16 páginas extras: completar / ler / ligar
    extras=[("Complete a sílaba","Escreva a sílaba que falta para formar a palavra."),
            ("Leia e circule","Leia as sílabas e circule a que o adulto falar."),
            ("Ligue sílaba e palavra","Ligue cada sílaba à palavra que começa com ela."),
            ("Monte a palavra","Junte as sílabas e leia a palavra formada.")]
    allsyl=list(SYLLABLE_WORDS.items())
    for i in range(16):
        title,instr=extras[i%4]
        chunk=[allsyl[(i*3+k)%len(allsyl)] for k in range(3)]
        new_page(c,"silabas",title,instr)
        if i%4==0:
            for idx,(s,w) in enumerate(chunk):
                y=H-(90+idx*55)*mm
                c.setFont("Sans-Bold",32); c.setFillColor(INK)
                c.drawString(45*mm,y,"__"+w[len(s.lower()):] if w.lower().startswith(s.lower()) else "__ "+w)
                c.setFont("Sans",12); c.drawString(130*mm,y+2*mm,f"(dica: começa com {s})")
        elif i%4==1:
            syls=[s for s,_ in chunk]+["MA","PA","LU","SO","TA","BE"]
            random.shuffle(syls)
            for idx,s in enumerate(syls[:9]):
                cx=(45+idx%3*60)*mm; cy=H-(90+idx//3*55)*mm
                box(c,cx-22*mm,cy-18*mm,44*mm,34*mm)
                c.setFont("Sans-Bold",28); c.setFillColor(INK); c.drawCentredString(cx,cy-10*mm,s)
        elif i%4==2:
            left=[s for s,_ in chunk]; right=[w for _,w in chunk]; random.shuffle(right)
            for idx in range(3):
                y=H-(90+idx*55)*mm
                c.setFont("Sans-Bold",28); c.setFillColor(INK)
                c.drawString(35*mm,y,left[idx]); c.circle(70*mm,y+3*mm,2*mm,stroke=1,fill=1)
                c.circle(120*mm,y+3*mm,2*mm,stroke=1,fill=1); c.drawString(130*mm,y,right[idx])
        else:
            pairs=[("BO","LA","bola"),("CA","SA","casa"),("PA","TO","pato"),("LU","A","lua"),
                   ("SO","L","sol"),("MA","ÇÃ","maçã"),("PEI","XE","peixe"),("GA","TO","gato"),
                   ("SA","PO","sapo"),("LI","VRO","livro"),("RO","DA","roda"),("TA","TU","tatu")]
            for idx in range(3):
                a,b,w=pairs[(i+idx)%len(pairs)]; y=H-(90+idx*55)*mm
                box(c,30*mm,y-14*mm,38*mm,30*mm); box(c,76*mm,y-14*mm,38*mm,30*mm)
                c.setFont("Sans-Bold",26); c.setFillColor(INK)
                c.drawCentredString(49*mm,y-5*mm,a); c.drawCentredString(95*mm,y-5*mm,b)
                c.drawString(122*mm,y-5*mm,"= __________")

def palavras(c):
    sets=[["bola","casa","sol"],["pato","lua","flor"],["gato","peixe","maçã"],["livro","roda","sapo"],
          ["banana","macaco","tomate"],["escola","janela","pipoca"],["tartaruga","borboleta","elefante"]]
    for i in range(15):
        mode=i%3; words=sets[i%len(sets)]
        if mode==0:
            new_page(c,"palavras","Leia e desenhe","Leia cada palavra com o adulto e desenhe o que ela significa.")
            for idx,w in enumerate(words):
                y=H-(85+idx*58)*mm
                c.setFont("Sans-Bold",28); c.setFillColor(INK); c.drawString(22*mm,y,w)
                box(c,85*mm,y-20*mm,100*mm,42*mm)
        elif mode==1:
            new_page(c,"palavras","Qual é a palavra?","Circule a palavra que combina com o desenho.")
            shapes={"bola":"circulo","casa":"casa","sol":"sol","pato":"peixe","lua":"lua","flor":"flor",
              "gato":"circulo","peixe":"peixe","maçã":"coracao","livro":"quadrado","roda":"circulo","sapo":"flor"}
            for idx,w in enumerate(words):
                y=H-(85+idx*58)*mm
                shape(c,shapes.get(w,"estrela"),38*mm,y,16*mm)
                opts=[w,"mesa","nuvem"] if idx%2==0 else ["dedo",w,"trem"]
                for k,o in enumerate(opts):
                    box(c,(70+k*40)*mm,y-14*mm,36*mm,26*mm)
                    c.setFont("Sans-Bold",17); c.setFillColor(INK); c.drawCentredString((88+k*40)*mm,y-6*mm,o)
        else:
            phrases=["O sol brilha.","A bola rola.","O pato nada.","A lua aparece.","O gato dorme.",
                     "A flor abre.","O peixe nada.","A casa é azul.","O sapo pula.","A roda gira.",
                     "O livro abre.","A maçã é doce.","O trem passa.","A vaca come.","O bebê ri."]
            new_page(c,"palavras","Primeiras frases","Leia a frase apontando cada palavra. Depois copie nos quadrados.")
            ph=phrases[i%len(phrases)]
            c.setFont("Sans-Bold",30); c.setFillColor(HexColor("#00838F"))
            c.drawCentredString(W/2,H-85*mm,ph)
            words_ph=ph.replace(".","").split()
            for idx,w in enumerate(words_ph[:3]):
                y=H-(125+idx*42)*mm
                dotted_letter(c,w,60*mm,y,30)
                box(c,105*mm,y-6*mm,80*mm,26*mm)

def numeros(c):
    for i in range(8):
        if i<5:
            n=i*2+1
            new_page(c,"numeros",f"Números {n} e {n+1}","Contorne os números e pinte a quantidade certa de estrelas.")
            for idx,num in enumerate([n,n+1]):
                cx=(55+idx*100)*mm
                c.setFont("Sans-Bold",80); c.setFillColor(HexColor("#4527A0")); c.drawCentredString(cx,H-100*mm,str(num))
                dotted_letter(c,str(num),cx,H-145*mm,64)
                for k in range(num):
                    star(c,(cx-30*mm+(k%5)*15*mm),H-(180+(k//5)*22)*mm,6*mm)
        elif i==5:
            new_page(c,"numeros","Conte e circule","Conte as figuras e circule o número certo.")
            for idx,count in enumerate([3,5,2]):
                y=H-(85+idx*58)*mm
                for k in range(count): shape(c,"flor",(30+k*20)*mm,y,8*mm)
                for k,o in enumerate([count-1,count,count+1]):
                    box(c,(130+k*20)*mm,y-11*mm,17*mm,22*mm)
                    c.setFont("Sans-Bold",20); c.setFillColor(INK); c.drawCentredString((138.5+k*20)*mm,y-7*mm,str(o))
        elif i==6:
            new_page(c,"numeros","Ligue número e quantidade","Ligue cada número ao grupo com a mesma quantidade de bolinhas.")
            nums=[2,4,6]; groups=[4,6,2]
            for idx in range(3):
                y=H-(90+idx*55)*mm
                c.setFont("Sans-Bold",34); c.setFillColor(INK); c.drawString(35*mm,y,str(nums[idx]))
                c.circle(60*mm,y+4*mm,2*mm,stroke=1,fill=1); c.circle(105*mm,y+4*mm,2*mm,stroke=1,fill=1)
                for k in range(groups[idx]): c.circle((120+k*13)*mm,y+4*mm,5*mm,stroke=1,fill=0)
        else:
            new_page(c,"numeros","Complete a sequência","Escreva os números que faltam de 1 a 10.")
            for idx in range(10):
                cx=(35+idx%5*36)*mm; cy=H-(100+idx//5*60)*mm
                box(c,cx-15*mm,cy-15*mm,30*mm,30*mm)
                if idx%2==0:
                    c.setFont("Sans-Bold",30); c.setFillColor(INK); c.drawCentredString(cx,cy-10*mm,str(idx+1))
            c.setFont("Sans",12); c.drawCentredString(W/2,80*mm,"Depois conte em voz alta apontando cada número. Você conseguiu!")
            star(c,W/2,55*mm,14*mm)

def certificado(c):
    global page_no
    c.showPage(); page_no += 1; footer(c)
    c.setStrokeColor(HexColor("#F9A825")); c.setLineWidth(3)
    c.roundRect(15*mm,25*mm,W-30*mm,H-50*mm,6*mm,stroke=1,fill=0)
    star(c,W/2,H-55*mm,16*mm)
    c.setFillColor(HexColor("#6A1B9A")); c.setFont("Sans-Bold",28)
    c.drawCentredString(W/2,H-90*mm,"Certificado de Conquista")
    c.setFillColor(INK); c.setFont("Sans",14)
    c.drawCentredString(W/2,H-108*mm,"Este certificado é para")
    c.setFont("Sans-Bold",22); c.drawCentredString(W/2,H-125*mm,"______________________________")
    c.setFont("Sans",13)
    y=wrap(c,"que praticou letras, sons, sílabas e números com dedicação e alegria no Evolution Kids. Continue lendo, desenhando e perguntando — cada página é uma vitória!",35*mm,H-145*mm,W-70*mm,size=13,leading=19)
    c.drawCentredString(W/2,y-18*mm,"Data: ____ / ____ / ________        Assinatura do adulto: ____________________")

def main():
    c = canvas.Canvas(OUT, pagesize=A4)
    c.setTitle("Evolution Kids — 180 atividades imprimíveis")
    c.setAuthor("Evolution Kids")
    front(c); motora(c); fonologica(c); vogais(c); alfabeto(c); silabas(c); palavras(c); numeros(c)
    certificado(c)
    c.showPage(); c.save()
    print(f"atividades={activity_no} paginas={page_no} arquivo={OUT}")

if __name__ == "__main__":
    main()
