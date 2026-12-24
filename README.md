# The code 19 in the Quran: sura and verse numbers

Site: https://signs-19.ahmetunaz.workers.dev ([English](https://signs-19.ahmetunaz.workers.dev/en/) · [Türkçe](https://signs-19.ahmetunaz.workers.dev/tr/))

In Appendix 1 of *Quran: The Final Testament*, God's Messenger of the Covenant Rashad Khalifa builds numbers from nothing but the Quran's sura numbers and the number of verses in each sura. This repository rebuilds every one of them from the Arabic text and shows that each is a multiple of 19 when Sura 9 has 127 verses, and that none is when it has 129 (Appendix 24: the code rejects only 9:128-129).

| Number | With Sura 9 at 127 verses | With 129 verses |
|---|---|---|
| Sura numbers + numbers of verses + sums of verse numbers (Table 25) | 346199 = 19 × 19 × 959 | 346458, remainder 12 |
| Every sura's number of verses, then all its verse numbers, in a row (first long number) | 12692 digits (19 × 668), multiple of 19 | 12698 digits, remainder 4 |
| 4 table totals and 15 long numbers of Appendix 1, up to 12930 digits | all multiples of 19 | none |

## Run it yourself

You need Python 3 and nothing else.

    python3 code/sura_verse.py data/quran-simple-clean.txt        # Sura 9 with 127 verses
    python3 code/sura_verse.py data/quran-simple-clean.txt 129    # Sura 9 with 129 verses

The program reads how many verses each sura has, builds the numbers the way Appendix 1 describes and prints each one's digits and its remainder after dividing by 19. It finds the remainder by long division, digit by digit, so it runs in a fraction of a second. `code/sure_ayet.py` is the same program in Turkish.

## Build and publish the site

    python3 build.py        # writes site/: plain HTML, no JavaScript
    scripts/publish.sh      # builds, then deploys site/ to Cloudflare Workers (free plan)

`build.py` takes every number on the pages from `code/sura_verse.py` and stops if a number written in the page text differs from the computed one. The page texts are in `content/tr` and `content/en`; the Turkish is written on its own, not translated from the English.

## Sources and licences

- Verses, appendices and the Messenger's calculations: *Quran: The Final Testament* (English) and *Kuran: Son Ahit* (Turkish), Appendix 1, Appendix 24 and the footnote to 74:1. The pages quote short passages from them.
- `data/quran-simple-clean.txt`: Tanzil Quran Text (Simple Clean, version 1.1), Copyright (C) 2007-2026 Tanzil Project, Creative Commons Attribution 3.0, a verbatim copy, https://tanzil.net. `data/suras.json` holds the sura names as the two translations give them.
- Code: MIT licence (LICENSE). Our own page text and the generated data files: Creative Commons Attribution 4.0.

The site has no ads, no tracking and no fees.

## Türkçe

Kuran'ın sure ve ayet numaralarından kurulan sayılar, Sure 9'u 127 ayet saydığımızda 19'un katıdır; 129 ayet saydığımızda hiçbiri 19'un katı değildir. Antlaşma Elçisi Reşad Halife bu sayıları *Kuran: Son Ahit*'in Ek 1'inde verir; Ek 24'te de kodun yalnızca 9:128-129'u reddettiğini yazar. Bu depo o sayıların hepsini Arapça metinden yeniden kurar. Sayfalar: https://signs-19.ahmetunaz.workers.dev/tr/

    python3 code/sure_ayet.py data/quran-simple-clean.txt
    python3 code/sure_ayet.py data/quran-simple-clean.txt 129
