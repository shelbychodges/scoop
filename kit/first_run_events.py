"""Builds events JSON from records confirmed on visitstaugustine.com listing pages (fetched 2026-12-09)
and actionnewsjax / visitstaugustine Hastings page. Recurring items expanded only where the listing states the pattern."""
import json, datetime as dt, sys
V="https://www.visitstaugustine.com/event/"
SRC="visitstaugustine.com"
START=dt.date(2026,12,9); END=dt.date(2027,1,8)
ev=[]
def add(title,date,time,venue,city,cat,path,desc,tags=(),price="See event page",end=None,section="main",ages=None,url=None,source=SRC,ongoing=False):
    ev.append(dict(title=title,date=date,end_date=end or date,time=time,venue=venue,address="",city=city,category=cat,
        price=price,description=desc,url=url or V+path,source=source,tags=list(tags),ages=ages or [],section=section,ongoing=ongoing))
SA,SAB,PV,HA="St. Augustine","St. Augustine Beach","Ponte Vedra","Hastings"
# ---- Ongoing (multi-week) ----
add("Nights of Lights","2026-11-21","Nightly, after dark","Plaza de la Constitucion",SA,"Holiday","nights-lights","The city's holiday light display, nightly through Jan. 18.",["outdoor","kids","date"],end="2027-01-18",ongoing=True)
add("Nights of Lights Tours","2026-11-21","Nightly, after dark","Various tour operators",SA,"Holiday","nights-lights-tours","Trolley, boat and walking tours of the lights. Operators and prices vary.",["outdoor","date"],end="2027-01-18",ongoing=True)
add("Lighthouse Illuminations: Tides, Tidings, and Trees","2026-11-20","Select nights, 6:30, 7:00 and 7:30 p.m.","St. Augustine Lighthouse & Maritime Museum",SA,"Holiday","lighthouse-illuminations-tides-tidings-and-trees","Evening holiday tours at the lighthouse on select nights.",["kids","date"],end="2027-01-16",ongoing=True)
add("The Christmas Market at Colonial Quarter","2026-11-21","Daily from 5:00 p.m.","Colonial Quarter",SA,"Festivals & Markets","nights-lights-holiday-market","Nightly holiday market through Christmas Eve.",["kids","outdoor"],end="2026-12-24",ongoing=True)
add("Villa Zorayda Holiday and Candlelight Tours","2026-11-28","Select days, times vary","Villa Zorayda Museum",SA,"Holiday","villa-zoraydas-christmas-tree-lighting-holiday-event","Holiday and candlelight tours of the museum.",["date"],end="2027-01-02",ongoing=True)
add("Artists Celebrate Family Traditions","2026-11-21","Mon to Sat, 10 a.m. to 5 p.m.","Ximenez-Fatio House Museum",SA,"Arts & Theater","ximenez-fatio-nights-lights-exhibition","Holiday art exhibition at the house museum.",[],end="2027-01-18",ongoing=True)
add("Nights of Pints","2026-11-20","See event page","Participating breweries",SA,"Food & Drink","nights-pints","Seasonal brewery promotion during Nights of Lights.",[],end="2027-01-18",ongoing=True)
add("Holiday Concerts by Old Town Trolley Tours","2026-11-22","Select days, 6:00 to 8:00 p.m.","Visitor Information Center",SA,"Music","old-town-trolley-tours-holiday-performances","Holiday performances on select evenings.",["music","outdoor","kids"],end="2026-12-31",ongoing=True)
add("A Very Merry Christmas","2026-12-03","Times vary","See event page",SA,"Arts & Theater","very-merry-christmas","Holiday show running through Dec. 20.",["kids"],end="2026-12-20",ongoing=True)
add("Breakfast with Santa","2026-12-06","Select days, 8:45 and 10:00 a.m.","Conch House Restaurant",SA,"Family & Kids","breakfast-santa","Breakfast seatings with Santa on select days.",["kids"],end="2026-12-21",ongoing=True)
add("Christmas Experience at Ancient City Farmstead","2026-12-12","Select days, 4:30 to 9:00 p.m.","Ancient City Farmstead",SA,"Holiday","christmas-experience-ancient-city-farmstead","Farm holiday experience on select evenings.",["kids","outdoor"],end="2026-12-22",ongoing=True)
add("Limelight Theatre: A Christmas Carol","2026-12-10","Thu to Sat 7:30 p.m.; Sat and Sun 2:00 p.m.","Limelight Theatre",SA,"Arts & Theater","limelight-theatre-christmas-carol","The holiday classic on stage, Dec. 10 to 20.",["kids","date"],end="2026-12-20",ongoing=True)
add("Venardos Circus: Alice","2026-12-17","Times on event page","St. Augustine Amphitheatre",SA,"Family & Kids","venardos-circus","Circus performances Dec. 17 to Jan. 3.",["kids"],end="2027-01-03",ongoing=True)
# ---- Dated single events ----
D=[
("Wax and DJ Hoppa","2026-12-09","6:00 to 10:00 p.m.","Colonial Oak Music Park",SA,"Music","wax-and-dj-hoppa-colonial-oak-music-park","Live music under the oak.",["music","outdoor"]),
("Kevin Farley","2026-12-09","7:00 to 10:00 p.m.","Cafe Eleven",SAB,"Nightlife","kevin-farley","Stand-up comedy.",["date"]),
("Jim Norton","2026-12-09","8:00 to 10:00 p.m.","Ponte Vedra Concert Hall",PV,"Nightlife","jim-norton","Stand-up comedy.",["date"]),
("Military Veteran Kayaking: Durbin Creek","2026-12-10","10:00 a.m. to 1:00 p.m.","Durbin Creek",SA,"Outdoors & Nature","military-veteran-kayaking-durbin-creek","Paddle outing for military veterans.",["outdoor"]),
("Pecha Kucha: Good Grief","2026-12-10","6:00 to 9:00 p.m.","See event page",SA,"Classes & Talks","pecha-kucha-night-good-grief","Rapid-fire community talks.",[]),
("Music in the Garden at the Lightner","2026-12-10","6:00 to 8:00 p.m.","Lightner Museum",SA,"Music","jazz-garden-lightner-bad-dog-mama","Evening music in the museum courtyard garden.",["music","outdoor","date"]),
("Tommy Emmanuel with Trey Hensley","2026-12-10","7:00 to 10:00 p.m.","Ponte Vedra Concert Hall",PV,"Music","tommy-emmanuel-0","Guitar virtuoso in concert.",["music","date"]),
("TreeHouse! x Brothers Within","2026-12-10","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","treehouse-x-brothers-within","Live band night.",["music"]),
("Luxury Coach and Lights Tour","2026-12-11","4:00 to 8:30 p.m.","First Coast Cultural Center",SA,"Holiday","luxury-coach-lights-tour","Coach tour of the holiday lights.",["date"]),
("Tommy Emmanuel","2026-12-11","See event page","Ponte Vedra Concert Hall",PV,"Music",None,"Second night of the guitar great.",["music","date"],"https://www.songkick.com/venues/1201146-ponte-vedra-concert-hall","songkick.com"),
("Messiah Sing-Along","2026-12-12","2:00 to 3:00 p.m.","See event page",SA,"Music","st-augustine-community-chorus-messiah-sing-along","St. Augustine Community Chorus invites everyone to sing.",["music"]),
("St. Augustine Beach Holiday Market","2026-12-12","3:00 to 7:00 p.m.","St. Johns County Ocean Pier",SAB,"Festivals & Markets","st-augustine-beach-holiday-market","Holiday market by the pier.",["outdoor","kids"]),
("Una Noche de Navidad and Las Posadas","2026-12-12","3:00 to 8:00 p.m.","Mission Nombre de Dios",SA,"Holiday","noche-de-navidad-and-las-posadas","Christmas celebration and Las Posadas procession.",["outdoor","kids"]),
("Regatta of Lights","2026-12-12","6:00 to 7:30 p.m.","Bayfront, Bridge of Lions to the Castillo",SA,"Holiday","regatta-lights","Lighted boat parade along the bayfront.",["outdoor","kids","date"]),
("Celebrate the Season Concert","2026-12-12","6:30 to 7:30 p.m.","The Link",SA,"Music","celebrate-season-concert","Holiday concert.",["music"]),
("Gamble Rogers Benefit Concert: They Came From The Same","2026-12-12","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","gamble-rogers-benefit-concert-they-came-same","Benefit concert.",["music"]),
("Shaun Cassidy","2026-12-12","8:00 to 10:00 p.m.","Ponte Vedra Concert Hall",PV,"Music","shaun-cassidy","In concert.",["music","date"]),
("Kidz Entrepreneur Holiday Market","2026-12-13","1:00 to 5:00 p.m.","Tringali Barn",SAB,"Family & Kids","kidz-entrepreneur-holiday-market","Young makers sell their goods.",["kids"]),
("Mike Zito","2026-12-13","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","mike-zito","Blues guitar.",["music"]),
("Mike Zito","2026-12-14","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","mike-zito","Blues guitar, night two.",["music"]),
("Community Chanukah Celebration","2026-12-15","5:00 to 6:00 p.m.","Plaza de la Constitucion",SA,"Holiday","community-chanukah-celebration","Community menorah lighting and celebration.",["outdoor","kids"]),
("Holiday Pops with the Ocala Symphony Orchestra","2026-12-15","7:30 to 9:30 p.m.","Lewis Auditorium",SA,"Music","emma-holiday-pops-ocala-symphony-orchestra","EMMA Concert Association holiday pops.",["music","date"]),
("Shakedown Shuffle","2026-12-15","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","shakedown-shuffle","Live music.",["music"]),
("Rickshaw Billie's Burger Patrol","2026-12-16","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","rickshaw-billies-burger-patrol","Live music.",["music"]),
("Do They Know It's Christmas... Again!","2026-12-17","7:00 to 9:00 p.m.","The Waterworks",SA,"Music","do-they-know-its-christmasagain","Holiday music show.",["music"]),
("Michael Winslow","2026-12-17","7:00 to 10:00 p.m.","Cafe Eleven",SAB,"Nightlife","michael-winslow","Comedy and sound effects.",[]),
("Jingle Jog 5K Glow Run","2026-12-18","6:00 to 8:00 p.m.","St. Johns Golf and Country Club",SA,"Sports & Fitness","jingle-bell-jog-5k-and-reindeer-run-glow-sticks","Evening glow run.",["outdoor","kids","fitness"]),
("The Nutcracker Ballet","2026-12-18","Times vary","Lewis Auditorium",SA,"Arts & Theater","st-augustine-ballet-performs-nutcracker-0","St. Augustine Ballet, Dec. 18 to 20.",["kids","date"],None,SRC,"2026-12-20"),
("Eric Johanson","2026-12-18","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","eric-johanson","Blues rock.",["music"]),
("A Guitar Outlaw Christmas","2026-12-19","4:00 and 7:00 p.m.","The Waterworks",SA,"Music","live-waterworks-gamble-rogers-guitar-outlaw-christmas","Two holiday guitar shows.",["music"]),
("Santa's Silent Disco","2026-12-19","8:00 to 11:00 p.m.","Ancient City Farmstead",SA,"Nightlife","santas-silent-disco","Headphone dance party at the farm.",["date"]),
("St. Augustine Community Chorus Holiday Concert","2026-12-19","Times vary","Cathedral Basilica of St. Augustine",SA,"Music","st-augustine-community-chorus-holiday-concert","Holiday concert, Dec. 19 and 20.",["music"],None,SRC,"2026-12-20"),
("Gent Treadly featuring Stanley Jordan","2026-12-28","8:00 to 10:00 p.m.","Cafe Eleven",SAB,"Music","gent-treadly-featuring-stanley-jordan","Live music.",["music"]),
("Light Up the Night New Year's Eve Fireworks","2026-12-31","8:30 to 9:00 p.m.","St. Johns County Ocean Pier",SAB,"Holiday","light-night-new-years-eve-fireworks-show","Family-timed fireworks over the beach.",["outdoor","kids"]),
("Vilano Beach New Year's Eve Fireworks","2026-12-31","9:30 p.m.","Vilano Beach",SA,"Holiday","vilano-beachs-new-years-eve-fireworks-show","Fireworks at Vilano Beach.",["outdoor"]),
("First Coast Opera: The Elixir of Love","2026-12-31","Times vary","Lewis Auditorium",SA,"Arts & Theater","first-coast-opera-elixir-love","Also Jan. 2.",["date","music"]),
("First Coast Opera: The Elixir of Love","2027-01-02","Times vary","Lewis Auditorium",SA,"Arts & Theater","first-coast-opera-elixir-love","Second performance.",["date","music"]),
("St. Augustine Film Festival","2027-01-06","Times and locations vary","Lewis Auditorium",SA,"Arts & Theater","st-augustine-film-festival","17th annual festival, Jan. 6 to 10.",["date"],None,SRC,"2027-01-10"),
]
for t in D:
    title,date,time,venue,city,cat,path,desc,tags=t[:9]
    url=t[9] if len(t)>9 else None; src=t[10] if len(t)>10 else SRC; end=t[11] if len(t)>11 else None
    add(title,date,time,venue,city,cat,path,desc,tags,url=url,source=src,end=end)
