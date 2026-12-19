"""Read original DICOM headers again and write a separate, non-approving audit."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
import os
from pathlib import Path
from zipfile import ZipFile

import pydicom
from scripts.prepare import ArchiveIndex
from scripts.session_review import SessionAudit


class SessionRecheck:
    def __init__(self, root, archives):
        self.root = root
        self.archives = archives

    def rows(self, name, split):
        with (self.root / name).open(encoding='utf-8-sig') as f:
            return [r for r in csv.DictReader(f) if r['split'] == split]

    def read(self, split):
        patients = {r['pair_key']:r['source_patient_id'] for r in self.rows('pair_keys.csv', split)}
        rows = self.rows('dicom_lookup.csv', split)
        folder = self.root / ('expert-' + split)
        old = [json.loads(s) for s in (self.root / (split+'.audit.jsonl')).read_text().splitlines()]
        text = (folder/'index.html').read_text().split('const data=',1)[1]
        data = json.JSONDecoder().raw_decode(text)[0]
        wanted = {r['file_name'] for r in rows}
        index = ArchiveIndex(self.archives, wanted)
        if wanted != index.files.keys() or len(wanted)!=len(rows) or data['split']!=split:
            raise ValueError('Source mismatch')
        headers = {}
        for name, (path, member) in index.files.items():
            with ZipFile(path) as z, z.open(member) as f:
                headers[name] = pydicom.dcmread(f, stop_before_pixels=True)
        counts = Counter(str(ds.get('SOPInstanceUID') or '') for ds in headers.values())
        for item, case in zip(old, data['cases'], strict=True):
            if item['version']!=data['version'] or case['code']!=item['code']:
                raise ValueError('Wrong gallery version')
            key = item['pair_key']
            group = [r for r in rows if r['pair_key']==key]
            audit = SessionAudit(patients[key], group, [headers[r['file_name']] for r in group], counts)
            frames = sorted(audit.timeline(),key=lambda f:(not f['selected'],f['view']!='LL'))
            for frame, saved in zip(frames, case['frames'], strict=True):
                if any(saved[k]!=v for k,v in frame.items()):
                    raise ValueError('Timeline mismatch')
            hashes = [sha256((folder/f['image']).read_bytes()).hexdigest()
                      for f in case['frames'] if f['selected']]
            if hashes != item['hashes']:
                raise ValueError('Image mismatch')
            yield dict(code=item['code'], previous=item['initial_status'], state=audit.state,
                       reasons=audit.reasons, extra_warnings=audit.extra_warnings,
                       gap_seconds=audit.gap_seconds, version=data['version'],
                       images=[f['image'] for f in case['frames'] if f['selected']])

    def save(self, dest):
        groups = {s:list(self.read(s)) for s in ('technical','pilot')}
        dest.mkdir(mode=0o700,parents=True,exist_ok=False)
        report = ['# Сверка сеансов VetXRay', '',
                  'Проверены исходные заголовки DICOM, временные шкалы и SHA-256 выбранных PNG. '
                  'Время между кадрами указано в минутах и секундах. '
                  'Дополнительные кадры показаны справочно. Техническая проверка не даёт экспертного допуска.',
                  '', 'different_studies — разные Study UID, different_dates — разные даты, time_gap — интервал от 15 минут.']
        for split, records in groups.items():
            print(split, Counter(r['state'] for r in records), Counter(tuple(r['reasons']) for r in records))
            relative = Path(os.path.relpath(self.root/('expert-'+split),dest)).as_posix()
            report += ['', '## '+split,'','|Пара|Интервал|Было|Стало|Причины по паре|Доп. кадры|Снимки|',
                       '|---|---|---|---|---|---|---|']
            with (dest/(split+'.jsonl')).open('x') as out:
                for r in records:
                    print(json.dumps(r),file=out)
                    gap = r['gap_seconds']
                    links = ' · '.join(f'[Кадр {i}]({relative}/{f})' for i,f in enumerate(r['images'],1))
                    report.append('|'+'|'.join([r['code'],'%d:%02d'%divmod(gap,60) if gap is not None else '?',
                                                r['previous'],r['state'],', '.join(r['reasons']) or '—',
                                                ', '.join(r['extra_warnings']) or '—',links])+'|')
        (dest/'sessions.md').write_text('\n'.join(report)+'\n')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description='Run with python -m scripts.recheck_sessions')
    parser.add_argument('archives', type=Path)
    parser.add_argument('--root', type=Path, default=Path('private'))
    parser.add_argument('--out', type=Path, default=Path('private/session-v2'))
    args = parser.parse_args()
    SessionRecheck(args.root,args.archives).save(args.out)
