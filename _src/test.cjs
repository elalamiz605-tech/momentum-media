const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const origin = 'http://127.0.0.1:8000/';
const base = 'https://media.momentum-habits.com/';
const paths = [...fs.readFileSync('sitemap.xml','utf8').matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1].slice(base.length));
assert.equal(new Set(paths).size,64);
(async()=>{
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM || '/usr/bin/chromium'});
  try {
    const page = await browser.newPage();
    const errors = [], external = new Set();
    page.on('pageerror', e=>errors.push(e.message));
    page.on('response', r=>{if(!r.ok()) errors.push(r.url())});
    for (const width of [360,1280]) {
      await page.setViewportSize({width,height:820});
      for (const path of paths) {
        await page.goto(origin+path);
        const data = await page.evaluate(async()=>{
          await Promise.all([...document.images].map(img=>{img.loading='eager';return img.decode()}));
          return {
            links:[...document.links].map(a=>a.href),
            isArticle:JSON.parse(document.querySelector('[type="application/ld+json"]').textContent)['@type']==='Article',
            references: [...document.querySelectorAll('.article-references')].map(e=>[...e.querySelectorAll('a')].map(a=>a.href)),
            canonical:document.querySelector('[rel=canonical]').href,
            json:JSON.parse(document.querySelector('[type="application/ld+json"]').textContent).url,
            valid:document.querySelectorAll('h1').length===1 && document.documentElement.scrollWidth<=innerWidth
          };
        });
        assert(data.valid,path);
        if(data.isArticle){assert.equal(data.references.length,1,path);assert(data.references[0].length>0,path);assert(data.references[0].every(url=>url.startsWith('https://')&&!url.includes('github.com/')),path);}
        assert.equal(data.canonical,base+path);
        assert.equal(data.json,base+path);
        for(const link of data.links) {
          const u = new URL(link);
          if (u.origin+'/'===origin) {
            assert(paths.includes(u.pathname.slice(1))||u.pathname==='/feed.xml'||/^\/pines\/[a-z0-9-]+\.jpg$/.test(u.pathname),link);
            if(u.hash && u.pathname===new URL(page.url()).pathname) assert(await page.locator(u.hash).count()>0,link);
          } else external.add(link);
        }
      }
      await page.goto(origin);
      if(process.env.SHOTS) await page.screenshot({path:'/tmp/home'+width+'.jpg'});
      const visible = page.locator('#historias .grid article:visible');
      assert.equal(await visible.count(),53);
      for(const btn of await page.locator('[data-filter]').all()){
        await btn.click();
        assert(await visible.count()>0);
        const cat=await btn.textContent();
        if(cat!=='Todas') assert(await visible.evaluateAll((els,c)=>els.every(e=>e.dataset.category===c),cat));
      }
      await page.locator('button').first().click();
      await page.fill('#search','programacionzz');
      assert.equal(await visible.count(),0);
      await page.fill('#search','linea ciego');
      assert.equal(await visible.count(),1);
      await visible.locator('h3 a').click();
      await page.click('#toggle');
      assert.equal(await page.locator('#target.line').count(),1);
      await page.goto(origin+'ahorrar-supermercado.html');
      await page.fill('#weight','500');
      assert.match(await page.textContent('output'),/6,00/);
      await page.fill('#weight','0');
      assert.match(await page.textContent('output'),/Indica/);
      await page.goto(origin+'recursos.html');
      assert.match(await page.locator('[data-calculator=budget] output').textContent(),/200,00/);
      assert.match(await page.locator('[data-calculator=power] output').textContent(),/60 kWh/);
      await page.fill('#hours','25');assert.match(await page.locator('[data-calculator=power] output').textContent(),/24 horas/);
      console.log(width,paths.length,'pages OK');
    }
    assert.deepEqual(errors,[]);
    console.log([...external].join('\n'));
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
