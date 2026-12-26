async (page) => {
  const base = new URL('.', page.url()).href;
  if (!base.startsWith('http://127.0.0.1:')) throw new Error('Open a local fixture state first.');
  const configFile = async (name) => (await page.request.get(`${base}config/${name}`)).text();
  const saved = {}, blocked = [];
  await page.route('https://api.github.com/**', async (route) => {
    const request = route.request();
    const name = request.url().match(/config\/([\w.]+)/)?.[1];
    const allowed = /^https:\/\/api\.github\.com\/repos\/WilliamEbong\/spontaneous-travel-radar(\/|$)/.test(request.url());
    if (allowed && request.method() === 'PUT' && request.headers().authorization === 'Bearer test-token') {
      const body = request.postDataJSON();
      if (['cities.yaml', 'scoring.yaml', 'days_off.yaml'].includes(name) && body.branch === 'main' && body.sha === 'local') {
        saved[name] = Buffer.from(body.content, 'base64').toString('utf8');
        return route.fulfill({ json: {} });
      }
    }
    if (!allowed || request.method() !== 'GET') { blocked.push(`${request.method()} ${request.url()}`); return route.abort(); }
    const text = name ? saved[name] ?? await configFile(name) : '';
    return route.fulfill({ json: { sha: 'local', content: Buffer.from(text).toString('base64') } });
  });
  await page.evaluate(() => localStorage.removeItem('radar.githubToken'));
  await page.reload();
  await page.getByRole('button', { name: 'Settings' }).click();
  await page.getByLabel('GitHub token').fill('test-token');
  await page.getByRole('button', { name: 'Connect', exact: true }).click();
  await page.getByText('Connected.').waitFor({ timeout: 10000 });
  await page.getByRole('button', { name: 'Move Las Vegas up' }).click();
  await page.locator('#crows [role=switch]').nth(2).click({ force: true });
  await page.locator('#settings-body input[name=mode][value=live]').check({ force: true });
  await page.getByRole('switch', { name: 'No day off needed' }).click({ force: true });
  await page.locator('#f-dayoffHit').fill('85');
  await page.locator('[data-iso="2026-10-14"]').click();
  await page.locator('[data-iso="2026-10-15"]').dblclick();
  await page.locator('#save-btn').click();
  await page.getByText('Saved. Applies').waitFor({ timeout: 10000 });
  const changes = {};
  for (const [name, text] of Object.entries(saved)) {
    const before = (await configFile(name)).split('\n'), after = text.split('\n');
    changes[name] = { removed: before.filter((l) => !after.includes(l)), added: after.filter((l) => !before.includes(l)),
      lines: [before.length, after.length], cities: name === 'cities.yaml' ? after.filter((l) => l.startsWith('  - key:')).slice(0, 8) : undefined };
  }
  const cityBlocks = (saved['cities.yaml'] ?? '').split(/^  - key: /m).slice(1);
  const disabled = cityBlocks.filter((block) => /^    enabled: false/m.test(block)).map((block) => block.split('\n')[0].trim());
  await page.getByRole('button', { name: 'Disconnect' }).click();
  const tokenLeft = await page.evaluate(() => localStorage.getItem('radar.githubToken'));
  await page.unroute('https://api.github.com/**');
  const daysOff = (saved['days_off.yaml'] ?? '').split('\n').filter((l) => /^(extra|blocked):/.test(l));
  return { changes, disabled, daysOff, blocked, tokenLeft };
}
