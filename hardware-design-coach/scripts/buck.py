"""Ideal buck CCM exercise. No external dependencies."""
import argparse
import math


def calculate(vin, vout, load_a, freq_khz, inductance_uh, ripple_pct):
    values = (vin, vout, load_a, freq_khz, inductance_uh, ripple_pct)
    if not all(math.isfinite(v) and v > 0 for v in values):
        raise ValueError("All inputs must be positive and finite")
    if vin <= vout or ripple_pct >= 200:
        raise ValueError("Require Vin > Vout and target ripple below 200% for CCM")
    duty = vout / vin
    volt_us = (vin - vout) * duty * 1000 / freq_khz
    target = volt_us / (load_a * ripple_pct / 100)
    ripple = volt_us / inductance_uh
    peak = load_a + ripple / 2 if load_a > ripple / 2 else None
    return duty, target, ripple, peak


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("vin", "vout", "load-a", "freq-khz", "inductance-uh", "ripple-pct"):
        parser.add_argument("--" + key, required=True, type=float)
    try:
        duty, target, ripple, peak = calculate(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    print(f"Ideal CCM: D={duty:.3f}, target L={target:.2f} uH")
    print(f"CCM boundary load for selected L: {ripple/2:.4f} A")
    if peak is None:
        print("Boundary or DCM: CCM ripple and peak estimates withheld.")
    else:
        print(f"Selected L: ripple={ripple:.4f} A p-p, peak={peak:.4f} A")
