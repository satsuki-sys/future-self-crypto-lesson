#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt.
"""
import os

LETTER = """Dear future me,

Remember the night you sold 0.4 ETH at 2 a.m. because the chart was red and your thumb was tired? You weren't afraid of losing money. You were afraid of lying awake. That was the lesson: you don't trade the market, you trade your sleep.

So now you decide in daylight, you write the reason down, and you don't touch it after dark. The coins can wait. Your daughter's mornings can't.

- You, still learning"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
