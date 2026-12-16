"""Reproduce the locked feline cohort from VetXRay v3 metadata."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


class Cohort:
    def __init__(self, tags, folds):
        self.records = defaultdict(list)
        self.selected = {}
        for path, checksum in [(tags, '34c6faf77e0690f3674825a6cd4734c5'),
                               (folds, '0a1e3e5d63a7d26943bb14575d773f92')]:
            if hashlib.md5(path.read_bytes()).hexdigest() != checksum:
                raise ValueError(f'Unexpected metadata version: {path.name}')
        with ZipFile(tags) as archive:
            sheet = ElementTree.fromstring(archive.read('xl/worksheets/sheet1.xml'))
        rows = []
        for row in sheet.findall('.//{*}row')[1:]:
            fields = [''] * 6
            for cell in row:
                fields[ord(cell.get('r')[0])-65] = ''.join(cell.itertext()).strip()
            rows.append(fields)
        with folds.open(encoding='utf-8-sig') as stream:
            index = list(csv.DictReader(stream))
        names = Counter(row[0] for row in rows)
        excluded = {r['PatientID'].strip() for r in index if names[r['FileName']] > 1}
        for (name, breed, species, view, quality, labels), item in zip(rows, index, strict=True):
            if name != item['FileName']:
                raise ValueError('Metadata alignment')
            pid = item['PatientID'].strip()
            if pid and pid not in excluded:
                self.records[pid].append((name, breed, species, view, quality,
                                          tuple(sorted(x.strip() for x in labels.split('|')))))
        self.pairs = {}
        for pid, group in self.records.items():
            if {r[2] for r in group} != {'Cat'} or len({r[1] for r in group}) != 1:
                continue
            usable = [r for r in group if r[4] == 'correct' and self.label(r)]
            ll = [r for r in usable if r[3] == 'LL']
            front = [r for r in usable if r[3] in ('DV', 'VD')]
            if len(ll) == len(front) == 1 and (
                    len(group) == 2 or len({self.label(r) for r in group} - {None}) == 1):
                self.pairs[pid] = (ll[0], front[0])

    @staticmethod
    def label(r):
        if 'exclude' in r[-1] or not r[-1][0]:
            return None
        if 'pleural_effusion' in r[-1]:
            return 'P'
        return 'N2' if 'no_finding' in r[-1] else 'N1'

    @staticmethod
    def key(pid):
        return hashlib.sha256(('6816|' + pid).encode()).hexdigest()[:12]

    def group(self, pid):
        return min(map(self.label, self.pairs[pid]), key=['P', 'N1', 'N2'].index)

    def concordant(self, pid):
        return len(set(map(self.label, self.pairs[pid]))) == 1

    def priority(self, pid):
        group = self.group(pid)
        if group == 'P':
            return self.concordant(pid), self.key(pid)
        if group == 'N1':
            alveolar = any('alveolar_pattern' in r[-1] for r in self.pairs[pid])
            return not alveolar, not self.concordant(pid), self.key(pid)
        return self.key(pid)

    def select(self):
        for group in ['P', 'N1', 'N2']:
            for view, n in [('DV', 15), ('VD', 5)]:
                pool = [p for p, pair in self.pairs.items()
                        if pair[1][3] == view and self.group(p) == group]
                pilot = sorted([p for p in pool if len(self.records[p]) == 2], key=self.priority)[:n]
                technical = sorted([p for p in pool if p not in pilot and self.concordant(p)],
                                   key=lambda p: (len(self.records[p]) == 2, self.key(p)))[:2]
                if len(pilot) != n or len(technical) != 2:
                    raise ValueError('Insufficient stratum')
                self.selected.update(dict.fromkeys(pilot, 'pilot'))
                self.selected.update(dict.fromkeys(technical, 'technical'))
        if len(set(map(self.key, self.pairs))) != 199 or len(self.pairs) != 199:
            raise ValueError('Candidate count or key collision')

    def save(self, out):
        out.mkdir(parents=True, exist_ok=True)
        keys, lookup, blind = [], [], []
        for p in sorted(self.pairs, key=self.key):
            pair = self.pairs[p]
            names = [r[0] for r in pair]
            key, split = self.key(p), self.selected.get(p, 'reserve')
            keys.append([key, split, p, *names, pair[1][3], len(self.records[p]), self.group(p),
                         *['|'.join(r[-1]) for r in pair], 'pending', 'pending'])
            for r in self.records[p]:
                lookup.append([key, split, r[0], int(r[0] in names), r[3], r[4]])
            if p in self.selected:
                blind.append(dict(pair_key=key, split=split, species='Cat',
                                  views=['LL', pair[1][3]], session_verified=False))
        for name, fields, rows in [
            ('pair_keys', 'pair_key split source_patient_id ll_file frontal_file frontal_projection records_for_id class ll_tags frontal_tags dicom_session_check expert_review', keys),
            ('dicom_lookup', 'pair_key split file_name selected_for_pair projection quality', lookup)]:
            with (out / (name+'.csv')).open('w', encoding='utf-8-sig', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(fields.split())
                writer.writerows(rows)
        with (out / 'blind_index.jsonl').open('w') as f:
            for row in blind:
                print(json.dumps(row, separators=(',', ':')), file=f)
        print(len(keys), 'candidates,', Counter(self.selected.values()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('tags', type=Path)
    parser.add_argument('folds', type=Path)
    parser.add_argument('--out', type=Path, default=Path('private'))
    args = parser.parse_args()
    cohort = Cohort(args.tags, args.folds)
    cohort.select()
    cohort.save(args.out)
