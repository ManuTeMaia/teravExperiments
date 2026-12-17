from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

from scripts.evaluate import Evaluation
from scripts.prepare import ArchiveIndex
from scripts.session_review import SessionAudit
from scripts.review import ReviewImport


class TestImaging(TestCase):
    def test_inventory(self):
        with TemporaryDirectory() as folder:
            for i in range(2):
                with ZipFile(Path(folder)/f'{i}.zip', 'w') as z:
                    z.writestr('nested/x.dcm', b'x')
                if not i:
                    self.assertEqual(ArchiveIndex(Path(folder), {'x.dcm'}).read('x.dcm'), b'x')
            with self.assertRaises(ValueError):
                ArchiveIndex(Path(folder), {'x.dcm'})

    def audit(self, **update):
        a = dict(PatientID='p', StudyInstanceUID='s', StudyDate='20261217', StudyTime='010000',
                 AcquisitionTime='010000', SOPInstanceUID='a')
        b = dict(a, SOPInstanceUID='b')
        b.update(update)
        rows = [dict(projection=v, selected_for_pair='1') for v in ['LL','DV']]
        return SessionAudit('p', rows, [a,b], {'a': 2 if b['SOPInstanceUID']=='a' else 1,'b':1})

    def test_session(self):
        self.assertEqual(self.audit().state, 'verified')
        for change in [dict(StudyInstanceUID='other'),dict(StudyDate='20261218'),
                       dict(StudyTime=''),dict(StudyInstanceUID=''),dict(ViewPosition='LL'),
                       dict(AcquisitionTime='011500'),dict(PatientID='')]:
            self.assertEqual(self.audit(**change).state,'requires_review')
        for change in [dict(SOPInstanceUID=''),dict(SOPInstanceUID='a'),dict(PatientID='other')]:
            self.assertEqual(self.audit(**change).state,'rejected')

    def test_review(self):
        item = dict(initial_status='requires_review')
        answer = dict(session='verified',author='reviewer',date='2026-12-17T01:00:00Z',
                      reason='records checked',finding='uncertain',views=True,quality=True,privacy=True)
        self.assertFalse(ReviewImport.decision(item, answer)['approved'])
        for change in [dict(privacy=False),dict(reason=' '),dict(session='requires_review')]:
            with self.assertRaises(ValueError):
                ReviewImport.decision(item,dict(answer,**change))
        with self.assertRaises(ValueError):
            ReviewImport.decision(dict(initial_status='rejected'),answer)

    def test_scores(self):
        truth = {'a': 'P', 'b': 'P', 'c': 'N1', 'd': 'N2'}
        config = dict(arms=['R0', 'R1'], pairs=[dict(pair_key=k) for k in truth])
        events = []
        for k, v, state in [('a','R0','uncertain'), ('a','R1','present'),
                            ('c','R1','present'), ('d','R1','not_seen')]:
            call = f'{k}/{v}/text'
            events.extend([dict(kind='start', id=call), dict(kind='done', id=call,
                           usd=.01, ms=4, result=dict(answer=dict(state=state)))])
        r = Evaluation(config, truth, events).report()
        self.assertEqual(r['arms']['R1']['P']['present_rate'], .5)
        self.assertEqual(r['arms']['R0']['P']['coverage'], 0)
        self.assertEqual(r['arms']['R1']['N1']['present_rate'], 1)
        self.assertEqual(r['arms']['R1']['N2']['present_rate'], 0)
        self.assertEqual(r['comparisons']['R1 minus R0']['P']['gained'], 1)
