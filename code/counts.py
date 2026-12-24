"""Quran: The Final Testament, Appendices 1 and 24: letter and word counts on the Arabic text.

Texts, from https://tanzil.net/download/ in "Text" format, unchanged:
    quran-uthmani.txt        "Uthmani": the old spelling the counts refer to (letters and words)
    quran-simple-clean.txt   "Simple Clean": only for the numbers the Quran mentions (fact 19)

Usage:
    python3 counts.py quran-uthmani.txt quran-simple-clean.txt        Sura 9 with 127 verses
    python3 counts.py quran-uthmani.txt quran-simple-clean.txt 129    9:128-129 kept in

How the counts are made:
 1. Sura 9 has 127 verses: 9:128-129 are left out (kept in with the 129 option).
 2. The un-numbered Basmalah that opens every sura but 1 and 9 is counted with its sura's letters, not with its words.
 3. Only written letters count: no vowel signs, no small "dagger" alif, no pause marks, no tatweel.
 4. Ta marbuta counts as Ha; Ya is ي, ى and ئ.
 5. Where the text writes Saad with a small Seen over it (7:69 "bastatan" and a few others), the letter is a Seen.
 6. The Noon that opens Sura 68 counts as two Noons: it is spelled Noon-Waw-Noon.
 7. "Ism" (name) counts where it is spelled in full: ism, bi-ism, al-ism.
 8. "Allah" counts in every form: Allah, wallah, billah, lillah, walillah, tallah, fallah, falillah, a-allah, a-billah,
    watallah.
 9. A word of negation (la, lam, lan, with wa- or fa-, and alla) and the word it negates count as one word.
"""
import re
import sys

sys.set_int_max_str_digits(0)                 # some numbers have thousands of digits

UTHMANI, SIMPLE = sys.argv[1], sys.argv[2]
KEEP_9_END = len(sys.argv) > 3 and sys.argv[3] == '129'

MARKS = re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06db\u06dd-\u06ed\u0640]')     # vowel signs, Quranic marks, dagger alif, tatweel (rule 3)
SMALL_SEEN = '\u06dc'
LETTER = {'A': 'اأإآٱ', 'L': 'ل', 'M': 'م', 'S': 'ص', 's': 'س', 'K': 'ك', 'H': 'هة', 'HH': 'ح', 'Y': 'يىئ',
          'E': 'ع', 'T': 'ط', 'Q': 'ق', 'N': 'ن', 'R': 'ر'}
ALLAH = {'الله', 'والله', 'بالله', 'لله', 'ولله', 'تالله', 'فالله', 'فلله', 'آلله', 'أبالله', 'وتالله'}
NEGATION = {'لا', 'ولا', 'فلا', 'لم', 'ولم', 'فلم', 'لن'}
ABJAD = dict(zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100,
                                                    200, 300, 400, 500, 600, 700, 800, 900, 1000]))   # Appendix 1, Table 7


def letters(text):
    return [c for c in MARKS.sub('', text) if 'ء' <= c <= 'ي' or c == 'ٱ']


def plain(word):
    return MARKS.sub('', word).replace('ٱ', 'ا').replace('ءا', 'آ')


def count(text, key):
    return sum(1 for c in letters(text) if c in LETTER[key])


def words(text):
    """Words, with a negation joined to the word after it (rule 9)."""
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
        text = text.replace('ص' + SMALL_SEEN, 'س')                                # rule 5
        ws = [w for w in text.split() if letters(w)]
        if v == 1 and s not in (1, 9) and plain(ws[0]) == 'بسم':                  # rule 2
            basmalah[s] = ' '.join(ws[:4])
            ws = ws[4:]
        verses[(s, v)] = ' '.join(ws)
    return verses, basmalah


q, basmalah = load(UTHMANI)
nverses = {s: max(v for t, v in q if t == s) for s in range(1, 115)}
INITIALS = {2: 'ALM', 3: 'ALM', 7: 'ALMS', 10: 'ALR', 11: 'ALR', 12: 'ALR', 13: 'ALMR', 14: 'ALR', 15: 'ALR',
            19: 'KHYES', 20: 'TH', 26: 'TsM', 27: 'Ts', 28: 'TsM', 29: 'ALM', 30: 'ALM', 31: 'ALM', 32: 'ALM',
            36: 'Ys', 38: 'S', 40: 'HHM', 41: 'HHM', 42: 'HHM EsQ', 43: 'HHM', 44: 'HHM', 45: 'HHM', 46: 'HHM',
            50: 'Q', 68: 'N'}                                                          # Appendix 1, Table 1


