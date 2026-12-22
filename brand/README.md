# PRKR brand

The mark is a bold **P** cut by a precise diagonal slash, with **dev** set underneath in the page's monospace font.

| File | Use |
|---|---|
| `logo.svg` | Primary mark (dark tile), P + cut + dev |
| `logo-light.svg` | Light-background version |
| `logo-circle.svg` | Round avatars (social profiles) |
| `favicon.svg` | Tab icon: P + cut only (dev is unreadable at 16-32px) |
| `logo-512.png` | Raster master, full-bleed square (app icons crop their own corners) |
| `wordmark.svg` / `wordmark.png` | Wide lockup: P tile + PRKRdev, as in the site header. Built by `tools/wordmark.py` (SVG text is live, PNG is rendered with Consolas) |
| `logo-rkr.svg` / `logo-rkr-512.png` | Still of the finished RKR intro: same mark with `RKR` (bold) under the P. Built by `tools/logo_png.py RKR` |
| `animations/terminal.gif` | P, blinking cursor, cut, then `dev` typed in. Preferred intro. |
| `animations/terminal-rkr.gif` | Same intro with `RKR` typed instead of `dev` (P + RKR reads PRKR). Built by `tools/intro_rkr.py` from `terminal.gif` |
| `animations/slash.gif` | P drawn in one stroke, slash cut, `dev` fades in |
| `archive/` | Earlier explorations and mockups, kept for reference |

## Spec (64-unit canvas)

- **Colors:** ink `#0b0b0f`, white `#ffffff` (accent), text `#f5f5f7`, muted `#8a919c`, surface `#15151b`, border `#26262e`. No other accent.
- **Tile:** rounded square, radius 14/64.
- **P:** one stroke, width 9, square joins, path `M24 52 V14 h12 a11 11 0 0 1 0 22 H24`, shifted (-3.5, +1.25).
- **Cut:** gap 3.5 wide on the line x + y = 61.25 (45 degrees). A 1-unit hairline at 18% white runs along the same line to the tile edges, clipped to the tile.
- **dev:** Consolas / `ui-monospace` stack, size 12.6, letter-spacing -0.02em, baseline aligned with the bottom of the P's stem (y = 53.25), starting under the hump at x = 27.2.
- **Name:** write it PRKRdev (capital PRKR, lowercase dev).

The SVG `dev` text is live text, so it renders in whichever monospace font the viewer has. The PNGs and og image are rendered with Consolas.
