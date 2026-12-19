from unittest import TestCase
from scripts.session_review import SessionAudit


class TestPairScope(TestCase):
    def audit(self, extra, second=None, selection='101'):
        base = dict(PatientID='p', StudyInstanceUID='s', StudyDate='20261217',
                    StudyTime='010000', AcquisitionTime='010000')
        datasets = [dict(base, SOPInstanceUID=k) for k in 'abc']
        datasets[1].update(extra)
        datasets[2].update(second or {})
        rows = [dict(projection=v, selected_for_pair=s)
                for v, s in zip(['LL', 'LL', 'VD'], selection)]
        return SessionAudit('p', rows, datasets, dict(a=1, b=1, c=1))

    def test_other_visit_is_context_only(self):
        a = self.audit(dict(StudyInstanceUID='other', StudyDate='20261216'),
                       dict(AcquisitionTime='010044'))
        self.assertEqual(a.state, 'verified')
        self.assertEqual(a.reasons, [])
        self.assertCountEqual(a.extra_warnings, ['different_studies','different_dates','time_gap'])
        self.assertEqual(a.gap_seconds, 44)
        self.assertEqual(len(list(a.timeline())), 3)

    def test_pair_flags_survive_extra(self):
        a = self.audit(dict(StudyTime='', ViewPosition='DV'), dict(StudyInstanceUID='other'))
        self.assertEqual(a.state, 'requires_review')
        self.assertEqual(a.reasons, ['different_studies'])
        self.assertIn('missing_time', a.extra_warnings)
        self.assertIn('check_view', a.extra_warnings)
        self.assertEqual(self.audit({}, dict(AcquisitionTime='011459')).state,'verified')
        self.assertIn('time_gap', self.audit({}, dict(AcquisitionTime='011500')).reasons)
        self.assertIsNone(self.audit({}, dict(AcquisitionTime='')).gap_seconds)

    def test_integrity_and_cardinality(self):
        for bad in [dict(PatientID='other'),dict(SOPInstanceUID='')]:
            self.assertEqual(self.audit(bad).state, 'rejected')
        for selection in ['001','111']:
            with self.assertRaises(ValueError):
                self.audit({}, selection=selection)
