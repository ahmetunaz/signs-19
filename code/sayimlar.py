"""Kuran: Son Ahit, Ek 1 ve Ek 24: Arapça metinde harf ve kelime sayımları.

Metinler, https://tanzil.net/download/ adresinden "Text" biçiminde, değiştirilmeden:
    quran-uthmani.txt        "Uthmani": sayımların dayandığı eski yazım (harfler ve kelimeler)
    quran-simple-clean.txt   "Simple Clean": yalnızca Kuran'da geçen sayılar için (19. gerçek)

Kullanım:
    python3 sayimlar.py quran-uthmani.txt quran-simple-clean.txt        Sure 9 127 ayetle
    python3 sayimlar.py quran-uthmani.txt quran-simple-clean.txt 129    9:128-129 da sayılarak

Sayımlar nasıl yapılır:
 1. Sure 9 127 ayettir: 9:128-129 dışarıda bırakılır (129 seçeneğiyle içeride kalır).
 2. Sure 1 ve 9 dışındaki her surenin başındaki numarasız besmele, o surenin harflerine katılır, kelimelerine katılmaz.
 3. Yalnızca yazılı harfler sayılır: hareke, küçük "hançer" elif, durak işaretleri ve uzatma çizgisi sayılmaz.
 4. Te merbûta He sayılır; Ya, ي, ى ve ئ harfleridir.
 5. Metnin üstünde küçük bir Sin bulunan Sad yazdığı yerlerde (7:69 "bastaten" ve birkaç kelime) harf Sin'dir.
 6. Sure 68'i açan Nun iki Nun sayılır: Nun-Vav-Nun diye yazılır.
 7. "İsm" (isim), tam yazıldığı yerlerde sayılır: ism, bi-ism, el-ism.
 8. "Allah" her biçimiyle sayılır: Allah, vallahi, billahi, lillahi, ve-lillahi, tallahi, fe-llahu, fe-lillahi,
    e-allahu, e-billahi, ve-tallahi.
 9. Olumsuzluk kelimesi (la, lem, len; ve- ya da fe- ile; ve ella) olumsuzladığı kelimeyle birlikte tek kelime sayılır.
"""
import re
import sys

sys.set_int_max_str_digits(0)                 # bazı sayılar binlerce basamaklı

UTHMANI, SIMPLE = sys.argv[1], sys.argv[2]
KEEP_9_END = len(sys.argv) > 3 and sys.argv[3] == '129'

MARKS = re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06db\u06dd-\u06ed\u0640]')     # hareke, Kuran işaretleri, hançer elif, uzatma çizgisi (kural 3)
SMALL_SEEN = '\u06dc'
LETTER = {'A': 'اأإآٱ', 'L': 'ل', 'M': 'م', 'S': 'ص', 's': 'س', 'K': 'ك', 'H': 'هة', 'HH': 'ح', 'Y': 'يىئ',
          'E': 'ع', 'T': 'ط', 'Q': 'ق', 'N': 'ن', 'R': 'ر'}
ALLAH = {'الله', 'والله', 'بالله', 'لله', 'ولله', 'تالله', 'فالله', 'فلله', 'آلله', 'أبالله', 'وتالله'}
NEGATION = {'لا', 'ولا', 'فلا', 'لم', 'ولم', 'فلم', 'لن'}
ABJAD = dict(zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100,
                                                    200, 300, 400, 500, 600, 700, 800, 900, 1000]))   # Ek 1, Tablo 7


def letters(text):
    return [c for c in MARKS.sub('', text) if 'ء' <= c <= 'ي' or c == 'ٱ']


def plain(word):
    return MARKS.sub('', word).replace('ٱ', 'ا').replace('ءا', 'آ')


def count(text, key):
    return sum(1 for c in letters(text) if c in LETTER[key])


def words(text):
    """Kelimeler; olumsuzluk kelimesi sonraki kelimeye bitişik sayılır (kural 9)."""
    out = []
    for w in text.split():
        if out and out[-1][1]:
            out[-1] = (out[-1][0] + ' ' + w, False)
        else:
            out.append((w, plain(w) in NEGATION or (plain(w) == 'ألا' and 'ّ' in w)))
    return [w for w, _ in out]


