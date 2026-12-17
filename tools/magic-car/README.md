# Magic Car round tools (for Claude)

- `make-images-example.py` — how Round 7's images were made: trims each library car (removes aerials),
  sizes them the same, and builds the blue-row silhouette with one feature showing through an ellipse.
  Paths assume the repo is at /home/claude/carcophony.github.io — change them to wherever the repo is.
  Output goes to `magic-car/img/rN_*.webp`.
- `cards-template.html` — the six 1080×1350 X cards. Edit the `R` array and the ROUND number, put the
  `rN_*.webp` images next to it, serve the folder over http, open `cards-template.html#0` … `#5`
  (reload after changing the hash) and screenshot each at 1080×1350.
- The plan, rules and used-car list: https://only9built.com/notes/magic-car-auto/
