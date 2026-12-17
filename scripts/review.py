"""Import a local review into a pending manifest. No network or automatic approval."""
import argparse
from datetime import datetime
from pathlib import Path
import hashlib
import json


class ReviewImport:
    def __init__(self, root, split):
        self.folder = root / ('expert-'+split)
        self.root = root
        self.split = split
        self.audit = [json.loads(s) for s in (root/(split+'.audit.jsonl')).read_text().splitlines()]

    @staticmethod
    def decision(item, answer):
        if item['initial_status'] == 'rejected':
            raise ValueError('Blocked by identifiers')
        if answer.get('session') != 'verified' or any(
                answer.get(k) is not True for k in ('quality','privacy','views')):
            raise ValueError('Session, quality, privacy and views must be confirmed')
        if not all(isinstance(answer.get(k),str) and answer[k].strip()
                   for k in ('author','date','reason','finding')):
            raise ValueError('Incomplete expert decision')
        if datetime.fromisoformat(answer['date'].replace('Z','+00:00')).tzinfo is None:
            raise ValueError('Missing timezone')
        return dict(item, decision=answer, session_verified=True, session_status='verified',
                    approved=False)

    def stage(self, report):
        if report['split'] != self.split or not self.audit or any(
                r['version'] != report['version'] for r in self.audit):
            raise ValueError('Wrong dataset version')
        if set(report['answers']) != {r['code'] for r in self.audit}:
            raise ValueError('Incomplete review')
        pending = [self.decision(r,report['answers'][r['code']]) for r in self.audit]
        dest = self.root / (self.split+'.review.jsonl')
        if dest.exists():
            raise FileExistsError(dest)
        wanted = [h for r in pending for h in r['hashes']]
        if len(set(wanted)) != 2*len(pending) or len(wanted) != len(set(wanted)):
            raise ValueError('Missing or repeated images')
        images = self.root/'images'
        images.mkdir(exist_ok=True,mode=0o700)
        missing = set(wanted)
        for path in self.folder.glob('frame-*.png'):
            blob = path.read_bytes()
            digest = hashlib.sha256(blob).hexdigest()
            if digest in missing:
                target = images/(digest+'.png')
                if target.exists():
                    if target.read_bytes()!=blob:
                        raise ValueError('Conflicting image')
                else:
                    with target.open('xb') as f:
                        f.write(blob)
                missing.remove(digest)
        if missing:
            raise ValueError('Missing or modified image')
        with dest.open('x') as f:
            for item in pending:
                print(json.dumps(item,ensure_ascii=False),file=f)
        print('Pending independent label review:', len(pending))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('report',type=Path)
    parser.add_argument('--split',choices=['technical','pilot'],required=True)
    args=parser.parse_args()
    ReviewImport(Path('private'),args.split).stage(json.loads(args.report.read_text()))
