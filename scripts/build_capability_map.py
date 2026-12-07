"""Draw an isometric capability map from documented project evidence."""
from pathlib import Path
from html import escape
import json,re

ROOT=Path(__file__).resolve().parents[1]
FONT="-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo',sans-serif"
INK="#eef3ff";MUTED="#c4d0ef";GOLD="#f2c94c"
BLUE=("#8595e4","#5365b4","#35477f")
YELLOW=("#ffe395","#cfae55","#a1863b")

def text(x,y,value,size=18,color=INK,anchor="middle",weight=400):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="{FONT}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>'

def polygon(points,fill,stroke=None,opacity=1):
    p=" ".join(f"{x:.1f},{y:.1f}" for x,y in points)
    return f'<polygon points="{p}" fill="{fill}" opacity="{opacity}"'+(f' stroke="{stroke}" stroke-width="1"' if stroke else '')+'/>'

def cube(cx,cy,w=34,h=38,gold=False,label=""):
    a,b,c=YELLOW if gold else BLUE
    top=[(cx,cy-w*.45),(cx+w,cy),(cx,cy+w*.45),(cx-w,cy)]
    left=[(cx-w,cy),(cx,cy+w*.45),(cx,cy+w*.45+h),(cx-w,cy+h)]
    right=[(cx,cy+w*.45),(cx+w,cy),(cx+w,cy+h),(cx,cy+w*.45+h)]
    out=polygon(left,b)+polygon(right,c)+polygon(top,a,stroke="#c9d2ff" if not gold else "#ffeec4")
    if label:
        out+=text(cx,cy+4,label,12,"#222d5c" if gold else "#14213c",weight=750)
    return out

def cylinder(cx,cy):
    return f'<path d="M{cx-27} {cy}v42c0 13 54 13 54 0v-42" fill="#5365b4" stroke="#9cacef"/><ellipse cx="{cx}" cy="{cy}" rx="27" ry="10" fill="#a0b1ef" stroke="#c3ceff"/><path d="M{cx-27} {cy+21}c0 13 54 13 54 0" fill="none" stroke="#899ddb"/>'+text(cx,cy+34,"PG / ES",12,"#fff",weight=650)

def platform(cx,cy):
    shape=[(cx-161,cy),(cx,cy-78),(cx+161,cy),(cx,cy+78)]
    return polygon([(x+2,y+18) for x,y in shape],"#060b1c",opacity=.45)+polygon([(cx-161,cy),(cx,cy+78),(cx,cy+93),(cx-161,cy+15)],"#263762")+polygon([(cx,cy+78),(cx+161,cy),(cx+161,cy+25),(cx,cy+103)],"#17294b")+polygon(shape,"#30456e",stroke="#7386b9")+f'<path d="M{cx-112} {cy}l112-54 112 54-112 54Z" fill="none" stroke="#61769e" stroke-opacity=".6"/>'

def station(kind,cx,cy):
    out=platform(cx,cy)
    if kind=="agent":
        out+=f'<path d="M{cx-68} {cy-10}l68-34 68 34" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linejoin="round"/>'
        out+=cube(cx-68,cy-50,34,34,label="RAG")
        out+=cube(cx,cy-87,39,45,gold=True,label="TOOLS")
        out+=cube(cx+68,cy-50,34,34,label="DOC")
        out+=text(cx,cy+64,"맥락 → 도구 → 산출물",15,MUTED)
    elif kind=="guard":
        out+=cube(cx,cy-71,59,61,gold=True)
        out+=f'<path d="M{cx-16} {cy-39}l15 6v12c0 12-15 20-15 20s-15-8-15-20v-12Z" fill="#30397d"/><path d="m{cx-24} {cy-19} 6 6 13-15" fill="none" stroke="#ffe395" stroke-width="3.4" stroke-linecap="round"/>'
        out+=f'<path d="M{cx-99} {cy+6}c-3 65 201 65 198-2" fill="none" stroke="{GOLD}" stroke-width="3"/><path d="m{cx+91} {cy+10} 8-10 7 12" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linejoin="round"/>'
        out+=text(cx,cy+69,"검증 → 재작성 → 평가",15,MUTED)
    else:
        out+=f'<path d="M{cx-77} {cy-10}l62-33 66 32" fill="none" stroke="{GOLD}" stroke-width="3"/><circle cx="{cx-36}" cy="{cy-32}" r="4" fill="{GOLD}"/>'
        out+=cube(cx-80,cy-45,27,32,label="IN")
        out+=cube(cx-12,cy-81,33,43,gold=True,label="FLOW")
        out+=cylinder(cx+69,cy-37)
        out+=text(cx,cy+69,"수집 → 처리 → 저장·대조",15,MUTED)
    return out

