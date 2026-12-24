"""SHG Social Scoop Instagram/Facebook carousel renderer.
Usage: python3 kit/social_carousel.py kit/carousel.json OUT_DIR
carousel.json: {"weekend": "Dec. 12 to 13", "slug": "dec-11-13",
  "events": [{"day": "Sat", "date": "Dec 12", "time": "10 AM", "title": "...", "venue": "...",
              "town": "Hastings", "price": "Free", "line": "one plain sentence", "art": "parade|choir|market|boats|music|lights|outdoors|theater", "night": false}]}
Renders 1080x1350 PNG slides: 01 cover, one slide per event, last closing slide, plus a 1080x1920 story.
Needs google-chrome. Headshot: shelby.jpg in the repo root. Turtle mark: kit/turtle-teal.png and kit/turtle-white.png (cut from the SHG logo).
"""
import json, os, sys, subprocess, html, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
BASE = """*{box-sizing:border-box;margin:0}body{width:%dpx;height:%dpx;overflow:hidden;font-family:Montserrat,sans-serif;position:relative}
.serif{font-family:'Cormorant Garamond',serif}.abs{position:absolute}
.brand{position:absolute;left:80px;top:56px;font-weight:800;font-size:24px;letter-spacing:5px;text-transform:uppercase;display:flex;align-items:center;gap:16px}.brand img{width:84px;height:84px}
.count{position:absolute;right:80px;top:72px;font-weight:700;font-size:24px;letter-spacing:2px;opacity:.8}
.foot{position:absolute;left:80px;right:80px;bottom:64px;display:flex;align-items:center;gap:20px}
.foot img{width:84px;height:84px;border-radius:50%;object-fit:cover;border:4px solid currentColor}
.foot .n{font-weight:700;font-size:22px}.foot .s{font-size:17px;opacity:.85;margin-top:2px}
"""
DAY = dict(bg="#FBF7EF", ink="#0E3B40", sub="#3C6A6E", accent="#016D77", soft="#3CB9BB", sand="#F1E4CC", sun="#F2B45A", coral="#E9806E")
NIGHT = dict(bg="#062F35", ink="#FFFFFF", sub="#BFE7E6", accent="#3CB9BB", soft="#7FD8D6", sand="#0B4A52", sun="#F6CF7A", coral="#F29A86")

def waves(c, y, h=260):
    return f'''<svg class="abs" style="left:0;bottom:0" width="1080" height="{h}" viewBox="0 0 1080 {h}">
<path d="M0 {h*.35} C 180 {h*.15}, 360 {h*.55}, 540 {h*.35} S 900 {h*.15}, 1080 {h*.35} V{h} H0Z" fill="{c['soft']}" opacity=".35"/>
<path d="M0 {h*.55} C 200 {h*.38}, 380 {h*.72}, 560 {h*.55} S 900 {h*.38}, 1080 {h*.55} V{h} H0Z" fill="{c['accent']}" opacity=".55"/>
<path d="M0 {h*.75} C 220 {h*.62}, 420 {h*.88}, 620 {h*.75} S 940 {h*.62}, 1080 {h*.75} V{h} H0Z" fill="{c['accent']}"/></svg>'''

