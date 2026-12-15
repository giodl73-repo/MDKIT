import {test, expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';

test('embedded query playground reports failure and readiness and restores the reset export', async ({page}) => {
 await page.setViewportSize({width:390, height:844});
 await page.route('**/slice-embed', route => route.fulfill({
  contentType:'text/html',
  body:`<output id="engine"></output><iframe title="SLICE" style="width:100%"></iframe>
  <script>
   const frame=document.querySelector('iframe');
   window.addEventListener('message', event => {
    if(event.source===frame.contentWindow && event.origin===location.origin &&
       event.data?.type==='portfolio.workbench.status.v1' && event.data.project==='SLICE'){
     document.querySelector('#engine').textContent=event.data.state;
    }
   });
   frame.src='./';
  </script>`,
 }));
 const wasm='**/pkg/slice_web_bg.wasm';
 await page.route(wasm, route => route.fulfill({status:503}));
 await page.goto('./slice-embed');
 const engine=page.locator('#engine');
 const frame=page.frameLocator('iframe');
 await expect(engine).toHaveText('error');
 await expect(frame.locator('#report-download')).toBeDisabled();

 await page.unroute(wasm);
 await frame.locator('#retry').press('Enter');
 await expect(engine).toHaveText('ready');
 const download=async()=>{
  const button=frame.locator('#report-download');
  await expect(button).toBeEnabled();
  const pending=page.waitForEvent('download');
  await button.press('Enter');
  return readFile(await (await pending).path(),'utf8');
 };
 const original=await download();
 const report=JSON.parse(original);
 expect(report.ok).toBe(true);
 expect(report.match_count).toBeGreaterThan(0);

 await frame.locator('#expression').fill('(');
 await expect(frame.locator('#report-download')).toBeDisabled();
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#error')).toBeVisible();
 await expect(frame.locator('#results')).toBeHidden();
 await expect(engine).toHaveText('ready');

 await frame.locator('#reset').press('Enter');
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#results')).toBeVisible();
 expect(await download()).toBe(original);
});
