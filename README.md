# The code 19 in the Quran: calculations, tables and programs

Site: https://signs-19.ahmetunaz.workers.dev ([English](https://signs-19.ahmetunaz.workers.dev/en/) · [Türkçe](https://signs-19.ahmetunaz.workers.dev/tr/))

In Appendix 1 of *Quran: The Final Testament*, God's Messenger of the Covenant Rashad Khalifa shows that the Quran's sura and verse numbers, its letters and its words are built on 19. This repository rebuilds his numbers from the Arabic text with two short programs: one for the numbers built from the sura and verse numbers, one for the letter and word counts. With Sura 9 at 127 verses the results are multiples of 19; counting 9:128-129 changes many of them, and every number that changes stops being a multiple of 19 (Appendix 24: the code rejects only 9:128-129).

| Number | With Sura 9 at 127 verses | With 129 verses |
|---|---|---|
| Sura numbers + numbers of verses + sums of verse numbers (Table 25) | 346199 = 19 × 19 × 959 | 346458, remainder 12 |
| Every sura's number of verses, then all its verse numbers, in a row (first long number) | 12692 digits (19 × 668), multiple of 19 | 12698 digits, remainder 4 |
| 4 table totals and 15 long numbers of Appendix 1, up to 12930 digits | all multiples of 19 | none |
| Letters of the Basmalah (1:1) | 19 | 19 |
| The word God (Allah) | 2698 = 19 × 142 | 2699, remainder 1 |
| Q in Sura 50, Q in Sura 42 | 57 and 57 | 57 and 57 |
| H and M in Suras 40-46 | 2147 = 19 × 113 | 2147 |
| Counts of Appendix 24 that 9:128-129 change | 26, all multiples of 19 | none a multiple of 19 |

## Run it yourself

You need Python 3 and nothing else.

    python3 code/sura_verse.py data/quran-simple-clean.txt        # Sura 9 with 127 verses
    python3 code/sura_verse.py data/quran-simple-clean.txt 129    # Sura 9 with 129 verses

This program reads how many verses each sura has, builds the numbers the way Appendix 1 describes and prints each one's digits and its remainder after dividing by 19. It finds the remainder by long division, digit by digit, so it runs in a fraction of a second. `code/sure_ayet.py` is the same program in Turkish.

    python3 code/counts.py data/quran-uthmani.txt data/quran-simple-clean.txt        # Sura 9 with 127 verses
    python3 code/counts.py data/quran-uthmani.txt data/quran-simple-clean.txt 129    # 9:128-129 counted too

This one counts letters and words in the Uthmani text: the simple facts, the Quranic Initials, the word God and the four words of the Basmalah, and the items of Appendix 24. Its docstring lists how it counts (the Basmalah's letters go with its sura, Ta marbuta is Ha, NuN of 68:1 is two N's, a negation counts as one word with the word it negates, and so on). `code/sayimlar.py` is the same program in Turkish.

## Build and publish the site

    python3 build.py        # writes site/: plain HTML, no JavaScript
    scripts/publish.sh      # builds, then deploys site/ to Cloudflare Workers (free plan) and pings IndexNow

`build.py` takes every number on the pages from the two programs, checks each count against the number Appendices 1 and 24 give, checks that every "N = 19 × k" written on a page is true, and stops if anything differs. The page texts are in `content/tr` and `content/en`; the Turkish is written on its own, not translated from the English.

## Sources and licences

- Verses, appendices and the Messenger's calculations: *Quran: The Final Testament* (English) and *Kuran: Son Ahit* (Turkish), Appendix 1, Appendix 24 and the footnote to 74:1. The pages quote short passages from them.
- `data/quran-simple-clean.txt` and `data/quran-uthmani.txt`: Tanzil Quran Text (Simple Clean and Uthmani, version 1.1), Copyright (C) 2007-2026 Tanzil Project, Creative Commons Attribution 3.0, verbatim copies, https://tanzil.net. `data/suras.json` holds the sura names as the two translations give them.
- Code: MIT licence (LICENSE). Our own page text and the generated data files: Creative Commons Attribution 4.0.

The site has no ads, no tracking and no fees.

## Türkçe

Antlaşma Elçisi Reşad Halife *Kuran: Son Ahit*'in Ek 1'inde Kuran'ın sure ve ayet numaralarının, harflerinin ve kelimelerinin 19 üzerine kurulu olduğunu gösterir; Ek 24'te de kodun yalnızca 9:128-129'u reddettiğini yazar. Bu depo o sayıları iki kısa programla Arapça metinden yeniden kurar. Sure 9'u 127 ayet saydığımızda sonuçlar 19'un katıdır; 9:128-129'u da saydığımızda bu sayıların birçoğu değişir ve değişen sayıların hiçbiri 19'un katı olarak kalmaz. Sayfalar: https://signs-19.ahmetunaz.workers.dev/tr/

    python3 code/sure_ayet.py data/quran-simple-clean.txt
    python3 code/sure_ayet.py data/quran-simple-clean.txt 129
    python3 code/sayimlar.py data/quran-uthmani.txt data/quran-simple-clean.txt
    python3 code/sayimlar.py data/quran-uthmani.txt data/quran-simple-clean.txt 129
