import importlib.util
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location('audit', Path(__file__).parents[1]/'tools'/'audit.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

class AuditTests(unittest.TestCase):
    def report(self, findings=(), **updates):
        return {'schema':1,'checks':audit.CHECKS,'pages':[dict({'route':1,'route_key':'abc','width':390,'height':844,'direction':'rtl','theme':'light','status':'scanned','findings':list(findings)},**updates)]}
    def test_local(self):
        for url in ['http://localhost:8000','http://127.0.0.1:8000','http://[::1]:8000']:
            self.assertTrue(audit.local_url(url))
        for url in ['https://example.com','file:///etc/passwd','http://localhost.evil.test','http://foo@localhost','http://192.168.0.1']:
            self.assertFalse(audit.local_url(url))
    def test_new(self):
        issue={'check':'missing-name','node':'body/button:1'}
        self.assertEqual(len(audit.compare(self.report(),self.report([issue]))['new']),1)
    def test_cleared(self):
        issue={'check':'missing-name','node':'body/button:1'}
        self.assertEqual(len(audit.compare(self.report([issue]),self.report())['cleared']),1)
    def test_scope(self):
        with self.assertRaises(ValueError): audit.compare(self.report(),self.report(width=1280))
        with self.assertRaises(ValueError): audit.compare(self.report(),self.report(route_key='other'))
    def test_incomplete(self):
        with self.assertRaises(ValueError): audit.compare(self.report(),self.report(status='error'))

if __name__=='__main__': unittest.main()
