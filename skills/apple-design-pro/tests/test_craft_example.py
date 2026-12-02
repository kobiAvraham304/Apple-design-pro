import os,unittest
from pathlib import Path
class CraftExample(unittest.TestCase):
    def test_responsive_and_review(self):
        try: from playwright.sync_api import sync_playwright
        except ImportError: self.skipTest('Playwright missing')
        html=(Path(__file__).parents[1]/'assets/craft-example.html').read_text()
        with sync_playwright() as p:
            try: browser=p.chromium.launch(executable_path=os.environ.get('ADP_CHROMIUM'))
            except Exception: self.skipTest('Chromium unavailable')
            try:
                for theme in ('light','dark'):
                    for width in (320,390,768,1280):
                        with self.subTest(width=width,theme=theme):
                            page=browser.new_page(viewport={'width':width,'height':900},color_scheme=theme)
                            page.set_content(html)
                            self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                            page.get_by_text('Order R-104 · address review').click()
                            page.get_by_role('button',name='Mark reviewed').click()
                            self.assertEqual(page.locator('#progress').get_attribute('aria-valuenow'),'4')
                            self.assertTrue(page.locator('#empty').is_visible())
                            self.assertTrue(page.locator('#filter').evaluate('(e)=>e===document.activeElement'))
                            page.locator('#filter').select_option('all')
                            self.assertEqual(page.locator('#count').inner_text(),'4 shown')
                            page.get_by_role('button',name='Reopen review').click()
                            self.assertEqual(page.locator('#progress').get_attribute('aria-valuenow'),'3')
                            page.close()
            finally: browser.close()
