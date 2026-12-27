# JIT Sans · 0.1.0

| Property | Value |
|---|---|
| Family / manufacturer | JIT Sans / JIT STUDIO |
| Classification | Upright geometric sans serif |
| Design grid / units per em | 6 / 1200 |
| Baseline / x-height / cap height | 0 / 600 / 840 |
| Lowercase tall stem / deepest letter | 876 / −276 |
| Round overshoot | 12 above and below flat heights |
| Typographic and hhea ascent / descent / line gap | 1140 / −324 / 0 |
| Win ascent / descent | 1140 / 324 |
| Space and NBSP advance | 306 |
| Underline position / thickness | −138 / 72 |
| Head revision / name ID 5 | 0.100 / Version 0.100; JIT Sans 0.1.0 |
| Vendor field | JITS, a project identifier with no registry claim |
| Distribution | TrueType, CFF OpenType, WOFF2 from TrueType |
| License | SIL Open Font License 1.1, no reserved name specified |

## Optical decisions

Regular was drawn and proofed first. The coordinates in src/design.py describe closed contours, cubic handles and a limited set of expanded paths for symbols. The supplied logo sketch informed the capitals. No font binary serves as a source for the outlines. The J has a short level section under the curve. Horizontal terminals on S and s carry the lettering into text. The capital I has two bars, l ends in a foot and 1 has a diagonal flag. The zero has a central dot and a squarer bowl than O.

| Style | CSS | Stem | Horizontal target | GPOS pairs |
|---|---:|---:|---:|---:|
| Light | 300 | 60 | 56 | 194 |
| Regular | 400 | 90 | 80 | 194 |
| Medium | 500 | 111 | 96.8 | 197 |
| SemiBold | 600 | 132 | 113.6 | 197 |
| Bold | 700 | 150 | 128 | 197 |
| Black | 900 | 180 | 152 | 197 |

Stems drive separate width, curve, join and spacing functions. Capital H starts at 84 units of sidebearing in Regular and 54 in Black. The radius and inner contours of the figures, aperture of e and descent of g receive optical adjustments. The tnum feature substitutes ten alternates, centered on the widest figure of that cut. Default numbers are proportional. The kern feature uses Latin and default script records. These are the two layout features shipped.

## Coverage

Each file has 236 glyphs. The count includes 225 encoded entries, ten unencoded tabular alternates and .notdef. Blank spaces have no outlines. U+00AD has a hyphen outline for discretionary breaks. Text engines normally suppress it within a line.

- U+0020–007E and U+00A0–00FF
- U+0131, U+0152–0153, U+0160–0161, U+0178, U+017D–017E, U+0192, U+02C6, U+02DC
- U+2013–2014, U+2018–201A, U+201C–201E, U+2020–2022, U+2026, U+2030, U+2039–203A, U+2044
- U+20AC, U+2122, U+2212, U+2248, U+2260, U+2264–2265

Use precomposed accented letters. There is no general combining mark system or shaping for non-Latin scripts. No italic or variable font is shipped.

## Naming

The typographic family is JIT Sans for all weights. Regular and Bold form the legacy RIBBI pair. Light, Medium, SemiBold and Black each use a weight-specific legacy family with Regular as the legacy style. PostScript names use JITSans- followed by the style name. Desktop formats intentionally share their face names. Install one format at a time.
