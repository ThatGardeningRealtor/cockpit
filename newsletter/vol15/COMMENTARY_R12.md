# Vol 15 Round 12 (Dec 7, 2026, CT), Devine feature, two versions

Base: Round 11 (Tue Dec 8 send refresh). Script: edit/r3/apply_r12.py.
Fallback (main, live default): TGR-Garden-Edition-Vol15.html, md5 1f7d7a69c9ebf2d0a8eeb6457d07885e.
New price: TGR-Garden-Edition-Vol15-newprice.html, md5 33a7c61822710d2745421b8465c57a42.
Use the new price file only after the signed amendment is in and the MLS shows $274,600. Until then the live default stays the fallback, which has no price and does not say "just reduced."
Nothing was pushed, sent, or scheduled. latest.html untouched.

## Devine block

Placed in Real Estate Corner, after New Listings and before the Rates callout, so it sits with the listings rather than after the sign off. The compact Devine card that showed "181 CR 7751" (and that address in the alt text) is out, so the issue no longer prints those street numbers. Dakota Sun stays, now a photo plus details row, with its "See the listing" link. "I've got two listings up right now." still fits: Dakota Sun and this feature.

Photo: vol15-devine-kitchen.jpg, a 4:3 crop of stills/p1_kitchen.jpg from /workspace/content/devine/interim-2026-12-07/stills/. Remodeled kitchen, no house number, mailbox, or address. I did not use the front stills (p5_land shows a house number on the porch post; p3_front has shoes and debris), the price card 181cr 7751.jpg (dumpsters with phone numbers), or the highlight posters (burned in text differs by version, and the brief wants the same image in both files).

CTA is a private showing, not a buy or sell form: "Want a private showing or the full details?" then "Message me, call, or text 210.942.0487." (tel link) and a Message Me button to https://thatgardeningrealtor.github.io/. I'm Buying and I'm Selling still appear only in Next Move.

### Fallback copy (main file)

Label: On the Market
Heading: Back on My Radar
Body: A remodeled home on 3.62 acres in Devine. Two bedrooms, two and a half baths, and a full remodel. I have more to share, and I would rather walk you through it than spell it all out here.
CTA: Want a private showing or the full details? Message me, call, or text 210.942.0487.
Button: Message Me

### New price copy

Label: On the Market
Heading: NEW PRICE $274,600
Body and CTA: the same as the fallback.

## Checks

check_issue.py vol15 --live --layout on both files: no automatic failures. scrollWidth equals the viewport at 360, 390, 414, 375, 700, and 1280. Same remaining flags as Round 11 (Mulch and Water label lines, long gray source links, designed two line titles). mailto count 0. No street numbers for the Devine home in either file. No dashes or hyphens in the new copy. Shots: shots/round12/fallback/ and shots/round12/newprice/ (360, 390, 414, plus 700 and 1280 block crops).

## Lofty staging refresh

Updated /workspace/newsletter/vol15/lofty-stage/ with vol15_body_fallback.html and vol15_body_newprice.html, plus vol15_recipients_half_a.csv and vol15_recipients_half_b.csv (264 leads each, split by lead id). Still nothing created or sent in Lofty.
