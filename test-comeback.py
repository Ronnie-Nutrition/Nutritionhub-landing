from pathlib import Path
import re, unittest
class WinbackPage(unittest.TestCase):
 def test_form_is_separate_and_first(self):
  page=Path('comeback/index.html').read_text()
  self.assertNotIn('vrXCifpkphOjHh5tgplv',page)
  self.assertIn('JUeJ7frjIgcMZ2wYAXvU',page)
  self.assertLess(page.index('<iframe'),page.index('<section class="story"'))
  self.assertIn('flex-direction:column',page)
  self.assertIn('https://nutritionhub101.com/comeback/',page)
  self.assertIn('$3 Off Your Next Drink',page)
  self.assertNotIn('first-time',page)
 def test_tracking_initial_load_and_optout(self):
  code=Path('comeback/tracking-consent.js').read_text()
  self.assertIn("read(choiceName) !== 'declined'",code)
  self.assertIn("enabled() ? 'all' : 'essential'",code)
  self.assertIn('Path=/comeback;',code)
  self.assertLess(code.index('sync();'),code.index('function setup()'))
  self.assertIn('data-cookie-consent-provider="ghl_cookie"',Path('comeback/index.html').read_text())
if __name__=='__main__': unittest.main()
