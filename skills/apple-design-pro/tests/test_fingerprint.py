import unittest,copy,importlib.util
from pathlib import Path
path=Path(__file__).parents[1]/'tools'/'fingerprint.py'
if not path.exists(): path=Path(__file__).with_name('fingerprint.py')
s=importlib.util.spec_from_file_location('fp',path);f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
def fixture():
 x={'id':'a','product':'one','state':'initial','viewport':'1280','reference':'fixture','evidence':'concept','axes':{k:{'value':'same','basis':'synthetic'} for k in f.AXES}}
 y=copy.deepcopy(x);y['id']='b';return {'schema':1,'fingerprints':[x,y]}
class Fingerprint(unittest.TestCase):
 def test_identical(self): self.assertEqual(f.compare(fixture())['pairs'][0]['descriptor_match_fraction'],1)
 def test_structural(self):
  d=fixture(); a=d['fingerprints'][1]['axes'];
  for k in ('composition','navigation','regions'):a[k]['value']='other'
  self.assertEqual(len(f.compare(d)['pairs'][0]['structural_differences']),3)
 def test_unknown(self):
  d=fixture();d['fingerprints'][1]['axes']={k:None for k in f.AXES};self.assertIsNone(f.compare(d)['pairs'][0]['descriptor_match_fraction'])
 def test_viewport(self):
  d=fixture();d['fingerprints'][1]['viewport']='390';self.assertIsNone(f.compare(d)['pairs'][0]['descriptor_match_fraction'])
 def test_no_basis(self):
  d=fixture();d['fingerprints'][0]['axes']['motion']={'value':'x'};self.assertRaises(ValueError,f.compare,d)
 def test_duplicate(self):
  d=fixture();d['fingerprints'][1]['id']='a';self.assertRaises(ValueError,f.compare,d)
 def test_no_color_axis(self):
  d=fixture();d['fingerprints'][1]['axes']['color']={'value':'x','basis':'fixture'};self.assertRaises(ValueError,f.compare,d)
 def test_case(self):
  d=fixture();d['fingerprints'][1]['axes']['composition']['value']='SAME ';self.assertEqual(f.compare(d)['pairs'][0]['descriptor_match_fraction'],1)
 def test_context(self):
  d=fixture();d['fingerprints'][1]['product']='two';self.assertFalse(f.compare(d)['pairs'][0]['same_product'])
 def test_bad_schema(self):
  d=fixture();d['schema']=True;self.assertRaises(ValueError,f.compare,d)
if __name__=='__main__':unittest.main()
