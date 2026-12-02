import importlib.util, json, unittest
from pathlib import Path
root=Path(__file__).parents[1]
spec=importlib.util.spec_from_file_location('dna',root/'tools'/'dna.py'); dna=importlib.util.module_from_spec(spec); spec.loader.exec_module(dna)
class DNA(unittest.TestCase):
    def template(self): return json.loads((root/'assets'/'design-dna.json').read_text())
    def test_valid(self): self.assertEqual(dna.validate(self.template()),[])
    def test_contrast(self):
        d=self.template(); d['tokens']['text']=d['tokens']['surface']; self.assertTrue(any('contrast' in x for x in dna.validate(d)))
    def test_bad_input(self): self.assertTrue(dna.validate([])); self.assertTrue(dna.validate({}))
