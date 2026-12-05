# Write a fixed newspaper headline to the required output file.
from pathlib import Path

SETUP = "Bitcoin Dies at $41,500; "
PUNCH = "'Have Fun Staying Poor' Man Asks Bank for a Job"
HEADLINE = SETUP + PUNCH


def main():
    output = Path('/output/entry.txt')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HEADLINE + '\n', encoding='utf-8')
    print(HEADLINE)
    print(f'Character count: {len(HEADLINE)}')


if __name__ == '__main__':
    main()