def art(kind, c):
    """Simple illustrated scene in the upper-right area, 520x520 box."""
    s = c
    if kind == "boats":
        stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x, y, r in [(60,40,3),(180,90,2),(300,30,3),(420,110,2),(480,50,3),(250,150,2),(110,170,2)])
        boat = lambda x, y, sc: f'''<g transform="translate({x},{y}) scale({sc})"><path d="M0 0 H160 L135 34 H25Z" fill="{s['sand']}"/><line x1="80" y1="0" x2="80" y2="-150" stroke="#fff" stroke-width="4"/>
<path d="M80 -150 L80 -10 L20 -10Z" fill="none" stroke="{s['sun']}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/><path d="M80 -150 L80 -10 L150 -10Z" fill="none" stroke="{s['coral']}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
{''.join(f'<circle cx="{80-60*t/7}" cy="{-150+140*t/7}" r="5" fill="{s["sun"]}"/><circle cx="{80+70*t/7}" cy="{-150+140*t/7}" r="5" fill="{s["coral"]}"/>' for t in range(1,8))}</g>'''
        return f'<svg width="520" height="520" viewBox="0 0 520 520">{stars}<circle cx="430" cy="120" r="46" fill="{s["sun"]}" opacity=".9"/>{boat(40,380,1.1)}{boat(280,420,.8)}<path d="M0 440 Q130 420 260 440 T520 440 V520 H0Z" fill="{s["accent"]}" opacity=".5"/><path d="M0 470 Q130 450 260 470 T520 470 V520 H0Z" fill="{s["accent"]}"/></svg>'
    if kind == "beach":
        oats = "".join(f'<path d="M{x} 430 Q{x+6} 360 {x+18} 300" stroke="{s['soft']}" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="{x+20}" cy="296" rx="7" ry="16" fill="{s['sun']}" transform="rotate(25 {x+20} 296)"/>' for x in (40,80,120,420,460))
        return f'<svg width="520" height="520" viewBox="0 0 520 520"><circle cx="300" cy="170" r="90" fill="{s["sun"]}"/><path d="M0 330 Q130 300 260 330 T520 330 V520 H0Z" fill="{s["accent"]}" opacity=".45"/><path d="M0 380 Q130 350 260 380 T520 380 V520 H0Z" fill="{s["accent"]}"/><path d="M0 430 Q260 410 520 430 V520 H0Z" fill="{s["sand"]}"/>{oats}<circle cx="300" cy="470" r="12" fill="{s["coral"]}"/></svg>'
    if kind == "parade":
        conf = "".join(f'<rect x="{x}" y="{y}" width="14" height="26" rx="4" fill="{col}" transform="rotate({r} {x} {y})"/>' for x, y, r, col in [(40,60,20,s['sun']),(140,20,-30,s['coral']),(260,70,45,s['soft']),(380,30,-15,s['sun']),(470,90,30,s['coral']),(90,160,-40,s['soft']),(330,150,10,s['coral']),(200,200,60,s['sun']),(440,200,-25,s['soft'])])
        return f'''<svg width="520" height="520" viewBox="0 0 520 520">{conf}<path d="M40 300 Q260 380 480 300" fill="none" stroke="{s['accent']}" stroke-width="6"/>
{''.join(f'<path d="M{60+i*60} {310+ (8 if i in (2,3,4) else 0)} l-20 40 h40z" fill="{[s["coral"],s["sun"],s["soft"]][i%3]}"/>' for i in range(7))}
<rect x="110" y="400" width="300" height="70" rx="18" fill="{s['accent']}"/><circle cx="160" cy="480" r="26" fill="{s['ink']}"/><circle cx="360" cy="480" r="26" fill="{s['ink']}"/><path d="M150 400 L200 340 H320 L370 400Z" fill="{s['coral']}"/><circle cx="260" cy="330" r="22" fill="{s['sun']}"/></svg>'''
    if kind == "choir":
        notes = "".join(f'<g transform="translate({x},{y}) rotate({r})"><ellipse cx="0" cy="0" rx="22" ry="16" fill="{col}"/><rect x="18" y="-90" width="7" height="90" fill="{col}"/><path d="M25 -90 q40 10 30 50" stroke="{col}" stroke-width="7" fill="none"/></g>' for x, y, r, col in [(120,200,-12,s['accent']),(300,140,8,s['coral']),(420,280,-6,s['soft']),(210,360,10,s['sun'])])
        return f'<svg width="520" height="520" viewBox="0 0 520 520"><circle cx="260" cy="260" r="230" fill="{s["sand"]}"/>{notes}</svg>'
    if kind == "market":
        bulbs = "".join(f'<circle cx="{20+i*48}" cy="{70+30*((i%2))}" r="11" fill="{[s["sun"],s["coral"],s["soft"]][i%3]}"/>' for i in range(11))
        tent = lambda x, col: f'<g transform="translate({x},230)"><path d="M0 60 L110 0 L220 60Z" fill="{col}"/><rect x="10" y="60" width="200" height="150" fill="#fff" opacity=".92"/><path d="M0 60 h220 v26 q-27 18 -55 0 q-27 18 -55 0 q-27 18 -55 0 q-28 18 -55 0Z" fill="{col}"/><rect x="40" y="130" width="140" height="18" rx="9" fill="{s["sand"]}"/></g>'
        return f'<svg width="520" height="520" viewBox="0 0 520 520"><path d="M0 60 Q260 140 520 60" stroke="{s["ink"]}" stroke-width="3" fill="none"/>{bulbs}{tent(20,s["coral"])}{tent(280,s["accent"])}</svg>'
    if kind == "music":
        return f'''<svg width="520" height="520" viewBox="0 0 520 520"><circle cx="260" cy="260" r="220" fill="{s['sand']}"/>
<g transform="rotate(-35 260 260)"><rect x="245" y="40" width="30" height="230" rx="8" fill="{s['ink']}"/><rect x="236" y="20" width="48" height="50" rx="10" fill="{s['coral']}"/>
<path d="M260 250 c-110 0 -120 90 -70 120 c-50 40 -20 130 70 130 c90 0 120 -90 70 -130 c50 -30 40 -120 -70 -120z" fill="{s['sun']}"/><circle cx="260" cy="365" r="30" fill="{s['ink']}"/>{''.join(f'<line x1="{252+i*5}" y1="60" x2="{252+i*5}" y2="440" stroke="#fff" stroke-width="1.5" opacity=".8"/>' for i in range(4))}</g></svg>'''
    # default: lights
    bulbs = "".join(f'<circle cx="{30+i*46}" cy="{120+40*abs(5-i)/5}" r="13" fill="{[s["sun"],s["coral"],s["soft"]][i%3]}"/>' for i in range(11))
    return f'<svg width="520" height="520" viewBox="0 0 520 520"><path d="M10 120 Q260 200 510 120" stroke="{s["ink"]}" stroke-width="3" fill="none"/>{bulbs}<circle cx="260" cy="340" r="120" fill="{s["sand"]}"/></svg>'

