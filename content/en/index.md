---
slug: index.html
alt: index.html
title: The code 19 in the Quran: calculations, tables and programs
description: The Quran's sura and verse numbers, letters and words are built on 19: the sura and verse numbers add up to 346199 = 19 × 19 × 959, the Basmalah has 19 letters, the word God occurs 2698 times. Every number from the Arabic text, with programs you can run yourself.
---

# The code 19 in the Quran

Verse 30 of Sura 74 says "Over it is nineteen." The next verse gives five reasons for that number:

> We appointed angels to be guardians of Hell, and we assigned their number (19) (1) to disturb the disbelievers, (2) to convince the Christians and Jews (that this is a divine scripture), (3) to strengthen the faith of the faithful, (4) to remove all traces of doubt from the hearts of Christians, Jews, as well as the believers, and (5) to expose those who harbor doubt in their hearts, and the disbelievers; …
> — Quran 74:31, first part of the verse

A few verses later comes "This is one of the great miracles." (74:35)

The Quran's mathematical structure based on 19 came to light through God's Messenger of the Covenant Rashad Khalifa in 1974, which was 1406 lunar years after the Quran was revealed. 1406 is 19 × 74. He explains it in Appendix 1 of his translation, *Quran: The Final Testament*, under the title "One of the Great Miracles".

## What these pages show

The first pages show the numbers built from the sura and verse numbers. You need no Arabic and no letter counting to build them. The only data they use is how many verses each sura has, and any copy of the Quran shows you that in the last verse number of each sura. The other pages count letters and words in the Arabic text, as Appendix 1 does: the 19 letters of the Basmalah, the Quranic Initials in their own suras, the word God, and the evidence of Appendix 24 about the end of Sura 9.

The Quran has 114 suras and 6234 numbered verses. Add the 112 Basmalahs that carry no number and you get 6346, which is 19 × 334.

In the Arabic texts we have today, including the Tanzil text these pages use, Sura 9 has 129 verses. In Appendix 24 the Messenger explains that two sentences were added at the end of that sura nineteen years after the Prophet's death, and that the Quran's mathematical code rejects only those two, 9:128-129. With 127 verses in Sura 9, the results on these pages are multiples of 19. Counting 9:128-129 as well changes many of these numbers, and every number it changes stops being a multiple of 19.

## Pages

The sura and verse numbers:

- [346199: the sura numbers, the numbers of verses and the sums of verse numbers](346199.html)
- [A number of 12692 digits: every verse number of the Quran in a row](12692-digits.html)
- [All the long numbers of Appendix 1 together](long-numbers.html)

Letters and words:

- [The Basmalah has 19 letters: the simple facts](simple-facts.html)
- [The Quranic Initials: Q, Saad, NuN, Y.S., H.M. and the others](quranic-initials.html)
- [The word God (Allah) and the four words of the Basmalah](the-word-allah.html)
- [The two sentences at the end of Sura 9, 9:128-129](sura-9-last-two-sentences.html)

## Work it out yourself

Two short programs build the numbers on these pages on your own computer.

### Sura and verse numbers

The first program reads the number of verses in each sura from Tanzil's "Simple Clean" text, counts Sura 9 as 127 verses, builds the numbers the way Appendix 1 describes and prints what is left over after dividing each one by 19. It finds that remainder with long division as taught in school, digit by digit from the left, so even numbers of more than twelve thousand digits take less than a second.

1. Install Python 3.
2. Download the "Simple Clean" text in "Text" format from [tanzil.net/download](https://tanzil.net/download/).
3. Save [sura_verse.py](../code/sura_verse.py) in the same folder and run it: `python3 sura_verse.py quran-simple-clean.txt`
4. To see the same numbers with Sura 9 at 129 verses, add 129 at the end: `python3 sura_verse.py quran-simple-clean.txt 129`

What the program prints with Sura 9 at 127 verses:

{{output_127}}

And with Sura 9 at 129 verses:

{{output_129}}

The number of verses in each sura is in [verse-counts.txt](../data/verse-counts.txt), and every long number in full is linked from the [long numbers](long-numbers.html) page.

### Letter and word counts

The second program counts letters and words in Tanzil's "Uthmani" text, the old spelling that the counts of Appendix 1 refer to, and takes the numbers the Quran mentions from the "Simple Clean" text. For every count it prints the result and what is left over after dividing it by 19, with Sura 9 at 127 verses.

1. Download the "Uthmani" text in "Text" format from [tanzil.net/download](https://tanzil.net/download/), leaving the other options as they are, and the "Simple Clean" text as above.
2. Save [counts.py](../code/counts.py) in the same folder and run it: `python3 counts.py quran-uthmani.txt quran-simple-clean.txt`
3. To count 9:128-129 as well, add 129 at the end: `python3 counts.py quran-uthmani.txt quran-simple-clean.txt 129`

The program counts this way:

- Sura 9 has 127 verses: 9:128-129 are left out, unless you add 129.
- The Basmalah that opens every sura but Suras 1 and 9 carries no number. It counts with its sura's letters, not with its words.
- Only written letters count: no vowel signs, no small "dagger" Alef, no pause marks, no tatweel.
- Ta marbuta counts as Ha, and Ya is any of ي, ى and ئ.
- Where the text writes a Saad with a small Seen over it, as in "bastatan" in 7:69, the letter is a Seen.
- The NuN that opens Sura 68 counts as two N's, because it is spelled Noon-Waw-Noon.
- "Ism" (name) counts where it is spelled in full: ism, bi-ism, al-ism.
- The word God counts in all its Arabic forms: Allah, wallah, billah, lillah, walillah, tallah, fallah, falillah, a-allah, a-billah, watallah.
- A word of negation (laa, lam, lan, also with wa- or fa-, and allaa) counts as one word together with the word it negates.

What it prints, with Sura 9 at 127 verses: [counts-127.txt](../data/counts-127.txt); with 9:128-129: [counts-129.txt](../data/counts-129.txt). Both Tanzil texts are also in the [GitHub repository](https://github.com/ahmetunaz/signs-19/tree/main/data), unchanged.

## Sources

- *Quran: The Final Testament*, Appendix 1: One of the Great Miracles; Appendix 24: Two False Verses Removed from the Quran; footnote to 74:1.
- Arabic text of the Quran: Tanzil Project, "Simple Clean" and "Uthmani" texts, under the Creative Commons Attribution 3.0 licence, [tanzil.net](https://tanzil.net).
