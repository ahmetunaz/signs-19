"""Kuran: Son Ahit, Ek 1: sure ve ayet numaralarından kurulan sayılar.

Kur'an metni: https://tanzil.net/download/ adresinden "Simple Clean", "Text" biçiminde indirilen
quran-simple-clean.txt dosyası. Her satırı sure|ayet|metin biçimindedir.

Kullanım:
    python3 sure_ayet.py quran-simple-clean.txt        Tevbe Suresi 127 ayetle
    python3 sure_ayet.py quran-simple-clean.txt 129    Tevbe Suresi bugünkü baskılardaki gibi 129 ayetle
"""
import sys
from collections import Counter

dosya = sys.argv[1]
ayet = Counter(int(satir.split('|')[0]) for satir in open(dosya, encoding='utf-8') if satir[:1].isdigit())
ayet[9] = int(sys.argv[2]) if len(sys.argv) > 2 else 127  # Tevbe'nin sonundaki iki cümle sayılmaz (Ek 24)

sureler = range(1, 115)


def numaralar(s):
    """Surenin bütün ayet numaraları yan yana: 1234567 (Fatiha)."""
    return ''.join(str(i) for i in range(1, ayet[s] + 1))


def toplam(s):
    """Surenin ayet numaralarının toplamı: 1 + 2 + ... + son ayet."""
    return ayet[s] * (ayet[s] + 1) // 2


def kalan(sayi):
    """19'a bölümden kalan, okulda öğrenilen uzun bölmeyle: soldan sağa, kalanı her basamağa taşıyarak."""
    k = 0
    for rakam in str(sayi):
        k = (k * 10 + int(rakam)) % 19
    return k


def sola_yasla_topla(parcalar):
    """Sayıları alt alta sola yaslayıp toplar (sağdaki boşluklar sıfır sayılır)."""
    genislik = max(len(p) for p in parcalar)
    return sum(int(p.ljust(genislik, '0')) for p in parcalar)


butun_ayetler = sum(ayet[s] for s in sureler)    # numaralı ayetler: 6234
genel_toplam = sum(toplam(s) for s in sureler)   # bütün ayet numaralarının toplamı: 333410
S = sureler

sayilar = [
    ('Tablo 25', sum(s + ayet[s] + toplam(s) for s in S)),
    ('Tablo 27', sum(int(f'{s}{ayet[s]}{numaralar(s)}{toplam(s)}') for s in S)),
    ('Tablo 28', sola_yasla_topla([f'{ayet[s]}{toplam(s)}' for s in S])),
    ('Tablo 29', sola_yasla_topla([f'{numaralar(s)}{toplam(s)}' for s in S])),
    ('1. sayı', ''.join(f'{ayet[s]}{numaralar(s)}' for s in S)),
    ('2. sayı', ''.join(f'{numaralar(s)}{ayet[s]}' for s in S) + f'{butun_ayetler}'),
    ('3. sayı', ''.join(f'{numaralar(s)}{s}{ayet[s]}' for s in S) + f'{butun_ayetler}'),
    ('4. sayı', ''.join(f'{ayet[s]}{numaralar(s)}{s}' for s in S) + f'{butun_ayetler}'),
    ('5. sayı', ''.join(f'{numaralar(s)}{toplam(s)}' for s in S)),
    ('6. sayı', ''.join(f'{toplam(s)}{numaralar(s)}' for s in S)),
    ('7. sayı', ''.join(f'{numaralar(s)}{toplam(s)}' for s in reversed(S))),
    ('8. sayı', f'{genel_toplam}{butun_ayetler}114' + ''.join(f'{s}{ayet[s]}' for s in S)),
    ('9. sayı', f'{genel_toplam}{butun_ayetler}114' + ''.join(f'{ayet[s]}{s}' for s in S)),
    ('10. sayı', ''.join(f'{toplam(s)}' for s in S) + f'{genel_toplam}'),
    ('11. sayı', f'114{butun_ayetler}' + ''.join(f'{s}{toplam(s)}' for s in S)),
    ('12. sayı', f'114{butun_ayetler}{genel_toplam}' + ''.join(f'{s}{numaralar(s)}' for s in S)),
    ('13. sayı', f'{butun_ayetler}' + ''.join(f'{ayet[s]}' for s in S) + f'{butun_ayetler}'),
    ('14. sayı', f'{butun_ayetler}114' + ''.join(numaralar(s) for s in S) + f'{butun_ayetler}114'),
    ('15. sayı', ''.join(f'{numaralar(s)}{s + ayet[s]}' for s in S)),
]

if __name__ == '__main__':
    print(f'Tevbe Suresi {ayet[9]} ayet, numaralı ayetler {butun_ayetler}, ayet numaralarının toplamı {genel_toplam}')
    for ad, sayi in sayilar:
        print(f'{ad:12} {len(str(sayi)):6} basamak   19\'a bölümden kalan: {kalan(sayi)}')