def foot(c):
    return f'<div class="foot" style="color:{c["ink"]}"><img src="shelby.jpg"><div><div class="n">Shelby Hodges, Shelby Hodges Group</div><div class="s">Keller Williams Atlantic Partners St. Augustine</div></div></div>'

def cover(d, n):
    c = DAY
    picks = "".join(f'<div style="display:flex;gap:18px;align-items:baseline;padding:14px 0;border-top:2px solid rgba(14,59,64,.15)"><span style="flex:0 0 190px;font-weight:800;font-size:22px;color:{c["accent"]}">{E(e["day"])} {E(e["time"])}</span><span style="font-weight:700;font-size:27px;color:{c["ink"]}">{E(e["title"])}</span></div>' for e in d["events"])
    return f'''<div class="abs" style="inset:0;background:{c['bg']}"></div>
<svg class="abs" style="right:-120px;top:-120px" width="560" height="560"><circle cx="280" cy="280" r="250" fill="{c['sun']}" opacity=".9"/><circle cx="280" cy="280" r="250" fill="none" stroke="{c['coral']}" stroke-width="3" stroke-dasharray="4 14" transform="scale(1.12) translate(-30 -30)"/></svg>
<div class="brand" style="color:{c['accent']}"><img src="{'turtle-white.png' if c is NIGHT else 'turtle-teal.png'}">SHG Social Scoop</div>
<div class="abs" style="left:80px;top:200px;right:80px">
<div style="font-weight:700;font-size:30px;color:{c['coral']};letter-spacing:1px">{E(d['weekend'])}</div>
<h1 class="serif" style="font-size:118px;line-height:.92;color:{c['ink']};margin:18px 0 40px">This weekend<br>in St. Johns<br><i style="color:{c['accent']}">County</i></h1>
{picks}
<div style="margin-top:26px;font-weight:700;font-size:24px;color:{c['accent']}">Swipe for details &rarr;</div></div>
{waves(c,0,200)}'''

