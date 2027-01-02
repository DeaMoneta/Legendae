# Build and verification

Run from the repository root with Python 3, Node.js and HarfBuzz (hb-shape on PATH). The PDF step uses macOS CoreText and Swift.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/build.py
python src/verify.py
python src/gallery.py
node src/test-id.mjs
python src/atlas.py
swift src/catalogue.swift
pdftoppm -f 1 -l 1 -singlefile -scale-to 850 -png Catalogo.pdf assets/preview
```

The last command uses Poppler. To check the distributed files without rebuilding, run only the verification and Node commands after installing the dependencies. Use `shasum -a 256 -c SHA256.txt` on an unmodified checkout. Timestamps can change after rebuilding.

## Version 1.1.0

Run `python src/bold.py` to build just the three Bold styles from the released Regular fonts. The full build also runs this step. Bold uses outline expansion with a limited mitre, overlap removal and per-glyph counter checks. The circled Price devices at U+EC23–U+EC2A are inset before weighting. Dense signs gain less weight to preserve their internal spaces. All three families share the registered Bold outlines. The verifier checks style linking, identical character maps, increased ink area of each registered sign and ligature, and shaping across both weights. The PDF adds a comparison on page 50.

## Review baseline for 1.0.0

- All six TTF and WOFF2 files passed OpenType Sanitizer. The two text faces each map 3,331 characters and Symbols maps 1,721.
- The registry preserves 1,700 assignments across the six files. The keyboard test round-trips each identifier in the offline and web editions and checks legacy imports.
- HarfBuzz tests cover 3,225 Republican legends, 1,015 ligature occurrences and 89 sequences. CoreText checks the same 89 sequences for each text family.
- Text extraction from the 49-page PDF recovered all 1,700 private characters.

Before printing, proof the intended layout application at final size, including right-to-left runs and PDF embedding. A shaping test cannot establish the scholarly accuracy of a reading.

## Joined outlines

[Compare the two revisions](../Confronto.pdf) at 31 pt and inspect the revised outlines at 12 pt. The comparison uses the first Roman Republic and Hellenistic build as the baseline. The keyboard and specimen use the revised fonts.

For Regular and Crawford, the verification script checks all 89 ligature glyphs for a single connected exterior, duplicate nodes, tiny counters, cap height and contour changes after overlap removal. Recheck line breaks when updating existing layouts because some advance widths have changed.
