# Changelog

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