def slide(e, i, n):
    c = NIGHT if e.get("night") else DAY
    free = "free" in e["price"].lower()
    pill = f'<span style="display:inline-block;padding:10px 22px;border-radius:999px;background:{c["sun"] if free else c["sand"]};color:{"#0E3B40" if free else c["ink"]};font-weight:800;font-size:24px">{E(e["price"])}</span>'
    return f'''<div class="abs" style="inset:0;background:{c['bg']}"></div>
<div class="abs" style="right:40px;top:120px">{art(e.get('art','lights'), c)}</div>
<div class="brand" style="color:{c['accent']}"><img src="{'turtle-white.png' if c is NIGHT else 'turtle-teal.png'}">SHG Social Scoop</div><div class="count" style="color:{c['ink']}">{i} / {n}</div>
<div class="abs" style="left:80px;top:190px;width:380px;height:300px;border-radius:28px;background:{c['accent']};color:#fff;padding:34px 36px">
<div style="font-weight:800;font-size:30px;letter-spacing:3px;text-transform:uppercase;opacity:.9">{E(e['day'])}</div>
<div class="serif" style="font-size:96px;line-height:1;margin-top:6px">{E(e['date'])}</div>
<div style="font-weight:700;font-size:34px;margin-top:14px">{E(e['time'])}</div></div>
<div class="abs" style="left:80px;right:80px;top:640px;color:{c['ink']}">
<h2 class="serif" style="font-size:{86 if len(e['title'])<28 else 70}px;line-height:.98">{E(e['title'])}</h2>
<div style="font-weight:700;font-size:30px;margin-top:24px;color:{c['accent'] if not e.get('night') else c['soft']}">{E(e['venue'])} &middot; {E(e['town'])}</div>
<p style="font-size:28px;line-height:1.4;margin-top:18px;color:{c['sub']};max-width:900px">{E(e['line'])}</p>
<div style="margin-top:26px">{pill}</div></div>
{waves(c,0,250)}<div class="foot" style="color:#fff;bottom:28px"><img src="shelby.jpg"><div><div class="n">Shelby Hodges, Shelby Hodges Group</div><div class="s">Keller Williams Atlantic Partners St. Augustine</div></div></div>'''

def closing(d, n, i=None):
    i = i or n
    c = NIGHT
    return f'''<div class="abs" style="inset:0;background:linear-gradient(170deg,#016D77,#062F35)"></div>
<div class="brand" style="color:{c['soft']}"><img src="{'turtle-white.png' if c is NIGHT else 'turtle-teal.png'}">SHG Social Scoop</div><div class="count" style="color:#fff">{i} / {n}</div>
<div class="abs" style="left:80px;right:80px;top:230px;color:#fff">
<h2 class="serif" style="font-size:104px;line-height:.95">Every event.<br><i style="color:{c['soft']}">One link.</i></h2>
<p style="font-size:32px;line-height:1.45;margin-top:36px;opacity:.92">Times, prices, directions and a daily forecast for everything confirmed in St. Johns County this month.</p>
<div style="margin-top:44px;display:inline-block;background:#fff;color:#016D77;font-weight:800;font-size:34px;padding:22px 34px;border-radius:999px">Link in bio</div>
<p style="font-size:22px;margin-top:30px;opacity:.75">Times change, so check the event page before you go.</p></div>
<img class="abs" src="turtle-white.png" style="right:80px;top:690px;width:300px;opacity:.95">
{waves(dict(DAY, accent='#3CB9BB', soft='#7FD8D6'),0,180)}
<div class="foot" style="color:#fff;bottom:220px">'''+f'<img src="shelby.jpg"><div><div class="n">Shelby Hodges, Shelby Hodges Group</div><div class="s">Keller Williams Atlantic Partners St. Augustine</div></div></div>'

def submit(d, n):
    c = DAY
    bubble = f'<svg width="420" height="340" viewBox="0 0 420 340"><path d="M40 20 H380 Q400 20 400 40 V230 Q400 250 380 250 H170 L100 315 L112 250 H40 Q20 250 20 230 V40 Q20 20 40 20Z" fill="{c["accent"]}"/>' + "".join(f'<circle cx="{x}" cy="135" r="22" fill="#fff"/>' for x in (130,210,290)) + '</svg>'
    return f'''<div class="abs" style="inset:0;background:{c['bg']}"></div>
<svg class="abs" style="right:-150px;top:-150px" width="560" height="560"><circle cx="280" cy="280" r="250" fill="{c['sun']}" opacity=".9"/></svg>
<div class="brand" style="color:{c['accent']}"><img src="turtle-teal.png">SHG Social Scoop</div><div class="count" style="color:{c['ink']}">{n} / {n}</div>
<div class="abs" style="right:70px;top:150px">{bubble}</div>
<div class="abs" style="left:80px;right:80px;top:520px;color:{c['ink']}">
<h2 class="serif" style="font-size:104px;line-height:.95">Know a local event<br><i style="color:{c['accent']}">we missed?</i></h2>
<p style="font-size:34px;line-height:1.45;margin-top:34px;color:{c['sub']};max-width:880px">Send us a DM with the name, date and a link. We'll check it out.</p>
<div style="margin-top:40px;display:inline-block;background:{c['accent']};color:#fff;font-weight:800;font-size:34px;padding:22px 34px;border-radius:999px">DM us</div>
<p style="font-size:22px;margin-top:28px;color:{c['sub']}">We list events once we can confirm them on an official event page.</p></div>
{waves(c,0,200)}<div class="foot" style="color:#fff;bottom:28px"><img src="shelby.jpg"><div><div class="n">Shelby Hodges, Shelby Hodges Group</div><div class="s">Keller Williams Atlantic Partners St. Augustine</div></div></div>'''

