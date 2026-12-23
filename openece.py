"""OpenECE: dependency-free educational circuit and signal utilities (SI units)."""
import argparse
import math


def positive(x):
    if not math.isfinite(x) or x <= 0:
        raise ValueError("Expected a finite positive value.")
    return x


def series(*resistors):
    if not resistors:
        raise ValueError("Supply at least one resistance.")
    return math.fsum(positive(r) for r in resistors)


def parallel(*resistors):
    if not resistors:
        raise ValueError("Supply at least one resistance.")
    values = [positive(r) for r in resistors]
    scale = min(values)
    return scale / math.fsum(scale / r for r in values)


def divider(vin, r_top, r_bottom):
    """Unloaded resistive voltage divider; input voltage may be signed."""
    if not math.isfinite(vin):
        raise ValueError("Input voltage must be finite.")
    a, b = positive(r_top), positive(r_bottom)
    scale = max(a, b)
    return vin * ((b / scale) / (a / scale + b / scale))


def rc_cutoff(r, c):
    return (1 / (2 * math.pi)) / positive(r) / positive(c)


def rc_time_constant(r, c):
    return positive(r) * positive(c)


def nyquist_rate(f_max):
    """Theoretical minimum sampling rate for a bandlimited signal."""
    return 2 * positive(f_max)


def rms(*samples):
    if not samples or not all(math.isfinite(x) for x in samples):
        raise ValueError("Supply finite samples.")
    scale = max(abs(x) for x in samples)
    if scale == 0:
        return 0.0
    return scale * math.sqrt(math.fsum((x / scale) ** 2 for x in samples) / len(samples))


OPERATIONS = {
    "series": (series, None, "ohm"),
    "parallel": (parallel, None, "ohm"),
    "divider": (divider, 3, "V"),
    "rc-cutoff": (rc_cutoff, 2, "Hz"),
    "rc-time": (rc_time_constant, 2, "s"),
    "nyquist": (nyquist_rate, 1, "Hz"),
    "rms": (rms, None, ""),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=OPERATIONS)
    parser.add_argument("values", type=float, nargs="+")
    args = parser.parse_args()
    fn, count, unit = OPERATIONS[args.operation]
    if count is not None and len(args.values) != count:
        parser.error(f"{args.operation} requires {count} values")
    try:
        value = fn(*args.values)
        if not math.isfinite(value):
            raise ValueError("Result outside finite floating-point range.")
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(f"{value:.8g} {unit}".rstrip())


if __name__ == "__main__":
    main()
