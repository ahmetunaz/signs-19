"""Builds the static site in site/ from content/<lang>/*.md and the Quran text.

Every number on the pages comes from code/sura_verse.py, the same program the pages offer for download, run on
data/quran-simple-clean.txt (Tanzil, verbatim). Plain HTML, no JavaScript, so that every reader and crawler sees it all.

    /opt/homebrew/bin/python3 -I build.py            build into site/
    BASE=https://example.org /opt/homebrew/bin/python3 -I build.py
"""
import html
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'site'
TEXT = ROOT / 'data' / 'quran-simple-clean.txt'
BASE = os.environ.get('BASE', 'https://signs-19.ahmetunaz.workers.dev').rstrip('/')
sys.set_int_max_str_digits(0)


def compute(verses_of_sura_9):
    argv = sys.argv
    sys.argv = ['sura_verse.py', str(TEXT), str(verses_of_sura_9)]
    try:
        return runpy.run_path(str(ROOT / 'code' / 'sura_verse.py'), run_name='lib')
    finally:
        sys.argv = argv


A = compute(127)
B = compute(129)
NUMS = [(name, str(n)) for name, n in A['results']]
NUMS_129 = [(name, str(n)) for name, n in B['results']]
FILES = ['t25', 't27', 't28', 't29'] + [f'n{i:02}' for i in range(1, 16)]
verses = A['verses']
names = {d['sura']: d for d in json.loads((ROOT / 'data' / 'suras.json').read_text(encoding='utf-8'))}

# What the pages say in words must be what the code computes.
assert A['all_verses'] == 6234 and A['grand_total'] == 333410 and sum(range(1, 115)) == 6555
assert int(NUMS[0][1]) == 346199 == 19 * 19 * 959 and int(NUMS_129[0][1]) == 346458
assert [len(n) for _, n in NUMS] == [6, 759, 10, 757, 12692, 12696, 12930, 12930, 12836, 12836, 12836, 474, 474,
                                     377, 612, 12712, 235, 12479, 12774]
assert int(NUMS[2][1]) == 4859309774 == 19 * 255753146
assert all(A['remainder'](n) == 0 for _, n in NUMS)
assert all(B['remainder'](n) != 0 for _, n in NUMS_129)
init = {2, 3, 7, 10, 11, 12, 13, 14, 15, 19, 20, 26, 27, 28, 29, 30, 31, 32, 36, 38, 40, 41, 42, 43, 44, 45, 46, 50, 68}
row = lambda s: s + verses[s] + A['total'](s)
assert sum(row(s) for s in init) == 190133 == 19 * 10007
assert sum(row(s) for s in range(1, 115) if s not in init) == 156066 == 19 * 8214


def fmt(n):
    """346199 -> 346 199 (thin space groups, only for numbers up to 12 digits)."""
    s = str(n)
    return s if len(s) <= 4 else re.sub(r'(?<=\d)(?=(\d{3})+$)', '\u2009', s)


def output(lang, nine):
    script = 'sure_ayet.py' if lang == 'tr' else 'sura_verse.py'
    args = [sys.executable, '-I', str(ROOT / 'code' / script), str(TEXT)] + ([str(nine)] if nine != 127 else [])
    return subprocess.run(args, capture_output=True, text=True, check=True, cwd='/').stdout.rstrip()


LABELS = {
    'tr': dict(sura='Sure', name='Adı', verses='Ayet sayısı', vsum='Ayet numaralarının toplamı', total='Toplam',
               all='Hepsi', digits='Basamak', r127='19\'a bölümden kalan', r129='Sure 9\'da 129 ayetle kalan',
               file='Sayının tamamı', number='Sayı', built='Nasıl kurulur'),
    'en': dict(sura='Sura', name='Name', verses='Verses', vsum='Sum of verse numbers', total='Total',
               all='All', digits='Digits', r127='Remainder after dividing by 19', r129='Remainder if Sura 9 has 129',
               file='The whole number', number='Number', built='How it is built'),
}


def sura_table(lang):
    L = LABELS[lang]
    key = 'arabic_tr' if lang == 'tr' else 'arabic_en'
    rows = [f'| {L["sura"]} | {L["name"]} | {L["verses"]} | {L["vsum"]} | {L["total"]} |', '|---|---|---|---|---|']
    for s in range(1, 115):
        rows.append(f'| {s} | {names[s][key]} | {verses[s]} | {fmt(A["total"](s))} | {fmt(row(s))} |')
    rows.append(f'| **6555** | **{L["all"]}** | **6234** | **{fmt(333410)}** | **{fmt(346199)}** |')
    return '\n'.join(rows)


