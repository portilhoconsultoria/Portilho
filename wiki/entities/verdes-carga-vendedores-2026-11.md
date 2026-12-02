---
title: "Verdes Plantas — carga dos vendedores (novembro/2026)"
type: entity
created: 2026-12-02
updated: 2026-12-02
tags: [verdes-plantas, capacidade, rodizio, quarto-vendedor, gestao]
related: ["[[verdes-ciclo-mes-2026-11]]", "[[verdes-analise-semana-2026-11-23]]"]
status: stable
confidence: medium
---

# A equipe de 3 vendedores está sobrecarregada? (pergunta do Fernando, 02/12)

Fonte: a coleta de novembro (`semana_2026-11-01`, em 01/12) e os diários de 25/11 a 01/12. As mensagens humanas foram contadas assim: `fromMe` com `userId`, sem `flow` nem `colAuto`. O campo `sys` vem verdadeiro também nas mensagens humanas, então não serve de filtro.

## Medidas (dias úteis de novembro)

| | Carine | Jaqueline (desde 10/11) | Edimar | Douglas | Fernando |
|---|---|---|---|---|---|
| Cards novos no mês | 286 | 143 | 215 | 96 | 57 |
| Conversas atendidas por dia (mediana) | 33 | 24 (29–36 no fim do mês) | 29 | 14 | 5,5 |
| Mensagens enviadas por dia (mediana) | 244 | 160 | 141 | 48 | 24 |
| Janela de trabalho no WhatsApp | 9,1 h | 7,9 h | 9,1 h | 8,8 h | 5,5 h |
| Vendas · valor | 163 · R$ 19.567 | 31 · R$ 2.750 | 48 · R$ 36.554 | 31 · R$ 5.305 | 22 · R$ 26.137 |
| Ticket médio | R$ 120 | R$ 89 | R$ 762 | R$ 171 | R$ 1.188 |
| Mensagens por venda | 30 | 83 | 60 | 58 | 39 |

- Cards novos por semana, de 02/11 a 23/11: 119 → 169 → 211 → 268 (+30% por semana, puxado por anúncios).
- Os clientes mandam em média 620 mensagens por dia útil. Os picos são das 9h às 11h e das 15h às 17h.
- Fora do horário coberto, novembro teve 959 mensagens de cliente às 12h (6,9%, com a Jaqueline parada nesse horário) e 628 depois das 18h (4,5%, sem ninguém respondendo depois das 18h). Domingo, 243; sábado à tarde, 379.
- Tempo de resposta: 1ª resposta com mediana de 19 a 28 min nas últimas semanas; no meio da conversa, cerca de 4 min. Para quem estivesse saturado, esses tempos seriam muito maiores.

## Diagnóstico

1. **Hoje o problema é de gestão e distribuição, não de quadro.**
   - O rodízio não segue a regra (40/40/20): em 23–27/11 foram Carine 106, Edimar 79 e Jaqueline 39.
   - A pessoa mais carregada (Carine) recebe o dobro da que tem folga (Jaqueline). É ajuste da fila no DKW (Thiago).
2. **Coordenador e dono atendem cliente:** Douglas com 1.788 mensagens no mês e 14 conversas por dia; Fernando com 851. Com isso a coordenação fica sem tempo: a lista de pendências resolvida caiu de 57% para 30%, e a pilha está em 222.
3. **Trabalho administrativo atrasado aparece como "excesso":** 106 cards sem tag, 56 conversas abertas em cards encerrados, follow-up sem agendamento, cards duplicados, Atendimento Inicial que chegou a 85 cards.
4. **Buracos de cobertura:** às 12h e depois das 18h. A venda da Michele (26/11) se perdeu por resposta às 9h22 do dia seguinte.
5. **Perfis diferentes:**
   - Carine: volume, buquê, ticket baixo; é a mais eficiente em mensagens por venda.
   - Edimar: ticket alto (grama, eucalipto, serviço); ciclo de 5 a 8 dias; carteira grande e lenta para mover.
   - Jaqueline: nova (desde 10/11); ticket baixo e mais mensagens por venda — curva de aprendizado; é a melhor na tag.

## Quando o 4º vendedor passa a fazer sentido (gatilhos)

Contratar se, **com o rodízio já corrigido**, por 2 semanas seguidas:
- conversas por vendedor do rodízio ficarem acima de 40 por dia; ou
- 1ª resposta com mediana acima de 30 min, ou P90 acima de 3 h; ou
- clientes novos sem resposta acima de 15% do dia.

**Dezembro (Natal)** deve subir o volume. A tendência de +30% por semana em novembro sugere isso, mas não há série do ano anterior para confirmar. Alternativa mais barata do que contratar: reforço temporário de 15/12 a 24/12 e/ou plantão até 19h. Medir na semana de 07/12.

## Transferências entre vendedores (pergunta do Jhonatan, 02/12)

Método: card novo de novembro com resposta humana (709). Compara quem deu a 1ª mensagem com o dono atual. Também lê as notas com "passei para" ou "responsável pelo setor".

- Houve troca de vendedor em 120 cards (17%).
- Quem repassa, sobre o que respondeu primeiro:
  - Edimar 26 de 190 (14%): Carine 12, Douglas 6, Fernando 4, Jaqueline 3, Luana 1;
  - Jaqueline 22 de 123 (18%): Carine 12, Edimar 5, Fernando 4;
  - Carine 14 de 234 (6%);
  - Douglas 42 de 119 (35%): Jaqueline 16, Carine 14, Edimar 8.
- **A Carine recebe a maior parte dos repasses (42).**
- O Edimar anotou 10 vezes "passei para o responsável pelo setor" (jardim com mão de obra e plantio, orçamento fora do WhatsApp). O card fica no nome dele e vai para a Incógnita.
- **Ponto cego:** card repassado antes de qualquer resposta não deixa rastro na conversa, porque o CRM guarda só o dono atual. O histórico de transferências existe no DKW, mas o coletor não lê. Os números acima são o mínimo.
- Regras sugeridas:
  - repasse de cliente de flores vai para quem tem folga no rodízio, não para a Carine;
  - toda transferência leva uma nota no card dizendo para quem e por quê.
