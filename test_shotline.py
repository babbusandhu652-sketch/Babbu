from pathlib import Path
import re, os, json
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--no-sandbox'])
    for width in [360,1280]:
        page=browser.new_page(viewport={'width':width,'height':850})
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(Path('index.html').resolve().as_uri())
        assert 'fox' in page.input_value('#prompt')
        page.fill('#idea','A kitten climbs a tree.')
        assert not page.input_value('#ending')
        for i,seconds in enumerate([8,10,15,30,45,60]):
            page.select_option('#model',index=i%5)
            page.select_option('#style',index=i)
            page.select_option('#seconds',str(seconds))
            page.click('.go')
            prompt=page.input_value('#prompt')
            assert 'kitten' in prompt and 'fox' not in prompt
            spans=re.findall(r'^(\d+)–(\d+)s',prompt,re.M)
            assert spans[0][0]=='00' and int(spans[-1][1])==seconds
            assert all(a[1]==b[0] for a,b in zip(spans,spans[1:]))
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.select_option('#seconds','30')
        page.select_option('#pace','5')
        page.fill('#prompt','Keep this edit')
        page.click('.go')
        assert '25–30s' in page.input_value('#prompt')
        page.click('#undo')
        assert page.input_value('#prompt')=='Keep this edit'
        page.select_option('#seconds','60')
        page.click('summary')
        page.fill('#beats','Start climbing\nReach the branch')
        page.fill('#ending','Curl up.')
        page.click('.go')
        assert '40–60s  Curl up.' in page.input_value('#prompt')
        with page.expect_download() as dl:
            page.click('#save')
        assert dl.value.path().read_text()==page.input_value('#prompt')
        page.click('#copy')
        page.get_by_text(re.compile('Copied!|Selected •')).wait_for(timeout=3000)
        page.click('#sceneBtn')
        assert page.locator('.shot').count()==3
        page.fill('.shot:first-child textarea','Look up at the branches')
        page.click('.shot:first-child button')
        page.get_by_text(re.compile('Clip copied|Selected •')).wait_for(timeout=3000)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        with page.expect_download() as scenes:
            page.click('#json')
        data=json.loads(scenes.value.path().read_text())
        assert data[0]['action']=='Look up at the branches'
        assert data[0]['prompt'].startswith('Create a 20-second')
        assert 'Reach the branch' not in data[0]['prompt']
        assert data[-1]['end']==60
        page.click('#fullBtn')
        assert 'Look up at the branches' in page.input_value('#prompt')
        page.fill('#prompt','Freeform')
        page.click('#sceneBtn')
        assert page.is_visible('#prompt') and 'Restore' in page.inner_text('#status')
        assert not errors, errors
        print(width,'passed')
    browser.close()
