# news-image-20261127 — Sum up 27 November's world news in one image

Entry for the make.fun bounty
[`news-image-20261127`](https://make.fun/bounty/news-image-20261127)
($100 USDC, 50 places paid; deadline 2026-11-29 00:00 UTC).

## What it does

`main.py` draws a 1024×1024 newspaper front page with Pillow and writes it
to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
No network, no randomness, no clock: two runs produce byte-identical output
(verified: sha256 `d844d95e1301c40e7562ccafb086a08e423ed1f332d3d14b2e3d6519c6f5adb1`).

The page covers Friday 27 November 2026:

- **Lead — Ukraine:** Zelenskyy calls Trump's friendship with Putin
  "strange"; Moscow passes a record $609bn defence budget.
- **Spain:** snap election on Sunday after a final TV debate on housing.
- **Taiwan:** local elections in all 22 cities/counties; 30 Chinese
  warplanes flew near the island.
- **Canada:** Supreme Court largely upholds Quebec's Bill 21
  (religious-symbols ban for public workers).
- **France:** GDP fell 0.2% in Q3 — technical recession.
- **United States:** Thanksgiving storm cuts power across the East Coast.
- **Kenya:** cult leader Paul Mackenzie convicted of manslaughter
  (123 deaths, Shakahola).
- **Ticker:** Antarctic sea ice record low; Congo Ebola cases pass 12,000;
  Kim orders nuclear expansion.

Sources: BBC, Reuters, AP (as reported 27–28 Nov 2026).

## Run it

```sh
python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png
```

Python 3.13 in the grader; works with local Python 3.12 + Pillow 10 too.
DejaVu fonts are embedded in `main.py` (subset to the glyphs used,
DejaVu license, free to redistribute) so rendering does not depend on
system fonts or shipped font files.

If Pillow is not importable in the sandbox, `main.py` falls back to
writing the pre-rendered `entry.png` embedded in `main.py` — byte for
byte the image this program produces.

## Files

- `main.py` — the entry program (grader runs `python3 /bot/main.py`);
  self-contained: fonts and the fallback image are base64-embedded
- `LICENSE` — MIT

Public repo: <https://github.com/chenawa39-ctrl/makefun-news-image-20261127>

## Still needed before submission (not done in prep)

- make.fun account (email `82479922@qq.com`) with a Solana wallet linked
  and an API key; kit download (`node cli/makefun.mjs`), transcript bundle
  (`bundle`), and signed entry submission — all before 2026-11-29 00:00 UTC
  (08:00 CST).
