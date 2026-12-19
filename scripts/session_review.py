"""Local review only. Never expose the source identifiers to the viewer."""
from datetime import datetime
import hashlib
import json
import re
from pathlib import Path


class SessionAudit:
    def __init__(self, patient, rows, datasets, sop_counts):
        self.reasons = []
        self.extra_warnings = []
        self.frames = []
        self.state = 'verified'
        self.times = []
        for row, ds in zip(rows, datasets, strict=True):
            self.inspect(patient, row, ds, sop_counts)
        pair = [f for f in self.frames if f['selected']]
        if len(pair) != 2:
            raise ValueError('Expected exactly two selected frames')
        for reason in self.discrepancies(pair):
            self.flag(reason)
        for extra in self.frames:
            if not extra['selected']:
                for selected in pair:
                    for reason in self.discrepancies([selected, extra]):
                        self.warn(reason)
        self.origin = min(self.times, default=None)
        ac = [f['acquired'] for f in pair]
        self.gap_seconds = int(abs((ac[1]-ac[0]).total_seconds())) if all(ac) else None

    @staticmethod
    def discrepancies(frames):
        if len({f['study'] for f in frames}) > 1:
            yield 'different_studies'
        for field in ('study_time', 'acquired'):
            times = [f[field] for f in frames if f[field]]
            if len({t.date() for t in times}) > 1:
                yield 'different_dates'
            if times and (max(times)-min(times)).total_seconds() >= 900:
                yield 'time_gap'

    def warn(self, reason):
        if reason not in self.extra_warnings:
            self.extra_warnings.append(reason)

    def flag(self, reason, reject=False):
        if reason not in self.reasons:
            self.reasons.append(reason)
        if reject or self.state != 'rejected':
            self.state = 'rejected' if reject else 'requires_review'

    @staticmethod
    def timestamp(date, time):
        value = str(time or '').split('.')[0]
        if not re.fullmatch(r'\d{8}', str(date)) or not re.fullmatch(r'\d{6}', value):
            return None
        try:
            return datetime.strptime(str(date)+value, '%Y%m%d%H%M%S')
        except ValueError:
            return None

    def inspect(self, patient, row, ds, counts):
        # Patient and SOP integrity remain mandatory for every displayed frame.
        note = self.flag if row['selected_for_pair'] == '1' else self.warn
        pid = str(ds.get('PatientID') or '').strip()
        if not pid:
            self.flag('missing_patient')
        elif pid != patient:
            self.flag('patient_mismatch', True)
        sop = str(ds.get('SOPInstanceUID') or '')
        if not sop or counts[sop] != 1:
            self.flag('invalid_or_duplicate_sop', True)
        study = str(ds.get('StudyInstanceUID') or '')
        if not study:
            note('missing_study')
        date = ds.get('StudyDate')
        st = self.timestamp(date, ds.get('StudyTime'))
        ac = self.timestamp(ds.get('AcquisitionDate') or date, ds.get('AcquisitionTime'))
        if not st or not ac:
            note('missing_time')
        if st and ac and abs((ac-st).total_seconds()) >= 900:
            note('clock_discrepancy')
        self.times.extend(t for t in (st, ac) if t)
        view = str(ds.get('ViewPosition') or '').strip().upper()
        if view and view != row['projection']:
            note('check_view')
        self.frames.append(dict(study=study, study_time=st, acquired=ac, view=view,
                                projection=row['projection'], selected=row['selected_for_pair']=='1',
                                annotation=str(ds.get('BurnedInAnnotation') or 'unknown')))

    def timeline(self):
        codes = {}
        for f in self.frames:
            def offset(t):
                return int((t-self.origin).total_seconds()) if t else None
            yield dict(series=codes.setdefault(f['study'], len(codes)+1) if f['study'] else None,
                       study=offset(f['study_time']), acquisition=offset(f['acquired']),
                       view=f['projection'], selected=f['selected'], annotation=f['annotation'],
                       view_confirmed=bool(f['view'] and f['view']==f['projection']))


class ReviewSet:
    def __init__(self, root, split):
        self.directory = root / ('expert-' + split)
        self.directory.mkdir(mode=0o700)
        self.cases = []
        self.files = []
        self.digests = []

    def render(self, dataset):
        from PIL import Image
        import numpy as np
        from pydicom.pixels import apply_modality_lut
        if dataset.PhotometricInterpretation not in ('MONOCHROME1','MONOCHROME2'):
            raise ValueError('Unsupported photometric interpretation')
        x = apply_modality_lut(dataset.pixel_array, dataset).astype(float)
        low, high = np.percentile(x, (2,98))
        if x.ndim != 2 or not high > low:
            raise ValueError('Invalid frame')
        files = []
        for left, right, scale, dtype in [(low,high,255,'uint8'),(x.min(),x.max(),65535,'uint16')]:
            y = np.clip((x-left)/(right-left),0,1)
            if dataset.PhotometricInterpretation == 'MONOCHROME1':
                y = 1-y
            path = self.directory / ('frame-%04d.png' % (len(self.files)+1))
            Image.fromarray(np.rint(y*scale).astype(dtype)).save(path, compress_level=2)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            self.files.append(path)
            self.digests.append(digest)
            files.append((path.name, digest))
        return files, [float(low),float(high)]

    def add(self, item, audit, datasets):
        frames = []
        hashes = {}
        if audit.state != 'rejected':
            for frame, dataset in zip(audit.timeline(), datasets, strict=True):
                files, window = self.render(dataset)
                frame.update(image=files[0][0], full=files[1][0], window=window)
                frames.append(frame)
                if frame['selected']:
                    hashes[frame['view']] = files[0][1]
        frames.sort(key=lambda f:(not f['selected'], f['view']!='LL'))
        code = 'Case-%03d' % (len(self.cases)+1)
        status = dict(reasons=audit.reasons, extra_warnings=audit.extra_warnings,
                      gap_seconds=audit.gap_seconds)
        self.cases.append(dict(code=code, frames=frames, state=audit.state, **status))
        item.update(code=code, session_status=audit.state, initial_status=audit.state,
                    **status, session_verified=False, approved=False,
                    decision=None, hashes=[hashes[v] for v in item['views']] if hashes else [])

    def save(self, split):
        version = hashlib.sha256(json.dumps([self.cases,self.digests], sort_keys=True).encode()).hexdigest()
        data = json.dumps(dict(split=split, cases=self.cases, version=version),ensure_ascii=True).replace('<',r'\u003c')
        template = Path(__file__).with_name('viewer.html').read_text()
        if template.count('/*DATA*/') != 1:
            raise ValueError('Invalid viewer template')
        (self.directory/'index.html').write_text(template.replace('/*DATA*/',data))
        return version
