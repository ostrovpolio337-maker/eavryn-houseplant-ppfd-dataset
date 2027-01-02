/**
 * EAVRYN Open Horticultural Optics — Hanging Height & Beam Coverage Estimator (CC BY 4.0)
 * Zero-dependency ES/CommonJS utility comparing spotlight inverse-square falloff (~1/d^1.82)
 * against reflective linear cabinet bars (~1/d^1.32), beam diameter, and glazing PAR loss.
 *
 * Interactive SVG Calculator: https://eavryn.com/tools/grow-light-hanging-height-and-beam-calculator/
 */

const GLAZING_TRANSMITTANCE = {
  open_air: 1.0,
  cast_acrylic_10mm: 0.92,
  clear_terrarium_glass_3mm: 0.9,
  ikea_tempered_glass_5mm: 0.88,
  condensation_lid: 0.82,
  frosted_privacy_glass: 0.68,
  low_e_double_pane_window: 0.66,
};

function estimateCanopyBeam({
  watts = 31,
  beamAngleDeg = 60,
  heightCm = 60,
  photoperiodHours = 12,
  glazing = 'open_air',
  linearBarLengthCm = 0,
} = {}) {
  const w = Math.max(1, Number(watts) || 31);
  const angle = Math.max(15, Math.min(120, Number(beamAngleDeg) || 60));
  const h = Math.max(12, Number(heightCm) || 60);
  const hrs = Math.max(1, Math.min(24, Number(photoperiodHours) || 12));
  const tau = GLAZING_TRANSMITTANCE[glazing] ?? 1.0;
  const isLinear = angle >= 100 || linearBarLengthCm > 0;

  const angleBoost = Math.pow(60 / Math.min(angle, 110), 1.35);
  const refPpfd30 = w * (isLinear ? 10.8 : 24.5 * angleBoost);
  const exp = isLinear ? 1.32 : 1.82;

  const centerPpfd = Math.round(refPpfd30 * Math.pow(30 / h, exp) * tau);
  const edgePpfd = Math.round(centerPpfd * 0.5);
  const footcandles3000k = Math.round(centerPpfd * 4.6);
  const dli = Number((centerPpfd * hrs * 0.0036).toFixed(2));
  const barSpan = linearBarLengthCm > 0 ? linearBarLengthCm : isLinear ? 42 : 0;
  const diamCm = Number((2 * h * Math.tan((angle * Math.PI) / 360) + barSpan).toFixed(1));
  const diamIn = Number((diamCm / 2.54).toFixed(1));

  return {
    centerPpfdUmolM2S: centerPpfd,
    edgePpfdUmolM2S: edgePpfd,
    footcandles3000kCri95: footcandles3000k,
    dliMolM2D: dli,
    beamDiameterCm: diamCm,
    beamDiameterIn: diamIn,
    glazingFactor: tau,
  };
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { GLAZING_TRANSMITTANCE, estimateCanopyBeam };
}
