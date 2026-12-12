"""Capture QA release help screens with runtime credentials from the ignored .env.
Only reads tenant data; blocks API mutations. Never writes credentials to output.
Run with the docs Python environment. Client captures enter via View as Client.
"""
import asyncio
import re
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
import take_screenshots as auth
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets/screenshots/v279'
EVIDENCE = Path('/tmp/vsap-help-v279')
ACCOUNT = '51899e42-31b1-4545-9574-70df220581c5'
ASSESSMENT = 'bd3f6a72-1207-47f9-8cae-dd3394fdd4d4'

async def main():
 if not auth.ACCESS_TOKEN:
  raise SystemExit('Set VSAP_ACCESS_TOKEN at runtime or in the ignored .env.')
 OUT.mkdir(parents=True,exist_ok=True)
 EVIDENCE.mkdir(exist_ok=True)
 manifest_path=ROOT/'scripts/screenshot-manifest-v279.json'
 manifest=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
 async with async_playwright() as p:
  browser=await p.chromium.launch(headless=True)
  context=await browser.new_context(viewport={'width':1440,'height':1000})
  async def guard(route):
   if 'schema-api' in route.request.url and route.request.method not in ('GET','HEAD','OPTIONS'):
    await route.abort()
   else:
    await route.continue_()
  await context.route('**/*',guard)
  page=await context.new_page()
  await auth.setup_auth(page,context)
  async def snap(name):
   await page.wait_for_timeout(1200)
   body=await page.locator('body').inner_text()
   if len(body)<200 or 'Network Error' in body or '/login' in page.url or 'Your session has expired' in body or 'Please enter your credentials' in body:
    raise RuntimeError(f'{name}: missing authenticated content')
   await page.mouse.move(1430,990)
   await page.screenshot(path=str(OUT/(name+'.png')))
   (EVIDENCE/(name+'.txt')).write_text(body)
   manifest[name]={'file':f'docs/assets/screenshots/v279/{name}.png','source_origin':auth.BASE_URL,'source_path':urlsplit(page.url).path,'captured_utc':datetime.now(timezone.utc).isoformat(),'viewport':page.viewport_size}
   (ROOT/'scripts/screenshot-manifest-v279.json').write_text(json.dumps(manifest,indent=2)+'\n')
   print('Captured '+name,flush=True)
  async def goto(path):
   await page.goto(auth.BASE_URL+path,wait_until='domcontentloaded')
   await page.wait_for_timeout(5000)
  await goto('/get-started')
  await snap('getting-started')
  for title in ['Add an account','Design an assessment','Assign an assessment','Deliver to respondents','Build your report','Share the results','Explore your dashboard','Explore the Client Portal','Understand your ecosystem','Track and measure impact']:
   await page.get_by_role('button',name='Learn more: '+title,exact=True).click()
   await snap('guide-'+title.lower().replace(' ','-'))
   await page.keyboard.press('Escape')
  await page.get_by_text('Deliver',exact=True).last.scroll_into_view_if_needed()
  await snap('getting-started-deliver')
  import sys
  if '--guides-only' in sys.argv:
   await browser.close()
   return
  await goto('/evaluation-assessment-detail/'+ASSESSMENT)
  await snap('assessment-summary')
  await page.get_by_role('tab',name=re.compile(r'Report\s*Builder')).click()
  await page.get_by_role('heading',name='NOTES AND RECOMMENDATIONS',exact=True).wait_for(state='visible')
  await snap('report-builder')
  (EVIDENCE/'report-buttons.json').write_text(json.dumps(await page.get_by_role('button').all_text_contents()))
  share=page.get_by_role('button',name='Share Report',exact=True)
  if await share.count():
   await share.click()
   await snap('share-report')
   await page.keyboard.press('Escape')
  await goto('/evaluation-assessment-list/library/edit/18d301ec-bb02-4880-b004-9ce3ff8d5c5f')
  await snap('library-editor')
  (EVIDENCE/'library-buttons.json').write_text(json.dumps(await page.get_by_role('button').all_text_contents()))
  await goto('/evaluation-assessment-list/reports')
  await snap('reports')
  (EVIDENCE/'report-links.json').write_text(json.dumps(await page.locator('a[href]').evaluate_all('(els)=>els.map(e=>({text:e.innerText,path:e.getAttribute("href")}))')))
  await goto('/account/'+ACCOUNT)
  await page.get_by_role('button',name='View as Client',exact=True).click()
  await page.wait_for_url('**/client-portal/**')
  prefix=urlsplit(page.url).path.split('/client-portal')[0]+'/client-portal'
  for name,path in [('client-getting-started','get-started'),('client-library','client-assessments'),('client-assessments','assessments'),('client-dashboard','dashboard')]:
   await goto(prefix+'/'+path)
   if 'Preview Mode:' not in await page.locator('body').inner_text():
    raise RuntimeError('View as Client missing')
   await snap(name)
  await browser.close()

if __name__=='__main__':
 asyncio.run(main())
