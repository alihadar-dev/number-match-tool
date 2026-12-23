"""Number Match Tool - compare two sets of numbers and count matches."""
import argparse, sys


def parse_numbers(text):
    parts = text.replace(',', ' ').split()
    try:
        numbers = [int(p) for p in parts]
    except ValueError:
        raise ValueError("Numbers must be integers, e.g. '3, 11, 25, 42'")
    if not numbers:
        raise ValueError('At least one number is required.')
    if len(set(numbers)) != len(numbers):
        raise ValueError('Numbers must not contain duplicates.')
    if any(n < 1 for n in numbers):
        raise ValueError('Numbers must be positive.')
    return numbers


def find_matches(selected, target):
    """Return sorted numbers present in both lists."""
    return sorted(set(selected) & set(target))


def main(argv=None):
    parser = argparse.ArgumentParser(description='Compare two sets of numbers and count matches.')
    parser.add_argument('--selected', required=True, help="Your numbers, e.g. '3,11,25,42,7'")
    parser.add_argument('--target', required=True, help="Target numbers, e.g. '7,11,19,25,42'")
    args = parser.parse_args(argv)
    try:
        selected = parse_numbers(args.selected)
        target = parse_numbers(args.target)
    except ValueError as exc:
        parser.error(str(exc))
    matches = find_matches(selected, target)
    print('Selected:', sorted(selected))
    print('Target:', sorted(target))
    print(f"Matches ({len(matches)}):", matches if matches else 'none')
    return 0


if __name__ == '__main__':
    sys.exit(main())