def sura(n, with_basmalah=True):
    return ' '.join([basmalah.get(n, '')] * with_basmalah + [q[(n, v)] for v in range(1, nverses[n] + 1)])


def span(a, b):
    return [k for k in sorted(q) if a <= k <= b]


def ssv(keys):
    """Sura numbers (each once) + number of verses + sum of verse numbers."""
    return sum({s for s, _ in keys}) + len(keys) + sum(v for _, v in keys)


def numbers_mentioned(path):
    """Whole numbers the Quran mentions, each named the way Arabic names it (Appendix 1, Table 24), from Simple Clean."""
    names = {1: 'واحد واحدة واحدا', 2: 'اثنان اثنين اثنتين اثنتان اثنا اثني اثنتا اثنتي', 3: 'ثلاث ثلاثة',
             4: 'أربع أربعة', 5: 'خمس خمسة', 6: 'ستة', 7: 'سبع سبعة سبعا', 8: 'ثماني ثمانية', 9: 'تسع تسعة تسعا',
             10: 'عشر عشرة عشرا', 20: 'عشرون عشرين', 30: 'ثلاثون ثلاثين', 40: 'أربعون أربعين', 50: 'خمسون خمسين',
             60: 'ستون ستين', 70: 'سبعون سبعين', 80: 'ثمانون ثمانين', 90: 'تسعون تسعين', 100: 'مائة مئة',
             200: 'مائتين مائتان', 1000: 'ألف ألفا', 2000: 'ألفين', 'thousands': 'آلاف', 'ahad': 'أحد'}
    lookup = {w: n for n, ws in names.items() for w in ws.split()}
    not_numbers = {(5, 3): 'السبع', (3, 103): 'فألف', (8, 63): 'ألف'}     # "the beast", "reconciled"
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
            elif t == 'ahad':                                    # ahad alone is "anyone"; ahada 'ashar is 11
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


results = []     # (id, description, parts or None, total)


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

# Appendix 1, "The Simple Facts"
add('f01', 'Letters of the Basmalah (1:1)', len(letters(q[(1, 1)])))
add('f02', 'Suras', len(nverses))
add('f03', 'Numbered verses + un-numbered Basmalahs', len(q) + len(basmalah), [len(q), len(basmalah)])
add('f04', 'Basmalahs: un-numbered + inside verses (1:1, 27:30)', len(basmalah) + sum(bas_text in plain(t) for t in q.values()),
    [len(basmalah), sum(bas_text in plain(t) for t in q.values())])
add('f05', 'Suras from the missing Basmalah (Sura 9) to the extra one (Sura 27)', len(range(9, 28)))
add('f06', 'Sum of the sura numbers from 9 to 27', sum(range(9, 28)))
add('f07', 'Words from the Basmalah opening Sura 27 to the one in 27:30', len(words(' '.join(q[(27, v)] for v in range(1, 31)))))
add('f08', 'Words of the first revelation, 96:1-5', len(words(first)))
add('f09', 'Letters of the first revelation, 96:1-5', len(letters(first)))
add('f10', 'Verses of Sura 96', nverses[96])
add('f11', 'Suras from Sura 96 to the end of the Quran', len(range(96, 115)))
add('f12', 'Letters of Sura 96, with its Basmalah', len(letters(sura(96))))
add('f13', 'Words of the last revelation, Sura 110', len(words(sura(110, False))))
add('f14', 'Letters of 110:1', len(letters(q[(110, 1)])))
add('f15', 'Letters used in the initials + sets of initials + initialed suras', len(used) + len(sets) + len(initialed),
    [len(used), len(sets), len(initialed)])