add("Hastings Hometown Christmas Parade","2026-12-12","10:00 to 11:30 a.m.","Downtown Hastings, starts at W.E. Harris Community Center",HA,"Holiday","hastings-hometown-christmas-parade","Floats, music and candy along Main Street.",["outdoor","kids"],price="Free")
# ---- Recurring, expanded from stated pattern ----
def every(wd, fn, skip=()):
    d=START
    while d<=END:
        if d.weekday()==wd and d.isoformat() not in skip: fn(d.isoformat())
        d+=dt.timedelta(days=1)
HOL=("2026-12-24","2026-12-25","2026-12-31","2027-01-01")
every(2,lambda d:add("Wednesday Pier Farmers Market",d,"Times vary","St. Johns County Ocean Pier",SAB,"Festivals & Markets","wednesday-pier-farmers-market","Weekly market at the pier.",["outdoor","kids","recurring"]),HOL)
every(4,lambda d:add("Ponte Vedra Farmers Market",d,"10:00 a.m. to 2:00 p.m.","Palm Valley Outdoors Bar & Grill",PV,"Festivals & Markets","ponte-vedra-farmers-market","Weekly waterfront market.",["outdoor","recurring"]),HOL)
every(5,lambda d:add("Amphitheatre Farmers Market",d,"8:30 a.m. to 12:30 p.m.","St. Augustine Amphitheatre",SA,"Festivals & Markets","st-augustine-amphitheatre-farmers-market","Weekly Saturday market.",["outdoor","kids","recurring"]),HOL)
every(5,lambda d:add("Market at Wobbly Whale",d,"1:00 to 5:00 p.m.","The Wobbly Whale Public House",SA,"Festivals & Markets","market-wobbly-whale","Saturday makers market.",["recurring"]),HOL)
every(5,lambda d:add("Magic Hideaway: Magic Show",d,"6:00 p.m.","Casa Monica Resort",SA,"Arts & Theater","magic-hideaway","Close-up magic show.",["date","recurring"]),HOL)
for d in ("2026-12-12","2026-12-19","2026-12-26","2027-01-02"):
    add("Holiday Hootenanny",d,"7:30 to 9:30 p.m.","Third Space Improv",SA,"Nightlife","holiday-hootenanny","Holiday improv comedy.",["recurring"])
