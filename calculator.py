"""Small command-line electronics calculator using SI units."""
import argparse


def voltage(current, resistance):
    return current * resistance


def current(volts, resistance):
    if resistance == 0:
        raise ValueError('Resistance must be nonzero.')
    return volts / resistance


def power(volts, amps):
    return volts * amps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=['voltage', 'current', 'power'])
    parser.add_argument('a', type=float)
    parser.add_argument('b', type=float)
    args = parser.parse_args()
    functions = {'voltage': (voltage, 'V'), 'current': (current, 'A'), 'power': (power, 'W')}
    fn, unit = functions[args.operation]
    try:
        print(f'{fn(args.a, args.b):.6g} {unit}')
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