add('f16', 'Sum of the 29 initialed sura numbers + 14 sets', sum(initialed) + len(sets), [sum(initialed), len(sets)])
add('f17', 'Un-initialed suras between Sura 2 and Sura 68', sum(1 for s in range(3, 68) if s not in INITIALS))
add('f18', 'Alternating groups of initialed and un-initialed suras from Sura 2 to Sura 68', runs + 1)
add('f19', f'Sum of the {len(numbers)} different numbers the Quran mentions', sum(numbers))

# Appendix 1, the Quranic initials
add('q50', 'Q in Sura 50', count(sura(50), 'Q'))
add('q42', 'Q in Sura 42', count(sura(42), 'Q'))
add('q42v', 'Sura 42: its number + its number of verses', 0, [42, nverses[42]])
add('q50v', 'Sura 50: its number + its number of verses', 0, [50, nverses[50]])
add('s', 'Saad in Suras 7, 19 and 38', 0, [count(sura(n), 'S') for n in (7, 19, 38)])
add('n68', 'Noon in Sura 68', count(sura(68), 'N') + 1)
add('ys', 'Y and S in Sura 36', 0, [count(sura(36), 'Y'), count(sura(36), 's')])
add('hm', 'H and M in Suras 40-46', 0, [sum(count(sura(n), 'HH') for n in range(40, 47)),
                                         sum(count(sura(n), 'M') for n in range(40, 47))])
for n in range(40, 47):
    add(f'hm{n}', f'H and M in Sura {n}', 0, [count(sura(n), 'HH'), count(sura(n), 'M')])
add('asq', "'A, S and Q in Sura 42", 0, [count(sura(42), k) for k in ('E', 's', 'Q')])
add('khyas', "K, H, Y, 'A and S in Sura 19", 0, [count(sura(19), k) for k in ('K', 'H', 'Y', 'E', 'S')])
add('t6', 'Table 6: H in 19 and 20, T in 20, 26, 27, 28, S in 26, 27, 28, M in 26 and 28', 0,
    [count(sura(19), 'H') + count(sura(20), 'H'), sum(count(sura(n), 'T') for n in (20, 26, 27, 28)),
     sum(count(sura(n), 's') for n in (26, 27, 28)), count(sura(26), 'M') + count(sura(28), 'M')])
add('q19', 'Q in every verse numbered 19', sum(count(t, 'Q') for (s, v), t in q.items() if v == 19))

# Appendix 1, the word "Allah" and the four words of the Basmalah
outside = [(s, v) for s, v in allah if not (2, 1) <= (s, v) <= (68, 1)]
add('allah', 'The word Allah', len(allah))
add('allah_v', 'Sum of the verse numbers where Allah occurs', sum(v for _, v in set(allah)))
add('allah_in', 'Allah from the first initial (2:1) to the last (68:1)', len(allah) - len(outside))
add('allah_out', 'Allah outside that section', len(outside))
add('allah_out_sv', 'Outside: sum of their sura numbers + verse numbers', 0,
    [sum({s for s, _ in outside}), sum(v for _, v in set(outside))])
add('ism', 'Ism (name), spelled in full', sum(w in ('اسم', 'باسم', 'الاسم') for w in all_words))
add('rahman', 'Al-Rahman', sum(w in ('الرحمن', 'للرحمن', 'بالرحمن') for w in all_words))
add('raheem', 'Raheem', sum(w in ('رحيم', 'الرحيم', 'رحيما') for w in all_words))
for key, name, word in (('g1', 'Waahed (One)', 'واحد'), ('g2', "Zul Fadl Al-'Azim (Possessor of Infinite Grace)", 'ذو الفضل العظيم'),
                        ('g3', 'Majid (Glorious)', 'مجيد'), ('g4', "Jaami' (Summoner)", 'جامع')):
    add(key, f'Numerical value of {name}', sum(ABJAD[c] for c in word if c != ' '))

