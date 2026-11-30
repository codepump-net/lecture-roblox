// Own the temporary server, then stop it even if a layout check fails.
const {spawn, spawnSync} = require('node:child_process');
const path = require('node:path');
const os = require('node:os');
const root = path.resolve(__dirname, '..');
const port = process.env.SLIDE_REVIEW_PORT || '4318';
const output = process.env.REVIEW_OUTPUT || path.join(os.tmpdir(), 'lecture-roblox-slides-review');
const server = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], {cwd: root, stdio: 'ignore'});
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
(async () => {
  let running = false;
  try {
    for (let attempt = 0; attempt < 40; attempt++) {
      await sleep(100);
      if (server.exitCode !== null) throw new Error('Preview server failed to start; check port ' + port);
      try { if ((await fetch(`http://127.0.0.1:${port}/index.html`)).ok) {running = true; break;} } catch {}
    }
    if (!running) throw new Error('Preview server did not become ready');
    for (const number of ['01', '02', '03', '04']) {
      const result = spawnSync(process.execPath, ['packages/web-deck/tests/authoring-layout.cjs'], {
        cwd: root, stdio: 'inherit', env: {...process.env,
          DECK_PATH: 'lectures/' + number, DECK_URL: 'http://127.0.0.1:' + port,
          PLAYWRIGHT_PATH: require.resolve('playwright'), REVIEW_OUTPUT: path.join(output, number)}
      });
      if (result.status !== 0) throw new Error('Layout check failed for lecture ' + number);
    }
    const interaction = spawnSync(process.execPath, ['scripts/check-interactions.cjs'], {
      cwd: root, stdio: 'inherit', env: {...process.env,
        DECK_URL: 'http://127.0.0.1:' + port, REVIEW_OUTPUT: output}
    });
    if (interaction.status !== 0) throw new Error('Slide interaction check failed');
    console.log('Review images, PDF exports, and audits: ' + output);
  } finally {
    if (server.exitCode === null) {
      await new Promise(resolve => {server.once('exit', resolve); server.kill('SIGTERM');});
    }
  }
})().catch(error => {console.error(error); process.exitCode = 1;});
