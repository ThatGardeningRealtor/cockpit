# TGR Garden Edition: style and proofreading checklist

One list, every correction Chris has given so far. Run it top to bottom on every round before building the zip. Tick a box only after you looked, not after you assumed. Write the results in that round's COMMENTARY file.

Run the automatic part first:

    python3 /workspace/newsletter/check_issue.py vol15 --live --layout

Then do the boxes marked EYES by looking at the screenshots yourself.

Where each rule came from: NOTES.md (vol14, vol15), COMMENTARY_R3 and R4, the Oct 27 handoff doc, /workspace/claude-history/CONTEXT.md and mem_dump.md (preferences and the Garden Edition build spec), and Chris's own notes in rounds 1 to 5 of Vol 15.

---

## 1. Layout: lines, orphans, split bold (EYES + auto)

- [ ] Check at 375, 700 and about 1280 pixel widths. Take screenshots into shots/roundN/ (phone, desktop 700, wide 1280).
- [ ] LOOK at every screenshot slice. The analyzer misses things your eyes catch.
- [ ] No horizontal scroll at any width (analyze.py prints scrollWidth equal to innerWidth).
- [ ] No orphans: no paragraph ends with one lonely word, and no line is cut short with a big gap after it.
- [ ] No split bold phrases or button labels. Short bold phrases and link text get white-space:nowrap, with &nbsp; as the fallback.
- [ ] Texas&nbsp;A&amp;M, Earth&nbsp;Kind, Master&nbsp;Gardener, dates, times and addresses never break across lines.
- [ ] Headings use text-wrap:balance. Body text uses text-wrap:pretty. The last two words of a paragraph are joined with &nbsp;.
- [ ] Known harmless flags only: the "Mulch" and "Water" label lines, and long gray source links that break at a comma or colon. Anything else gets fixed.
- [ ] Images never cut off and never shift oddly. Pairs of images are the same shape (same crop) so their buttons line up. Stacked images fill the full width on a phone.
- [ ] Buttons in a group are the same width (fixed table layout).
- [ ] Desktop looks as good as the phone, not just "not broken."
- [ ] Footer and link text is 12px or bigger. Section badges are 12px bold uppercase, never two lines.

## 2. Header hierarchy (EYES + auto)

- [ ] A section header is visibly bigger than the subheads inside it. Quick Local Take is 28px, subheads are 18px.
- [ ] Order is badge, headline, photo, caption, body. Subheads inside a card are smaller than the card or section title.
- [ ] Small uppercase eyebrow labels (11px) are labels, not headers. Do not use one as a section header.
- [ ] No headline repeats the same words as the line right under it.

## 3. Photos

- [ ] Chris's own Drive photos come first. Search Social Content Intake, Newsletter Photo Drop and 03 Marketing and Content before using anything else.
- [ ] Look at the full original before writing any crop numbers. Never crop blind.
- [ ] Real event photos only when he took them at that event. Otherwise keep the drawn icons and say which events use icons.
- [ ] Creative Commons photos only from Wikimedia Commons with the author and license linked. The credit can sit small near the photo or in the credits line at the bottom of the issue.
- [ ] Collages: say "shared under CC BY-SA 4.0" and credit every slice.
- [ ] NO Texas A&M or AgriLife photos. Their Earth Kind pages show no reuse terms, and AgriLife Today only grants use "to the news and media" with attribution, which does not clearly cover marketing. Link to their pages instead.
- [ ] Rose wheel: the center of each rose sits at the center of the circle, petals fan out into its slice, and the six slices read as ONE big rose. View it at full size and at 360px.
- [ ] Never show people in photos without permission. Properties and plants are fine.
- [ ] Verify the subject of every photo by looking (past misses: a cat called a squirrel, aerial roots called new growth). Never guess a plant variety. Say you don't know the variety if you don't.
- [ ] Every new or changed image gets a NEW file name, so the CDN cache cannot serve the old one.
- [ ] Every image src returns 200 (check_issue.py --live). New vol files 404 until the push, so confirm them right after the push.
- [ ] Every image has alt text. The 56px event icons are decorative on purpose, so their alt is empty. Alt text follows the same word rules as copy (no graduated, no certified).
- [ ] If a QR code is shown, test decode it. Do not just look at it.

