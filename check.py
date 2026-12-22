import os, sys, tempfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare import build

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    root = Path(tmp)
    a,b,c = [root / name for name in ('a.png','b.png','c.jpg')]
    im = Image.new('RGB',(200,100),'white')
    im.save(a)
    im.paste((235,255,255),(0,0,50,100))
    im.save(b)
    im.resize((100,100)).save(c)
    out = root/'review.html'
    try:
        build(a,c,out)
        raise AssertionError('Accepted mismatched sizes')
    except ValueError as e:
        assert 'sizes differ' in str(e)
    build(a,b,out)
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':390,'height':844})
    page.goto(out.as_uri())
    page.wait_for_selector('#toggle:enabled', timeout=4000)
    assert page.inner_text('#stat') == '25.00% changed'
    page.press('#split','ArrowRight')
    assert page.locator('#stage').evaluate("e=>e.style.getPropertyValue('--pos')") == '51%'
    page.click('#toggle')
    assert page.is_visible('#mask')
    page.press('#limit','End')
    assert page.inner_text('#stat') == '0.00% changed'
    page.click('#toggle')
    assert page.is_visible('#split')
    browser.close()
    print('Passed')
