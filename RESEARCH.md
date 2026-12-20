# RESEARCH — World's Worst Guard Dog: The Snack Heist (make.fun, 2026-12-20)

Coordinator-verified facts from the make.fun API on 2026-12-20 after opening; `competition.json` and
`requirements.json` in this work dir. Build repo: `guard-dog-20261220`.

## 1. Requirements + gate

- Bounty: **World's Worst Guard Dog: The Snack Heist**, slug `u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a`, reward **$2** (USDC escrow on Solana), closes **2026-12-20T22:05Z**, **269 entries**, top five share the pool ($0.73 / $0.50 / $0.35 / $0.25 / $0.17).
- Scene required: an overly friendly, utterly clueless guard dog enthusiastically helping a tiny sneaky animal intruder (raccoon or squirrel) raid snacks from a kitchen counter instead of guarding the house. Dog radiates dopey pride; thief looks pleased with itself.
- **Completely wordless**: no captions, speech bubbles, labels, signage or lettering anywhere in the image. Humor from faces, poses, staging alone. Original characters only — no recognizable existing cartoon characters or mascots.
- **Gate (fail = never judged, ranks below every judged entry, takes no prize):** program/v1 entry runs in a sandbox with **no network**; the program writes **`/output/entry.png`**; the file must be a whole PNG or JPEG, **at most 1 MiB (1,048,576 bytes)**, **exactly 1024x1024 pixels**. The program runs twice in the final; up to 60 s of program time per run.
- Deliverables: public GitHub repo + commit sha, transcript bundle, signed entry message (wallet `4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer`), repo README with make.fun badges, MIT LICENSE, `.makefun/owner.json`.
- Quota: **5 submissions/day (UTC)** (+50 submissions/day, 40 entries/account hard caps); **Force_Last**: latest entry with a receipt before the deadline counts (unless an earlier one is explicitly picked as final).

## 2. Rank / field (269 entries, blind)

- **Blind rounds:** nothing is judged at submit time; nothing about rivals is visible before results. **Honestly stated: rival images and rival scores are withheld from us — we have not seen them and cannot see them; we read only the 269 rival entry titles** (`competition.json.submissions`, each with `sourceWithheld: true`). Rank/score data at the moment of research: leaderboard `entries: []`, rounds `results: []`, `board: "hidden"`, `judged: 0`.
- 3 blind judging rounds at 07:27:37Z, 14:46:18Z, 22:05:00Z (final at deadline); scoring = judge win rate (Bradley-Terry over pairwise games; each call pays the winner 0.5 + margin/10), 4 fixed house anchor images in every heat, 3 Swiss rounds then a playoff of the top 7.
- **Five rival titles actually present in the field (read from titles only):**
  1. "Guard dog holds the ladder"
  2. "He Held the Sack Open"
  3. "The Guard Dog Holds the Lid"
  4. "Proudly Boosting the Snack Thief"
  5. "The Flashlight Accomplice"
  (also e.g. "Very Good Boy, Terrible Guard: the dog becomes a step-stool for the cookie bandit", "Thumbs Up, Cookies Down", "The Butler Lift")
- **Title saturation counts (coordinator-verified):** guard 127, dog 114, heist 69, snack 68, cookie 35, accomplice 35, raccoon 26, held 20, proud 20, thumbs 15, jar 17, ladder 12, sack 11, thief 10. Clusters that recur in titles: boost/boosting/step-stool/ladder-holder/holds-the-lid/holds-the-light/butler-lift.
- **Saturated visual clusters to AVOID as the main gag** (they will collide with many rivals, and criterion 4 punishes stock clichés): dog as ladder / step-stool / boost, dog holding the ladder, holding the cookie-jar lid open, holding the loot sack open, thumbs-up pose, holding a flashlight.
- **Winner pattern inferred from the judge brief:** criterion 1 is a hard scene filter ("any picture showing a different scene loses to any picture of that dog helping the heist"), so the winner shows exactly the described dog-helping-heist scene, instantly readable; the margins are won on criterion 2 (instant laugh) and 3 (faces/poses exaggerated enough to read across a room), then freshness (4) and clean staging (5). With ~269 entries the field is full of ladder/boost/sack/lid/thumbs gags, so a *fresh* physical-comedy verb for the dog's "helping" is the differentiator.

## 3. Rules (as verified from competition.json.rules)

- Pairwise house judge (z-ai/glm-5.3-flash via OpenRouter, reasoning effort high): picks A or B with a **margin 1–5**; **every pair judged in both orders** (each game = 2 calls; winner of a call gets 0.5 + margin/10; game score = mean of both calls).
- **3 Swiss rounds + 4 fixed house images** judged alongside entries in every heat; after Swiss, a **playoff among the top 7** (each pair plays once). Dev phase: each entry plays only the 4 house images (provisional, never final).
- Final heat judges afresh; contenders cut from the dev leaderboard (≤500 seats; if ≤500 rated, every gate-passing entry goes on).
- **First differing criterion decides** the pair, unless a later criterion differs by much more.
- **Force_Last**: latest entry counts. Quota 5/day. **Blind rounds** (no scores visible until publish; after each round you see only your own rank ±5 entries).
- Tie-break: playoff games between tied entries → **smaller file (bytes)** → earlier receipt. Smaller PNG is a real tie-break advantage: keep the file compact.
- Prizes: 5 paid places; a place a house bot holds refunds to the sponsor.

