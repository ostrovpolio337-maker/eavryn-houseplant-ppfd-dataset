# EAVRYN 2027 Indoor Houseplant PPFD, Footcandle & Glazing PAR Reference Dataset (`v1.5`)

An open, machine-readable horticultural lighting reference dataset compiled by the **EAVRYN Optical & Engineering Desk** for indoor growers, botanical writers, extension educators, and lighting specifiers.

- **Web Study & Interactive Tables:** https://eavryn.com/research/indoor-plant-ppfd-and-glass-transmission-dataset/
- **Direct CSV Endpoint:** https://eavryn.com/datasets/eavryn-houseplant-ppfd-and-glass-transmission-2026.csv
- **Live Interactive Tools (Zero-Ad):**
  - [Houseplant Footcandle / Lux ⇄ PPFD & DLI Converter](https://eavryn.com/tools/houseplant-ppfd-dli-and-footcandle-calculator/)
  - [Grow Light Hanging Height & Beam Coverage Calculator](https://eavryn.com/tools/grow-light-hanging-height-and-beam-calculator/)
  - [IKEA® 8-Cabinet Greenhouse Clearance & Shelf PPFD SVG Planner](https://eavryn.com/tools/ikea-greenhouse-cabinet-lighting-planner/)
  - [Press Kit & Quotable Photometric Data Bank](https://eavryn.com/press/)
  - [Multi-Factor Houseplant Light & Leaf Symptom Diagnoser](https://eavryn.com/tools/houseplant-light-symptom-diagnoser/)
  - [LED Grow Light Electricity Cost Calculator (US / UK / AU)](https://eavryn.com/tools/grow-light-electricity-cost-calculator/)
  - [Free Standalone `<iframe>` Embeddable Widgets](https://eavryn.com/embed-tools/)
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE)

---

## Repository Contents

| File | Description |
|---|---|
| [`data/eavryn-houseplant-ppfd-and-glass-transmission-2026.csv`](./data/eavryn-houseplant-ppfd-and-glass-transmission-2026.csv) | Exact 10-column UTF-8 CSV covering 32 indoor houseplant species + 6 common glazing/acrylic PAR transmission reference tiers (`39` lines incl. header) |
| [`data/eavryn-houseplant-ppfd-and-glass-transmission-2026.json`](./data/eavryn-houseplant-ppfd-and-glass-transmission-2026.json) | Structured JSON representation of the exact same dataset + conversion constants |
| [`infographics/`](./infographics/) | 3 high-resolution (`1000×1500` PNG) CC BY 4.0 visual reference posters (20-species chart, IKEA 8-cabinet millimeter chart, glazing PAR loss chart) |
| [`scripts/ppfd_dli_converter.py`](./scripts/ppfd_dli_converter.py) & [`.js`](./scripts/ppfd_dli_converter.js) | Zero-dependency Python & JavaScript utilities for Footcandle/Lux ⇄ PPFD ⇄ DLI & glazing PAR transmission (Home Assistant, ESPHome, DIY sensors) |
| [`scripts/hanging_height_beam_estimator.py`](./scripts/hanging_height_beam_estimator.py) & [`.js`](./scripts/hanging_height_beam_estimator.js) | Zero-dependency Python & JavaScript optical beam-cone diameter & spotlight (`~1/d^1.82`) vs. linear-bar (`~1/d^1.32`) canopy PPFD estimator |
| [`CITATION.cff`](./CITATION.cff) | Standard citation metadata file (enables GitHub's native "Cite this repository" BibTeX/APA button) |
| [`CHANGELOG.md`](./CHANGELOG.md) | Version history and schema integrity notes |
| [`LICENSE`](./LICENSE) | Full CC BY 4.0 license text |

---

## Downloadable CC BY 4.0 Visual Reference Posters (`1000×1500` PNG)

Free to save, print, repost on gardening blogs, or share in plant communities with plain attribution (`EAVRYN Optical & Engineering Desk — CC BY 4.0`):

1. **[20 Houseplants: Exact PPFD, 3000K Footcandles & 12h DLI Cheat Sheet](./infographics/eavryn-20-houseplants-ppfd-footcandle-cheat-sheet-2026.png)**
2. **[IKEA® 8 Greenhouse Cabinets: Interior Clearance & Shelf PPFD Millimeter Chart](./infographics/eavryn-ikea-8-cabinets-clearance-millimeter-chart-2026.png)**
3. **[How Much Plant Light Do Glass, Acrylic & Low-E Windows Block? (400–700 nm)](./infographics/eavryn-glass-acrylic-lowe-window-par-loss-chart-2026.png)**

<p align="center">
  <img src="./infographics/eavryn-20-houseplants-ppfd-footcandle-cheat-sheet-2026.png" alt="20 Houseplants PPFD, Footcandles and 12h DLI Cheat Sheet (CC BY 4.0)" width="31%" />
  <img src="./infographics/eavryn-ikea-8-cabinets-clearance-millimeter-chart-2026.png" alt="IKEA 8 Greenhouse Cabinets Millimeter Clearance and PPFD Chart (CC BY 4.0)" width="31%" />
  <img src="./infographics/eavryn-glass-acrylic-lowe-window-par-loss-chart-2026.png" alt="Glass, Cast Acrylic and Low-E Window PAR Light Loss Chart (CC BY 4.0)" width="31%" />
</p>

---

## Core Photometric Conversion Constants

For broadband **3000K CRI ≥95 (`R9 ≥85–92`) phosphor-converted warm-white LEDs**:

- **Footcandles to PPFD:** `1 µmol/m²/s ≈ 4.6 Footcandles (fc)`
- **Lux to PPFD:** `1 µmol/m²/s ≈ 49.5 Lux (lx)`
- **Daily Light Integral (DLI):** `DLI (mol/m²/day) = PPFD (µmol/m²/s) × Hours/Day × 0.0036`

> **Spectrum Note:** Footcandle/Lux-to-PPFD conversion factors depend on spectral power distribution (e.g., ~`4.6 fc/µmol` for 3000K CRI 95+ warm white LEDs, ~`5.0 fc/µmol` for natural daylight, ~`6.2 fc/µmol` for cool 5000K–6500K LEDs). Narrow-band purple/blurple LEDs cannot be converted reliably from Lux or Footcandles and require a quantum PAR sensor.

---

## CSV Schema (`10` Columns)

| Column | Description |
|---|---|
| `section` | `species_reference` or `glazing_reference` |
| `item_name` | Common plant name or glazing/shelf material |
| `botanical_or_material` | Botanical taxa or glazing composition |
| `target_ppfd_umol_m2_s` | Target canopy PPFD range (`µmol/m²/s`, blank for glazing rows) |
| `footcandles_3000k_cri95` | Derived 3000K CRI 95+ Footcandle range (`fc`, blank for glazing rows) |
| `dli_12h_mol_m2_d` | Derived 12-hour DLI range (`mol/m²/day`, blank for glazing rows) |
| `photoperiod_hours` | Typical daily photoperiod window |
| `humidity_rh_or_par_transmittance` | Typical indoor RH target (species) or 400–700 nm PAR transmission range (glazing) |
| `notes` | Horticultural canopy cues or optical transmission notes |
| `source_url` | Canonical EAVRYN reference URL |

---

## Reference Optical Glazing Transmission Ranges (400–700 nm)

| Material / Glazing Type | Reference PAR Passed | Typical Loss |
|---|---:|---:|
| Optical Cast Acrylic Shelf (9.5–10 mm PMMA) | `91% – 93%` | `7% – 9%` |
| Clear Terrarium / Cloche Glass (3 mm Dry) | `88% – 92%` | `8% – 12%` |
| Stock IKEA Tempered Glass Shelf (4–5 mm) | `86% – 90%` | `10% – 14%` |
| Condensation-Beaded Terrarium Lid | `80% – 85%` | `15% – 20%` |
| Frosted / Acid-Etched Privacy Glass | `62% – 75%` | `25% – 38%` |
| Double-Pane Low-E Apartment Window | `60% – 72%` | `28% – 40%` |

*Values represent compiled visible-spectrum optical reference ranges; actual transmittance varies by glass coating formulation, iron content, thickness, and angle of incidence.*

---

## Embedding Zero-Ad Interactive Calculators

Bloggers, nurseries, and educators can embed standalone `<8 KB` HTML `<iframe>` widgets with zero third-party ad trackers or injected host links:

```html
<!-- Footcandle / Lux -> PPFD & DLI Converter -->
<iframe src="https://eavryn.com/embed/ppfd-calculator/" title="Houseplant PPFD & DLI Calculator" width="100%" height="365" style="border:0;max-width:700px;border-radius:8px;" loading="lazy"></iframe>

<!-- IKEA 8-Cabinet Greenhouse Clearance & Shelf PPFD Spec -->
<iframe src="https://eavryn.com/embed/ikea-cabinet-planner/" title="IKEA 8-Cabinet Greenhouse Lighting Planner" width="100%" height="375" style="border:0;max-width:700px;border-radius:8px;" loading="lazy"></iframe>

<!-- LED Grow Light Electricity Cost Calculator (US / UK / AU / CA / EU) -->
<iframe src="https://eavryn.com/embed/electricity-cost-calculator/" title="LED Grow Light Electricity Cost Calculator" width="100%" height="330" style="border:0;max-width:700px;border-radius:8px;" loading="lazy"></iframe>

<!-- Grow Light Hanging Height & Beam Spread Calculator -->
<iframe src="https://eavryn.com/embed/hanging-height-calculator/" title="Grow Light Hanging Height & Beam Coverage Calculator" width="100%" height="330" style="border:0;max-width:700px;border-radius:8px;" loading="lazy"></iframe>

<!-- 30-Second Houseplant Light & Leaf Symptom Diagnoser -->
<iframe src="https://eavryn.com/embed/symptom-diagnoser/" title="30-Second Houseplant Light & Leaf Symptom Diagnoser" width="100%" height="315" style="border:0;max-width:700px;border-radius:8px;" loading="lazy"></iframe>
```

---

## Citation

> EAVRYN Optical & Engineering Desk (2027). *Indoor Houseplant PPFD, 3000K Footcandle Conversion & Glazing PAR Reference Dataset (v1.5)* [Data set]. Creative Commons Attribution 4.0 International (CC BY 4.0). https://eavryn.com/research/indoor-plant-ppfd-and-glass-transmission-dataset/

Issues, horticultural corrections, and peer pull requests are welcome. Contact: `pr@eavryn.com`
