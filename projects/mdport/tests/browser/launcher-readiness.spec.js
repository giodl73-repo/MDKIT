import {test, expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';

test('embedded record inspector reports failure and readiness and restores the reset export', async ({page}) => {
 await page.setViewportSize({width:390, height:844});
 await page.route('**/mdport-embed', route => route.fulfill({
  contentType:'text/html',
  body:`<output id="engine"></output><iframe title="MDPORT" style="width:100%"></iframe>
  <script>
   const frame=document.querySelector('iframe');
   window.addEventListener('message', event => {
    if(event.source===frame.contentWindow && event.origin===location.origin &&
       event.data?.type==='portfolio.workbench.status.v1' && event.data.project==='MDPORT'){
     document.querySelector('#engine').textContent=event.data.state;
    }
   });
   frame.src='./';
  </script>`,
 }));
 const wasm='**/pkg/mdport_web_bg.wasm';
 await page.route(wasm, route => route.fulfill({status:503}));
 await page.goto('./mdport-embed');
 const engine=page.locator('#engine');
 const frame=page.frameLocator('iframe');
 await expect(engine).toHaveText('error');
 await expect(frame.locator('#download')).toBeDisabled();

 await page.unroute(wasm);
 await frame.locator('#retry').press('Enter');
 await expect(engine).toHaveText('ready');
 const download=async()=>{
  const button=frame.locator('#download');
  await expect(button).toBeEnabled();
  const pending=page.waitForEvent('download');
  await button.press('Enter');
  return readFile(await (await pending).path(),'utf8');
 };
 const original=await download();
 const report=JSON.parse(original);
 expect(report.sections).toHaveLength(2);
 expect(report.refs).toHaveLength(2);

 const record=JSON.parse(await frame.locator('#record').inputValue());
 record.extension={note:'Preserve original input'};
 await frame.locator('#record').fill(JSON.stringify(record));
 await expect(frame.locator('#download')).toBeDisabled();
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#unknown-warning')).toBeVisible();
 await expect(frame.locator('#download')).toBeDisabled();
 await expect(frame.locator('#original-download')).toBeEnabled();
 await expect(engine).toHaveText('ready');

 await frame.locator('#reset').press('Enter');
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#download')).toBeEnabled();
 expect(await download()).toBe(original);
});
