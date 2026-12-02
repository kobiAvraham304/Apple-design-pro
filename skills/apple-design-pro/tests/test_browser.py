import importlib.util
import os
import unittest
from pathlib import Path
ROOT=Path(__file__).parents[1]
spec=importlib.util.spec_from_file_location('audit', ROOT/'tools'/'audit.py')
audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)

class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try: from playwright.sync_api import sync_playwright
        except ImportError: raise unittest.SkipTest('Playwright not installed')
        cls.p=sync_playwright().start()
        try: cls.browser=cls.p.chromium.launch(executable_path=os.environ.get('ADP_CHROMIUM'))
        except Exception:
            cls.p.stop(); raise unittest.SkipTest('Chromium unavailable')
        assets=ROOT/'assets'
        cls.demo=(assets/'demo.html').read_text(encoding='utf-8').replace('<link rel="stylesheet" href="components.css">','<style>'+(assets/'components.css').read_text(encoding='utf-8')+'</style>')
    @classmethod
    def tearDownClass(cls): cls.browser.close(); cls.p.stop()
    def page(self,width=390,theme='light'):
        page=self.browser.new_page(viewport={'width':width,'height':844},has_touch=width<768,is_mobile=width<768,color_scheme=theme)
        self.addCleanup(page.close); return page
    def test_eight_layouts(self):
        for theme in ('light','dark'):
            for width in (320,390,768,1280):
                with self.subTest(theme=theme,width=width):
                    page=self.page(width,theme); page.set_content(self.demo)
                    result=page.evaluate(audit.COLLECT)
                    self.assertEqual(result['direction'],'rtl'); self.assertEqual(result['findings'],[])
    def test_seeded_findings(self):
        page=self.page(); page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1"><button style="width:20px;height:20px"></button><img style="width:30px;height:30px"><div style="width:1800px">x</div>')
        self.assertEqual({x['check'] for x in page.evaluate(audit.COLLECT)['findings']},set(audit.CHECKS))
    def test_dialog(self):
        page=self.page(); page.set_content(self.demo); page.locator('#open').click()
        self.assertTrue(page.locator('#settings').is_visible()); page.locator('#name').fill('בדיקה'); page.get_by_role('button',name='שמירה מקומית').click()
        page.wait_for_function("document.getElementById('status').textContent.includes('בדיקה')")
        self.assertTrue(page.locator('#open').evaluate('(el)=>el===document.activeElement')); page.locator('#open').click(); page.keyboard.press('Escape'); page.locator('#settings').wait_for(state='hidden')

if __name__=='__main__': unittest.main()