def load(path):
    verses, basmalah = {}, {}
    for line in open(path, encoding='utf-8'):
        if not line[:1].isdigit():
            continue
        s, v, text = line.rstrip('\n').split('|', 2)
        s, v = int(s), int(v)
        if s == 9 and v > 127 and not KEEP_9_END:
            continue
        text = text.replace('ص' + SMALL_SEEN, 'س')                                # kural 5
        ws = [w for w in text.split() if letters(w)]
        if v == 1 and s not in (1, 9) and plain(ws[0]) == 'بسم':                  # kural 2
            basmalah[s] = ' '.join(ws[:4])
            ws = ws[4:]
        verses[(s, v)] = ' '.join(ws)
    return verses, basmalah


q, basmalah = load(UTHMANI)
nverses = {s: max(v for t, v in q if t == s) for s in range(1, 115)}
INITIALS = {2: 'ALM', 3: 'ALM', 7: 'ALMS', 10: 'ALR', 11: 'ALR', 12: 'ALR', 13: 'ALMR', 14: 'ALR', 15: 'ALR',
            19: 'KHYES', 20: 'TH', 26: 'TsM', 27: 'Ts', 28: 'TsM', 29: 'ALM', 30: 'ALM', 31: 'ALM', 32: 'ALM',
            36: 'Ys', 38: 'S', 40: 'HHM', 41: 'HHM', 42: 'HHM EsQ', 43: 'HHM', 44: 'HHM', 45: 'HHM', 46: 'HHM',
            50: 'Q', 68: 'N'}                                                          # Ek 1, Tablo 1


def sura(n, with_basmalah=True):
    return ' '.join([basmalah.get(n, '')] * with_basmalah + [q[(n, v)] for v in range(1, nverses[n] + 1)])


def span(a, b):
    return [k for k in sorted(q) if a <= k <= b]


def ssv(keys):
    """Sure numaraları (her biri bir kez) + ayet sayısı + ayet numaralarının toplamı."""
    return sum({s for s, _ in keys}) + len(keys) + sum(v for _, v in keys)


def numbers_mentioned(path):
    """Kuran'da geçen tam sayılar, her biri Arapçanın adlandırdığı gibi (Ek 1, Tablo 24), Simple Clean metninden."""
    names = {1: 'واحد واحدة واحدا', 2: 'اثنان اثنين اثنتين اثنتان اثنا اثني اثنتا اثنتي', 3: 'ثلاث ثلاثة',
             4: 'أربع أربعة', 5: 'خمس خمسة', 6: 'ستة', 7: 'سبع سبعة سبعا', 8: 'ثماني ثمانية', 9: 'تسع تسعة تسعا',
             10: 'عشر عشرة عشرا', 20: 'عشرون عشرين', 30: 'ثلاثون ثلاثين', 40: 'أربعون أربعين', 50: 'خمسون خمسين',
             60: 'ستون ستين', 70: 'سبعون سبعين', 80: 'ثمانون ثمانين', 90: 'تسعون تسعين', 100: 'مائة مئة',
             200: 'مائتين مائتان', 1000: 'ألف ألفا', 2000: 'ألفين', 'thousands': 'آلاف', 'ahad': 'أحد'}
    lookup = {w: n for n, ws in names.items() for w in ws.split()}
    not_numbers = {(5, 3): 'السبع', (3, 103): 'فألف', (8, 63): 'ألف'}     # "yırtıcı hayvan", "uzlaştırdı"
    found = []
    for line in open(path, encoding='utf-8'):
        if not line[:1].isdigit():
            continue
        s, v, text = line.rstrip('\n').split('|', 2)
        ref = (int(s), int(v))
        if ref in ((9, 128), (9, 129)) and not KEEP_9_END:
            continue
        toks = []
        for w in text.split():
            p = plain(w)
            if not_numbers.get(ref) == p:
                toks.append(None)
                continue
            for cand in (p, p[1:] if p[:1] in 'وفبل' else None, p[2:] if p[:2] in ('ال', 'وب', 'فب') else None,
                         p[3:] if p[:3] == 'وال' else None):
                if cand in lookup:
                    toks.append(lookup[cand])
                    break
            else:
                toks.append(None)
        i, ws = 0, text.split()
        while i < len(toks):
            t, nxt = toks[i], toks[i + 1] if i + 1 < len(toks) else None
            if t is None or t == 'thousands':
                i += 1
            elif t == 'ahad':                                    # tek başına ahad "kimse" demektir; ahade aşer 11'dir
                found += [11] if nxt == 10 else []
                i += 2 if nxt == 10 else 1
            elif isinstance(t, int) and t < 10 and nxt == 10:    # 12, 19
                found.append(t + 10)
                i += 2
            elif isinstance(t, int) and t < 10 and nxt in (100, 'thousands'):   # 300, 3000, 5000
                found.append(t * (100 if nxt == 100 else 1000))
                i += 2
            elif t in (50, 100) and nxt == 1000:                 # 50000, 100000
                found.append(t * 1000)
                i += 2
            elif t == 9 and i + 1 < len(ws) and plain(ws[i + 1]).startswith('وتسع'):   # 99
                found.append(99)
                i += 2
            else:
                found.append(t)
                i += 1
    return sorted(set(found))


