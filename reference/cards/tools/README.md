How new cars become cards: new16.py (which uses paint.py) paints the blue library drawing in its real colour. Then check by eye for stray blue, paint in the windscreen and repainted badges (BMW's is blue). Add the car to CARS in master/index.html and test/dealer/cars.js, its price, bay and temperament to test/dealer/engine.js, and its own gag to W.car in test/dealer/more.js.

The 18 December 2026 cars: new18.py painted them, add18.py made the cards, test/dealer-work/new27.js has everything they say in the game (copy its layout for the next batch).

RULE (EB, 19 Dec 2026): the library and BBFS must always agree on each car's colour. The library chat picks it (EB's choice, or the colour the car is best known for) and saves it as library/heads/{key}_{colourname}.png. The BBFS card for that car must use exactly that colour: take it from the library file, never pick a new one. If a card colour ever needs changing, change the library file too.

FROM 20 DECEMBER 2026: no painting here any more. The library picks and paints the colour. Copy new20.py for the next batch: it takes each car's master colour and picture straight from library/colours.json. The Montego's card is filed as mgmaestro (library key mgmontego).

CARD FRONTS TO COPY (22 Dec 2026): reference/cards/fronts/ holds every master card front as a clean picture. After adding cards, run /tmp-style fronts.py (photographs each .card with a see-through background) then fronts_page.py to rebuild the pictures and page.