## 4. Calls to action

- [ ] Buyer link: https://thatgardeningrealtor.github.io/buyer-intake-form.html (returns 200).
- [ ] Seller link: https://thatgardeningrealtor.github.io/seller-intake-form.html (returns 200).
- [ ] Renter: there is no renter form. Use call or text (tel:+12109420487 / sms), not a mailto. Do not invent a renter URL. Where the email address should appear, show chris@getrealtytx.com as plain text with no link.
- [ ] Bottom CTA has all three buttons: I'm Buying, I'm Selling, I'm Renting.
- [ ] No keyword reply prompts such as "Reply YARD" or "Comment WORD." Replies are plain: send a photo, send your question, send me their info.
- [ ] Buy and sell buttons say what the reader gets back. The cards say it is low effort and that Chris writes back himself.
- [ ] Never repeat the same CTA wording twice in one issue. Vary Community Corner examples each volume.
- [ ] The Google review ask stays short, with a one line buyer or seller pitch.
- [ ] Links are bold and underlined, not just a color change.
- [ ] There are no mailto links. Every tel or sms link uses +12109420487. Where the email address should appear, it is plain text: chris@getrealtytx.com.

## 5. Wording rules (auto + EYES)

- [ ] "Finished my last class" (Master Gardener). NEVER "certified" and NEVER "graduated", anywhere, including alt text, captions and file names. Chris is still an intern.
- [ ] No em dashes. No hyphens in copy ("first time buyer," "no fuss," "research based"). License names such as CC BY-SA and the author name Captain-tucker are the only exceptions.
- [ ] Never name or tag a builder. New construction routes to showingnew.com/chrisdrawdy and christopherdrawdy.exprealty.com.
- [ ] No commission talk. No co-op talk.
- [ ] No street address or MLS number in teasers. Addresses show only on the listing cards, and for public event venues. Never Chris's home street, never a Little Red House stand address, never in garden sections.
- [ ] Rate claims need the qualifier footnote right nearby, exactly: "*Builder incentive or buydown, varies by builder, lender, and buyer qualifications. APR may differ. Ask me for current terms." The claim itself carries the asterisk ("as low as 2.99%*").
- [ ] Never guess a plant variety name. If Chris does not know, the caption says he does not know yet.
- [ ] No relative dates in anything that goes out Sunday: no "this morning," "tonight," "yesterday." Use the weekday ("Friday") or the date. "Next Week" is OK only as the Coming Up label.
- [ ] Never invent a fact, count, stat, story, review or event detail. Anything only Chris knows, ask him. Every looked up fact carries a source line. Events and dates are rechecked the week of send.
- [ ] Fair Housing safe: no steering by family status, religion, race, national origin, disability, age, or military status. No "perfect for families," "safe area," "walk to church." VA loans are available to any qualifying buyer, never targeted. Renter and buyer asks use neutral prompts (area, move in date, bedrooms, budget).
- [ ] Say "real estate" claims plainly and generally. "I'm a REALTOR, not a lawyer" and "not legal or financial advice" where it fits.
- [ ] Avoid the word "genuinely." Do not use "doing exactly what it's supposed to" style phrases more than once an issue.
- [ ] No parenthetical jargon, no "let's get into it" closers, no talking about the newsletter itself.
- [ ] Never mention Lauren or how a blog was written. Never publish a buyer's full name.
- [ ] Phone is always shown as 210.942.0487. Never the old 210.214.2673.
- [ ] Plants first, real estate second. Real estate must tie in with real value, not stretch.
- [ ] Do not repeat the same question or line twice in one issue (the trivia question appears once, the dog walk line appears once).

## 6. Voice and sign off

