import { existsSync, mkdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { basename, dirname, resolve } from 'node:path';
import { setTimeout as pause } from 'node:timers/promises';

const require = createRequire(import.meta.url);
const lookup = process.env.HW05_PLAYWRIGHT_ROOT
  ? { paths: [process.env.HW05_PLAYWRIGHT_ROOT, process.cwd()] }
  : undefined;
const { chromium } = require(require.resolve('playwright', lookup));
const [mode, input, output, minimum = '0'] = process.argv.slice(2);
if (!['run', 'hardware', 'issue'].includes(mode) || !input || !output) {
  throw new Error('Usage: node scripts/capture_evidence.mjs MODE INPUT OUTPUT.png [MIN_SECONDS]');
}

const esc = (s) => String(s).replace(/[&<>"']/g, (ch) => (
  { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
));

function html(title, intro, content) {
  return `<!doctype html><html lang="en"><meta charset="utf-8"><title>${esc(title)}</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#f1f5f7;color:#1a2f40;font:16px Segoe UI,sans-serif}
    main{max-width:1320px;margin:0 auto;padding:38px 35px}h1{margin:0;font-size:38px;letter-spacing:-1px}
    h2{font-size:20px;margin:0 0 14px}h3{font-size:15px;margin:18px 0 5px}
    p{margin:8px 0 22px;color:#486274}.layout{display:grid;grid-template-columns:1.62fr 1fr;gap:18px}
    article{background:white;border:1px solid #cbdbe3;border-radius:12px;padding:20px;min-width:0}
    .terminal{background:#142737;color:#f0f8fc;border-radius:8px;padding:17px;font:13px/1.65 Consolas,monospace;
      white-space:pre-wrap;overflow-wrap:anywhere;margin:0}
    .pid{font-family:Consolas,monospace;color:#3c626d}.metrics{display:grid;grid-template-columns:1fr 1fr;gap:10px}
    .metric{background:#e8f3f2;border-radius:8px;padding:11px;color:#145750}.metric b{display:block;font-size:24px}
    .note{font-size:13px;color:#486274;margin-top:14px}table{border-collapse:collapse;width:100%}
    td{padding:9px;border-bottom:1px solid #dce5eb}td:first-child{color:#456274;width:30%}small{display:block;margin-top:20px;color:#486274}
  </style><main><h1>${esc(title)}</h1><p>${esc(intro)}</p>${content}</main></html>`;
}

const number = (value) => Number(value).toFixed(1);
function tile(value, label) {
  return `<div class="metric"><b>${esc(value)}</b>${esc(label)}</div>`;
}

async function waitForLiveSample(run) {
  const deadline = Date.now() + 6 * 60 * 1000;
  const min = Number(minimum);
  if (!Number.isFinite(min) || min < 0) throw new Error('MIN_SECONDS must be nonnegative');
  while (Date.now() < deadline) {
    if (existsSync(resolve(run, 'run.json'))) {
      throw new Error('Run completed before live capture');
    }
    const resource = resolve(run, 'resources.csv');
    const log = resolve(run, 'console.log');
    if (existsSync(resource) && existsSync(log)) {
      const rows = readFileSync(resource, 'utf8').trim().split(/\r?\n/);
      const values = rows.at(-1)?.split(',');
      const consoleLines = readFileSync(log, 'utf8').split(/\r?\n/)
        .filter((line) => /^(Starting standalone test|summary [+=]|Tidying up)/.test(line)).slice(-11);
      if (values?.length === 10 && Number(values[1]) >= min &&
          Date.now() - Date.parse(values[0]) < 3500 && consoleLines.some((line) => line.startsWith('summary'))) {
        process.kill(Number(values[2]), 0);
        process.kill(Number(values[3]), 0);
        return { values, consoleLines };
      }
    }
    await pause(650);
  }
  throw new Error('No fresh process sample was found');
}

async function captureRun(page, run) {
  const { values, consoleLines } = await waitForLiveSample(run);
  const [at, elapsed, nodePid, javaPid, nodeCpu, nodeRss, javaCpu, javaRss, systemCpu, available] = values;
  const scenario = basename(dirname(run));
  const id = basename(run);
  const content = `<div class="layout"><article><h2>Apache JMeter 5.6.3 console</h2>
     <pre class="terminal">${esc(consoleLines.join('\n'))}</pre>
     <p class="note">Latest console summary from the current CLI process.</p></article>
     <article><h2>Live process resources</h2>
     <h3>EShop backend <span class="pid">PID ${esc(nodePid)}</span></h3>
     <div class="metrics">${tile(number(nodeCpu) + '%', 'CPU, one core')}${tile(number(nodeRss) + ' MiB', 'Working set')}</div>
     <h3>JMeter JVM <span class="pid">PID ${esc(javaPid)}</span></h3>
     <div class="metrics">${tile(number(javaCpu) + '%', 'CPU, one core')}${tile(number(javaRss) + ' MiB', 'Working set')}</div>
     <h3>Host</h3>
     <div class="metrics">${tile(number(systemCpu) + '%', 'Total CPU')}${tile(number(available) + ' MiB', 'Available RAM')}</div>
     </article></div>
     <small>Sampled ${esc(at)} | Runner elapsed ${esc(elapsed)} s | psutil resource sampling by PID | Playwright capture</small>`;
  await page.setContent(html(`HW05 ${scenario[0].toUpperCase()}${scenario.slice(1)}`,
    `${id} | Live display of measured CLI and resource data`, content));
}

async function captureHardware(page) {
  const data = JSON.parse(readFileSync(input, 'utf8').replace(/^\uFEFF/, ''));
  const content = `<article><h2>System information</h2><table>${Object.entries(data)
    .map(([label, value]) => `<tr><td>${esc(label)}</td><td>${esc(value)}</td></tr>`).join('')}</table></article>
    <small>Selected fields from the DxDiag XML export | Playwright capture</small>`;
  await page.setContent(html('DirectX Diagnostic Tool', 'Hardware report from the measurement machine', content));
}

async function captureIssue(page) {
  if (!/^https:\/\/github\.com\/tkob-team\/eshop-sut\/issues\/[1-9]\d*$/.test(input)) {
    throw new Error('Expected a public issue in the EShop team tracker');
  }
  await page.goto(input, { waitUntil: 'domcontentloaded' });
  const title = page.getByRole('heading', { name: /Bộ đếm đăng nhập sai/i }).first();
  await title.waitFor({ timeout: 20000 });
  await title.scrollIntoViewIfNeeded();
}

if (mode === 'run') await waitForLiveSample(resolve(input));
const browser = await chromium.launch({ channel: 'chrome', headless: true });
try {
  const page = await browser.newPage({ viewport: { width: 1380, height: 820 }, deviceScaleFactor: 1 });
  if (mode === 'run') await captureRun(page, resolve(input));
  else if (mode === 'hardware') await captureHardware(page);
  else await captureIssue(page);
  mkdirSync(dirname(resolve(output)), { recursive: true });
  await page.screenshot({ path: output, fullPage: mode !== 'issue', animations: 'disabled' });
  console.log(output);
} finally {
  await browser.close();
}
