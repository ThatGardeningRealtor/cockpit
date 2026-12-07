# Vol 15 Round 13 (Dec 7, 2026, CT), Chris review of Round 12

Base: Round 12 (from TGR-Vol15-GITHUB-FILES-ROUND12.zip). Script: edit/r3/apply_r13.py.
Fallback (main, live default): TGR-Garden-Edition-Vol15.html, md5 428ebdf23d59d5cb74e023279aa710a3.
New price: TGR-Garden-Edition-Vol15-newprice.html, md5 3d3a6bac231615a944aa20d9c1f70ca2.
The two files differ only in the Devine heading ("Back on My Radar" vs "NEW PRICE $274,600").
Nothing was pushed, sent, or scheduled. latest.html untouched. The Lofty scheduled bundles were not touched.

## 1. Forecast

The Monday "forecast coming" row is removed. The heading now reads "Tuesday, December 8 through Sunday, December 13".
update_forecast.py: new drop_no_data(rows) removes any day with no high and no low. range_line(rows) builds the heading from the first and last day actually shown. Tested offline on forecast_raw_20261207.json: Monday Dec 14 dropped, range Tuesday December 8 through Sunday December 13. Backup of the Round 12 script: edit/r13/update_forecast_r12.py.

## 2. Rose wheel

New file vol15-earthkind-wheel13.jpg (720x720, 2x the 360 display width), built by edit/r3/composite13.py from the full resolution Wikimedia Commons originals (raw13/commons/, up to 4864 px). Supersampled 2x then reduced to 720. Mild global tone curve, a stronger highlight pull down on the Chuckles slice (pixels above 240 luminance in that slice: 18.7% before, 0.0% after), light unsharp. The area outside the outer green ring is white. One centered rose per slice, same layout as wheel10. vol15-earthkind-wheel10.jpg is left in place, no longer referenced.

## 3. Candy Oh! Vivid Red favorite line

Removed from the Three D's box (it sat alone after "Cut out anything that is dead, dying, or diseased.").
Candy Oh! entry in New Earth Kind Roses, before: "Red blooms in clusters."
After: "Candy Oh! Vivid Red is one of my favorites, with bright red blooms in clusters. What's yours?"
The citation "Candy Oh! Vivid Red: Missouri Botanical Garden." moved from the Plant It Right source line to the New Earth Kind Roses source line.

## 4. "I could only remember four" aside

Removed: "In class I could only remember four of the five new ones for 2026. I looked it up, and the fifth is Candy Oh!"
"Here they are, one by one." stays under "Five New Earth Kind Roses".

## 5. Show Me Your Winter Prep poll

Label "Quick Neighbor Poll" changed to "Quick Poll" (readers outside the neighborhood).
The five sms chips are removed.
Body, after: "Text me a photo, or post it on our Little Red House News page on Facebook or Nextdoor." Facebook links to https://www.facebook.com/GetRealtyTx/ and Nextdoor to https://nextdoor.com/g/rokbaivyq/ (both are the footer's existing links; bold, underlined).
"Got a photo of your setup? Even better. You'll always hear back from me." became "You'll always hear back from me."
One button: "Text Me a Photo" (sms:+12109420487). No extra buttons.

## 6. Devine photo

Both versions now use vol15-devine-flower-front.jpg (653x600), the white daisy flower front from vol15-devine-43.jpg, cropped at x=147 to drop the dumpsters with phone numbers on the left. Zoomed checks: no house number on the porch, no mailbox, no address, no shoes. Minor: a white pipe on the ground by the porch and a little yard clutter in the grass.
Alt: "White wildflowers in the foreground, with the front of the house and its covered porch in Devine behind them".

## 7. Referral box

Removed the headline "Had Some Work Done on Your House Lately?".
Box now: "Know Someone Great?" / "I'm always looking for great local connections." / "Would you recommend the contractor? Send me their info and I'll share them with the neighborhood." / "Landscapers, mowers, contractors, project managers: brag on them!" / button "Brag On My Pro".
There was no separate Brag box; only one Brag On My Pro button in the issue.

## Checks

check_issue.py vol15 --live --layout on both files: no automatic failures. scrollWidth equals the viewport at 360, 390, 414, 375, 700, and 1280. Remaining flags are the known ones (Mulch and Water label lines, long gray source links). No em dashes or en dashes; the only hyphens are in license names (CC BY-SA) and a photographer's handle. mailto count 0. The new images vol15-earthkind-wheel13.jpg and vol15-devine-flower-front.jpg return 404 until pushed.
Desktop note: on 700 and 1280 the Candy Oh! entry text is now three lines, so it is taller than Chuckles beside it. On phones the entries stack.

Shots: shots/round13/before/ and shots/round13/after/, each with item1_forecast, item2_rose_wheel, item3_threeDs_box, item3_4_new_roses, item5_winter_prep, item6_devine_fallback, item6_devine_newprice, item7_referral at 360, 390, 414, 700, 1280. Full page renders per version and width are in shots/round13/{before,after}/{fallback,newprice}/.

## Lofty staging refresh

lofty-stage/vol15_body_fallback.html, vol15_body_newprice.html and vol15_body.html (the older generic copy, which was still pre Round 12) now match the Round 13 files. Backups: edit/r13/lofty_body_*_r12.html. Nothing created or sent in Lofty.