- [ ] Chris's voice: direct, warm, honest, neighborly, a little dry humor. Contractions. Short sentences. "Hey neighbors," "y'all." Never salesy, never corporate.
- [ ] Use his actual words first. Light polish only. Voice typed notes get read from context, and anything unclear gets flagged, not guessed.
- [ ] Intro opens with a direct hook and the Big news on its own line.
- [ ] Subject line: emoji first, punchy hook, no volume number, sprout and green heart for Garden Edition. Chosen by Chris (Vol 15: 🌱💚 The Roses Texas A&M Left Alone).
- [ ] Sign off line: "Y'all make the most of it, and take care of each other. Peace ✌️" with the emoji row under it starting with the green heart.
- [ ] Sign off block: Chris's circle photo, QR code and GRTX logo, same size, evenly spaced, centered.
- [ ] Footer keeps the TREC number, brokerage lines, forward link, social links, and the TREC IABS and Consumer Protection Notice links. Credits line sits just above the TREC links.
- [ ] Keep the standing sections: Coming Up teaser, Real Estate Corner, Community Corner, Little Red House.
- [ ] Little Red House copy: most stands are resting for winter. No street, no "my stand."
- [ ] Emails Chris sends end with just "Best,". (Not used inside the newsletter.)

## 7. Process and push

- [ ] Start from the previous round's actual HTML and stage file. Never rebuild from memory.
- [ ] Work only under /workspace/newsletter/volN/. Never touch latest.html.
- [ ] Run the formatter (edit/format_r2.py) after every content patch, then the analyzer, then the screenshots.
- [ ] Package ONLY the volN files (the HTML plus the images it references) as TGR-VolN-GITHUB-FILES-ROUNDX.zip, folder newsletter/volN/ inside. Record the HTML md5 and confirm the copy inside the zip matches.
- [ ] Also keep the PREVIEW html with images embedded so Chris can see photos before the push.
- [ ] Upload the zip to Drive, folder Newsletter Photo Drop. Share anyone with link. Check the permission afterward.
- [ ] Do NOT push to GitHub and do NOT send. The cloud agent pushes from the Drive zip after Chris approves.
- [ ] Do NOT build or send anything in Lofty from here. Lofty goes only through the box scripts with LOFTY_API_KEY, never the connector.
- [ ] After the push: raw image URLs return 200, the GitHub Pages page loads, the intake forms still return 200, then the send steps.
- [ ] Report times in America/Chicago.

## 8. Round 5 notes (Dec 5, 2026) kept as standing rules

- [ ] Big news line starts on its own line, with a bold "Big news:".
- [ ] Hero subheading is large (78px baked into the image) and easy to read on a phone.
- [ ] Rose wheel is built so each bloom center sits at the hub. Caption under it is one short line. Credits live in the footer credits line.
- [ ] Quick Local Take is a real section header, bigger than its subheads.
- [ ] Poinsettia caption: door prize, Master Gardener Speaker Bureau training on speaking at events, Friday, variety unknown, no "this morning."
- [ ] The "free, research based help with your yard" line is gone from Coming Up.
- [ ] Buyer card title is "Dreaming of new keys?" with the "Rates holding you back?" line and its asterisk footnote in the same card. No builder, no specific home.

## 9. Round 6 notes (Dec 5, 2026) kept as standing rules

- [ ] Intro line: "I finished my Master Gardener class, and now I'm knocking out my 50 volunteer hours." Date (November 19) may stay. Never graduated or certified.
- [ ] A rose that has a deep dive page gets a photo, and the photo itself is the link to that page (plus a text link). Credit under the photo.
- [ ] Stock photos (Pexels, Unsplash) are credited by photographer and site even when the license does not require it. Event thumbnails are labeled as stock, "not from the events," and alt text starts with "Stock photo:".
- [ ] Event thumbnails: all the same size (56px square, 112px source), rounded, new file names each round they change.
- [ ] Never promise giveaways in print.
- [ ] Health tiles are Chris's version: Dead, Brown, Diseased, Pests. Title no longer says "3 D's."
- [ ] QR: the click URL and the encoded URL are the same, and that URL returns 200. Add "On a computer? Scan it from your screen with your phone."
- [ ] "Ready for Your Next Move" is three listed ways (Buying, Selling, Renting or a question) with equal width buttons, plus one line with phone and email. No keyword replies.
- [ ] No military or other group targeting in CTA copy (for example "PCSing"). Keep it Fair Housing neutral.
- [ ] Buttons inside narrow cards: no nowrap on long labels, or the 375 view scrolls sideways. Always check scrollWidth equals 375.
- [ ] Blog posts: link only published posts. A draft lives in /workspace/blogs/ and gets no link or placeholder in the issue until Chris OKs it.

## 10. Round 7 notes (Dec 5, 2026) kept as standing rules

