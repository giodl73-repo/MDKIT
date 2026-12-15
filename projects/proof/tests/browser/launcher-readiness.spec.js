import {test, expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';

test('embedded document validation reports failure and readiness and restores the reset export', async ({page}) => {
 await page.setViewportSize({width:390, height:844});
 await page.route('**/proof-embed', route => route.fulfill({
  contentType:'text/html',
  body:`<output id="engine"></output><iframe title="PROOF" style="width:100%"></iframe>
  <script>
   const frame=document.querySelector('iframe');
   window.addEventListener('message', event => {
    if(event.source===frame.contentWindow && event.origin===location.origin &&
       event.data?.type==='portfolio.workbench.status.v1' && event.data.project==='PROOF'){
     document.querySelector('#engine').textContent=event.data.state;
    }
   });
   frame.src='/PROOF/';
  </script>`,
 }));
 const wasm='**/pkg/proof_web_bg.wasm';
 await page.route(wasm, route => route.fulfill({status:503}));
 await page.goto('./proof-embed');
 const engine=page.locator('#engine');
 const frame=page.frameLocator('iframe');
 await expect(engine).toHaveText('error');
 await expect(frame.locator('#html')).toBeDisabled();

 await page.unroute(wasm);
 await frame.locator('#retry').press('Enter');
 await expect(engine).toHaveText('ready');
 const download=async()=>{
  const button=frame.locator('#html');
  await expect(button).toBeEnabled();
  const pending=page.waitForEvent('download');
  await button.press('Enter');
  return readFile(await (await pending).path(),'utf8');
 };
 const original=await download();
 expect(original).toContain('Field notes');
 const source=await frame.locator('#source').inputValue();
 await frame.locator('#source').fill('x'.repeat(65537));
 await expect(frame.locator('#status')).toContainText('64KB');
 await expect(frame.locator('#html')).toBeDisabled();
 await expect(frame.locator('#markdown')).toBeEnabled();
 await expect(engine).toHaveText('ready');

 await frame.locator('#source').fill(source);
 await expect(frame.locator('#html')).toBeEnabled();
 expect(await download()).toBe(original);
});
