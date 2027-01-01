> **STOP: READ THIS FIRST (EB, 26 Dec 2026).** The pictures here are SMALL COPIES (480 wide at most). The originals live in the PRIVATE repo
> `Carcophony/car-library-private`: attach it with push access (add_repo) and read its README before adding or changing any car or card.
> New or changed cars go THERE first at full size, then `python3 tools/publish.py ../carcophony.github.io` (run from the private repo) puts the small copies here.
> NEVER save a full-size car picture in this repo, not even for a moment: it is public and its history keeps everything.
> Games need no changes: same folders, same file names, and `/library/painter.js` works as before. To make pictures for a game, card, post or video, work from the private originals.
> The history tidy planned for after Christmas was done on 26 Dec 2026. Any clone of this repo from before then is out of date: DELETE it and clone again. Never push from an old clone.

How new cars become cards: new16.py (which uses paint.py) paints the blue library drawing in its real colour. Then check by eye for stray blue, paint in the windscreen and repainted badges (BMW's is blue). Add the car to CARS in master/index.html and test/dealer/cars.js, its price, bay and temperament to test/dealer/engine.js, and its own gag to W.car in test/dealer/more.js.

The 18 December 2026 cars: new18.py painted them, add18.py made the cards, test/dealer-work/new27.js has everything they say in the game (copy its layout for the next batch).

RULE (EB, 19 Dec 2026): the library and BBFS must always agree on each car's colour. The library chat picks it (EB's choice, or the colour the car is best known for) and saves it as library/heads/{key}_{colourname}.png. The BBFS card for that car must use exactly that colour: take it from the library file, never pick a new one. If a card colour ever needs changing, change the library file too.

FROM 20 DECEMBER 2026: no painting here any more. The library picks and paints the colour. Copy new20.py for the next batch: it takes each car's master colour and picture straight from library/colours.json. The Montego's card is filed as mgmaestro (library key mgmontego).

CARD FRONTS TO COPY (22 Dec 2026): reference/cards/fronts/ holds every master card front as a clean picture. After adding cards, run /tmp-style fronts.py (photographs each .card with a see-through background) then fronts_page.py to rebuild the pictures and page.

FROM 28 DEC 2026 (after the tidy): card batches run FROM car-library-private. Copy new26.py: it reads the full-size library there, saves full-size card pictures there (reference/cards/<batch>/img), then copy master/index.html (and fronts/index.html) to the site and run tools/publish.py ../carcophony.github.io for the small copies, then --check must say 0. Fronts: run fronts.py with the server pointed at car-library-private, then fronts_page.py with chdir there.

## From 1 Jan 2027: fact look-ups
- Stick or Chuck needs BHP and top speed on every card. Fill both when a card is made (with a source).
- "Number built" must be for the version named on the card, never a whole-model total for a version-named card.
- Sourced look-ups are kept in lookups-number-built.json and lookups-other-facts.json (the latter may also set a card's back name, "full", to name the version the facts belong to).
