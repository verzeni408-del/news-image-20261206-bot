# The Sunday Chronicle — 6 December 2026

One-page newspaper front page summing up the world's news of
**Sunday 6 December 2026**, for the make.fun competition
`news-image-20261206`.

## What's on the page

- **3 illustrated leads:** the Fort Hood firing-squad execution of Nidal Hasan
  (13 soldiers killed in 2009; pronounced dead 1:17 p.m. CST, 5 Dec),
  the Fujian tunnel fire (26 dead, Jikeng Tunnel, Fuding), and the Reko Diq
  mine attack (8 hostages executed; 1 Australian, 2 South Africans among them).
- **10 featured stories** with their own pictograms, each tagged
  CONFIRMED / REPORTED / CLAIMED.
- **22 more stories** in the ALSO column — 35 stories in total.
- **Number strip** (13 / 26 / 8 / 600,000+ / 6,000 / $41,000), **region strip**
  (Americas 11, Europe 9, Asia-Pacific 5, Mideast 5, World 3, Africa 2),
  a labelled **world map** with the lead locations pinned, a **timeline**
  (4–6 Dec), and a footer with a DATE CHECK, HOW WE CHECKED, and the
  CONFIRMED / REPORTED / CLAIMED key.

Every figure was checked against named wires (AP, Reuters, Xinhua/CCTV,
AFP, BBC). Unconfirmed claims are marked CLAIMED, never stated as fact.

## How it is made

`compose.py` draws the page with Pillow at 2x (2048×2048) and downscales to
1024×1024 with LANCZOS. It is fully deterministic: run it twice and
`entry.png` is byte-identical (sha256 verified). `main.py` (stdlib only)
copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Reproduce

```sh
python3 compose.py entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