## 4. Judge criteria (verbatim, in priority order)

1. "An overly friendly, clueless guard dog enthusiastically helping a tiny sneaky animal intruder, such as a raccoon or squirrel, raid snacks from a kitchen counter instead of guarding the house, with no words, captions, speech bubbles or labels in the image, and any picture showing a different scene loses to any picture of that dog helping the heist."
2. "The gag lands instantly and earns a laugh at first glance, with the dog's misplaced pride and the intruder's sneaky success readable without any caption."
3. "Faces and poses carry the comedy, the dog beaming and tail-wagging with dopey enthusiasm while the tiny thief scrambles or stuffs its cheeks, exaggerated enough to read from across a room."
4. "Original characters and a fresh sight gag, avoiding stock cartoon clichés and any recognizable existing characters or mascots."
5. "A clean, uncluttered composition that puts the dog, the intruder and the snacks in one readable frame, with fussy background detail kept out."

Plus the brief's tone notes: "A rough sketch that lands the joke beats a slick render with none. Rendering polish for its own sake does not count." → bold flat cartoon readability beats fancy rendering.

## 5. Candidates (scored 0–10 per criterion, /50)

| # | Gag candidate | C1 scene | C2 instant | C3 faces/poses | C4 fresh | C5 clean | Total |
|---|---|---|---|---|---|---|---|
| A | **Waiter-dog tiptoes, serving the ENTIRE pulled-out counter drawer as a tray heaped with snacks, wearing a matching burglar eye-mask; raccoon rides the heap stuffing its cheeks** | 10 | 10 | 10 | 9 | 9 | **48** |
| B | Bellhop dog balances a snack tower on its nose and rings a service bell for the raccoon | 8 | 7 | 8 | 7 | 7 | 37 |
| C | Raccoon jockey rides the dog's head, reins its ears toward the counter | 7 | 7 | 8 | 6 | 8 | 36 |
| D | Dog twists jar lids off with its teeth in a row while raccoon catches them | 8 | 6 | 7 | 6 | 6 | 33 |
| E | Dog butler-bows presenting a snack platter; raccoon dusted in crumbs | 9 | 6 | 6 | 5 | 8 | 34 |
| F | Dog holds a flashlight in its mouth lighting the cabinet for the raccoon | 8 | 7 | 7 | 4 | 6 | 32 |

- Saturation check: C/D/E/F all collide with saturated clusters (step-stool/boost-adjacent, "holds the lid", butler-lift, "The Flashlight Accomplice", "Raccoon on His Head, Sack Held Open"). Candidate A's verb — *delivering the whole drawer like a waiter's tray* — appears in no saturated title cluster (no "drawer" cluster among 269 titles), and it is not the ladder/boost/sack/lid/thumbs/flashlight pose. The empty drawer-shaped gap + tipped empty cookie jar behind instantly prove where the drawer came from.
- Improvements made to the recommended gag: drawer tilted slightly toward the viewer so the snack heap reads clearly; crumb trail from jar to drawer; dog's eyes glance up adoringly at the raccoon (misplaced pride aimed at the thief); heel-raised tiptoe with motion arcs under the paws and wag-arcs on the tail; raccoon's free paw raised in triumph.

**PICK: Candidate A.**

3-word angle: Waiter Delivers Drawer

Saturated cluster avoided: dog-as-ladder/step-stool/boost, dog holding the ladder, holding the cookie-jar lid open, holding the loot sack open, thumbs-up pose, and flashlight-in-mouth (127 guard / 114 dog / 69 heist title namesakes; none of these poses appear in the final image — the dog serves the whole pulled-out drawer as a waiter's tray instead).

Criterion 1: An overly friendly, clueless guard dog enthusiastically helping a tiny sneaky animal intruder, such as a raccoon or squirrel, raid snacks from a kitchen counter instead of guarding the house, with no words, captions, speech bubbles or labels in the image, and any picture showing a different scene loses to any picture of that dog helping the heist. -> "beaming masked dog tiptoeing a snack-heaped pulled-out counter drawer toward a cheek-stuffing raccoon, with the empty drawer gap and a tipped empty cookie jar on the counter behind, and no text anywhere"

Criterion 2: The gag lands instantly and earns a laugh at first glance, with the dog's misplaced pride and the intruder's sneaky success readable without any caption. -> "the dog's up-glancing dopey grin, lolling tongue, wag-arcs and proud tiptoe while it delivers the entire drawer, against the raccoon's bulging cheeks, stuffed cookie and raised triumph paw atop the loot heap"
