# Vol 15 Round 11 (Dec 7, 2026, CT), refresh for a Tuesday Dec 8 send

Base: live Round 10, commit a35ac8f, HTML md5 8b2b0e0b056bba8cc4d5078ecda45cfc.
Script: edit/r3/apply_r11.py (edit/live_r10_formatted_forecast_r11.html -> edit/stage_r11.html), then format_r2.py. Forecast from update_forecast.py.
Output md5: d2bfe3bbaac4bb32b6f65be47623031a.
Nothing was pushed, sent, or scheduled. latest.html untouched.

## Changes

1. Forecast. update_forecast.py now starts at Tue Dec 8 (WEEK_START) and builds the heading line from the date range: "Tuesday, December 8 through Monday, December 14". New NWS pull Dec 7, 2026, 11:39 AM CT (forecast_raw_20261207.json). Tue 60/47 33% rain, Wed 61/42 19%, Thu 67/37 0%, Fri 66/45 1%, Sat 72/51 0%, Sun 68/41 21%, Mon "forecast coming". No night is at 36 or below, so no tarp tip or freeze flag shows. Tip logic is unchanged (36 or below tarp tip, 32 or below frost or freeze, 28 or below hard freeze).
2. Past event removed. The Sunday, December 6 raised beds class at Rainbow Gardens is gone, with its thumbnail (vol15-ev-raised-beds.jpg is no longer in the zip) and its photographer, Karen F, is out of the stock credit line (Pexels photo 38843811). Illuminate is now the first event row.
3. Events footnote now reads "Event listings checked December 4 through 7, 2026." Re-verified Dec 7: Guadalupe Brewing (official site https://www.guadalupebrew.com/) lists Chris Boss Band, 2026-12-12 20:00 to 23:00 UTC = Saturday, December 12, 2 to 5 PM Central, 1586 Wald Rd, New Braunfels, TX 78132. SABG pages (TREES Sat Dec 12, Family Night Fri Dec 11, WaterSaver tour Fridays through Dec 18, Illuminate Nov 20 to Jan 10, 2027) still show the same dates. Rainbow Gardens pages block the box, so Tea Garden (Sun Dec 13) and Sprout 'N About (Sat Dec 19) were last checked Dec 4 and 5.
   Guadalupe also lists a Marty Stoner Open Mic (Wed Dec 9, 6:30 to 8:30 PM), Devin Baize (Fri Dec 11, 6 to 9 PM, which corrects my Round 10 note that said Dec 11 as UTC), and a Jamie Krueger Group Christmas Blues Jam (Sun Dec 27, 2 to 5 PM). I left the issue at one music event.
4. "I won this poinsettia ... at Friday's" is now "at last Friday's" so it still reads right on a Tuesday.
5. Nothing else in the copy assumed Dec 6. "Next Week" (Coming Up and trivia) is still next Tuesday, Dec 15. "Try This Today" is a section label.
6. Graduation group photo: Chris said it is out. It is not in the issue, and no line, caption, or placeholder promises it. The Coming Up photo is still the solo "November 19: I finished my last Master Gardener class." shot.

## Rose images in the issue (live R10 and this build)

Header: vol15-hero-roses5.jpg. Garden Trivia: vol15-trivia-rose.jpg (drawing). Master Gardener Intern: vol15-earthkind-wheel10.jpg (six slice collage), vol15-mutabilis.jpg, vol15-marie-daly.jpg, vol15-caldwell-pink.jpg. New Earth Kind Roses 2026: vol15-candy-oh.jpg, vol15-chuckles.jpg, vol15-easy-does-it.jpg, vol15-lady-banks-white.jpg, vol15-pink-knock-out.jpg. Quick Local Take (cold tip): vol15-rose-b.jpg. Coming Up trivia answer: vol15-belindas-closeup.jpg. The large Belinda's Dream photo was removed in Round 10 as asked.

## Checks

check_issue.py vol15 --live --layout: no automatic failures. scrollWidth equals the viewport at 360, 390, 414, 375, 700, 1280. Same remaining flags as Round 10 (Mulch and Water label lines, long gray source links, designed two line titles, letter above label on the D tiles). mailto count 0. No dashes or hyphens in new copy. Shots: shots/round11/after and shots/round11/before (360, 390, 414).

## Lofty staging (draft only)

See lofty-stage/ (kept on the box, not in the zip because it holds lead emails). The Lofty REST API cannot hold an unsent mass email, so nothing was created in Lofty.
