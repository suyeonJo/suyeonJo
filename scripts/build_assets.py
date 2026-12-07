"""Generate the restrained header, links, and capability-map assets."""
from pathlib import Path
from html import escape
from build_capability_map import build as build_capability_map

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/"assets"
FONT="-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo',sans-serif"

def svg(width,height,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>{body}</svg>\n'

def header(mobile=False):
    w,h=(480,210) if mobile else (1200,190)
    body=f'<defs><linearGradient id="bg" x1="0" x2="1"><stop stop-color="#19234b"/><stop offset="1" stop-color="#30397d"/></linearGradient></defs><rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>'
    body+=f'<g font-family="{FONT}">'
    if mobile:
        body+='<rect x="24" y="30" width="4" height="146" rx="2" fill="#f2c94c"/>'
        body+='<text x="44" y="72" fill="#fff" font-size="43" font-weight="750">조수연</text>'
        body+='<text x="44" y="111" fill="#ffe395" font-size="25" font-weight="600">AI Agent Engineer</text>'
        body+='<text x="44" y="151" fill="#d7dff5" font-size="19">Agent Design · Guardrails</text>'
        body+='<text x="44" y="178" fill="#d7dff5" font-size="19">Data Engineering</text>'
    else:
        body+='<rect x="46" y="38" width="5" height="112" rx="2" fill="#f2c94c"/>'
        body+='<text x="78" y="92" fill="#fff" font-size="50" font-weight="750">조수연</text>'
        body+='<text x="260" y="91" fill="#ffe395" font-size="31" font-weight="600">AI Agent Engineer</text>'
        body+='<text x="82" y="139" fill="#d7dff5" font-size="22">Agent Design · Guardrails · Data Engineering</text>'
    return svg(w,h,body+"</g>","조수연 · AI Agent Engineer · Agent Design · Guardrails · Data Engineering")

def badge(name,label,width,kind="nav"):
    if kind=="award":
        bg="#253365";fg="#ffe395";line="#5162a1";dot="#f2c94c"
    elif kind=="secondary":
        bg="#edf0f7";fg="#30397d";line="#bcc7df";dot="#6b78a7"
    else:
        bg="#30397d";fg="#fff";line="#606bab";dot="#f2c94c"
    body=f'<rect x="1" y="1" width="{width-2}" height="36" rx="10" fill="{bg}" stroke="{line}"/><circle cx="17" cy="19" r="3.5" fill="{dot}"/><text x="{width/2+7}" y="24" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{fg}">{escape(label)}</text>'
    (ASSETS/"badges"/name).write_text(svg(width,38,body,label))

def build():
    (ASSETS/"profile-header.svg").write_text(header(False))
    (ASSETS/"profile-header-mobile.svg").write_text(header(True))
    badge("portfolio.svg","PORTFOLIO ↗",156)
    badge("projects.svg","PROJECTS ↓",144,"secondary")
    badge("amore-result.svg","우수상 · 전체 2위 / 부문 1위",278,"award")
    badge("top-result.svg","제출 전 자체 평가 · 14/15 통과",286,"award")
    badge("gage-result.svg","검증·재시도 · Lightsail 배포",270,"award")
    build_capability_map()
    print("generated_simplified_profile_assets")

if __name__=="__main__":
    build()