results = []     # (anahtar, açıklama, parçalar ya da None, toplam)


def add(key, text, total, parts=None):
    results.append((key, text, parts, total))


allah = [(s, v) for (s, v), t in sorted(q.items()) for w in t.split() if plain(w) in ALLAH]
all_words = [plain(w) for t in q.values() for w in t.split()]
first = ' '.join(q[(96, v)] for v in range(1, 6))
initialed = sorted(INITIALS)
sets = {x for i in INITIALS.values() for x in i.split()}
used = {k for i in INITIALS.values() for k in re.findall('HH|[A-Za-z]', i.replace(' ', ''))}
runs = sum(1 for s in range(3, 69) if (s in INITIALS) != (s - 1 in INITIALS))
numbers = numbers_mentioned(SIMPLE)
bas_text = plain(q[(1, 1)])

# Ek 1, "Basit Gerçekler"
add('f01', "Besmelenin harfleri (1:1)", len(letters(q[(1, 1)])))
add('f02', "Sureler", len(nverses))
add('f03', "Numaralı ayetler + numarasız besmeleler", len(q) + len(basmalah), [len(q), len(basmalah)])
add('f04', "Besmeleler: numarasız + ayet içinde (1:1, 27:30)", len(basmalah) + sum(bas_text in plain(t) for t in q.values()),
    [len(basmalah), sum(bas_text in plain(t) for t in q.values())])
add('f05', "Eksik besmeleden (Sure 9) fazla besmeleye (Sure 27) kadar sureler", len(range(9, 28)))
add('f06', "9'dan 27'ye sure numaralarının toplamı", sum(range(9, 28)))
add('f07', "Sure 27'yi açan besmeleden 27:30'daki besmeleye kadar kelimeler", len(words(' '.join(q[(27, v)] for v in range(1, 31)))))
add('f08', "İlk vahyin kelimeleri, 96:1-5", len(words(first)))
add('f09', "İlk vahyin harfleri, 96:1-5", len(letters(first)))
add('f10', "Sure 96'nın ayetleri", nverses[96])
add('f11', "Sure 96'dan Kuran'ın sonuna kadar sureler", len(range(96, 115)))
add('f12', "Sure 96'nın harfleri, besmelesiyle", len(letters(sura(96))))
add('f13', "Son vahyin kelimeleri, Sure 110", len(words(sura(110, False))))
add('f14', "110:1'in harfleri", len(letters(q[(110, 1)])))
add('f15', "Başlangıçlarda kullanılan harfler + başlangıç takımları + başlangıçlı sureler", len(used) + len(sets) + len(initialed),
    [len(used), len(sets), len(initialed)])
add('f16', "29 başlangıçlı surenin numaraları toplamı + 14 takım", sum(initialed) + len(sets), [sum(initialed), len(sets)])
add('f17', "Sure 2 ile Sure 68 arasındaki başlangıçsız sureler", sum(1 for s in range(3, 68) if s not in INITIALS))
add('f18', "Sure 2'den Sure 68'e sırayla gelen başlangıçlı ve başlangıçsız gruplar", runs + 1)
add('f19', f"Kuran'da geçen {len(numbers)} farklı sayının toplamı", sum(numbers))

