import importlib.util,unittest,copy
from pathlib import Path
spec=importlib.util.spec_from_file_location('bench',Path(__file__).parents[1]/'tools/benchmark.py'); b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
class BenchmarkTests(unittest.TestCase):
    def fixture(self):
        return {'schema':1,'arms':['baseline','skill'],'rater_type':'model-heuristic','ratings':[{'task':'x','run':'1','rater':'test','arm':a,'scores':{k:v for k in b.WEIGHTS},'evidence':{k:'synthetic fixture' for k in b.WEIGHTS},'blocker':a=='baseline'} for a,v in [('baseline',2),('skill',3)]]}
    def test_delta(self):
        r=b.summarize(self.fixture());self.assertEqual(r['mean_by_arm'],{'baseline':50,'skill':75});self.assertEqual(r['delta_by_task']['x']['skill'],25);self.assertEqual(r['blocker_records']['baseline'],1)
    def test_unpaired(self):
        d=self.fixture();d['ratings'].pop();self.assertRaises(ValueError,b.summarize,d)
    def test_duplicate(self):
        d=self.fixture();d['ratings'].append(copy.deepcopy(d['ratings'][0]));self.assertRaises(ValueError,b.summarize,d)
    def test_no_evidence(self):
        d=self.fixture();d['ratings'][0]['evidence']['motion']='';self.assertRaises(ValueError,b.summarize,d)
    def test_boolean_score(self):
        d=self.fixture();d['ratings'][0]['scores']['motion']=True;self.assertRaises(ValueError,b.summarize,d)