def numbers_table(lang, built):
    L = LABELS[lang]
    rows = [f'| {L["number"]} | {L["built"]} | {L["digits"]} | {L["r127"]} | {L["r129"]} | {L["file"]} |',
            '|---|---|---|---|---|---|']
    for i, ((name, n), (_, n129), f, how) in enumerate(zip(NUMS, NUMS_129, FILES, built)):
        label = name if lang == 'en' else (name.replace('Table', 'Tablo') if i < 4 else f'{i - 3}. sayı')
        rows.append(f'| {label} | {how} | {len(n)} | {A["remainder"](n)} | {B["remainder"](n129)} | '
                    f'[{f}.txt](../data/{f}.txt) |')
    return '\n'.join(rows)


def preview(n, head=36, tail=22):
    return f'{n[:head]}…{n[-tail:]}'


def stem(slug):
    """346199.html -> 346199, index.html -> '' (Cloudflare serves both without .html)."""
    s = slug.removesuffix('.html')
    return '' if s == 'index' else s


def href(h):
    if re.match(r'[a-z]+:', h) or not re.search(r'\.html(#|$)', h):
        return h
    page, _, frag = h.partition('#')
    folder, _, name = page.rpartition('/')
    target = (folder + '/' if folder else '') + (stem(name) or './' if not folder else stem(name))
    return target + ('#' + frag if frag else '')


def anchor(title):
    folded = title.lower().translate(str.maketrans('ğüşıöçâîû', 'gusiocaiu'))
    return re.sub(r'[^a-z0-9]+', '-', folded).strip('-')


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\*([^*\s][^*]*)\*', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{href(m.group(2))}">{m.group(1)}</a>', t)
    return t


def markdown(text):
    """The small part of Markdown these pages use: headings, paragraphs, quotes, lists, tables, raw HTML blocks."""
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.split('\n')
        first = lines[0]
        if first.startswith('<'):
            out.append(block)
        elif first.startswith('#'):
            level = len(first) - len(first.lstrip('#'))
            title = first[level:].strip()
            out.append(f'<h{level} id="{anchor(title)}">{inline(title)}</h{level}>')
        elif first.startswith('>'):
            body = [l[1:].strip() for l in lines]
            cite = [l[1:].strip() for l in body if l.startswith('—')]
            quote = ' '.join(l for l in body if not l.startswith('—'))
            c = f'<cite>{inline(cite[0])}</cite>' if cite else ''
            out.append(f'<blockquote><p>{inline(quote)}</p>{c}</blockquote>')
        elif first.startswith('- '):
            out.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif re.match(r'\d+\. ', first):
            out.append('<ol>' + ''.join(f'<li>{inline(l.split(". ", 1)[1])}</li>' for l in lines) + '</ol>')
        elif first.startswith('|'):
            cells = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if not re.match(r'^\|[-| ]+\|$', l)]
            head, body = cells[0], cells[1:]
            num = lambda c: ' class="n"' if re.fullmatch(r'[\d\u2009×=\s*()]+', c.replace('**', '')) else ''
            wide = ' class="wide"' if len(head) > 5 else ''
            t = f'<div class="table"><table{wide}><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td{num(c)}>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(t + '</tbody></table></div>')
        elif first.startswith('    '):
            out.append('<pre>' + html.escape('\n'.join(l[4:] for l in lines)) + '</pre>')
        else:
            out.append(f'<p>{inline(" ".join(lines))}</p>')
    return '\n'.join(out)


def read_page(path):
    meta, body = path.read_text(encoding='utf-8').split('\n---\n', 1)
    m = dict(l.split(': ', 1) for l in meta.strip().strip('-').strip().split('\n'))
    return m, body


CSS = """
:root{--ink:#1d1b18;--soft:#5b554c;--line:#d9d2c5;--paper:#fbf9f4;--accent:#7a4b12}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.6 Georgia,'Times New Roman',serif}
main,header,footer{max-width:46rem;margin:0 auto;padding:0 1.2rem}
header{padding-top:1.2rem;font-size:.9rem;color:var(--soft)}
header a{color:var(--soft)}
h1{font-size:1.9rem;line-height:1.25;margin:1.4rem 0 1rem}
h2{font-size:1.3rem;margin:2rem 0 .6rem}
a{color:var(--accent)}
blockquote{margin:1.2rem 0;padding:.2rem 1rem;border-left:3px solid var(--accent);background:#f3eee4}
blockquote cite{display:block;font-style:normal;font-size:.9rem;color:var(--soft);padding-bottom:.6rem}
code,pre{font:15px/1.5 Menlo,Consolas,monospace}
pre{background:#f0ebe1;padding:.8rem;overflow-x:auto;white-space:pre}
.table{overflow-x:auto}
table{border-collapse:collapse;font-size:.92rem;margin:1rem 0;width:100%}
table.wide{min-width:40rem}
th,td{border-bottom:1px solid var(--line);padding:.3rem .5rem;text-align:left;vertical-align:top}
td:first-child{white-space:nowrap}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.digits{font:13px/1.45 Menlo,Consolas,monospace;word-break:break-all;background:#f0ebe1;padding:.8rem;max-height:18rem;overflow-y:auto}
footer{margin-top:3rem;padding-bottom:2rem;font-size:.85rem;color:var(--soft);border-top:1px solid var(--line)}
"""

