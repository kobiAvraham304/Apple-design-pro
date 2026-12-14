import copy, json, unittest
from pathlib import Path
from check_scroll_score import validate
ROOT=Path(__file__).resolve().parents[1]
class ScoreTests(unittest.TestCase):
    def setUp(self): self.plan=json.loads((ROOT/'templates/scroll-score.json').read_text())
    def test_valid(self): self.assertEqual(validate(self.plan)['status'],'pass')
    def test_task_first(self):
        self.plan['surface']='checkout'; self.assertEqual(validate(self.plan)['status'],'fail')
    def test_forbidden_device(self):
        self.plan['beats'][1]['device']='pin'; self.assertEqual(validate(self.plan)['status'],'fail')
    def test_duplicate(self):
        self.plan['beats'][1]['id']='opening'; self.assertEqual(validate(self.plan)['status'],'fail')
    def test_peak(self):
        self.plan['peak']='unknown'; self.assertEqual(validate(self.plan)['status'],'fail')
    def test_missing_fallback(self):
        del self.plan['beats'][0]['fallback']; self.assertRaises(ValueError,validate,self.plan)
    def test_span(self):
        self.plan['beats'][0]['span']=float('nan'); self.assertRaises(ValueError,validate,self.plan)
    def test_short_page(self): self.assertFalse(validate(self.plan)['warnings'])
    def test_repeat_feeling(self):
        self.plan['beats'][1]['feeling']='curiosity'; self.assertTrue(validate(self.plan)['warnings'])
    def test_static_task(self):
        self.plan.update(surface='operate',grammar='static'); self.plan['beats'][1]['device']='flow'; self.assertEqual(validate(self.plan)['status'],'pass')
    def test_worldflight_exclusive(self):
        self.plan['grammar']='continuous-world'; self.assertEqual(validate(self.plan)['status'],'fail')
    def test_unknown_device(self):
        self.plan['beats'][0]['device']='unknown'; self.assertRaises(ValueError,validate,self.plan)
if __name__=='__main__': unittest.main()
