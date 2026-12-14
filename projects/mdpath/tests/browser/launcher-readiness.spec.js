import {test,expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';

test('embedded status follows a resolved document and recovers from startup failure',async({page,baseURL})=>{
 await page.setViewportSize({width:390,height:844});
 const parent=new URL('/readiness-test',baseURL);
 await page.route(parent.href,route=>route.fulfill({
  contentType:'text/html',
  body:`<script>
   window.states=[];
   addEventListener('message',event=>{
    if(event.origin===location.origin&&event.source===document.querySelector('iframe').contentWindow&&
       event.data?.type==='portfolio.workbench.status.v1'&&event.data.project==='MDPATH'){
     window.states.push({state:event.data.state,downloadable:!event.source.document.querySelector('#content-download').disabled});
    }
   });
  </script><iframe title="MDPATH" src="${new URL(baseURL).pathname}"></iframe>`
 }));
 const wasm='**/*.wasm';
 await page.route(wasm,route=>route.fulfill({status:503,body:'unavailable'}));
 await page.goto(parent.href);
 const frame=page.frameLocator('iframe');
 const states=()=>page.evaluate(()=>window.states);
 await expect.poll(states).toEqual([{state:'error',downloadable:false}]);
 await page.unroute(wasm);
 await frame.locator('#retry').press('Enter');
 await expect.poll(states).toEqual([{state:'error',downloadable:false},{state:'ready',downloadable:true}]);
 const download=async id=>{
  const pending=page.waitForEvent('download');
  await frame.locator('#'+id).press('Enter');
  return readFile(await (await pending).path(),'utf8');
 };
 const report=await download('report-download');
 const content=await download('content-download');
 expect(content).toBe(JSON.parse(report).resolved.content);
 await frame.locator('[data-example="numeric-stale"]').press('Enter');
 await expect(frame.locator('#report-download')).toBeDisabled();
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#diagnostic')).toContainText('NumericUriStale');
 await expect(frame.locator('#content-download')).toBeDisabled();
 await frame.locator('#reset').press('Enter');
 await frame.locator('#run').press('Enter');
 await expect(frame.locator('#content-download')).toBeEnabled();
 expect(await download('report-download')).toBe(report);
 expect(await download('content-download')).toBe(content);
 expect(await states()).toHaveLength(2);
});