REPO = 'https://github.com/ahmetunaz/signs-19'
FOOT = {
    'tr': 'Ayetler ve ekler: <em>Kuran: Son Ahit</em>. Kuran\'ın Arapça metni: <a href="https://tanzil.net">Tanzil Projesi</a>, '
          '"Simple Clean" metni, Creative Commons Attribution 3.0. Sayfaları ve sayıları üreten kod ve veriler: '
          f'<a href="{REPO}">GitHub</a>. Reklam yok, ücret yok.',
    'en': 'Verses and appendices: <em>Quran: The Final Testament</em>. Arabic text of the Quran: <a href="https://tanzil.net">'
          'Tanzil Project</a>, "Simple Clean" text, Creative Commons Attribution 3.0. The code and data that make these pages '
          f'and numbers: <a href="{REPO}">GitHub</a>. No ads, no fees.',
}
HOME = {'tr': 'Kuran\'daki 19 kodu', 'en': 'The code 19 in the Quran'}
OTHER = {'tr': ('en', 'English'), 'en': ('tr', 'Türkçe')}


def page(lang, meta, body_html):
    alt_lang, alt_name = OTHER[lang]
    slug, alt = meta['slug'], meta['alt']
    url = f'{BASE}/{lang}/{stem(slug)}'
    alt_url = f'{BASE}/{alt_lang}/{stem(alt)}'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(meta['title'])}</title>
<meta name="description" content="{html.escape(meta['description'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{lang}" href="{url}">
<link rel="alternate" hreflang="{alt_lang}" href="{alt_url}">
<style>{CSS}</style>
</head>
<body>
<header><a href="./">{HOME[lang]}</a> · <a href="../{alt_lang}/{stem(alt)}" hreflang="{alt_lang}">{alt_name}</a></header>
<main>
{body_html}
</main>
<footer><p>{FOOT[lang]}</p></footer>
</body>
</html>
"""


def fill(body, lang):
    first = dict(NUMS)['1st number']
    subs = {
        'sura_table': sura_table(lang),
        'output_127': '\n'.join('    ' + l for l in output(lang, 127).split('\n')),
        'output_129': '\n'.join('    ' + l for l in output(lang, 129).split('\n')),
        'first_number': f'<div class="digits">{first}</div>',
        'first_preview': preview(first),
    }
    def numbers(m):
        built = [l.strip()[2:] for l in m.group(1).strip().split('\n')]
        assert len(built) == 19, len(built)
        for (_, n), how in list(zip(NUMS, built))[4:]:  # the written example must be the number's real start and end
            example = re.search(r': ([\d …]+?)\.?(?: \[|$)', how).group(1).replace(' ', '').split('…')
            assert n.startswith(example[0]) and n.endswith(example[-1]), how
        return numbers_table(lang, built)
    body = re.sub(r'\{\{numbers\n(.*?)\}\}', numbers, body, flags=re.S)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: subs[m.group(1)], body)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'data').mkdir(parents=True)
    (OUT / 'code').mkdir()
    urls = []
    for lang in ('tr', 'en'):
        (OUT / lang).mkdir()
        for path in sorted((ROOT / 'content' / lang).glob('*.md')):
            meta, body = read_page(path)
            (OUT / lang / meta['slug']).write_text(page(lang, meta, markdown(fill(body, lang))), encoding='utf-8')
            urls.append(f'{BASE}/{lang}/{stem(meta["slug"])}')
    for (name, n), f in zip(NUMS, FILES):
        (OUT / 'data' / f'{f}.txt').write_text(n + '\n', encoding='ascii')
    (OUT / 'data' / 'verse-counts.txt').write_text(
        '# sura verses (Sura 9: 127)\n' + ''.join(f'{s} {verses[s]}\n' for s in range(1, 115)), encoding='ascii')
    for script in ('sure_ayet.py', 'sura_verse.py'):
        shutil.copy(ROOT / 'code' / script, OUT / 'code' / script)
    for name in ('index.html', '404.html', 'llms.txt', '_headers'):
        shutil.copy(ROOT / 'content' / name, OUT / name)
    key = (ROOT / 'content' / 'indexnow-key.txt').read_text().strip()
    shutil.copy(ROOT / 'content' / f'{key}.txt', OUT / f'{key}.txt')  # proves the site to IndexNow
    urls.insert(0, f'{BASE}/')
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + BASE + '/sitemap.xml\n', encoding='utf-8')
    (OUT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
    print(f'{len(urls)} pages, {sum(1 for _ in OUT.rglob("*") if _.is_file())} files in {OUT}')


if __name__ == '__main__':
    main()
