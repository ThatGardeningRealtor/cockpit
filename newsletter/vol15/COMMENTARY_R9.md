# Vol 15 Round 9 (Dec 5, 2026, CT)

Base: live Round 8, commit b5fe3f0, HTML md5 50095071a91ba56675ec37098c513266 (matched local R8).
Script: edit/r3/apply_r9.py (stage_r8 -> stage_r9), then format_r2.py. Forecast block from update_forecast.py.
Output md5: 942051f75a68fe2d3a905d924f7f4afa.
Shots: shots/round9/before/ (R8 at 360/390) and shots/round9/after/.
Nothing was pushed, sent, or scheduled.

## Phone wrap fixes

Chris saw split, badly wrapped labels on his phone (chips, tiles, buttons, event cards, listing cards, CTA cards). I checked at 360, 390, and 414 with an iPhone user agent and device pixel ratio 2, plus 375, 700, and 1280.

What I changed:
- Added -webkit-text-size-adjust:100% and text-size-adjust:100% on html, body, and the wrapper. Viewport meta was already present.
- Added the mob-pad class to 25 section cells so side padding drops from 36px to 18px under 640px. That was the highest leverage fix (most cells had never gotten the class).
- Four Things is now a real two by two table (Dead / Brown, then Diseased / Pests). A first CSS 50% inline-block attempt overflowed at 360, and a broken regex briefly nested the tiles. Both are fixed. Labels stay on one line.
- Forced clean breaks on: the trivia question ("How many petals does / a rose need"), Coming Up ("Next Week: / What Do Master Gardeners Do?"), Illuminate at the / San Antonio Botanical Garden, Tea Garden and / Tasting Class, Guided Tour of the / Texas WaterSaver Garden, and the native plants link at the colon.
- New Listings, winter prep chips, buy/sell/rent buttons, Next Move buttons, and "CALL OR TEXT A PHOTO" already fit on one line once padding was cut. The brag heading is now two balanced lines at 360 ("Had Some Work Done / on Your House Lately?") instead of three.

After the fixes, scrollWidth equals the viewport at 360, 390, 414, 375, 700, and 1280. No sideways scroll.

Remaining wrap flags I looked at and left: designed two line titles (VOL. 15 / DECEMBER 2026, Got Extra Plants? / Share Them!, Garden Events Coming Up / Around Town, Which Way Does / Your House Face?), the letter-plus-label Four Things cells, Call or Text with the phone on the next line, long gray source links, and the Mulch / Water label lines in Plant It Right. Those are not mid phrase splits.

## A) Audit of rounds 1 to 8

I went through NOTES.md, COMMENTARY_R3 through COMMENTARY_R8, and STYLE_CHECKLIST.md, then checked the current HTML and the 360/390 shots.

- December 2026 masthead, Happy December y'all, "This issue is all about roses": confirmed
- Rose Petal Trivia appears once: confirmed
- "December works great" cold tip and 36°F tarp rule: confirmed
- Silver squill (Ledebouria socialis), NC State link, "Spots Worth a Second Look," no shelf wording: confirmed
- Best Native Plants post linked: confirmed
- No CHRIS TO CONFIRM or PHOTO NEEDED boxes: confirmed
- Phone is 210.942.0487 throughout: confirmed
- "I'll feature you in a future issue!": confirmed
- Sign off: Peace ✌️ on the line above, emoji row starts with 💚: confirmed
- "Hi, I'm Chris" plus That Gardening Realtor, garden selfie in the sign off: confirmed
- Dakota Sun Active $149,900; Devine shows acres, not a price: confirmed
- Header "GREEN THUMB REALTY CO." does not wrap "CO." at 360: confirmed
- YARD removed; buyer and seller intake forms remain: confirmed
- Hero is the real rose photo (vol15-hero-roses5.jpg), no HTML title bar: confirmed
- Coming Up uses the class photo (vol15-mg-last-class.jpg), not roses: confirmed
- "I finished my Master Gardener class" plus 50 volunteer hours, Nov 19; "graduated" and "certified" are absent: confirmed
- "free, research based help with your yard" stays gone (removed in Round 5): confirmed
- Dog walk caption "Roses I see on my dog walks..." stays gone: confirmed
- Which Way Does Your House Face?, 8 hours of sun, House hunting? in the same box: confirmed
- Compass photo credited Joachim Schnürle, Pexels; drawn compass kept below: confirmed
- Four Things copy: Dead, Brown, Diseased, Pests: confirmed (layout is now 2x2 on phones)
- Caldwell Pink photo itself links to the Texas A&M cultivar page: confirmed
- Poinsettia still says "I don't know the variety yet.": confirmed
- No giveaway promise: confirmed
- Event thumbnails are credited Pexels stock, "not from the events": confirmed
- Got Extra Plants explains Little Red Houses, no street addresses there: confirmed
- Browse New Builds and Search Homes still under the cards: confirmed
- QR file and click both go to https://thatgardeningrealtor.github.io/ (decoded, HTTP 200); "On a computer?" line present: confirmed
- Published curb appeal post is linked; the unpublished rose draft is not: confirmed
- Venue copy is "Rainbow Gardens, 2585 Thousand Oaks." three times: confirmed
- No mailto (count 0); no details/summary: confirmed
- Winter prep chips are static labels, with one "Call or Text a Photo" SMS button: confirmed
- New Listings header is one clean line at 360, 390, and 375: confirmed
- Next Move copy is word for word from Round 8, even stacked buttons, plain chris@getrealtytx.com: confirmed
- Brag heading kept; exact line "I'm always looking for great local connections."; box stays prominent: confirmed
- "Ask Me About New Builds" stays gone; one form CTA per mid issue card: confirmed
- PCSing stays gone: confirmed