# Appendix 24: Sura 9 and its last two sentences
uninit = [s for s in range(1, 115) if s not in INITIALS]
keys_9_27 = span((9, 1), (27, 29))
add('a3', 'Allah from the beginning to the end of Sura 9', sum(1 for s, _ in allah if s <= 9))
add('a5', 'Verses with Allah in the 85 un-initialed suras', len({k for k in allah if k[0] in uninit}))
add('a6', 'Verses with Allah from 9:1 to 27:29', len({k for k in allah if (9, 1) <= k <= (27, 29)}))
add('a13', 'Sura numbers + numbers of verses + sums of verse numbers, all suras', ssv(list(q)))
add('a14', 'The same for the 85 un-initialed suras', ssv([k for k in q if k[0] in uninit]))
add('a15', 'Un-initialed suras from Sura 1 to Sura 9: sura numbers + numbers of verses',
    sum(s + nverses[s] for s in uninit if s <= 9))
add('a16', 'Un-initialed suras from Sura 9 to the end: sura numbers + verses + verse numbers',
    ssv([k for k in q if k[0] in uninit and k[0] >= 9]))
add('a17', 'From 9:1 to 27:29: sura numbers + verses + verse numbers', ssv(keys_9_27))
add('a18', 'From 9:1 to 74:30: sura numbers + verses + verse numbers', ssv(span((9, 1), (74, 30))))
add('a19', 'From 9:1 to 27:29: sura numbers + verses + verse numbers whose digits add up to 10',
    sum(s + len(span((s, 1), (27, 29) if s == 27 else (s, nverses[s])))
        + sum(1 for _, v in span((s, 1), (27, 29) if s == 27 else (s, nverses[s])) if sum(map(int, str(v))) == 10)
        for s in range(9, 28)))
add('a20', 'Suras whose number of verses ends in 9: sura numbers + verses + verse numbers',
    ssv([k for k in q if nverses[k[0]] % 10 == 9]))
add('a21', 'The digit 1 in all verse numbers', sum(str(v).count('1') for _, v in q))
add('a22', 'The digit 1 in the verse numbers of the 85 un-initialed suras', sum(str(v).count('1') for s, v in q if s in uninit))
add('a23', 'The digits 1, 2, 8 and 9 (the digits of 128 and 129) in all verse numbers', 0,
    [sum(str(v).count('1') for _, v in q), sum(str(v).count(c) for _, v in q for c in '289')])
add('a61', 'La ilaha illa Hu (there is no god but He) from 9:1 to 27:29: sum of its verse numbers',
    sum(v for (s, v), t in q.items() if (9, 1) <= (s, v) <= (27, 29) and 'لا إله إلا هو' in ' '.join(map(plain, t.split()))))
add('a63', 'Digits of 9, its number of verses and all its verse numbers in a row',
    int(f'9{nverses[9]}' + ''.join(str(v) for v in range(1, nverses[9] + 1))))
add('a64', "Each sura's number of verses, then the last digit of each odd-numbered verse, all in a row",
    int(''.join(str(nverses[s]) + ''.join(str(v)[-1] for v in range(1, nverses[s] + 1, 2)) for s in range(1, 115))))
add('a65', 'Every verse number of the 85 un-initialed suras in a row',
    int(''.join(str(v) for s in uninit for v in range(1, nverses[s] + 1))))
add('a67', 'Verses after 3:81 to the end of Sura 9', len(span((3, 82), (9, nverses[9]))))
add('a68', 'Sum of the verse numbers from 3:81 to the end of Sura 9', sum(v for _, v in span((3, 81), (9, nverses[9]))))
add('a69', 'The 361st Allah is in verse', 0, [allah[360][0], allah[360][1]])
add('a70', 'Allah after 3:78 to the end of Sura 9', sum(1 for k in allah if (3, 78) < k <= (9, nverses[9])))

if __name__ == '__main__':
    print(f'Sura 9 has {nverses[9]} verses')
    for key, text, parts, total in results:
        if key.startswith('hm') and key != 'hm':                # one sura's share of the 2147 above
            print(f'{key:12} {text}: {"+".join(map(str, parts))} = {sum(parts)}')
            continue
        if key == 'a69':
            print(f'{key:12} {text}: {parts[0]}:{parts[1]}')
            continue
        total = sum(parts) if parts and not total else total
        shown = f'{"+".join(map(str, parts))} = {total}' if parts else str(total)
        if len(str(total)) > 20:
            shown = f'{len(str(total))} digits'
        print(f'{key:12} {text}: {shown}   remainder after dividing by 19: {total % 19}')