def story(d):
    c = DAY
    pad = 26 if len(d["events"]) <= 5 else 16
    rows = "".join(f'<div style="padding:{pad}px 0;border-top:2px solid rgba(14,59,64,.15);display:flex;gap:24px"><div style="flex:0 0 190px"><div style="font-weight:800;font-size:28px;color:{c["accent"]}">{E(e["day"])} {E(e["time"])}</div><div style="font-size:22px;color:{c["coral"]};font-weight:700;margin-top:4px">{E(e["price"]) if "free" in e["price"].lower() else ""}</div></div><div><div class="serif" style="font-size:50px;line-height:1;color:{c["ink"]};font-weight:700">{E(e["title"])}</div><div style="font-size:24px;color:{c["sub"]};margin-top:8px">{E(e["venue"])}</div></div></div>' for e in d["events"])
    return f'''<div class="abs" style="inset:0;background:{c['bg']}"></div>
<svg class="abs" style="right:-160px;top:-160px" width="620" height="620"><circle cx="310" cy="310" r="280" fill="{c['sun']}"/></svg>
<div class="brand" style="color:{c['accent']};top:110px"><img src="{'turtle-white.png' if c is NIGHT else 'turtle-teal.png'}">SHG Social Scoop</div>
<div class="abs" style="left:80px;right:80px;top:250px"><div style="font-weight:700;font-size:32px;color:{c['coral']}">{E(d['weekend'])}</div>
<h1 class="serif" style="font-size:124px;line-height:.92;color:{c['ink']};margin:16px 0 40px">This weekend in<br><i style="color:{c['accent']}">St. Johns County</i></h1>{rows}</div>
<div class="abs" style="left:80px;right:80px;bottom:330px;height:150px;border:3px dashed {c['accent']};border-radius:28px;display:flex;align-items:center;justify-content:center;color:{c['accent']};font-weight:700;font-size:26px;opacity:.7">Put the link sticker here</div>
{waves(c,0,220)}<div class="foot" style="color:#fff;bottom:26px"><img src="shelby.jpg"><div><div class="n">Shelby Hodges, Shelby Hodges Group</div><div class="s">Keller Williams Atlantic Partners St. Augustine</div></div></div>'''

def render(body, w, h, out, work):
    p = os.path.join(work, "_s.html")
    open(p, "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{BASE.replace("%dpx;height:%dpx", f"{w}px;height:{h}px", 1)}</style></head><body>{body}</body></html>')
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                    "--virtual-time-budget=4000", "--allow-file-access-from-files", f"--screenshot={out}", "file://" + p],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)

if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    work = "/tmp/scoop_render"; os.makedirs(work, exist_ok=True)
    for f in ("shelby.jpg", "kit/turtle-teal.png", "kit/turtle-white.png"): shutil.copy(os.path.join(ROOT, f), os.path.join(work, os.path.basename(f)))
    n = len(d["events"]) + 3; slug = d["slug"]
    render(cover(d, n), 1080, 1350, f"{out}/{slug}-01-cover.png", work)
    for i, e in enumerate(d["events"], 2):
        render(slide(e, i, n), 1080, 1350, f"{out}/{slug}-{i:02d}.png", work)
    render(closing(d, n, n - 1), 1080, 1350, f"{out}/{slug}-{n-1:02d}-link.png", work)
    render(submit(d, n), 1080, 1350, f"{out}/{slug}-{n:02d}-tips.png", work)
    render(story(d), 1080, 1920, f"{out}/{slug}-story.png", work)
    print("rendered", n, "slides + story to", out)
