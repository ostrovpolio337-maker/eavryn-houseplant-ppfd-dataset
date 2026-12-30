/**
 * EAVRYN Photometric Conversion Utilities (CC BY 4.0)
 * Zero-dependency ES/CommonJS helper for Footcandles / Lux <-> PPFD <-> DLI
 * and glass/acrylic/Low-E glazing PAR loss estimation.
 *
 * Interactive Calculator & Full Dataset:
 *   https://eavryn.com/tools/houseplant-ppfd-dli-and-footcandle-calculator/
 *   https://eavryn.com/research/indoor-plant-ppfd-and-glass-transmission-dataset/
 */

const FC_PER_PPFD = {
  led_3000k_cri95: 4.6,
  daylight_sun: 5.0,
  led_4000k_cri90: 5.4,
  led_6500k_shop: 6.2,
};

const LUX_PER_FC = 10.76391;

const GLAZING_TRANSMITTANCE = {
  open_air: 1.0,
  cast_acrylic_10mm: 0.92,
  clear_glass_3mm: 0.9,
  ikea_tempered_glass: 0.88,
  condensation_lid: 0.825,
  frosted_glass: 0.685,
  low_e_double_pane: 0.66,
};

function fcToPpfd(footcandles, spectrum = 'led_3000k_cri95') {
  const factor = FC_PER_PPFD[spectrum];
  if (!factor) throw new Error(`Unsupported spectrum: ${spectrum}`);
  return Number((Math.max(0, Number(footcandles) || 0) / factor).toFixed(1));
}

function luxToPpfd(lux, spectrum = 'led_3000k_cri95') {
  return fcToPpfd(Math.max(0, Number(lux) || 0) / LUX_PER_FC, spectrum);
}

function ppfdToFc(ppfd, spectrum = 'led_3000k_cri95') {
  const factor = FC_PER_PPFD[spectrum];
  if (!factor) throw new Error(`Unsupported spectrum: ${spectrum}`);
  return Number((Math.max(0, Number(ppfd) || 0) * factor).toFixed(1));
}

function ppfdToDli(ppfd, photoperiodHours = 12) {
  return Number((Math.max(0, Number(ppfd) || 0) * Math.max(0, Number(photoperiodHours) || 0) * 0.0036).toFixed(2));
}

function applyGlazingLoss(ppfd, barrier = 'ikea_tempered_glass') {
  const t = GLAZING_TRANSMITTANCE[barrier];
  if (t === undefined) throw new Error(`Unsupported barrier: ${barrier}`);
  return Number((Math.max(0, Number(ppfd) || 0) * t).toFixed(1));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { FC_PER_PPFD, GLAZING_TRANSMITTANCE, fcToPpfd, luxToPpfd, ppfdToFc, ppfdToDli, applyGlazingLoss };
}
