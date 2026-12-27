# Build and audit dependencies

The Python source constructs the outlines without importing another typeface. Dependencies are installed separately. No third-party font outlines, libraries or executables are bundled with the font kit. The license of the JIT Sans font software is in [OFL.txt](OFL.txt), based on the [official SIL text](https://openfontlicense.org/open-font-license-official-text/).

| Tool | Role | License from distribution metadata or license file |
|---|---|---|
| fontTools 4.69.1 | TTF, CFF, WOFF2 and feature compilation | MIT |
| skia-pathops 0.9.2 | Curve boolean operations | BSD-3-Clause |
| Brotli 1.2.1 | WOFF2 compression | MIT |
| ufoLib2 0.19.1 | Editable UFO3 snapshots | Apache-2.0 |
| uharfbuzz 0.57.0 | Shaping | Apache-2.0 |
| freetype-py 2.5.1 | Rasterization interface | Revised BSD |
| Pillow 13.0.0 | Bitmap composition | MIT-CMU |
| Shapely 2.2.0 | Sampled outline validation | BSD-3-Clause |
| NumPy 2.5.5 | Geometry dependency | BSD-3-Clause, 0BSD, MIT, Zlib, CC0-1.0 |
| opentype-sanitizer 9.2.0 | OTS validation | BSD-style |
| Playwright 1.66.1 and greenlet 3.5.6 | Website checks | Apache-2.0 and MIT / PSF-2.0 respectively |
| FontBakery 1.1.0, glyphsets 1.1.3 | Optional universal profile and check discovery | Apache-2.0 |
| [Shaperglot](https://github.com/googlefonts/shaperglot/blob/main/shaperglot-lib/Cargo.toml) 1.2.2 | Check discovery dependency | Apache-2.0 library |

The tool versions used for the core build are pinned in requirements.txt. Chrome is used through a clean temporary profile. To repeat the optional family audit in the activated environment, run the following.

```text
python -m pip install fontbakery==1.1.0 glyphsets==1.1.3 shaperglot==1.2.2
fontbakery check-universal --skip-network -l WARN --succinct "docs/fonts/*.ttf"
fontbakery check-universal --skip-network -l WARN --succinct "docs/fonts/*.otf"
```
