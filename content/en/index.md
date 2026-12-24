---
slug: index.html
alt: index.html
title: The code 19 in the Quran: sura and verse numbers
description: Numbers built from the Quran's sura and verse numbers, such as 346199 and a number of 12692 digits, are multiples of 19 when Sura 9 has 127 verses. The calculations, the tables and a program you can run yourself.
---

# The code 19 in the Quran: the sura and verse numbers

Verse 30 of Sura 74 says "Over it is nineteen." The next verse gives five reasons for that number:

> We appointed angels to be guardians of Hell, and we assigned their number (19) (1) to disturb the disbelievers, (2) to convince the Christians and Jews (that this is a divine scripture), (3) to strengthen the faith of the faithful, (4) to remove all traces of doubt from the hearts of Christians, Jews, as well as the believers, and (5) to expose those who harbor doubt in their hearts, and the disbelievers; …
> — Quran 74:31, first part of the verse

A few verses later comes "This is one of the great miracles." (74:35)

The Quran's mathematical structure based on 19 came to light through God's Messenger of the Covenant Rashad Khalifa in 1974, which was 1406 lunar years after the Quran was revealed. 1406 is 19 × 74. He explains it in Appendix 1 of his translation, *Quran: The Final Testament*, under the title "One of the Great Miracles".

## Why the sura and verse numbers

These pages show one part of that structure: the numbers built from the sura and verse numbers. You need no Arabic and no letter counting to build them. The only data they use is how many verses each sura has, and any copy of the Quran shows you that in the last verse number of each sura.

The Quran has 114 suras and 6234 numbered verses. Add the 112 Basmalahs that carry no number and you get 6346, which is 19 × 334.

In the Arabic texts we have today, including the Tanzil text these pages use, Sura 9 has 129 verses. In Appendix 24 the Messenger explains that two sentences were added at the end of that sura nineteen years after the Prophet's death, and that the Quran's mathematical code rejects only those two, 9:128-129. Every number on these pages is a multiple of 19 when Sura 9 has 127 verses, and none of them is when it has 129.

## Pages

- [346199: the sura numbers, the numbers of verses and the sums of verse numbers](346199.html)
- [A number of 12692 digits: every verse number of the Quran in a row](12692-digits.html)
- [All the long numbers of Appendix 1 together](long-numbers.html)

## Work it out yourself

A short program builds every number on these pages on your own computer. It reads the number of verses in each sura from Tanzil's "Simple Clean" text, counts Sura 9 as 127 verses, builds the numbers the way Appendix 1 describes and prints what is left over after dividing each one by 19. It finds that remainder with long division as taught in school, digit by digit from the left, so even numbers of more than twelve thousand digits take less than a second.

1. Install Python 3.
2. Download the "Simple Clean" text in "Text" format from [tanzil.net/download](https://tanzil.net/download/).
3. Save [sura_verse.py](../code/sura_verse.py) in the same folder and run it: `python3 sura_verse.py quran-simple-clean.txt`
4. To see the same numbers with Sura 9 at 129 verses, add 129 at the end: `python3 sura_verse.py quran-simple-clean.txt 129`

What the program prints with Sura 9 at 127 verses:

{{output_127}}

And with Sura 9 at 129 verses:

{{output_129}}

The number of verses in each sura is in [verse-counts.txt](../data/verse-counts.txt), and every long number in full is linked from the [long numbers](long-numbers.html) page.

## Sources

- *Quran: The Final Testament*, Appendix 1: One of the Great Miracles; Appendix 24: Two False Verses Removed from the Quran; footnote to 74:1.
- Arabic text of the Quran: Tanzil Project, "Simple Clean" text, under the Creative Commons Attribution 3.0 licence, [tanzil.net](https://tanzil.net).
