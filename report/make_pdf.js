const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ colorScheme: 'light', viewport: { width: 1000, height: 1200 } });
  const html = require('fs').readFileSync('' + __dirname + '/phase9_report.html', 'utf8');
  await p.setContent('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + html + '</body></html>', { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: `
    @page { size: Letter; margin: 14mm 12mm; }
    body { background: #fff !important; padding: 0 !important; font-size: 13px; }
    main { padding-block: 0 !important; gap: 28px !important; max-width: none !important; }
    .panel, figure, .tablewrap, tr, details, .chip { break-inside: avoid; }
    h2, h3 { break-after: avoid; }
    .viz-tip { display: none !important; }
    details > *:not(summary) { display: block; }
    .tablewrap { overflow: visible !important; }
    .grid2 { grid-template-columns: 1fr 1fr !important; }
    .grid3 { grid-template-columns: 1fr 1fr 1fr !important; }
    .tablewrap.long { break-inside: auto !important; }
    thead { display: table-header-group; }
    section, div.prose { display: block !important; }
    .panel.answer { break-inside: auto !important; display: block !important; }
    .panel.answer > * + * { margin-top: 10px; }
    section > * + *, div.prose > * + * { margin-top: 12px !important; }
    table { font-size: 10.5px !important; }
    th, td { padding: 6px 6px !important; }
    th { font-size: 9px !important; }
    td.num, th.num { white-space: normal !important; font-size: 10px !important; }
    .chip { white-space: normal !important; font-size: 10px !important; padding: 4px 7px !important; }` });
  await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: '' + __dirname + '/phase9_report.pdf', printBackground: true, format: 'Letter',
    margin: { top: '14mm', bottom: '14mm', left: '12mm', right: '12mm' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#6f7c87">H-01 Phase 9 Results · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
  await b.close();
})();