- [ ] The contact card is the GitHub Pages root: https://thatgardeningrealtor.github.io/. There is no /contact.html. The page has "Save my contact" (a vCard built in the browser), "New buyer? Start here," and "Selling? Start here." The QR click URL and the encoded URL must be this same address, and a new QR file needs a new filename.
- [ ] After you make a QR, decode the file and a screenshot of it in the issue, and confirm both match the click href and return 200.
- [ ] If a published getrealtytx.com post already covers the topic, link that post. Do not link an unpublished draft. Use a short nowrap link phrase (for example "curb appeal gardening") instead of a long title that will split.
- [ ] Event venues: do not write "Rainbow Gardens Thousand Oaks, 2585 Thousand Oaks." The extra "Thousand Oaks," sits alone on a phone. Write "Rainbow Gardens, 2585 Thousand Oaks." and keep the street address together with nbsps.

## 11. Round 8 notes (Dec 5, 2026) kept as standing rules

- [ ] No mailto links anywhere. Use the contact card, a buyer or seller form, or call or text (tel:+12109420487 / sms). Show chris@getrealtytx.com only as plain text.
- [ ] No details/summary dropdowns or other expandable sections. Email clients render those inconsistently and they split text. Keep that content static, and check it open or closed if any expandable is unavoidable.
- [ ] Check closed and open states (when any expandable exists) at 375, 700, and 1280 for orphans, split bold phrases, and sideways scroll.
- [ ] Section headers must fit on one clean line on a phone at 375. Shorten or size down as needed, and keep them bigger than their subheads.
- [ ] Each section has at most one clear buyer or seller form CTA. Keep the referral box prominent.
- [ ] Ready for Your Next Move stays short and even: a togetherness line for buyers and sellers, even buttons, and a plain call or text line for renting or a question.

## 12. Round 9 notes (Dec 5, 2026) kept as standing rules

- [ ] Check the issue at 360, 390, 414, 375, 700, and 1280. Use a mobile user agent and device pixel ratio of 2 (or 3) for the phone widths, and look at chips, tiles, button rows, event cards, listing cards, and CTA cards, not just body copy.
- [ ] html and body have -webkit-text-size-adjust:100% and text-size-adjust:100%, and a viewport meta of width=device-width, initial-scale=1.0.
- [ ] Main section cells use the mob-pad class so side padding drops to 18px on a phone (default inline padding stays 36px for desktop and email clients that skip the query).
- [ ] Tiles that would get cramped at four across go to two by two (or one column) under about 400px. Chip and button labels stay on one line, or the label is shortened. No sideways scroll.
- [ ] The San Antonio forecast block is Sunday through Saturday, from the National Weather Service only (api.weather.gov, User-Agent with chris@getrealtytx.com). Days the NWS has not published yet say "forecast coming." Nights at 32 or below are flagged as frost or freeze, 28 or below as a hard freeze. Refresh numbers before the Sunday send with vol15/update_forecast.py.

## 13. Round 10 notes (Dec 5, 2026) kept as standing rules

These replace the older rules they conflict with (the R6 four tiles note, the R8 one CTA per section note, and the R8 togetherness line for Next Move).

