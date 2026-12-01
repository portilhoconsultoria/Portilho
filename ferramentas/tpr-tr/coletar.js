// Coleta só leitura: cards do pipeline 10541 com mensagem desde DESDE e o histórico de mensagens de cada ticket.
// Uso: node coletar.js <desde ISO UTC> <dir saída>
const { open, S } = require('./common');
const { personify, unpersonify } = require('./pers');
const { installApi } = require('./common_api');
const fs = require('fs');
const STEPS = [44341, 132981, 69421, 36971, 113074, 32318, 36613, 121919, 44334]; // 132981: coluna nova de Atendimento Inicial (Meta), vista em 18/11
const FECHA = new Set([32318, 36613, 44334]); // cards encerrados: conversa inteira (ciclo da venda e onde travou, reunião de 18/11)
const DESDE = new Date(process.argv[2]);
const CTX = new Date(DESDE.getTime() - 24 * 3600e3); // 24h antes, para saber se o atendimento já estava aberto
const OUT = process.argv[3];
(async () => {
  const t0 = Date.now(); let calls = 0, bytes = 0;
  const { ctx, page } = await open();
  let personificado = false;
  try {
  await personify(page); personificado = true; await installApi(page);
  const get = async p => { calls++; const r = await page.evaluate(p => window.__apiGet(p), p); bytes += r.body.length; if (r.status !== 200) throw new Error(r.status + ' ' + p); return JSON.parse(r.body); };
  const cards = [];
  for (const step of STEPS) {
    for (let pg = 1; pg < 500; pg++) {
      const d = await get(`/commercial-order/step/${step}?searchParam=&sortBy=lastMessageHour&sortDirection=DESC&dateField=created_at&archived=false&timezone=UTC&pageNumber=${pg}`);
      const os = d.orders || [];
      for (const o of os) if (new Date(o.sortingTimestamp) >= DESDE) cards.push({ id: o.id, step, userId: o.userId, user: o.name, ticketIds: o.ticketIds, contact: o.contactName, number: o.contactNumber, createdAt: o.createdAt, last: o.sortingTimestamp, status: o.status, amount: o.amount, orderTags: (o.orderTags || []).map(t => t.name), contactTags: (o.tags || []).map(t => t.name) });
      if (!os.length || new Date(os[os.length - 1].sortingTimestamp) < DESDE) break;
    }
    console.log('coluna', step, 'cards acumulados', cards.length);
  }
  const tickets = [...new Set(cards.flatMap(c => c.ticketIds || []))];
  const inteiro = new Set(cards.filter(c => FECHA.has(c.step)).flatMap(c => c.ticketIds || []));
  const msgs = {}; const falhas = [];
  // 403/erro num ticket isolado (01/12: ticket 7336448, página 2) não derruba a coleta: tenta de novo uma vez e segue
  const getMsg = async p => { try { return await get(p); } catch (e) { await page.waitForTimeout(3000); try { return await get(p); } catch (e2) { falhas.push(e2.message); if (falhas.length > 30) throw new Error('falhas demais: ' + falhas.slice(-3).join(' | ')); return null; } } };
  for (const [i, t] of tickets.entries()) {
    const all = [];
    for (let pg = 1; pg < 200; pg++) {
      const d = await getMsg(`/messages/${t}?pageNumber=${pg}`);
      if (!d) break;
      const ms = d.messages || [];
      all.push(...ms.map(m => ({ id: m.id, at: m.createdAt, fromMe: m.fromMe, userId: m.userId, sys: m.sendBySystem, ai: m.generatedByAi, colAuto: m.columnAutomationId, flow: m.automationFlowExecutionId, type: m.mediaType, deleted: m.isDeleted, body: (m.body || '').slice(0, 400) })));
      if (!d.hasMore || !ms.length || (!inteiro.has(t) && ms.reduce((a, m) => Math.min(a, new Date(m.createdAt)), Infinity) < CTX) || (inteiro.has(t) && pg >= 25)) break;
    }
    msgs[t] = all;
    if (i % 50 === 0) console.log('tickets', i + 1, '/', tickets.length);
  }
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/cards.json', JSON.stringify(cards));
  fs.writeFileSync(OUT + '/mensagens.json', JSON.stringify(msgs));
  const back = await unpersonify(page); personificado = false;
  const meta = { falhas, desde: DESDE, coletadoEm: new Date(), segundos: Math.round((Date.now() - t0) / 1000), chamadas: calls, bytesRecebidos: bytes, cards: cards.length, tickets: tickets.length, mensagens: Object.values(msgs).reduce((a, m) => a + m.length, 0), empresaAoFinal: back };
  fs.writeFileSync(OUT + '/meta.json', JSON.stringify(meta, null, 1));
  console.log(JSON.stringify(meta));
  await ctx.close();
  } finally {
    // nunca deixar a conta presa na Verdes (01/12: coleta abortou e a conta ficou em 7078)
    if (personificado) { try { console.error('desfazendo personificação:', await unpersonify(page)); } catch (e) { console.error('ERRO ao desfazer personificação', e.message); } }
  }
})().catch(e => { console.error('ERRO', e.message); process.exit(1); });
