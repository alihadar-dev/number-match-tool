# Lottery Number Checker

A simple open-source Python tool to check lottery numbers against winning numbers and count matches.

## Features

- Parses comma- or space-separated numbers
- Validates duplicates and non-positive numbers
- Reports matching numbers and the match count

## Requirements

- Python 3.8 or newer (standard library only)

## Usage

```bash
python lottery_checker.py --ticket "3,11,25,42,7" --winning "7,11,19,25,42"
```

Example output:

```text
Ticket: [3, 7, 11, 25, 42]
Winning: [7, 11, 19, 25, 42]
Matches (4): [7, 11, 25, 42]
```

## Disclaimer

This tool only compares numbers you provide. It does not predict future draws or improve the odds of winning. Always verify results with the official lottery operator.

## License

MIT - see [LICENSE](LICENSE).
