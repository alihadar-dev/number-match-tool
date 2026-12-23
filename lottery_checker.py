"""Lottery Number Checker - compare ticket numbers with winning numbers."""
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

def check_numbers(ticket, winning):
    """Return sorted numbers present in both lists."""
    return sorted(set(ticket) & set(winning))

def main(argv=None):
    parser = argparse.ArgumentParser(description='Check lottery numbers against winning numbers.')
    parser.add_argument('--ticket', required=True, help="Your numbers, e.g. '3,11,25,42,7'")
    parser.add_argument('--winning', required=True, help="Winning numbers, e.g. '7,11,19,25,42'")
    args = parser.parse_args(argv)
    try:
        ticket = parse_numbers(args.ticket)
        winning = parse_numbers(args.winning)
    except ValueError as exc:
        parser.error(str(exc))
    matches = check_numbers(ticket, winning)
    print('Ticket:', sorted(ticket))
    print('Winning:', sorted(winning))
    print(f"Matches ({len(matches)}):", matches if matches else 'none')
    return 0

if __name__ == '__main__':
    sys.exit(main())
