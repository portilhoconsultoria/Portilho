---
title: "Verdes Plantas — ciclo da venda, novembro/2026"
type: entity
created: 2026-12-01
updated: 2026-12-01
tags: [verdes-plantas, ciclo-da-venda, follow-up, origem-do-lead, mensal]
related: ["[[verdes-analise-semana-2026-11-23]]", "[[verdes-plantas]]"]
status: stable
confidence: high
---

# Ciclo da venda — novembro de 2026 (base para comparar dezembro)

Relatório: `relatorios/ciclo/Ciclo_Venda_VP_2026-11.md` (+ PDF). Dados derivados: `relatorios/dados/mes_2026-11/ciclo.json` (saída do `ciclo.py`, sem nome nem telefone de cliente). Coleta de 01/12, às 11h31 (7.758 negócios, 1.493 cards, 63.705 mensagens; zero tickets pulados; conta terminou na 7061).

## Números de fechamento
- 294 vendas · R$ 90.241,14 · ciclo mediano 2,7 dias. Faixas: mesmo dia 33% · 1–3 dias 20% · 4–7 dias 22% · mais de 7 dias 25%.
- Follow-up: 107 vendas (36%), R$ 29.061,21 (32%), mediana 6,7 dias, 89 de 107 depois do 3º dia. Sem follow-up: 187 vendas, 0,9 dia.
- Categoria: buquê 124 vendas, 0,9 dia (52% no dia); grama 28 · R$ 13.736,91 · 5,0 dias; eucalipto 8 · R$ 9.250,89 · 8,1 dias; sem tag 43 · R$ 36.618,56 (41% do valor; 13 no usuário do Fernando, R$ 23.957,16).
- Coorte por origem: WhatsApp direto 512 → 117 (23%); anúncio 138 → 27 (20%); já conversava antes 78 → 17; Instagram/Facebook 76 → 1 (1%). Ticket médio: anúncio R$ 192 · WhatsApp direto R$ 355.
- Por vendedor (só para a coordenação): Carine 162 vendas, Edimar 48, Douglas 31, Jaqueline 30, Fernando 22 (R$ 26.136,70), Luana 1.

## Conclusões
1. O follow-up é etapa de venda: um terço das vendas e do valor, com retorno depois do 3º dia.
2. Há dois relógios: buquê (no dia) e jardim/plantio (5 a 8 dias). O prazo do follow-up deve seguir a categoria.
3. A diferença anúncio × WhatsApp na semana de 21 a 27/11 (13% × 20%) era ruído: no mês é 20% × 23%. A diferença real é o ticket (metade).
4. Instagram/Facebook quase não vira venda pelo WhatsApp.
5. A semana de 28 a 30/11 tem ciclo inflado (6,4 dias) pela limpeza do Atendimento Inicial em 30/11.

## Incidente do instrumento (01/12)
A 1ª coleta abortou num 403 isolado (ticket 7336448, página 2) e deixou a conta personificada na 7078. A conta foi devolvida para a 7061, e os coletores agora desfazem a personificação no `finally` e pulam o ticket com falha (commit 2926cb8). Na 2ª coleta não houve nenhum 403.
