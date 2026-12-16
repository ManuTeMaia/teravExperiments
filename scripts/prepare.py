"""Inspect selected studies in ZIPs without unpacking the dataset."""
import argparse
import csv
import hashlib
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


class Study:
    def __init__(self, rows, index, patient):
        import pydicom
        self.selected = {}
        self.audit = []
        for row in rows:
            d = pydicom.dcmread(io.BytesIO(index.read(row['file_name'])))
            if str(d.PatientID).strip() != patient or not d.StudyInstanceUID:
                raise ValueError('Patient or study identifier mismatch')
            self.audit.append([str(getattr(d, k, '')) for k in
                               ('StudyInstanceUID', 'StudyDate', 'StudyTime', 'AcquisitionTime',
                                'ViewPosition', 'SOPInstanceUID', 'BurnedInAnnotation')])
            if row['selected_for_pair'] == '1':
                self.selected[row['projection']] = d
        self.validate(self.audit)

    @staticmethod
    def validate(rows):
        if len({r[0] for r in rows}) != 1 or len({r[1] for r in rows if r[1]}) > 1:
            raise ValueError('Ambiguous session')
        if len({r[5] for r in rows if r[5]}) != len(rows):
            raise ValueError('Missing or repeated SOPInstanceUID')

    def export(self, item, folder):
        import numpy as np
        from PIL import Image
        from pydicom.pixels import apply_modality_lut
        hashes = []
        for view in item['views']:
            d = self.selected[view]
            if d.PhotometricInterpretation not in ('MONOCHROME1', 'MONOCHROME2'):
                raise ValueError('Unsupported photometric interpretation')
            x = apply_modality_lut(d.pixel_array, d).astype(float)
            low, high = np.percentile(x, (2, 98))
            if x.ndim != 2 or not high > low:
                raise ValueError('Invalid frame')
            y = np.clip((x-low)/(high-low), 0, 1)
            if d.PhotometricInterpretation == 'MONOCHROME1':
                y = 1-y
            buffer = io.BytesIO()
            Image.fromarray(np.rint(y*255).astype('uint8')).save(buffer, format='PNG')
            blob = buffer.getvalue()
            digest = hashlib.sha256(blob).hexdigest()
            (folder / (digest+'.png')).write_bytes(blob)
            hashes.append(digest)
        return hashes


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
    folder = root / 'images'
    folder.mkdir(exist_ok=True)
    pending = []
    for line in (root / 'blind_index.jsonl').read_text().splitlines():
        item = json.loads(line)
        if item['split'] != args.split:
            continue
        k = item['pair_key']
        study = Study([r for r in lookup if r['pair_key'] == k], index, patients[k])
        item['hashes'] = study.export(item, folder)
        pending.append(dict(**item, audit=study.audit, approved=False))
    with (root / (args.split+'.review.jsonl')).open('x') as f:
        for item in pending:
            print(json.dumps(item), file=f)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archives', type=Path)
    parser.add_argument('--root', type=Path, default=Path('private'))
    parser.add_argument('--split', choices=['technical', 'pilot'], default='technical')
    parser.add_argument('--inventory', action='store_true')
    prepare(parser.parse_args())
