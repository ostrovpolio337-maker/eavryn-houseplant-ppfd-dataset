#!/usr/bin/env python3
"""
EAVRYN Open Horticultural Optics — Hanging Height & Beam Coverage Estimator (CC BY 4.0)
Zero-dependency utility comparing point/spotlight inverse-square falloff (~1/d^1.82)
against enclosed reflective linear cabinet bars (~1/d^1.32), including beam footprint
diameter and glazing/acrylic PAR attenuation.

Interactive visual SVG version:
https://eavryn.com/tools/grow-light-hanging-height-and-beam-calculator/
"""

import math
from typing import Dict, Union

GLAZING_TRANSMITTANCE: Dict[str, float] = {
    "open_air": 1.00,
    "cast_acrylic_10mm": 0.92,
    "clear_terrarium_glass_3mm": 0.90,
    "ikea_tempered_glass_5mm": 0.88,
    "condensation_lid": 0.82,
    "frosted_privacy_glass": 0.68,
    "low_e_double_pane_window": 0.66,
}


def estimate_canopy_beam(
    watts: float,
    beam_angle_deg: float = 60.0,
    height_cm: float = 60.0,
    photoperiod_hours: float = 12.0,
    glazing: str = "open_air",
    linear_bar_length_cm: float = 0.0,
) -> Dict[str, Union[float, int, str]]:
    """
    Estimate center & edge canopy PPFD (umol/m2/s), 3000K CRI 95+ Footcandles,
    12h DLI (mol/m2/d), and beam diameter (cm / inches).
    """
    w = max(1.0, float(watts))
    angle = max(15.0, min(120.0, float(beam_angle_deg)))
    h = max(12.0, float(height_cm))
    hrs = max(1.0, min(24.0, float(photoperiod_hours)))
    tau = GLAZING_TRANSMITTANCE.get(glazing, 1.00)
    is_linear = angle >= 100.0 or linear_bar_length_cm > 0

    angle_boost = (60.0 / min(angle, 110.0)) ** 1.35
    ref_ppfd_30cm = w * (10.8 if is_linear else 24.5 * angle_boost)
    falloff_exp = 1.32 if is_linear else 1.82

    center_ppfd = round(ref_ppfd_30cm * ((30.0 / h) ** falloff_exp) * tau)
    edge_ppfd = round(center_ppfd * 0.5)
    footcandles_3000k = round(center_ppfd * 4.6)
    dli = round(center_ppfd * hrs * 0.0036, 2)

    bar_span = linear_bar_length_cm if linear_bar_length_cm > 0 else (42.0 if is_linear else 0.0)
    diam_cm = round(2.0 * h * math.tan(math.radians(angle / 2.0)) + bar_span, 1)
    diam_in = round(diam_cm / 2.54, 1)

    return {
        "center_ppfd_umol_m2_s": center_ppfd,
        "edge_ppfd_umol_m2_s": edge_ppfd,
        "footcandles_3000k_cri95": footcandles_3000k,
        "dli_mol_m2_d": dli,
        "beam_diameter_cm": diam_cm,
        "beam_diameter_in": diam_in,
        "glazing_factor": tau,
    }


if __name__ == "__main__":
    pendant = estimate_canopy_beam(watts=31, beam_angle_deg=60, height_cm=60, photoperiod_hours=12)
    cabinet = estimate_canopy_beam(
        watts=36, beam_angle_deg=110, height_cm=35, photoperiod_hours=12, glazing="cast_acrylic_10mm", linear_bar_length_cm=41.6
    )
    print("31W 60-deg Pendant @ 60 cm:", pendant)
    print("36W Linear Cabinet Twin-Bar @ 35 cm (through 10mm cast acrylic):", cabinet)
