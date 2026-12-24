"""Quran: The Final Testament, Appendix 1: the numbers built from the sura and verse numbers.

Quran text: quran-simple-clean.txt, downloaded from https://tanzil.net/download/ as "Simple Clean", "Text".
Each line reads sura|verse|text.

Usage:
    python3 sura_verse.py quran-simple-clean.txt        Sura 9 with 127 verses
    python3 sura_verse.py quran-simple-clean.txt 129    Sura 9 with 129 verses, as most printed copies have it
"""
import sys
from collections import Counter

path = sys.argv[1]
verses = Counter(int(line.split('|')[0]) for line in open(path, encoding='utf-8') if line[:1].isdigit())
verses[9] = int(sys.argv[2]) if len(sys.argv) > 2 else 127  # the two sentences at the end of Sura 9 are not counted (Appendix 24)

suras = range(1, 115)


def numbers(s):
    """Every verse number of the sura, written next to each other: 1234567 for Sura 1."""
    return ''.join(str(i) for i in range(1, verses[s] + 1))


def total(s):
    """Sum of the sura's verse numbers: 1 + 2 + ... + last verse."""
    return verses[s] * (verses[s] + 1) // 2


def remainder(number):
    """Remainder after dividing by 19, by long division as taught in school: left to right, carrying the remainder."""
    r = 0
    for digit in str(number):
        r = (r * 10 + int(digit)) % 19
    return r


def left_justified_sum(parts):
    """Writes the numbers under each other, aligned to the left, and adds them (empty places count as zeros)."""
    width = max(len(p) for p in parts)
    return sum(int(p.ljust(width, '0')) for p in parts)


all_verses = sum(verses[s] for s in suras)       # numbered verses: 6234
grand_total = sum(total(s) for s in suras)      # sum of all verse numbers: 333410
S = suras

results = [
    ('Table 25', sum(s + verses[s] + total(s) for s in S)),
    ('Table 27', sum(int(f'{s}{verses[s]}{numbers(s)}{total(s)}') for s in S)),
    ('Table 28', left_justified_sum([f'{verses[s]}{total(s)}' for s in S])),
    ('Table 29', left_justified_sum([f'{numbers(s)}{total(s)}' for s in S])),
    ('1st number', ''.join(f'{verses[s]}{numbers(s)}' for s in S)),
    ('2nd number', ''.join(f'{numbers(s)}{verses[s]}' for s in S) + f'{all_verses}'),
    ('3rd number', ''.join(f'{numbers(s)}{s}{verses[s]}' for s in S) + f'{all_verses}'),
    ('4th number', ''.join(f'{verses[s]}{numbers(s)}{s}' for s in S) + f'{all_verses}'),
    ('5th number', ''.join(f'{numbers(s)}{total(s)}' for s in S)),
    ('6th number', ''.join(f'{total(s)}{numbers(s)}' for s in S)),
    ('7th number', ''.join(f'{numbers(s)}{total(s)}' for s in reversed(S))),
    ('8th number', f'{grand_total}{all_verses}114' + ''.join(f'{s}{verses[s]}' for s in S)),
    ('9th number', f'{grand_total}{all_verses}114' + ''.join(f'{verses[s]}{s}' for s in S)),
    ('10th number', ''.join(f'{total(s)}' for s in S) + f'{grand_total}'),
    ('11th number', f'114{all_verses}' + ''.join(f'{s}{total(s)}' for s in S)),
    ('12th number', f'114{all_verses}{grand_total}' + ''.join(f'{s}{numbers(s)}' for s in S)),
    ('13th number', f'{all_verses}' + ''.join(f'{verses[s]}' for s in S) + f'{all_verses}'),
    ('14th number', f'{all_verses}114' + ''.join(numbers(s) for s in S) + f'{all_verses}114'),
    ('15th number', ''.join(f'{numbers(s)}{s + verses[s]}' for s in S)),
]

if __name__ == '__main__':
    print(f'Sura 9 has {verses[9]} verses; numbered verses {all_verses}; sum of verse numbers {grand_total}')
    for name, number in results:
        print(f'{name:12} {len(str(number)):6} digits   remainder after dividing by 19: {remainder(number)}')