# Ek 1, Kuran'ın başlangıç harfleri
add('q50', "Sure 50'de Kaf", count(sura(50), 'Q'))
add('q42', "Sure 42'de Kaf", count(sura(42), 'Q'))
add('q42v', "Sure 42: numarası + ayet sayısı", 0, [42, nverses[42]])
add('q50v', "Sure 50: numarası + ayet sayısı", 0, [50, nverses[50]])
add('s', "Sure 7, 19 ve 38'de Sad", 0, [count(sura(n), 'S') for n in (7, 19, 38)])
add('n68', "Sure 68'de Nun", count(sura(68), 'N') + 1)
add('ys', "Sure 36'da Ya ve Sin", 0, [count(sura(36), 'Y'), count(sura(36), 's')])
add('hm', "Sure 40-46'da Ha ve Mim", 0, [sum(count(sura(n), 'HH') for n in range(40, 47)),
                                         sum(count(sura(n), 'M') for n in range(40, 47))])
EK = {40: 'ta', 41: 'de', 42: 'de', 43: 'te', 44: 'te', 45: 'te', 46: 'da'}      # kırkta, kırk birde, ...
for n in range(40, 47):
    add(f'hm{n}', f"Sure {n}'{EK[n]} Ha ve Mim", 0, [count(sura(n), 'HH'), count(sura(n), 'M')])
add('asq', "Sure 42'de Ayn, Sin ve Kaf", 0, [count(sura(42), k) for k in ('E', 's', 'Q')])
add('khyas', "Sure 19'da Kef, He, Ya, Ayn ve Sad", 0, [count(sura(19), k) for k in ('K', 'H', 'Y', 'E', 'S')])
add('t6', "Tablo 6: 19 ve 20'de He, 20, 26, 27, 28'de Ta, 26, 27, 28'de Sin, 26 ve 28'de Mim", 0,
    [count(sura(19), 'H') + count(sura(20), 'H'), sum(count(sura(n), 'T') for n in (20, 26, 27, 28)),
     sum(count(sura(n), 's') for n in (26, 27, 28)), count(sura(26), 'M') + count(sura(28), 'M')])
add('q19', "Numarası 19 olan her ayette Kaf", sum(count(t, 'Q') for (s, v), t in q.items() if v == 19))

# Ek 1, "Allah" kelimesi ve besmelenin dört kelimesi
outside = [(s, v) for s, v in allah if not (2, 1) <= (s, v) <= (68, 1)]
add('allah', "Allah kelimesi", len(allah))
add('allah_v', "Allah geçen ayetlerin numaralarının toplamı", sum(v for _, v in set(allah)))
add('allah_in', "İlk başlangıçtan (2:1) sonuncusuna (68:1) kadar Allah", len(allah) - len(outside))
add('allah_out', "Bu bölümün dışında Allah", len(outside))
add('allah_out_sv', "Dışarıdakiler: sure numaraları + ayet numaraları toplamı", 0,
    [sum({s for s, _ in outside}), sum(v for _, v in set(outside))])
add('ism', "İsm (isim), tam yazılışıyla", sum(w in ('اسم', 'باسم', 'الاسم') for w in all_words))
add('rahman', "Er-Rahman", sum(w in ('الرحمن', 'للرحمن', 'بالرحمن') for w in all_words))
add('raheem', "Rahim", sum(w in ('رحيم', 'الرحيم', 'رحيما') for w in all_words))
for key, name, word in (('g1', 'Vahid (Bir)', 'واحد'), ('g2', "Zul Fadl El-'Azim (Sonsuz Lütuf Sahibi)", 'ذو الفضل العظيم'),
                        ('g3', 'Mecid (Şanlı)', 'مجيد'), ('g4', 'Cami (Toplayan)', 'جامع')):
    add(key, f'{name} isminin sayısal değeri', sum(ABJAD[c] for c in word if c != ' '))

# Ek 24: Sure 9 ve sonundaki iki cümle
uninit = [s for s in range(1, 115) if s not in INITIALS]
keys_9_27 = span((9, 1), (27, 29))
add('a3', "Baştan Sure 9'un sonuna kadar Allah", sum(1 for s, _ in allah if s <= 9))
add('a5', "85 başlangıçsız surede Allah geçen ayetler", len({k for k in allah if k[0] in uninit}))
add('a6', "9:1'den 27:29'a kadar Allah geçen ayetler", len({k for k in allah if (9, 1) <= k <= (27, 29)}))
add('a13', "Sure numaraları + ayet sayıları + ayet numaralarının toplamları, bütün sureler", ssv(list(q)))
add('a14', "Aynısı, 85 başlangıçsız sure için", ssv([k for k in q if k[0] in uninit]))
add('a15', "Sure 1'den Sure 9'a başlangıçsız sureler: sure numaraları + ayet sayıları",
    sum(s + nverses[s] for s in uninit if s <= 9))