def proof(area,x,y,w,h,mobile=False):
    fs=17 if mobile else 15.5
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#18284a" stroke="#445d88"/>'
    out+=text(x+20,y+26,"적용 프로젝트",13,GOLD,"start",650)
    for i,line in enumerate(area["evidence"]):
        out+=text(x+20,y+(50+i*23 if mobile else 54+i*25),line,fs,INK,"start",500)
    out+=f'<path d="M{x+20} {y+h-64}H{x+w-20}" stroke="#3d527b"/>'
    out+=text(x+20,y+h-43,area["result_label"],12.5,MUTED,"start")
    out+=text(x+20,y+h-15,area["result"],21 if mobile else 20,GOLD,"start",700)
    return '<g data-proof-card="">'+out+'</g>'

def mini_station(kind,x,y):
    geometry=station(kind,0,0)
    geometry=re.sub(r"<text\b[^>]*>.*?</text>","",geometry)
    return f'<g transform="translate({x},{y}) scale(.30)">{geometry}</g>'

def render(data,mobile=False):
    w,h=(480,700) if mobile else (1200,540)
    body=f'<rect width="{w}" height="{h}" rx="22" fill="#101a34"/>'
    if mobile:
        compact={
            "agent":("State · RAG · Tool Calling","Amore-Fit · AI TOP 100"),
            "guard":("검증·재시도 · 자체 평가","우리동네 리포트 · 가게그림"),
            "data":("Kafka · PyFlink · PG / ES","ReDay · 진행 중"),
        }
        for i,area in enumerate(data["areas"]):
            tech,projects=compact[area["id"]]
            body+=f'<g transform="translate(0,{i*230})"><g data-proof-card="">'
            body+='<rect x="14" y="8" width="452" height="216" rx="16" fill="#162443" stroke="#3a5078"/>'
            body+=mini_station(area["id"],76,96)
            body+=text(148,42,area["title"],25,INK,"start",750)
            body+=text(148,73,tech,16,MUTED,"start")
            body+=text(148,103,projects,15.5,MUTED,"start")
            body+='<path d="M30 134H450" stroke="#3b4f73"/>'
            body+=text(30,159,area["result_label"],13,MUTED,"start")
            body+=text(30,194,area["result"],22,GOLD,"start",700)
            body+='</g></g>'
    else:
        for area,cx in zip(data["areas"],[210,600,990]):
            body+=text(cx,42,area["title"],27,INK,weight=750)
            body+=text(cx,74,area["tools"][0],17,MUTED)
            body+=text(cx,100,area["tools"][1],16,MUTED)
            body+=station(area["id"],cx,220)
            body+=proof(area,cx-170,342,340,155)
        body+=text(600,525,"구현 기술 · 적용 프로젝트 · 검증 결과",15,MUTED)
    description=" ".join(a["title"]+". "+" ".join(a["evidence"])+". "+a["result"]+"." for a in data["areas"])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(data["title"])}</title><desc>{escape(description)}</desc>{body}</svg>\n'

def build():
    data=json.loads((ROOT/"data/capability-map.json").read_text())
    for mobile in [False,True]:
        (ROOT/"assets"/("capability-map-mobile.svg" if mobile else "capability-map.svg")).write_text(render(data,mobile))
    print("generated_capability_maps")

if __name__=="__main__":
    build()
