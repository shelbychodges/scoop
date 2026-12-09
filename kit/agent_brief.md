# SHG Social Scoop: weekly research brief

Coverage: all of St. Johns County, FL. Cities in the app and what folds into each:
- St. Augustine: Vilano Beach, Anastasia Island, World Golf Village, Elkton
- St. Augustine Beach: Crescent Beach
- Ponte Vedra: Ponte Vedra Beach, Nocatee, Palm Valley
- Hastings: Spuds
(St. Johns / Fruit Cove / Julington Creek: add as a fifth city once there are events from there.)

## Rules
- Only list an event whose date you confirmed on a page you opened this run. No guessing, no "usually happens."
- Skip private, members-only, canceled, postponed and online-only events.
- One record per event. If two sources disagree, trust the organizer's own page.
- Recurring items (weekly markets, third-Saturday tours) only when a current page states the pattern. Skip Dec 24, 25, 31 and Jan 1 for recurring items unless a page confirms them.
- Price: open each event detail page and copy its "Admission:" line (many are free). Only if no price is shown, write "See event page". Never assume "Free".
- Weekly bar nights go in section bar_weekly, library classes in library, city meetings in civic. They stay out of the main list.
- Read-only on every site. Never RSVP, like, comment, message or sign up.
- Fair housing: describe events, never areas. No "family-friendly neighborhood", "safe area" or similar anywhere in the app, picks or tip.

## Record fields
title, date, end_date (YYYY-MM-DD), time, venue, address, city, category (Music, Arts & Theater, Festivals & Markets, Food & Drink, Family & Kids, Holiday, Community & Civic, Sports & Fitness, Classes & Talks, Nightlife, Networking & Business, Charity & Galas, Outdoors & Nature, Other), price, description (one plain sentence), url, source, tags (kids, outdoor, date, music, fitness, recurring), ages, section (main, bar_weekly, library, civic), ongoing (true for runs longer than a week, like Nights of Lights).

## Steps
1. Read kit/sources.json. Start with the "working" sources, then try the "failed" and "not_yet_covered" ones.
2. Save new records to a file like new_events.json.
3. Run: python3 kit/build.py new_events.json (merges, drops past and duplicate events, rebuilds index.html).
4. Update kit/meta.json: picks (12 to 16 over the next 14 days: at least 4 this weekend, 2 kids, 2 outdoors, 2 live music), tip (1 or 2 factual sentences in Shelby's voice), openings, and "updated". Keep the codes exactly as they are.
5. Run build.py again, open index.html at phone width, check for script errors.
6. Update kit/sources.json with what worked and failed.

Writing rules: plain and specific, no emojis, no em dashes, nothing salesy.