add('a16', "Sure 9'dan sona başlangıçsız sureler: sure numaraları + ayetler + ayet numaraları",
    ssv([k for k in q if k[0] in uninit and k[0] >= 9]))
add('a17', "9:1'den 27:29'a: sure numaraları + ayetler + ayet numaraları", ssv(keys_9_27))
add('a18', "9:1'den 74:30'a: sure numaraları + ayetler + ayet numaraları", ssv(span((9, 1), (74, 30))))
add('a19', "9:1'den 27:29'a: sure numaraları + ayetler + rakamları toplamı 10 olan ayet numaraları",
    sum(s + len(span((s, 1), (27, 29) if s == 27 else (s, nverses[s])))
        + sum(1 for _, v in span((s, 1), (27, 29) if s == 27 else (s, nverses[s])) if sum(map(int, str(v))) == 10)
        for s in range(9, 28)))
add('a20', "Ayet sayısı 9 ile biten sureler: sure numaraları + ayetler + ayet numaraları",
    ssv([k for k in q if nverses[k[0]] % 10 == 9]))
add('a21', "Bütün ayet numaralarında 1 rakamı", sum(str(v).count('1') for _, v in q))
add('a22', "85 başlangıçsız surenin ayet numaralarında 1 rakamı", sum(str(v).count('1') for s, v in q if s in uninit))
add('a23', "Bütün ayet numaralarında 1, 2, 8 ve 9 rakamları (128 ve 129'un rakamları)", 0,
    [sum(str(v).count('1') for _, v in q), sum(str(v).count(c) for _, v in q for c in '289')])
add('a61', "9:1'den 27:29'a La ilahe illa Hu (O'ndan başka tanrı yoktur) geçen ayetlerin numaralarının toplamı",
    sum(v for (s, v), t in q.items() if (9, 1) <= (s, v) <= (27, 29) and 'لا إله إلا هو' in ' '.join(map(plain, t.split()))))
add('a63', "9, ayet sayısı ve bütün ayet numaraları yan yana",
    int(f'9{nverses[9]}' + ''.join(str(v) for v in range(1, nverses[9] + 1))))
add('a64', "Her surenin ayet sayısı, ardından tek numaralı ayetlerinin son rakamı, hepsi yan yana",
    int(''.join(str(nverses[s]) + ''.join(str(v)[-1] for v in range(1, nverses[s] + 1, 2)) for s in range(1, 115))))
add('a65', "85 başlangıçsız surenin bütün ayet numaraları yan yana",
    int(''.join(str(v) for s in uninit for v in range(1, nverses[s] + 1))))
add('a67', "3:81'den sonra Sure 9'un sonuna kadar ayetler", len(span((3, 82), (9, nverses[9]))))
add('a68', "3:81'den Sure 9'un sonuna kadar ayet numaralarının toplamı", sum(v for _, v in span((3, 81), (9, nverses[9]))))
add('a69', "361. Allah şu ayette", 0, [allah[360][0], allah[360][1]])
add('a70', "3:78'den sonra Sure 9'un sonuna kadar Allah", sum(1 for k in allah if (3, 78) < k <= (9, nverses[9])))

if __name__ == '__main__':
    print(f'Sure 9: {nverses[9]} ayet')
    for key, text, parts, total in results:
        if key.startswith('hm') and key != 'hm':                # yukarıdaki 2147'nin bir suredeki payı
            print(f'{key:12} {text}: {"+".join(map(str, parts))} = {sum(parts)}')
            continue
        if key == 'a69':
            print(f'{key:12} {text}: {parts[0]}:{parts[1]}')
            continue
        total = sum(parts) if parts and not total else total
        shown = f'{"+".join(map(str, parts))} = {total}' if parts else str(total)
        if len(str(total)) > 20:
            shown = f'{len(str(total))} basamak'
        print(f"{key:12} {text}: {shown}   19'a bölümden kalan: {total % 19}")
