"""Inspect selected studies in ZIPs without unpacking the dataset."""
import argparse
import csv
from collections import Counter
if __package__:
    from .session_review import SessionAudit, ReviewSet
else:
    from session_review import SessionAudit, ReviewSet
import io
import json
from pathlib import Path
from zipfile import ZipFile


class ArchiveIndex:
    def __init__(self, folder, wanted):
        self.files = {}
        for path in sorted(folder.rglob('*')):
            if path.suffix.lower() != '.zip':
                continue
            with ZipFile(path) as archive:
                for member in archive.namelist():
                    name = Path(member).name
                    if name in wanted:
                        if name in self.files:
                            raise ValueError('Duplicate DICOM in archives')
                        self.files[name] = (path, member)

    def read(self, name):
        path, member = self.files[name]
        with ZipFile(path) as archive:
            if archive.getinfo(member).file_size > 256 * 1024**2:
                raise ValueError('Oversized DICOM')
            return archive.read(member)


def prepare(args):
    root = args.root
    def rows(name):
        with (root / name).open(encoding='utf-8-sig') as f:
            return [r for r in csv.DictReader(f) if r['split'] == args.split]
    lookup = rows('dicom_lookup.csv')
    patients = {r['pair_key']: r['source_patient_id'] for r in rows('pair_keys.csv')}
    wanted = {r['file_name'] for r in lookup}
    index = ArchiveIndex(args.archives, wanted)
    print(len(index.files), '/', len(wanted), 'DICOM files found')
    if args.inventory:
        return
    if not wanted or wanted != index.files.keys():
        raise ValueError('Incomplete inventory')
    import pydicom
    target = root / (args.split+'.audit.jsonl')
    if target.exists():
        raise FileExistsError(target)
    items = [json.loads(line) for line in (root/'blind_index.jsonl').read_text().splitlines()]
    items = [i for i in items if i['split']==args.split]
    if len(items)!=len(patients) or set(patients)!={i['pair_key'] for i in items}:
        raise ValueError('Frozen selection mismatch')
    headers = {}
    for name, (path, member) in index.files.items():
        with ZipFile(path) as z, z.open(member) as f:
            headers[name] = pydicom.dcmread(f, stop_before_pixels=True)
    counts = Counter(str(d.get('SOPInstanceUID') or '') for d in headers.values())
    gallery = ReviewSet(root,args.split)
    for item in items:
        k = item['pair_key']
        group = [r for r in lookup if r['pair_key']==k]
        if sorted(r['projection'] for r in group if r['selected_for_pair']=='1')!=sorted(item['views']):
            raise ValueError('Selection mismatch')
        audit = SessionAudit(patients[k],group,[headers[r['file_name']] for r in group],counts)
        datasets = (pydicom.dcmread(io.BytesIO(index.read(r['file_name']))) for r in group)
        gallery.add(item,audit,datasets)
    version = gallery.save(args.split)
    with target.open('x') as f:
        for item in items:
            item["version"] = version
            print(json.dumps(item),file=f)
    print(args.split, Counter(i['session_status'] for i in items), len(gallery.files)//2, 'frames')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archives', type=Path)
    parser.add_argument('--root', type=Path, default=Path('private'))
    parser.add_argument('--split', choices=['technical', 'pilot'], default='technical')
    parser.add_argument('--inventory', action='store_true')
    prepare(parser.parse_args())
