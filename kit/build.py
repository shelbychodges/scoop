"""Merge event files, drop past/duplicate events, and fill the template.
Usage: python3 kit/build.py [new_events.json ...]
Reads kit/events.json (current list) plus any new files, writes kit/events.json and index.html."""
import json, sys, re, datetime as dt, os
K=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(K)
def key(e):
    t=re.sub(r'[^a-z0-9]','',e['title'].lower())
    v=re.sub(r'[^a-z0-9]','',e.get('venue','').lower())[:12]
    return (t,e['date'],v)
events={}
files=[os.path.join(K,'events.json')]+sys.argv[1:]
for f in files:
    if not os.path.exists(f): continue
    for e in json.load(open(f)):
        events[key(e)]=e   # later files win (newer research)
today=dt.date.today().isoformat()
out=[e for e in events.values() if e.get('end_date',e['date'])>=today and 'cancel' not in e['title'].lower()]
out.sort(key=lambda e:(e['date'],e['title']))
for i,e in enumerate(out): e['id']=f"e{i+1}"
json.dump(out,open(os.path.join(K,'events.json'),'w'),indent=1)
meta=json.load(open(os.path.join(K,'meta.json')))
def safe(o): return json.dumps(o,ensure_ascii=False).replace('</','<\\/')
html=open(os.path.join(K,'template.html')).read().replace('__EVENTS__',safe(out)).replace('__META__',safe(meta))
open(os.path.join(ROOT,'index.html'),'w').write(html)
print(f"{len(out)} events -> index.html")
