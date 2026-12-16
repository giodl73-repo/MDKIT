import {test, expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';

test('published source and engine match the linked build receipt', async ({page, request}) => {
 await page.goto('/PROOF/');
 await expect(page.getByRole('link', {name:'Committed Rust source ZIP'})).toHaveAttribute('href', 'source.zip');
 await expect(page.getByRole('link', {name:'Build provenance'})).toHaveAttribute('href', 'provenance.json');
 const response=await request.get('/PROOF/provenance.json');
 expect(response.ok()).toBe(true);
 const receipt=await response.json();
 expect(receipt.schema).toBe('proof.pages-build.v1');
 expect(receipt.tree).toMatch(/^[0-9a-f]{40}$/);
 for(const path of ['source.zip', 'pkg/proof_web_bg.wasm', 'pkg/proof_web.js']){
  const artifact=await request.get('/PROOF/'+path);
  expect(artifact.ok()).toBe(true);
  expect(createHash('sha256').update(await artifact.body()).digest('hex')).toBe(receipt.sha256[path]);
 }
});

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
