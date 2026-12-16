from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

from scripts.evaluate import Evaluation
from scripts.prepare import ArchiveIndex, Study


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

    def test_ambiguous_study(self):
        row = ['study', 'date', '', '', '', 'sop']
        Study.validate([row])
        for other in [row, ['other', 'date', '', '', '', 'sop2']]:
            with self.assertRaises(ValueError):
                Study.validate([row, other])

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
