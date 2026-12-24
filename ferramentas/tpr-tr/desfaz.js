// Garante que a conta da Portilho termine em 7061 (desfaz a personificação da Verdes, se ficou presa).
// Uso: TPR_PROFILE=<perfil> NODE_PATH=$(npm root -g) node desfaz.js  → imprime {"antes":id,"depois":id}
const { open } = require(process.cwd() + '/common');
const { unpersonify, login } = require(process.cwd() + '/pers');
(async () => { const { ctx, page } = await open();
  try { await login(page); } catch (e) {}
  await page.goto('https://gestao.portilhoconsultoria.com.br/', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
  const antes = await page.evaluate(() => (JSON.parse(localStorage.getItem('user')||'{}').company||{}).id);
  const depois = antes === 7061 ? 7061 : await unpersonify(page);
  console.log(JSON.stringify({ antes, depois })); await ctx.close(); })().catch(e => { console.error('ERRO', e.message); process.exit(1); });
