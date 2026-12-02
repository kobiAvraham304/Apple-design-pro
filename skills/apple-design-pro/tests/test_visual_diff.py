import importlib.util,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('vd',Path(__file__).parents[1]/'tools/visual_diff.py'); v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
class DiffTests(unittest.TestCase):
    def setUp(self):
        try: from PIL import Image
        except ImportError: self.skipTest('Pillow missing')
        self.Image=Image;self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name);self.a=self.p/'a.png';self.b=self.p/'b.png';Image.new('RGB',(2,2),'black').save(self.a); im=Image.new('RGB',(2,2),'black');im.putpixel((0,0),(100,0,0));im.save(self.b)
    def test_pixel(self):
        r=v.compare(self.a,self.b,out=self.p/'diff.png');self.assertEqual(r['changed_pixels'],1);self.assertEqual(r['changed_fraction'],.25)
    def test_threshold(self): self.assertEqual(v.compare(self.a,self.b,100)['changed_pixels'],0)
    def test_dimensions(self):
        self.Image.new('RGB',(3,2)).save(self.b);self.assertRaises(ValueError,v.compare,self.a,self.b)
    def test_overwrite(self): self.assertRaises(ValueError,v.compare,self.a,self.b,16,self.a)