for d in ("2026-12-12","2026-12-19","2026-12-26","2027-01-02"):
    add("A Very Grinchy Comedy Show",d,"10:30 p.m. to midnight","Third Space Improv",SA,"Nightlife","very-grinchy-comedy-show","Late-night holiday comedy.",["recurring"])
for d in ("2026-12-19","2026-12-26","2027-01-02"):
    add("Nights of Lights Under the Sea",d,"4:30 to 7:30 p.m.","St. Augustine Aquarium",SA,"Family & Kids","nights-lights-under-sea","Holiday lights at the aquarium.",["kids","recurring"])
every(6,lambda d:add("Farmers Market at the Classic Car Museum",d,"9:00 a.m. to 1:00 p.m.","Classic Car Museum of St. Augustine",SA,"Festivals & Markets","st-augustine-farmers-market","Sunday market.",["outdoor","recurring"]),HOL)
every(6,lambda d:add("Farmers Market at Schooner's Seafood House",d,"9:00 a.m. to 2:00 p.m.","Schooner's Seafood House",SA,"Festivals & Markets","north-city-farmers-market","Sunday market.",["outdoor","recurring"]),HOL)
every(1,lambda d:add("Improv Jam",d,"7:00 to 9:00 p.m.","Third Space Improv",SA,"Nightlife","super-sunday-improv-mixer","Weekly drop-in improv.",["recurring"]),HOL)
every(2,lambda d:add("Guided Tour of Flagler's Hotel Alcazar",d,"11:00 a.m. to noon","Lightner Museum",SA,"Arts & Theater","guided-tour-henry-flaglers-hotel-alcazar","Wednesday guided history tour.",["recurring"]),HOL)
# monthly patterns stated on listing
for t in [
("Classic Comedy Night","2026-12-11","8:00 to 10:00 p.m.","See event page",SA,"Nightlife","stand-comedy-night-ancient-city","Second Friday stand-up.",[]),
("Classic Comedy Night","2027-01-08","8:00 to 10:00 p.m.","See event page",SA,"Nightlife","stand-comedy-night-ancient-city","Second Friday stand-up.",[]),
("Cars and Caffeine","2026-12-12","8:00 to 10:00 a.m.","See event page",SA,"Community & Civic","cars-caffeine","Second Saturday car meetup.",["outdoor"]),
("GTM Research Reserve: Family Seining","2026-12-12","9:00 to 11:00 a.m.","GTM Research Reserve",PV,"Outdoors & Nature","gtm-family-seining","Second Saturday family net-fishing program.",["outdoor","kids"]),
("Country Market","2026-12-12","10:00 a.m. to 2:00 p.m.","Florida Agricultural Museum",HA,"Festivals & Markets","country-market","Second Saturday market, Sept. to May.",["outdoor","kids"]),
("Christmas Jazz Jam","2026-12-13","2:00 to 5:00 p.m.","Royal St. Augustine Club",SA,"Music","blues-jam-st-augustine-jazz-society","St. Augustine Jazz Society second Sunday jam.",["music"]),
("St. Augustine Songwriters Night","2026-12-15","6:00 to 8:00 p.m.","World Famous Oasis Restaurant",SAB,"Music","st-augustine-songwriters-night","Third Tuesday songwriter showcase.",["music"]),
("West King Wednesdays","2026-12-16","10:00 a.m. to 10:00 p.m.","West King Street",SA,"Community & Civic","west-king-wednesdays","Third Wednesday street gathering.",[]),
("Friday Night Live","2026-12-18","8:00 to 10:00 p.m.","Third Space Improv",SA,"Nightlife","unscripted-comedy","Third Friday comedy.",[]),
("Yoga in the Garden","2026-12-19","8:00 to 9:00 a.m.","Lightner Museum",SA,"Sports & Fitness","lightner-museum-yoga-garden","Third Saturday yoga.",["outdoor","fitness"]),
("GTM Research Reserve: Beach Exploration","2026-12-19","9:00 to 11:00 a.m.","GTM Research Reserve",PV,"Outdoors & Nature","gtm-north-beach-exploration","Third Saturday guided beach walk.",["outdoor","kids"]),
("Pep's Art Walk","2026-12-19","11:00 a.m. to 4:00 p.m.","Funkadelic Food Shack",SA,"Arts & Theater","peps-art-walk","Third Saturday art walk.",[]),
("Huguenot Cemetery Guided Tour","2026-12-19","11:00 a.m. to 2:00 p.m.","Huguenot Cemetery",SA,"Arts & Theater","huguenot-cemetery-guided-tour","Third Saturday history tour.",["outdoor"]),
("Tolomato Cemetery Tour","2026-12-19","11:00 a.m. to 2:00 p.m.","Tolomato Cemetery",SA,"Arts & Theater","tolomato-cemetery-tour","Third Saturday history tour.",["outdoor"]),
("World Golf Village Farmers Market","2026-12-19","11:00 a.m. to 3:00 p.m.","World Golf Village",SA,"Festivals & Markets","world-golf-village-farmers-market","Third Saturday market.",["outdoor"]),
("GTM Research Reserve: Guided Exploration Hike","2027-01-02","9:00 to 11:00 a.m.","GTM Research Reserve",PV,"Outdoors & Nature","gtm-research-reserve-guided-exploration-hike","First Saturday guided hike.",["outdoor"]),
("Fort Mose Militia Muster","2027-01-02","9:30 to 11:30 a.m.","Fort Mose Historic State Park",SA,"Family & Kids","first-saturday-militia-muster-and-training-fort-mose","First Saturday living history.",["outdoor","kids"]),
("Christmas Jazz Jam","2027-01-03","2:00 to 5:00 p.m.","Royal St. Augustine Club",SA,"Music","blues-jam-st-augustine-jazz-society","Second Sunday jam (listing title).",["music"]),
]:
    add(*t[:9],tags=t[8]+["recurring"]) if False else add(t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],t[8]+["recurring"])
# remove accidental Jan 3 jazz jam (Jan 3 is first Sunday, not second)
ev=[e for e in ev if not (e["title"]=="Christmas Jazz Jam" and e["date"]=="2027-01-03")]
# bar weekly section
every(2,lambda d:add("Line Dancing at Arnold's Lounge",d,"7:00 to 9:00 p.m.","Arnold's Lounge",SA,"Nightlife","line-dancing-arnolds-lounge","Weekly line dancing.",["recurring"],section="bar_weekly"),HOL)
for d in ("2026-12-15","2026-12-22","2026-12-29"):
    add("Waltz Lessons at Arnold's Lounge",d,"6:30 to 9:00 p.m.","Arnold's Lounge",SA,"Classes & Talks","waltz-lessons-arnolds-lounge","Tuesday waltz lessons through Dec. 29.",["recurring"],section="bar_weekly")
for i,e in enumerate(sorted(ev,key=lambda e:(e["date"],e["title"]))): e["id"]=f"e{i+1}"
ev.sort(key=lambda e:(e["date"],e["title"]))
json.dump(ev,open(sys.argv[1],"w"),indent=1)
print(len(ev),"events")
