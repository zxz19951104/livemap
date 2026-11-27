// 通用截图：node tools/shot_page.mjs <url路径> <输出名> [宽] [高] [full]
import { chromium } from 'playwright';
const [,, path, name, w = '1440', h = '900', full] = process.argv;
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: +w, height: +h } });
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(`http://localhost:8000/${path}`, { waitUntil: 'networkidle', timeout: 30000 }).catch(() => {});
await p.waitForTimeout(1200);
if (process.env.JS) { await p.evaluate(process.env.JS); await p.waitForTimeout(900); }
await p.screenshot({ path: `/tmp/livemap_qa/${name}.png`, fullPage: !!full });
console.log(`/tmp/livemap_qa/${name}.png`, errs.length ? 'ERR ' + errs.join(' | ') : 'ok');
await b.close();
