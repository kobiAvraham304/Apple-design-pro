import os,unittest
from pathlib import Path
ROOT=Path(__file__).parents[1];DIR=ROOT/'assets/diversity'
if not DIR.exists(): DIR=ROOT/'examples/diversity'
class DiversityBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try: from playwright.sync_api import sync_playwright
        except ImportError: raise unittest.SkipTest('Playwright unavailable')
        cls.p=sync_playwright().start()
        try: cls.browser=cls.p.chromium.launch(executable_path=os.environ.get('ADP_CHROMIUM') or None,args=['--no-sandbox'])
        except Exception as e:
            cls.p.stop();raise unittest.SkipTest('Chromium unavailable: '+str(e).splitlines()[0])
    @classmethod
    def tearDownClass(cls): cls.browser.close();cls.p.stop()
    def test_interactive(self):
        for k in 'abc':
            for width in (320,390,768,1280):
                with self.subTest(k=k,width=width):
                    page=self.browser.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                    try:
                        page.set_content((DIR/f'concept-{k}.html').read_text());self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'));self.assertEqual(page.locator('#count').inner_text(),'3');page.locator('#all').click();self.assertEqual(page.locator('button[data-id]').count(),4);page.locator('button[data-id="2"]').click();page.locator('#resolve').click();self.assertEqual(page.locator('#count').inner_text(),'2');self.assertTrue(page.locator('#undo').evaluate('(e)=>e===document.activeElement'));page.locator('#undo').click();self.assertEqual(page.locator('#count').inner_text(),'3');page.locator('#open').click();self.assertEqual(page.locator('button[data-id]').count(),3);self.assertEqual(errors,[])
                        if width<=700:
                            page.locator('#jump').click();self.assertTrue(page.locator('#selected').evaluate('(e)=>e===document.activeElement'))
                        if k=='c': self.assertEqual(page.locator('html').get_attribute('dir'),'rtl')
                    finally:page.close()
    def test_static(self):
        for name in ('employee','finance','consumer','commerce','marketing','ai','management','education','experimental'):
            for width in (320,390,768,1280):
                with self.subTest(name=name,width=width):
                    page=self.browser.new_page(viewport={'width':width,'height':900})
                    try:page.set_content((DIR/f'{name}.html').read_text());self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'));self.assertTrue(page.locator('h1').is_visible())
                    finally:page.close()
if __name__=='__main__':unittest.main()