- [ ] Cut list is the Three D's: Dead, Dying, Diseased, in one row of three. No Brown or Pests tile. It ends with the friendly Candy Oh! Vivid Red favorite line, which finishes with "What's yours?".
- [ ] Rose names come from an official source and are spelled exactly. Texas A&M's 2026 selection is "Candy Oh!". "Candy Oh! Vivid Red" is the original trade name (Missouri Botanical Garden). Current nursery name: Oso Happy Candy Oh!.
- [ ] Rose wheel slices: one rose centered in each slice, no gaps, no neighboring flowers, no blur. New wheel file gets a new filename (vol15-earthkind-wheel10.jpg).
- [ ] The wheel caption ("Six Earth Kind roses, one big rose.") is small, bold, and centered.
- [ ] No stock or credited photo of a compass. The drawn house compass stays. If a replacement photo is ever added it must be Chris's own or truly public domain, with nothing to credit.
- [ ] Give Them a Good Start: the two pictures sit directly under the section heading, before the intro line and the recipe box.
- [ ] Frost tip keeps the tarp line and adds the covers and heavy mulch line (pull mulch back from plant bases once it warms up).
- [ ] The winter prep chips are real tap targets. Each chip is an sms: link to 210.942.0487 with a prefilled body ("Winter prep: Mulched"). No fake buttons: anything that looks tappable must do something.
- [ ] The buy and sell form set (I'm Buying, I'm Selling) appears once in the whole issue, in Ready for Your Next Move. The Real Estate Corner has no Start My Wish List or Start My Selling Plan cards.
- [ ] Browse New Builds and the See the listing buttons stay only where they earn their place (new builds sits under the Rates callout). Search Homes was dropped.
- [ ] Ready for Your Next Move says it starts with a real conversation (where you are, your foundation, where you want to go), then Chris helps you get there. Fair Housing neutral, no dashes.
- [ ] Every event has a verified date, time, address, and an official source link. Local music events must come from the venue's own calendar. The events footnote says when listings were checked.
- [ ] Questions line: "Call me with any questions. I answer real estate and garden questions." with call or text 210.942.0487, no mailto. Tricky garden questions go to the Bexar County Master Gardener help line (210.631.0400, Mon to Fri 9 AM to noon and 1 to 4 PM, source https://bexarmg.org/may-we-help/). Email info@bexarmg.org is plain text only.
- [ ] check_issue.py treats a box side SSL chain error as REVIEW (not FAIL). Confirm those links with WebFetch or a browser.

## 14. Round 11 notes (Dec 7, 2026) kept as standing rules

- [ ] Before a send, re-run vol15/update_forecast.py and set WEEK_START to the send day. The forecast heading line is built from that date range, so it can never say a Sunday that is already past. The pull date and time show in the source line.
- [ ] Read every weekday, date, "today", and "this week" phrase against the actual send day. Fixed labels such as "Try This Today" are fine.
- [ ] Drop any event that is over by the send day, and give the next event the first row (no top border on the first row). Remove its thumbnail from the zip and its photographer from the stock credit line if no other thumbnail uses that photographer.
- [ ] Re-check local business music dates on the venue's own site the day of the send (Guadalupe Brewing times are listed in UTC, subtract 6 hours in winter).
- [ ] Do not promise a photo that is not in the issue. No graduation group photo is in Vol 15.
- [ ] Lofty staging uses only the box script (lofty.py with LOFTY_API_KEY). The API cannot hold an unsent mass email, so a draft is staged as files on the box and the mass email is built by hand in Lofty. Never use the Lofty connector.

## 15. Round 12 notes (Dec 7, 2026) kept as standing rules

- [ ] The Devine feature has two HTML files. TGR-Garden-Edition-Vol15.html is the safe fallback (no price, and no "just reduced"). TGR-Garden-Edition-Vol15-newprice.html is the "NEW PRICE $274,600" version, used only after the signed amendment is in and the MLS shows that price. Both share the same image set. Run check_issue and look at shots of the Devine block in both.
- [ ] No street address or address numbers in the Devine feature (text or alt text). Do not use a photo that shows a house number, mailbox, or address. The CTA is a private showing (contact card plus call or text 210.942.0487), not a second I'm Buying / I'm Selling ask. Those two buttons stay only in Ready for Your Next Move.
- [ ] Gateway copy teases 3.62 acres, full remodel, two bedrooms, two and a half baths, and Devine. It holds back the rest and ends with a reason to get with Chris.

## 16. Round 13 notes (Dec 7, 2026) kept as standing rules

- [ ] Forecast table: never show a "forecast coming" row. update_forecast.py drops days the NWS has no numbers for, and the heading range ends on the last day shown.
- [ ] Rose wheel: render at 2x display size from the highest resolution originals, pull blown out highlights down, light sharpening, white background outside the outer ring.
- [ ] Chris's personal lines (for example "one of my favorites") go inside the entry they describe, never alone in another box.
- [ ] No asides about what Chris forgot or could not remember. Roll straight into the article.
- [ ] Reader response prompts: one button plus a short plain mention of where else to post. Wording works for readers outside San Antonio (no "neighbor" label).
- [ ] Referral box ("Know Someone Great?") goes straight from the label to the body copy, with the Brag On My Pro button.

---

## Round log

Write the date, the round, the md5, and which boxes failed and how you fixed them in COMMENTARY_RN.md. If a box could not be checked (for example a site that blocks the box), say so there.
