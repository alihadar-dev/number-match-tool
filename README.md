# Number Match Tool

A simple open-source Python tool to compare two sets of numbers and count matches.

## Features

- Parses comma- or space-separated numbers
- Validates duplicates and non-positive numbers
- Reports matching numbers and the match count

## Requirements

- Python 3.8 or newer (standard library only)

## Usage

```bash
python number_match_tool.py --selected "3,11,25,42,7" --target "7,11,19,25,42"
```

Example output:

```text
Selected: [3, 7, 11, 25, 42]
Target: [7, 11, 19, 25, 42]
Matches (4): [7, 11, 25, 42]
```

## Disclaimer

This tool only compares numbers you provide.