Fixed in this round, not regressions of those earlier asks: mid phrase wraps on event titles, Coming Up, trivia, the WaterSaver tour, and the 360 sideways scroll (first from a long Friday "forecast coming" nowrap, then from a broken Four Things table). Those are fixed. The brag heading wrap also improved (2 lines, not 3).

## B) San Antonio forecast, Sun Dec 6 to Sat Dec 12

Real data only, from the National Weather Service. GET https://api.weather.gov/points/29.4241,-98.4936 with User-Agent ThatGardeningRealtor/1.0 (chris@getrealtytx.com), then the response forecast URL https://api.weather.gov/gridpoints/EWX/126,54/forecast. Pulled Dec 5, 2026, 2:00 AM CT (CST). Raw JSON: forecast_raw_20261205.json. Refresh script: update_forecast.py (rewrites the FORECAST START/END block).

The NWS payload had 14 periods and ended on Friday daytime, so Friday's low and all of Saturday are shown as "forecast coming." I did not invent those numbers. No night is at 32 or below, so there is no frost or hard freeze flag. Thursday's low is 36, which matches Chris's existing tarp rule, so I added one short tip in his voice, with no dashes.

Table used:

Day          Icon  High  Low              Rain  Flags
Sun Dec 6    🌦️    76    48               36%   —
Mon Dec 7    ☀️    63    41               0%    —
Tue Dec 8    ⛅     61    43               6%    —
Wed Dec 9    ☁️    61    39               11%   —
Thu Dec 10   ☀️    65    36               3%    tip only (36 is not a frost flag)
Fri Dec 11   ☀️    64    forecast coming  1%    —
Sat Dec 12   —     —     forecast coming  —     —

Tip: "Thursday night gets down to 36, so have a tarp ready for the tender ones."
Source line: "Source: National Weather Service, pulled Dec 5, 2026, 2:00 AM CT"

The block sits after Rose Petal Trivia and before Master Gardener Intern, near the top garden content.

## Checks

STYLE_CHECKLIST.md section 12 covers the new phone widths, text-size-adjust, mob-pad, 2x2 tiles, and the NWS forecast. check_issue.py layout widths are 360, 390, 414, 375, 700, 1280. vol15 --live --layout: 0 automatic failures. Some getrealtytx.com, Rainbow Gardens, and Pexels pages still return 403 from the box (REVIEW, same as prior rounds).

## Shots to look at

Changed sections and the forecast, 360 and 390, after the fixes:
- shots/round9/after/360_forecast.jpg
- shots/round9/after/390_forecast.jpg
- shots/round9/after/360_four.jpg
- shots/round9/after/390_four.jpg
- shots/round9/after/360_events.jpg
- shots/round9/after/390_events.jpg
- shots/round9/after/360_buycards.jpg
- shots/round9/after/390_buycards.jpg
- shots/round9/after/360_nextmove.jpg
- shots/round9/after/390_nextmove.jpg
- shots/round9/after/360_listings.jpg
- shots/round9/after/390_listings.jpg
- shots/round9/after/360_winter.jpg
- shots/round9/after/390_winter.jpg
- shots/round9/after/360_comingup.jpg
- shots/round9/after/390_comingup.jpg
- shots/round9/after/360_brag.jpg
- shots/round9/after/390_brag.jpg
- shots/round9/after/360_trivia.jpg
- shots/round9/after/360_house.jpg
- shots/round9/before/ has the Round 8 phone shots for comparison
