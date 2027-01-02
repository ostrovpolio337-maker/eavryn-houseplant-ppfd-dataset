# Changelog

## v1.5 (2027-01-02)
- Added zero-dependency Python (`scripts/hanging_height_beam_estimator.py`) and JavaScript (`scripts/hanging_height_beam_estimator.js`) optical beam-spread diameter and inverse-square spotlight (`~1/d^1.82`) vs. enclosed linear-bar (`~1/d^1.32`) canopy PPFD estimators.
- Expanded `README.md` embeddable zero-ad widget documentation to all 5 calculators (adding Hanging Height & Beam Calculator and 30-Second Leaf Symptom Diagnoser).
- Updated citation metadata (`CITATION.cff` & `README.md`) to `v1.5` (`2027-01-02`).

## v1.4 (2026-12-30)
- Expanded the canonical CC BY 4.0 species reference dataset from 20 to **32 indoor houseplant species** (+12 high-demand profiles: African Violet, Begonia Maculata/Rex, Nepenthes/Pinguicula carnivores, Ficus Audrey/Weeping Fig, Money Tree & Indoor Palms, Jade Plant/Echeveria, Peace Lily/Aglaonema, Boston/Maidenhair Ferns, Pilea/Peperomia, Christmas Cactus/Rhipsalis, Marble Queen Pothos/Scindapsus, and Monstera Adansonii/Esqueleto).
- Synchronized both CSV (`38` data rows) and structured JSON exports with zero schema drift.
- Added links to the new interactive Grow Light Hanging Height & Beam Coverage Calculator and `/press/` media data desk.

## v1.3 (2026-12-30)
- Added `CITATION.cff` for formal academic, blog, and horticultural software citation.
- Added zero-dependency Python (`scripts/ppfd_dli_converter.py`) and JavaScript (`scripts/ppfd_dli_converter.js`) conversion libraries for 3000K CRI 95+ Footcandle / Lux -> PPFD -> DLI and glazing transmission calculations (ready for Home Assistant, ESPHome, and custom scripts).
- Updated `README.md` with quick-start Python/JS snippets and citation metadata.

## v1.2 (2026-12-29)
- Added 3 high-resolution (`1000×1500`) CC BY 4.0 reference infographics (`infographics/`) covering PPFD/DLI tiers, IKEA cabinet shelf clearance, and glass/acrylic PAR transmission.

## v1.1 (2026-12-29)
- Generated CSV dynamically at build time from the canonical 20-species source table (`100%` parity between web tables and CSV download).
- Fixed column alignment on all 6 glazing transmission rows so every row strictly conforms to the 10-column schema.
- Added structured JSON export (`data/eavryn-houseplant-ppfd-and-glass-transmission-2026.json`).
- Clarified compiled reference ranges vs. spectrum-specific Footcandle/Lux conversion constants.

## v1.0 (2026-12-28)
- Initial public CC BY 4.0 release covering 20 indoor houseplant species and 6 glazing/acrylic reference transmission benchmarks.
