The Conveyor Belt (working title), first draft 20 Dec 2026. Unlinked.
- table.py: every car's shouted name, how to say it, its country, and all the spoken lines. Add new cars here.
- tts.py: records the voices (Kokoro, free British voices, Apache licence). img.py: small car pictures. fx.py / music.py: noises and our own tune (FluidR3 instruments). mkdata.py: writes data.js.
- logic.js decides the belt and the questions (robots can test it); index.html is the show.
- Left out: the 19 cars still on hold, the black cab (saved for later), lime and teal (too like green and blue).

Voices now (20 Dec, third version): voice2.py gives the Bloke and the Auctioneer a natural, quick delivery with Pocket TTS (Kyutai, CC BY 4.0: credit needed if the game is released), speaking in the voice of our own Kokoro characters. crowd2.py quickens the crowd. tts.py is only needed for a new car's first crowd recording. EB's rules: every car called correctly, the Bloke on a random half, never overlapping, belt under 60 seconds, music stays as it is.

Voices chosen by EB, 20 Dec: crowd D (crowd3.py, with names.py holding exactly how each car is said) and Bloke 3 (bloke3.py, voice sample gruff.wav). New car: add it to table.py, and to names.py if it has letters or a tricky name, then run crowd3, bloke3, auct2, mkdata. Never respell a name to fix it: that moves the stress. Use phonetics in names.py.

The Bloke is EB himself (20 Dec, late): ten recordings read from test/belt-script, split with words_all.py (Parakeet word timings), lined up with align4.py, cut by cutall.py, tightened by trim2.py; hand fixes in recut.py. Clips: a/eb<rec>_<line>.mp3, matching tools/script_recs.json. The computer Bloke clips are deleted.

Carveyor (21 Dec): EB's first cut. No Bloke, no telly, Electric Blue colours, steel doors, crowd calls every car, Auctioneer welcome (s_intro) on the first go only, then 'Here they come, sir' (s_open2). The Bloke's clips stay in a/ for later.

21 Dec evening: EB chose the 70s studio again. test/belt = Carveyor 70s (no Bloke), test/carveyor-bloke = Carveyor 70s with the Bloke. Electric Blue copies kept at test/carveyor-blue and test/carveyor-blue-bloke.
