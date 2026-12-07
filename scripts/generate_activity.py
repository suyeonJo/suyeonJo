"""Create a 3D SVG from dates and levels in the public GitHub contribution calendar."""
from argparse import ArgumentParser
from datetime import date,datetime,timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request,urlopen
from zoneinfo import ZoneInfo
import json,re

ROOT=Path(__file__).resolve().parents[1]
FONT="-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo',sans-serif"

class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells=[];self.tooltips={};self.tip_target=None;self.tip_parts=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "data-date" in a:
            self.cells.append({"date":a["data-date"],"level":int(a.get("data-level","0")),"id":a.get("id","")})
        if tag=="tool-tip":
            self.tip_target=a.get("for");self.tip_parts=[]
    def handle_data(self,data):
        if self.tip_target is not None:self.tip_parts.append(data)
    def handle_endtag(self,tag):
        if tag=="tool-tip" and self.tip_target is not None:
            self.tooltips[self.tip_target]="".join(self.tip_parts).strip()
            self.tip_target=None;self.tip_parts=[]

def parse_calendar(source,as_of):
    p=CalendarParser();p.feed(source)
    if len(p.cells)<250:raise ValueError("GitHub calendar did not contain a full year of dated cells.")
    days={}
    for cell in p.cells:
        d=date.fromisoformat(cell["date"])
        if d.year!=as_of.year or d>as_of:continue
        tooltip=p.tooltips.get(cell["id"],"")
        m=re.search(r"([\d,]+)\s+contributions?\b",tooltip,re.I)
        if m:count=int(m.group(1).replace(",",""))
        elif re.search(r"\bNo contributions\b",tooltip,re.I):count=0
        else:raise ValueError("Contribution count missing for "+d.isoformat())
        level=cell["level"]
        if not 0<=level<=4:raise ValueError("Unexpected contribution level")
        days[d.isoformat()]={"date":d.isoformat(),"level":level,"count":count}
    expected=(as_of-date(as_of.year,1,1)).days+1
    if len(days)!=expected:raise ValueError(f"Expected {expected} days, got {len(days)}")
    return [days[k] for k in sorted(days)]

def render(data,username,as_of):
    first=date(as_of.year,1,1)
    origin=first-timedelta(days=(first.weekday()+1)%7)
    colors={0:("#293552","#202c46","#18223a"),1:("#586bb8","#40518d","#334274"),2:("#879ce7","#667bbd","#4d609e"),3:("#d2b66c","#ac8f49","#89743e"),4:("#f2d278","#d2af50","#aa8c3e")}
    total=sum(x["count"] for x in data);active=sum(x["count"]>0 for x in data)
    body=['<rect width="1200" height="450" rx="24" fill="#111a36"/>']
    body.append(f'<g font-family="{FONT}"><text x="38" y="44" fill="#eef2ff" font-size="22" font-weight="700">GitHub Activity · {as_of.year}</text><text x="38" y="72" fill="#aebbdc" font-size="14">{first.isoformat()} — {as_of.isoformat()} · 프로필에 공개된 기여 기록</text><text x="1160" y="46" text-anchor="end" fill="#ffe395" font-size="20" font-weight="700">{escape(username)}</text><text x="1160" y="72" text-anchor="end" fill="#aebbdc" font-size="14">PUBLIC PROFILE</text></g>')
    by_date={x["date"]:x for x in data}
    # The board includes neutral future tiles; future activity is never counted.
    end=date(as_of.year,12,31)
    coords=[]
    d=first
    while d<=end:
        delta=(d-origin).days;week=delta//7;weekday=delta%7
        item=by_date.get(d.isoformat())
        coords.append((week,weekday,d,item))
        d+=timedelta(days=1)
    for week,weekday,d,item in sorted(coords,key=lambda x:(x[0]+x[1],x[0])):
        x=104+week*17+weekday*9
        y=116+week*3.4+weekday*7.5
        level=item["level"] if item else 0
        count=item["count"] if item else 0
        h=0 if level==0 else 10+level*12
        top,front,side=colors[level]
        opacity=".32" if item is None else "1"
        tip=f"{d.isoformat()}: {count} contributions" if item else f"{d.isoformat()}: future date"
        points=lambda pts:" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)
        body.append(f'<g opacity="{opacity}" data-date="{d.isoformat()}" data-count="{count}" data-level="{level}"><title>{escape(tip)}</title>')
        if h:
            body.append(f'<polygon points="{points([(x,y-h),(x+7.2,y+6-h),(x+7.2,y+6),(x,y)])}" fill="{side}"/>')
            body.append(f'<polygon points="{points([(x+7.2,y+6-h),(x+20.8,y+8.72-h),(x+20.8,y+8.72),(x+7.2,y+6)])}" fill="{front}"/>')
        body.append(f'<polygon points="{points([(x,y-h),(x+13.6,y+2.72-h),(x+20.8,y+8.72-h),(x+7.2,y+6-h)])}" fill="{top}" stroke="#10172b" stroke-width=".7"/></g>')
    body.append(f'<g font-family="{FONT}" fill="#aebbdc" font-size="13">')
    for month in range(1,13):
        d=date(as_of.year,month,1)
        week=(d-origin).days//7
        body.append(f'<text x="{106+week*17}" y="{99+week*3.4}">{month:02d}</text>')
    body.append('<text x="38" y="414">높이·색은 GitHub 기여 단계 기준</text><text x="1160" y="414" text-anchor="end">'+escape(username)+' · '+as_of.isoformat()+'</text></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="450" viewBox="0 0 1200 450" role="img"><title>{escape(username)}의 {as_of.year}년 GitHub 기여 기록</title><desc>{escape(username)} 공개 프로필의 {first.isoformat()}부터 {as_of.isoformat()}까지 기여 달력. 기여 {total}건, 활동한 날 {active}일.</desc>{"".join(body)}</svg>\n'

def main():
    parser=ArgumentParser()
    parser.add_argument("--username",default="suyeonJo")
    parser.add_argument("--as-of",type=date.fromisoformat,default=datetime.now(ZoneInfo("Asia/Seoul")).date())
    parser.add_argument("--input-html",type=Path)
    args=parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}",args.username):raise ValueError("Invalid GitHub username")
    url="https://github.com/users/"+args.username+"/contributions?"+urlencode({"from":date(args.as_of.year,1,1).isoformat(),"to":args.as_of.isoformat()})
    if args.input_html:source=args.input_html.read_text()
    else:
        req=Request(url,headers={"User-Agent":"GitHub-Profile-Contribution-Renderer","Accept":"text/html"})
        with urlopen(req,timeout=30) as response:source=response.read().decode("utf-8")
    days=parse_calendar(source,args.as_of)
    payload={"username":args.username,"as_of":args.as_of.isoformat(),"source_url":url,"total_contributions":sum(x["count"] for x in days),"days":days}
    (ROOT/"data").mkdir(exist_ok=True)
    (ROOT/"assets").mkdir(exist_ok=True)
    (ROOT/"data/github-activity.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
    (ROOT/"assets/github-activity.svg").write_text(render(days,args.username,args.as_of))
    print(json.dumps({"username":args.username,"as_of":args.as_of.isoformat(),"days":len(days),"total_contributions":payload["total_contributions"]},ensure_ascii=False))

if __name__=="__main__":
    main()
