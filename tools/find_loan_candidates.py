#!/usr/bin/env python3
"""
find_loan_candidates.py — find pre-2009 loanword spellings in the 6-volume
izahliq lughet [2] that imla_loan_map.tsv does not cover yet.

Each single-word headword of [2] that is not a verified form of [4] or [1],
and that the maps leave unmatched, is compared with those forms under the two
changes the 2009 reform made to loanwords:

    an inserted ى or ئى    كىلومېتر -> كىلومېتىر,  سپېكتر -> ئىسپېكتىر
    hiatus ئ -> ي          رادىئو -> رادىيو

Whatever matches is a CANDIDATE. A person must read the list, since a native
variant can look the same as an old spelling. When [4] has a match it is preferred
over [1]. Nothing is written to the maps.

    python tools/find_loan_candidates.py --lists <uyghur-headword-lists>/data/izahliq_lughet_1990s

--lists is the folder of the published *_headwords.tsv files.
"""
import argparse, collections, csv, glob, gzip, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from uyghur_normalizer import load_map, build_pattern, process_text, Report  # noqa: E402

SNAP = os.path.join(ROOT, 'tests', 'data', 'lexicon_snapshot.tsv.gz')


def skeleton(w):
    """The word without what the reform may add: ى and hiatus ئ/ي."""
    return re.sub('[ىئي]', '', w)


def reformed(old, new):
    """Can `new` be `old` plus inserted ى/ئى and ئ -> ي ?"""
    j = 0
    for ch in new:
        if j < len(old) and (old[j] == ch or (old[j] == 'ئ' and ch == 'ي' and j > 0)):
            j += 1
        elif ch not in 'ىئ':
            return False
    return j == len(old)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lists', required=True, help='folder with the 1990s *_headwords.tsv files')
    ap.add_argument('--out', default='loan_candidates.csv')
    a = ap.parse_args()

    with gzip.open(SNAP, 'rt', encoding='utf-8') as fh:
        lex, words = {}, set()
        for r in csv.DictReader((l for l in fh if not l.startswith('#')), delimiter='\t',
                                quoting=csv.QUOTE_NONE):
            if r['status'] == 'verified':
                lex.setdefault(r['form'], {}).setdefault(r['source'], r)
                words.update(re.split(r'[\s\-]+', r['form']))
    by_skel = collections.defaultdict(list)
    for f in lex:
        if not re.search(r'[\s\-]', f):
            by_skel[skeleton(f)].append(f)

    nd = os.path.join(ROOT, 'normalizer')
    passes = [build_pattern(load_map(os.path.join(nd, m), m, quiet=True))
              for m in ('era_map.tsv', 'imla_loan_map.tsv')]

    files = sorted(glob.glob(os.path.join(a.lists, '*_headwords.tsv')))
    if not files:
        sys.exit(f'ERROR: no *_headwords.tsv in {a.lists}')
    out, seen = [], set()
    for path in files:
        with open(path, encoding='utf-8') as fh:
            for r in csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE):
                w = re.sub(r'[\d¹²³⁴⁵]+', '', unicodedata.normalize('NFC', r['entry'])).strip(' _-')
                if w in seen or w in words or len(w) < 4 or re.search(r'[^\u0620-\u06ff]', w):
                    continue
                seen.add(w)
                got = process_text(w, passes, Report())
                if got in words:
                    continue
                hits = [f for f in by_skel[skeleton(w)] if reformed(w, f) or reformed(got, f)]
                hits = [f for f in hits if '2009' in lex[f]] or hits
                for f in hits:
                    ev = lex[f].get('2009') or lex[f]['2011']
                    out.append([w, f, r['row_id'], r['source_page'], ev['source'], ev['row_id'], ev['scan'], ''])
    with open(a.out, 'w', encoding='utf-8-sig', newline='') as fh:
        c = csv.writer(fh)
        c.writerow(['old', 'new', 'row_1990s', 'scan_1990s', 'attested_in', 'row_id', 'scan', 'verdict'])
        c.writerows(out)
    print(f'{len(out)} candidates -> {a.out}')


if __name__ == '__main__':
    main()
