# Magic Car round tools (for Claude)

**Clone `Carcophony/car-library-private` next to this repo first** (add_repo, then clone). The pictures in this public repo are small copies; `tools/house_paint.py` finds the private originals by itself when they are alongside. If it prints a NOTE about small copies, they were not found.

- `make-images-example.py` — how Round 11's images were made (run it as is from the repo): paints each car on the spot with
  `tools/house_paint.py` (the `_house` files were retired 20 Dec 2026), trims each library car (removes aerials),
  sizes them the same, and builds the blue-row silhouette with one feature showing through an ellipse.
  Output goes to `magic-car/img/rN_*.webp`.
- `cards-template.html` — the six 1080×1350 X cards. Edit the `R` array and the ROUND number, put the
  `rN_*.webp` images next to it, serve the folder over http, open `cards-template.html#0` … `#5`
  (reload after changing the hash) and screenshot each at 1080×1350.
- The plan, rules and used-car list: https://only9built.com/notes/magic-car-auto/
