"""
EAVRYN Photometric Conversion Utilities (CC BY 4.0)
Convert Footcandles / Lux <-> PPFD (µmol/m²/s) <-> DLI (mol/m²/day) and estimate
PAR transmission through glass, cast acrylic, and Low-E residential windows.

Source & Web Calculator:
  https://eavryn.com/tools/houseplant-ppfd-dli-and-footcandle-calculator/
  https://eavryn.com/research/indoor-plant-ppfd-and-glass-transmission-dataset/
"""

from typing import Dict

# Footcandles per 1 µmol/m²/s (PPFD) by light spectrum
FC_PER_PPFD: Dict[str, float] = {
    "led_3000k_cri95": 4.6,   # 3000K CRI >=95 (R9 >=85-92) full-spectrum warm-white LED
    "daylight_sun": 5.0,      # Broadband natural sunlight through clear sky
    "led_4000k_cri90": 5.4,   # Neutral 4000K white LED
    "led_6500k_shop": 6.2,    # Cool 5000K-6500K office / shop strip LED
}

LUX_PER_FC = 10.76391

# Reference 400-700 nm PAR transmission midpoints (decimal fraction passed)
GLAZING_TRANSMITTANCE: Dict[str, float] = {
    "open_air": 1.00,
    "cast_acrylic_10mm": 0.92,
    "clear_glass_3mm": 0.90,
    "ikea_tempered_glass": 0.88,
    "condensation_lid": 0.825,
    "frosted_glass": 0.685,
    "low_e_double_pane": 0.66,
}


def fc_to_ppfd(footcandles: float, spectrum: str = "led_3000k_cri95") -> float:
    """Convert Footcandles (fc) to PPFD (µmol/m²/s)."""
    factor = FC_PER_PPFD.get(spectrum)
    if factor is None:
        raise ValueError(f"Unsupported spectrum '{spectrum}'. Choose from: {list(FC_PER_PPFD)}")
    return round(max(0.0, float(footcandles)) / factor, 1)


def lux_to_ppfd(lux: float, spectrum: str = "led_3000k_cri95") -> float:
    """Convert Lux (lx) to PPFD (µmol/m²/s)."""
    return fc_to_ppfd(max(0.0, float(lux)) / LUX_PER_FC, spectrum=spectrum)


def ppfd_to_fc(ppfd: float, spectrum: str = "led_3000k_cri95") -> float:
    """Convert PPFD (µmol/m²/s) to Footcandles (fc)."""
    factor = FC_PER_PPFD.get(spectrum)
    if factor is None:
        raise ValueError(f"Unsupported spectrum '{spectrum}'. Choose from: {list(FC_PER_PPFD)}")
    return round(max(0.0, float(ppfd)) * factor, 1)


def ppfd_to_dli(ppfd: float, photoperiod_hours: float = 12.0) -> float:
    """Compute Daily Light Integral (mol/m²/day) from steady PPFD and daily hours."""
    return round(max(0.0, float(ppfd)) * max(0.0, float(photoperiod_hours)) * 0.0036, 2)


def apply_glazing_loss(ppfd: float, barrier: str = "ikea_tempered_glass") -> float:
    """Estimate transmitted PPFD (µmol/m²/s) after passing through a glass/acrylic shelf or window."""
    t = GLAZING_TRANSMITTANCE.get(barrier)
    if t is None:
        raise ValueError(f"Unsupported barrier '{barrier}'. Choose from: {list(GLAZING_TRANSMITTANCE)}")
    return round(max(0.0, float(ppfd)) * t, 1)


if __name__ == "__main__":
    sample_fc = 920
    ppfd = fc_to_ppfd(sample_fc, "led_3000k_cri95")
    dli = ppfd_to_dli(ppfd, 12)
    after_glass = apply_glazing_loss(ppfd, "ikea_tempered_glass")
    print(f"{sample_fc} fc (3000K CRI 95+) -> {ppfd} µmol/m²/s | 12h DLI: {dli} mol/m²/d | Below IKEA glass shelf: {after_glass} µmol/m²/s")
