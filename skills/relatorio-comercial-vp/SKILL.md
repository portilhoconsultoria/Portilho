---
name: "relatorio-comercial-vp"
description: "Relatório diário do comercial da Floricultura Verdes Plantas (e outros clientes com CRM DKW) + configuração do ambiente DKW. Use SEMPRE que Jhonatan mencionar \"relatório diário\", \"relatório do comercial\", \"relatório da Verdes Plantas\", \"relatório para o Fernando\", \"edição do relatório\", \"tempo de resposta\", \"TPR\", \"TR\", \"tags de atendimento\", \"classificação por tag\", \"encerramento por Ações\", \"mensagem agendada no follow-up\", \"cards na Incógnita\", \"notas dos cards\", \"ticket-notes\", \"nova negociação por contato\", \"travar o arrasto de coluna\", ou pedir para rodar, ajustar, enviar ou automatizar o relatório comercial de cliente no DKW."
---

# RELATÓRIO COMERCIAL DKW — Verdes Plantas

Gera o **relatório diário do comercial** a partir da base do CRM DKW e mantém o **checklist de configuração** do ambiente do cliente. Nasceu no caso Floricultura Verdes Plantas (Fernando Fernandes), mas a estrutura serve a qualquer cliente da Portilho com DKW.

> Atualizada em 22/10/2026 (edição nº 2 enviada). Mudanças desta versão: regra da versão única, seção de tempo de resposta, seção "O que eu pedi ontem", seção de classificação por tag (a partir de 22/10), `wonAt` carimbado por Ações, rotas de mensagens e de cards por coluna, envio por WhatsApp + e-mail.

---

## 0. REGRA DA VERSÃO ÚNICA — O ERRO DE 21/10

Em 21/10/2026 foi enviado ao Fernando um documento **paralelo** (só tempo de resposta, outro formato) em vez da edição nº 2 do relatório diário. O Jhonatan rejeitou.

> **O relatório é um só.** Toda informação nova entra como **seção nova da edição seguinte**, no mesmo formato, com a numeração de edição sequencial. Nunca mandar ao cliente um documento paralelo, uma "versão resumida" diferente da completa, ou um formato novo sem aprovação. Se a mensagem do WhatsApp/e-mail tiver texto, é só apresentação — os números estão no documento.

Também: **nada vai ao cliente sem o Jhonatan aprovar o formato** quando o formato muda. Edição de rotina (mesmo formato, dia novo) pode sair direto.

---

## 1. REGRA ZERO — O ERRO QUE JÁ FOI COMETIDO

Em 18/10/2026 este projeto reportou *"138 de 142 cards sem nota, regra com 0% de adoção"*. **Era falso.** O campo `observation` do negócio é preenchido pelo sistema; as notas dos vendedores ficam em outra entidade.

> **Quando um indicador der 0% ou 100% — ou saltar sem explicação — a primeira hipótese é instrumento errado, não comportamento extremo.** Validar contra o texto real antes de escrever qualquer coisa.

Casos já registrados:
- **Raspinha ≠ Venda Efetivada (27/10).** A mensagem "A Verdes Plantas preparou uma surpresa…" (columnAutomationId 56000) é a automação da **Venda Perdida**. A Venda Efetivada manda "Obrigado por escolher a Verdes Plantas"; a boas-vindas "Enquanto aguarda seu atendimento…" é a 46387. Antes de atribuir mensagem a coluna, conferir o `colAuto` nas mensagens.
- **Pós-venda não é venda nova (27/10).** Notas "já fez o pedido", "vai vir retirar", "confirmar a data da grama" e contatos da "Maria" são aviso/retirada de pedido já vendido — não pedir "Venda ganha" (risco de contar duas vezes). Regra pendente do Fernando.
- **Regra da Incógnita — DEFINITIVA, reunião de 28/10 (substitui a de 27/10):** produto identificado → **Venda Perdida, sempre com valor** (sem quantidade: menor unidade ou média de venda, ex. grama 20 m², buquê de menor valor; motivo na nota); produto NÃO identificado → Incógnita. Antes da Perdida, passa pelo follow-up. Perda sem valor volta a ser erro. Seção 2.3 = "Incógnita com produto identificado".
- **Raspinha (28/10):** ação de última tentativa para Venda Perdida (dados + visita à loja, validade 7 dias, presencial). Chegar a quem comprou NÃO é problema para o Fernando. Cliente que responde à Raspinha → negociação nova no Follow-up 1, tag RASPINHA, mensagem padrão agendada 1 dia antes do vencimento. Em aberto: destino da Raspinha vencida sem uso (sugestão: Não Comercial) e o "obrigado" pós-venda que reabre negociação.
- **Tags (28/10):** colocar ao identificar; obrigatória antes de passar de Atendimento Inicial para Vendedores; categorias = espelho do cadastro de produtos (lista final pendente do Fernando).
- **Maria (28/10):** faz avisos de pedido usando o LOGIN DA LU — cards "da Luana" no Atendimento Inicial são, em boa parte, da Maria. Avisos devem abrir/encerrar em Não Comercial (Lu configura). Separar Maria nos números quando possível.
- **Identificação (28/10):** Fernando pediu identificar casos pelo TELEFONE (nomes confundem); telefone sempre em destaque nas tabelas.
- **Card fechado que volta (29/10, medido pelo id do card):** quando o cliente escreve depois do encerramento, o DKW move o MESMO card (mesmo id, createdAt e wonAt) de volta ao Atendimento Inicial, mantendo o status. Se o vendedor reencerra na Incógnita, um ganho vira CANCELLED e a venda some (Rosenildo, cristianoxtz33). Medir na seção 2.3 do diário: cards com status ≠ OPEN no Atendimento Inicial. Orientação: devolver para Venda Efetivada, não reencerrar.
- **Cards duplicados** nascem quando o cliente volta a escrever e o DKW abre negociação nova; o vendedor encerra um pelo Ações e arrasta o outro. Tratar como causa de sistema.
- **Layout novo do DKW (26/10):** o menu da conta (com "Personificar empresa") fica no bloco do usuário, no rodapé da barra lateral; o botão de voltar virou "Sair da personificação". O `pers.js` antigo deixou a conta personificando a cliente (7078) — **sempre conferir `empresaAoFinal` = 7061** e, se não, desfazer antes de qualquer outra coisa.
- `observation` lido como nota (18/10).
- `wonAt` passou a ser carimbado em **todo encerramento pelo botão Ações** (Incógnita, perda e ganho) desde que os 4 estados foram liberados em 20/10. Contar "ganho" por `wonAt` fez o indicador saltar de 191 para 220 sem nada ter piorado. **Ganho = `status === "WON"`.** (21/10)
- `sendBySystem` vem `true` também em mensagem humana — não serve para separar automação (21/10).
- O card "Tempo de resposta" do painel (Relatórios › Conversas) mostra **segundos rotulados como minutos** e inclui automação — não usar como TPR/TR (21/10).

**Em todo relatório, declarar o que NÃO foi medido, em seção própria.** Nunca inventar número; sempre separar o que foi lido do que foi concluído. Conferir totais citados no texto contra a coleta do dia (em 22/10 saiu "9.839 mensagens" — número da coleta semanal — num relatório diário de 2.332).

---

## 2. ACESSO AO DKW

Painel: `https://gestao.portilhoconsultoria.com.br` · API do painel: `https://api.integrador-crm.com`

**Headers** (montar DENTRO da página, nunca copiar o token para fora):

```js
const c = s => (s||'').replace(/^"|"$/g,'');
const h = { Authorization: 'Bearer ' + c(localStorage.getItem('token')),
            TENANT: 'portilho-gestao-comercial-inteligente' };
```

**Personificar o cliente**: menu ⋮ no rodapé da barra lateral → *Personificar empresa* → Floricultura Verdes Plantas Ltda → Confirmar. Na janela "Qual empresa é a sua?" → **"Agora não"**. Confirmar lendo `localStorage.user` → `company.id === 7078` e `personificated: true`. **Desfazer ao final** (botão "Voltar para empresa original"; volta a 7061). Antes de abrir o menu, fechar anúncios do painel ("Novidades do DKW System") com Esc ou "Dispensar" — eles cobrem o menu.

**Rodando na nuvem (Claude Code / rotina):** Playwright + Chromium (`/opt/pw-browsers/chromium`), login com as variáveis `VP_ROBO_EMAIL` / `VP_ROBO_SENHA` (hoje são a conta da Portilho, que personifica — o usuário-robô dentro da Verdes ainda não existe). Kit pronto: `kit_tpr_tr.sh` na pasta verdes-plantas do Drive (recria `ferramentas/tpr-tr/`). Domínio `storage.integrador-crm.com` (imagens/logo) costuma estar bloqueado na nuvem — não é necessário.

**Caminho recomendado de longo prazo:** usuário-robô dentro da empresa do cliente, perfil de leitura. Credenciais em variável de ambiente, nunca no código.

---

## 3. ROTAS

| O quê | Rota |
|---|---|
| Negócios (base inteira) | `GET /commercial-order?pageNumber=N&pageSize=40` |
| Cards de uma coluna (com tags) | `GET /commercial-order/step/{stepId}?sortBy=lastMessageHour&sortDirection=DESC&archived=false&timezone=UTC&pageNumber=N` |
| **Mensagens de um ticket** | `GET /messages/{ticketId}?pageNumber=N` (página 1 = mais recentes; `hasMore`) |
| **Notas do card** | `GET /ticket-notes/contact/{contactId}?commercialOrderId={orderId}` |
| Mensagens agendadas | `GET /schedules?pageNumber=N` (`status` PENDENTE/ENVIADA, `sendAt`, `sentAt`, `contactId`) |
| Tags cadastradas | `GET /tags/list` |
| Etapas do funil | `GET /commercial-sales-step` |
| Usuários | `GET /users?pageNumber=1` |
| Contato | `GET /contacts/{id}` (**plural**) · busca: `GET /contacts/?searchParam=<8 últimos dígitos>` |
| Tickets de um contato | `GET /tickets?searchParam=<8 últimos dígitos>&showAll=true` |
| Tempo de resposta do painel | `GET /dashboard/chats?timezone=UTC&date_from=AAAA-MM-DD&date_to=AAAA-MM-DD[&userIds=N]` — **segundos, inclui automação; não é TPR/TR** |

**Campos e armadilhas medidas:**

- `pageSize` tem teto **40**; só `pageNumber` avança. `commercialSalesStepId` como filtro de query **é ignorado** — paginar tudo e filtrar em memória. A base traz negócios de outros funis: filtrar pelas 8 etapas do pipeline 10541.
- Negócio: `status` (OPEN · WON · LOST · CANCELLED · nulo), `amount`, `wonAt`, `lostAt`, `lostReason`, `lastTimeMoved` (só o último movimento), `userId`, `contactId`.
- **Encerrado por Ações** = `status` ≠ OPEN/nulo. **Arrastado** = card numa coluna de encerramento com `status` OPEN/nulo.
- **Ganho = `status === "WON"`**, nunca `wonAt` (ver Regra Zero).
- `observation` do negócio **não é** a nota do vendedor.
- **Quem escreveu cada mensagem** (rota `/messages/{ticketId}`): `fromMe` **funciona** aqui (true = loja). Vendedor = `fromMe` + `userId` preenchido (o texto traz o prefixo `*Nome:*`). Automação = `fromMe` sem `userId`. Cliente = `fromMe` false. Em outras rotas o `fromMe` veio sempre `false` — conferir na rota usada.
- **Tags:** `tags` = tag do **contato** (acompanha o cliente para sempre; um card novo herda GRAMA de agosto). `orderTags` = tag do **card** (desta negociação). Classificação do atendimento = `orderTags`.
- Download programático (Blob + `a.click()`) **não funciona** na aba automatizada.

**Verdes Plantas — pipeline 10541, companyId 7078:**

```
44341  Atendimento Inicial      69421  ATENDIMENTO VENDEDORES
36971  FOLLOW-UP 1              113074 FOLLOW-UP 2
32318  VENDA EFETIVADA          36613  VENDA PERDIDA
121919 NÃO COMERCIAL            44334  INCÓGNITA
```

Usuários: Carine 21035 · Douglas 15948 · Edimar 12198 · Fernando 12152 · Luana 28637 · Jaqueline 12197 · Portilho 12107.

---

## 4. AS REGRAS DO CLIENTE QUE O RELATÓRIO COBRA

Fechadas com o Fernando em 20/10/2026:

1. **Encerramento só por Ações** — venda ganha (com valor), venda perdida (com motivo), incógnita, não comercial. Arrastar a coluna **não contabiliza**.
2. **Manutenção × encerramento:** arrastar coluna é manutenção (Atendimento → Vendedores → FU1 → FU2); Ações é encerramento.
3. **Todo card em Follow-up precisa de mensagem agendada.** Definição de FU1/FU2 revista em 10/11 (seção 5-0): FU1 = aguardando o cliente; FU2 = respondeu e renegociou; sem contato = Venda Perdida.
4. **Coluna Atendimento esvaziada todo dia** — só quem está em atendimento naquele dia.
5. **Nota com data.** `parou de responder, reativei · retorno dia 23`.
6. **Incógnita só para quem não se sabe o que aconteceu.** Se a nota diz que comprou → Venda Efetivada; se diz por que perdeu → Venda Perdida com motivo.
7. **Contato recorrente gera nova negociação**, não reusa o card.
8. **Classificar o atendimento por tag no início** (pedido do Jhonatan em 22/10): todo atendimento iniciado recebe a tag do tipo — buquê, grama, paisagismo etc.

Expediente: **segunda a sexta, 08:00–18:00**. Sábado não publicado — fica fora do cálculo até o Fernando confirmar.

---

## 4-999. MEMÓRIA DA ANÁLISE — não reanalisar do zero (Jhonatan, 28/11/2026)

Toda análise que gasta leitura (conversas de "onde travou", vendas, ciclo, semanal) fica guardada em dois lugares, no mesmo commit do relatório:
1. **Dados derivados** em `relatorios/dados/`:
   - diário: copiar o `conversas.json` da coleta para `relatorios/dados/dia_AAAA-MM-DD/`;
   - semanal: `semana.json`, `gerencia.json`, `encerramentos_semana.json` e os `conversas_*.json` dos dias, em `relatorios/dados/semana_<inicio>/`.
   
   As mensagens brutas NÃO ficam guardadas (peso e conteúdo de clientes).
2. **Conclusões no vault:**
   - semanal: página `wiki/entities/verdes-analise-semana-<inicio>.md`, com números de fechamento, conclusões da leitura, decisões, hipóteses a testar e como reaproveitar (modelo: semana de 23/11);
   - diário: acrescentar 2–3 linhas de conclusão na página da semana em curso.

Antes de analisar uma semana nova, ler a página da semana anterior (hipóteses a testar). Para refazer um relatório já feito, usar `relatorios/dados/` e a página do vault, sem coletar de novo.

## 5-000. DECISÕES DE 24/11/2026 (Jhonatan, sessão nova)

- **Retorno dos vendedores** = nota no card começando com "Retorno:" — o relatório lê e soma.
- **Complementar, não substituir:** construímos aqui o motor que achamos melhor; o que o Fernando faz no ChatGPT dele continua e é complementado. **Destino provável do motor: virar skill no GPT da própria empresa** (hoje roda no Claude, com tokens do Jhonatan). Por isso: indicadores especificados num catálogo neutro, cálculo em scripts Python sem dependência do Claude, acesso por usuário-robô da Verdes. ERP (SIGCLOUD) não está conectado aqui.
- **Relatório do Douglas: só começa a ser emitido depois de o Jhonatan revisar e aprovar.**
- **Duas camadas (decisão da presidência, confidencial — não citar a origem a ninguém):** relatório de **coordenação** (Douglas; caso individual — é o diário + pendências de hoje, muda só o destinatário) e relatório de **gerência** (Fernando; rotina da coordenação e tendência, **sem nome, telefone nem quebra por vendedor**). Desenho em `comunicacoes/2026-11-24_Desenho_Relatorio_Gerencia_VP.md`, aguardando aprovação. **A comunicação ao Fernando é da presidência: até ela acontecer, o diário segue para o Fernando como está** e não se acrescentam ao diário novas listas por vendedor.
- **Desenho v2 aprovado (24/11):** três artefatos — relatório de gerência semanal (seg 8h), sinal diário da coordenação (9h30, ✓/✗ sem lista; ✓ a partir de 50% da lista resolvida em 24h) e 15 min semanais Fernando × Douglas com pauta do Douglas. Só entra em vigor quando o diário passar ao coordenador. Protótipo: `relatorios/gerencia/` + `ferramentas/tpr-tr/gerencia.py` (lista de telefones internos da equipe a confirmar).
- **"39% das vendas efetivadas sem valor"** é a base inteira com histórico: medido 32% (411/1.285) na base, **1% desde 20/10**. Não usar 39% como atual.
- **Feriado sem atendimento** (nenhuma mensagem de vendedor) entra em `FERIADOS` no `tpr_tr.py` — o relógio do TPR não corre (20/11/2026).
- Responsáveis e travas do CRM: rascunho em `comunicacoes/2026-11-24_Responsaveis_e_Travas_CRM_VP.md`. Thiago: o Jhonatan está tratando direto; a mensagem de 18/11 fica parada até ele pedir.

## 5-00. DECISÕES DE 18/11/2026 (reunião Jhonatan × Fernando + respostas do Jhonatan) — valem a partir da edição nº 22

- **Papéis:** Fernando = gestor comercial (acompanha os relatórios do Douglas e certifica que o trabalho é feito). Douglas = **coordenador** comercial (acompanha a execução dos vendedores). Não chamar o Douglas de "gestor".
- **Rodízio:** regra do Fernando no grupo do CRM (12/11): Jaqueline 40 · Carine 40 · Edimar 20; Douglas fora do rodízio.
- **Grupo "CRM - Verdes Plantas"** (ticket 9214242 no DKW da Portilho): ler antes de redigir; decisões e mudanças de configuração entram na seção de configuração.
- **Processo é a base, o relatório mede o processo** (mapa em comunicacoes/2026-11-18_Mapa_Processo_Comercial_VP.md).
- **Leitura das conversas (conversas.py → conversas.json):** ciclo da venda (início da conversa daquela venda → Venda ganha) por categoria; venda ganha com PDF do pedido, Pix e comprovante; **onde travou** (Incógnita/Venda Perdida do dia) — a classificação automática é 1ª passagem: eu leio os trechos e corrijo antes de publicar; o Douglas só confirma/corrige; rotina de 1 minuto no follow-up (tag, valor, mensagem agendada, nota); conversão por categoria.
- **Avaliar uma interação = conversa do WhatsApp + notas do card.** Nunca julgar um card só pela conversa (ligações e repasses ficam nas notas). Proposta ao Fernando (pergunta no relatório e no checklist): toda ligação vira nota no card; ligação sem nota conta como etapa não feita.
- **Cortes do relatório:** só depois que o Fernando responder o checklist. Até lá, só acrescentar.
- **Relatório do Douglas:** nesta 1ª etapa vai para o Fernando (seção/PDF próprio) até a estrutura estabilizar; depois, direto para o Douglas.
- **SIGCLOUD:** o que só o SIGCLOUD confirma vai como lista para o Fernando conferir (venda ganha sem baixa, cliente que pode ter comprado na loja, grama × estoque, pedidos em aberto).
- **Documentos de 18/11** em comunicacoes/2026-11-18_*.md (mapa, Douglas, checklist → Jhonatan revisa antes do Fernando; mensagem ao Thiago → Jhonatan envia).

## 5-0. NOVA ORDEM DO RELATÓRIO (Jhonatan, 10/11/2026) — vale a partir da edição nº 16

**Regra:** primeiro **tudo o que o Fernando pediu** (Parte 1), depois **as leituras da Portilho** (Parte 2). Por ora só se acrescenta; o corte de páginas será decidido numa reunião do Jhonatan com o Fernando (hoje são 3–4 páginas, o que é demais). Os números saem de `dados_edicao.py` (chaves abaixo).

**FU1/FU2 — definição nova (reunião de 10/11, transcrição Fireflies 01M72VEB2FBE1G2PTE13C5STDA). Substitui "FU1 = D+2, FU2 = D+7":**
- **FU1** = aguardando o cliente. Todo card precisa de mensagem agendada. Se o cliente não respondeu, **continua no FU1** com nova mensagem agendada.
- **FU2** = só quem respondeu e renegociou (lead quente, "pré-acertado"). Também é imprescindível ter mensagem agendada. **O FU2 é mais importante que o FU1.**
- Sem contato nenhum → **Venda Perdida**, não FU2.
- O critério é **interação, não tempo nem produto**.
- **Série:** FU1+FU2 somados até 09/11 (referência). Separados desde 10/11. A **meta** (100% com mensagem agendada) só vale **a partir do treinamento** com os três vendedores, que ainda não tem data. Declarar isso no relatório; não trocar a série em silêncio.

**Rodízio:** Carine 40% · Douglas 40% · Edimar 20%, desde 27/10. O Edimar foi reduzido de propósito, para focar grama e eucalipto. Fernando, Luana e Jaqueline ficam **fora do rodízio** e aparecem sempre separados. Comparação justa: **taxas primeiro** (tempo de resposta, % encerrado pelo Ações, conversão), **volume como contexto** — as duas visões. Princípio do Jhonatan: **"quem está fazendo melhor recebe mais"**.

**PARTE 1 — O QUE VOCÊ PEDIU** (cada bloco cita a data do pedido):
1. **Atendimentos novos por vendedor × tempo de resposta** (10/11: "não estão vencendo responder"). Chave `s6b_entrada`.
   - Cliente novo contado **por quem deu a 1ª resposta**, com "mesmo dono do card?" (sim/não, e de quem era). Isso também mede o pedido de transferência automática de 03/11.
   - Sem resposta conta para o dono do card. Rodízio e fora do rodízio em tabelas separadas.
   - Ao lado, os cards criados no dia por dono (`s7_tags.por_vendedor.iniciados`), que é o que o rodízio entregou.
   - Atenção: "cliente novo" do TPR = escreveu sem conversa humana nas últimas 24 h (inclui cliente antigo que volta); "card criado" é outra contagem. Não misturar.
2. **Follow-up 2 e Follow-up 1, separados — FU2 primeiro** (10/11 e 27/10). Chave `s3_followup.fu2/fu1` (cards, com agendamento, com nota, por vendedor) e a série `serie_separada`. A nota de série vai no texto.
3. **Motivo da perda: preenchimento e qualidade** (10/11: "quantos por cento das perdas não têm"). Chave `s8b_motivo_perda`.
   - % com motivo e % com valor, no dia e desde 20/10.
   - Categorias. Destacar **"cliente sem retorno (não explica a perda)"**: está preenchido, mas não explica.
   - É classificação por palavra-chave: dizer que é aproximada.
4. **Distribuição 40/40/20 e desempenho por vendedor — taxas e volume** (27/10 e 10/11). Chave `s8c_desempenho`.
   - Por vendedor: tempo de resposta, sem resposta, % pelo Ações, vendas (n e R$), conversão entre encerrados, carteira.
   - Edimar: o que mais fatura e o que menos organiza (leitura do Fernando, 10/11) — mostrar valor ao lado de organização.
5. **Encerramento pelo Ações e regra da Incógnita** (20/10 e 28/10). Seção 2 antiga.
6. **Cards parados no Atendimento Inicial** (27/10: "prazo máximo"). Seção 5 antiga.
7. **Feito e pendente — PDF de pendências** (30/10). Resumo e as 3 prioridades.
   - O PDF agora separa **FU2 sem agenda** (logo após "venda reaberta") de **FU1 sem agenda**.
   - Inclui as conversas abertas nas colunas de encerramento e os avisos da Maria.
8. **Pontos de configuração que ele levantou** (03/11), só o que dá para medir. Chave `s8d_automacoes`.
   - A ação 55993 disparou? (`acao_55993_disparou`).
   - Disparos de boas-vindas (46387), Raspinha (56000) e "obrigado".
   - Vendas que voltaram ao atendimento (o card que volta).

**PARTE 2 — LEITURAS DA PORTILHO:**
- tags;
- notas;
- carga total;
- os casos de card que volta (Ivair etc.);
- o que mais a leitura do dia mostrar;
- "Como este relatório é feito" (com o que não foi medido).

A estrutura antiga abaixo (seções 1–11) continua valendo como definição de cada bloco.

## 5. ESTRUTURA DO RELATÓRIO DIÁRIO

Destinatário: o dono. Lê em PDF, decide rápido. Título fixo **"Relatório diário do comercial"**, subtítulo `Floricultura Verdes Plantas · movimento de DD/MM/AAAA · edição nº N`. Abre com 2–3 linhas ao Fernando (a novidade do dia, boa primeiro). Ordem das seções antes de 10/11 (a ordem atual é a da seção 5-0):

**1. O que aconteceu hoje.** Cards movidos no dia (`lastTimeMoved` no dia, horário de Brasília) por destino. Comparar com a edição anterior e dizer a hora do corte.

**2. Encerramentos que não contaram.** Abre com "X dos Y encerramentos passaram pelo Ações".
- 2.1 vendas que entraram em Venda Efetivada sem Ações (`status` ≠ WON) ou sem valor — "N de M";
- 2.2 perdas sem `lostReason` — **listar todas** as N do "N de M". Checar se há card gêmeo do mesmo contato encerrado certo (duplicidade);
- 2.3 Incógnita cuja nota indica venda (`já fez o pedido`, `comprou`, `vem buscar`, `vai vir`, `vai passar na loja`, `veio até a loja`, `entregamos`) ou motivo de perda (`caro`, `mais barato`, `frete`, `outra cidade`, `desistiu`, `não temos`), e cards `WON` parados na Incógnita;
- 2.4 acumulado (série por data): perdida sem motivo · efetivada sem valor · **ganhos (status WON) fora da Venda Efetivada** — linha de base 124 em 21/10.

Sempre com **vendedor, cliente, telefone, valor e o trecho da nota**.

Kit automático: `rodar_edicao.sh <dia> <dados_anterior.json>` gera `dados.json` com todas as seções (`dados_edicao.py`); a sessão redige o texto no formato da edição anterior e preenche `pedidos_amanha` (texto + telefones), que viram a seção "O que eu pedi ontem" da edição seguinte.

**3. Mensagem agendada no Follow-up.** Cards em FU1+FU2 × com agendamento pendente (`sentAt` nulo, `sendAt` futuro, join por `contactId`). Série dia a dia. Totais da base (pendentes / história).

**4. As notas do dia.** Quantas (nos cards movidos no dia), por quem, quantas com data/prazo.

**5. A coluna Atendimento.** Contagem por coluna ativa e **quantos dormiram** (cards em Atendimento Inicial/Vendedores sem nenhum movimento no dia).

**6. Tempo de resposta.** TPR e TR por vendedor (mediana e P90), contra a meta de 4 min (TPR) e a proposta de 15 min (TR). Sem resposta no fim do dia e as que chegaram após 18h (não são atraso). Definições na seção 6-A.

**7. Classificação do atendimento por tag** (a partir da edição de 22/10). Nos atendimentos **iniciados no dia** (cards criados no dia no pipeline 10541): quantos receberam tag no card (`orderTags`), quais tags, por vendedor; quantos ficaram sem tag de tipo. Separar **tag de tipo** (BUQUES, GRAMA, FLOR DE PRESENTE, FLOR DE CORTE, PLANTAS ORNAMENTAIS, FRUTÍFERAS, ÁRVORES DE SOMBRA, PALMEIRA, CEDROS, EUCALIPTO, TREPADEIRA, FORRAÇÃO, PEDRA, TERRA/SUBSTRATO, VASOS, CESTA DE CAFÉ) de **tag de processo/campanha** (Follow-up, ORÇAMENTO, QUALIFICADO, PEDIDO DE CLIENTE, MENSAGEM AGENDADA, REMARKETING, SEMI PRESENCIAL, IA DESATIVADA, FORNECEDOR, 700, FESTIVAL DE PRIMAVERA, FINADOS CRISANTEMOS 2025, RASPINHA VP, SORTEIO RADIO). Tag do contato (`tags`) aparece à parte, como herança — não conta como classificação do dia. **Não existe tag PAISAGISMO** (medido 22/10): reportar até ser criada.

**8. Carga do dia por vendedor.** Cards ativos (Atendimento, Vendedores, FU1, FU2) por vendedor, com série dia a dia (para a decisão de redistribuir leads).

**9. O que eu pedi ontem.** Cada pedido da edição anterior com a situação de hoje (feito / não feito), relido na base pelo telefone do contato.

**10. O que eu peço para amanhã.** No máximo 4 itens, nominais, acionáveis hoje.

**11. Como o relatório é feito.** Fonte, hora da leitura, volume lido (números da coleta **do dia**) e o que ainda não entra. Correções de edições anteriores, assumidas aqui.

### 6-A. Tempo de resposta — definições (TPR/TR)

Fonte: `/messages/{ticketId}` dos tickets dos cards com mensagem no dia. Relógio só no expediente; fora dele começa na abertura do dia útil seguinte. Só vendedor humano para o relógio.
- **Bloco** = mensagens consecutivas do cliente; relógio na primeira. Cliente que volta após >24 h de silêncio abre bloco novo (o anterior fecha como abandonado).
- **TPR** = bloco sem resposta humana no ticket nas 24 h anteriores. Os demais blocos são **TR**.
- Respondido fora do expediente (ex.: sábado) sai da mediana e é contado à parte. Sem resposta até a coleta: separado entre "prazo correndo" e "chegou após 18h".
- Reportar **mediana e P90**, nunca média. Regras assumidas, a validar com o Fernando.
- Limitação: "ok/obrigado" de encerramento conta como bloco sem resposta.

### Tom

- Reconhecer o que está certo antes de apontar o que está errado, com número.
- Quando um vendedor acerta, citar nominalmente como modelo.
- Erro do consultor se assume no corpo do documento, não em nota de rodapé.
- Nunca transformar falha de desenho em cobrança de pessoa: se a Incógnita é a única saída sem exigência, o problema é a saída.
- Não escrever "o sistema calcula sozinho" nem "relatório automático" enquanto a montagem passar pelo consultor.

---

### 5-B. Análise semanal (desde 27/10/2026)

**Desde 10/11:** a semanal segue a mesma ordem da seção 5-0 (Parte 1 = pedidos do Fernando; Parte 2 = leituras da Portilho). FU2 e FU1 separados, entrada por quem respondeu primeiro, qualidade do motivo da perda e desempenho por vendedor (taxas + volume), agregados na semana.

Pedido do Jhonatan em 27/10: **análise semanal da semana seg–sáb, enviada ao Fernando todo sábado às 13h** (WhatsApp + e-mail, mesmo canal do diário). Tarefa agendada "Análise semanal Verdes Plantas — sábado 13h" acorda a conversa às 12h07 (sáb). A nº 1 é a semana 19–24/10 (linha de base).

- Método completo, agentes (A1 tempo de resposta · A2 qualidade do encerramento · A3 follow-up e estoque parado · A4 tags · A5 carga · A6 coorte · A7 "não temos" · A8 motivo de perda real · A9 comportamentos da conversa · A10 experimentos · orquestrador estatístico) e fontes: `relatorios/semanal/Proposta_Analise_Semanal_Verdes_Plantas.md`.
- Kit: `rodar_semana.sh <segunda> <último dia>` → `coletar.js` + `coletar_semana.js` + `semana.py` → `semana.json`. Leva ~20–30 min.
- Regras do orquestrador: com < 6 semanas de série, "linha de base em formação" e **nenhum alarme**; depois, só 3 regras de sinal (ponto fora do limite; 8 semanas do mesmo lado; 3 de 4 perto do limite). Tempo = mediana/P90; proporção com n à vista; vendedor com n < 10–15 não é comparado.
- Tom: sistema antes de pessoa; no máximo 3 decisões pedidas ao dono; nunca ranking.
- Limite da base: o DKW guarda só a última movimentação do card — movimento e carga por dia vêm dos `dados_edicao` diários.
- Série semanal em `relatorios/semanal/serie_semanal.json`.

## 6. SAÍDA EM PDF E WORD

Usar `timbrado_engine.py` (markdown → PDF timbrado) e `gerar_doc.py` (PDF + .docx do mesmo markdown).

**Padrão visual obrigatório (Jhonatan, 27/10):** todo documento ao Fernando — diário, semanal ou qualquer outro — sai no **timbrado da Portilho** pelo `gerar_doc.py`: mesmas cores (azul #1C6086), cabeçalho, rodapé com página, margens e fonte do relatório diário. Nunca gerar PDF por outro caminho nem inventar layout novo. Antes de enviar, renderizar as páginas e comparar com a última edição diária.

```python
from timbrado_engine import gerar_pdf
gerar_pdf("Relatorio_Diario_Verdes_Plantas_<dd-mm>.pdf", md, marca="portilho")
```

- **marca `portilho`** — cliente, vendedores, qualquer pessoa de fora.
- **marca `conselho`** — somente conselheiros. **Nunca** em documento que vá para cliente ou colaborador do cliente: O Conselho é confidencial.
- No Linux a fonte é a Carlito do sistema (`/usr/share/fonts/truetype/crosextra`). Sem `assets/logo_portilho_ic_branco.png`, o cabeçalho escreve "PORTILHO Inteligência Comercial" em texto branco.
- Símbolos ✅/❌ não existem na fonte: virar "(na meta)"/"(fora)".
- Renderizar as páginas (`pdftoppm`) e conferir antes de enviar.

Padrão completo: `wiki/entities/padrao-documentos-portilho.md`.

---

## 7. ENVIO

Autorizado pelo Jhonatan em 22/10/2026. **Desde 30/10: todo dia útil às 19h** (tarefa às 18h31), com o movimento do próprio dia. **Dois PDFs:** o relatório diário (seções 9 e 10 viram resumo: X resolvidas, Y abertas + até 3 prioridades) e o **"Pendências do comercial"** (`coletar_pendencias.js` + `pendencias.py`, lista acumulada em `relatorios/pendencias/`, uma seção por vendedor, só para o Fernando; grupos: venda reaberta, ganho fora da Efetivada, arrastado desde 21/10, encerrado com conversa aberta, parado no Atendimento Inicial, follow-up sem agenda, sem tag; avisos da Maria contados à parte com retorno do cliente). `enviar.js - "texto"` manda só texto (via JSON; FormData sem anexo responde 200 e NÃO grava — sempre conferir na conversa). **Nunca pular dia útil** (Jhonatan, 30/10): feriado inclusive — floricultura vende mais em datas como Finados; sem movimento, o relatório sai igual. **Nunca enviar com coleta em andamento** — a personificação é da conta e o envio recusa se a empresa não for 7061. Antes (até 29/10): às 20h (leitura depois das 18h; edição nº 3 = quinta 22/10). Tarefa agendada "Relatório diário Verdes Plantas — 20h" acorda a conversa Comercial Verdesplantas às 19:41 (seg–sex), que já tem Drive, Gmail e o kit:

1. **WhatsApp ao Fernando** pelo DKW **da Portilho** (empresa 7061 — nunca pelo WhatsApp da cliente): contato "Fernando - Verdes Plantas" (id 5517468, +55 42 99958-9335). Script `enviar.js <pdf> "<legenda>"` acha a conversa sozinho e confere a empresa. Legenda só apresenta; números ficam no PDF.
   **Formato da legenda do WhatsApp (Jhonatan, 28/10):** nunca um bloco só. Saudação sozinha na 1ª linha, linha em branco entre os blocos, destaques em tópicos curtos, negrito do WhatsApp (`*texto*`) só nos títulos. Modelo do diário:

   ```
   Fernando, boa noite!

   Segue o *relatório diário do comercial* — edição nº N, movimento de DD/MM.

   *Destaques do dia:*
   • <destaque 1, uma linha>
   • <destaque 2, uma linha>

   *Para amanhã:* <1 linha — os pedidos estão na seção 10>.

   Qualquer dúvida, estou à disposição.
   ```

   Semanal: mesmo modelo, com "*análise semanal do comercial* — nº N, semana de DD a DD/MM (segunda a sábado)", "*Destaques da semana:*" e "*Três decisões para você* estão na primeira página." Passar a legenda ao `enviar.js` com quebras de linha reais (`$'...\n...'` no bash).
2. **E-mail** para **`verdes_plantas@yahoo.com.br`** com o relatório no corpo (HTML de `md_html.py`, mesmo conteúdo do PDF). Assunto: `Relatório diário do comercial — Verdes Plantas — movimento de DD/MM (edição nº N)`.
   **Conferência do envio (22/10):** o POST devolve 200 antes de o WhatsApp entregar. O envio vai para o `@lid` do Fernando (mesmo identificador dos áudios dele), e no celular do Jhonatan pode não aparecer na hora — em 22/10 ele achou que não tinha chegado e reenviou, duplicando. Depois do envio, ler `/messages/4719278` e reportar o `ack` da mensagem (1 enviada · 2 entregue · 3 lida); só dizer "entregue" com ack ≥ 2.
3. Salvar o markdown da edição no Drive (pasta `relatorios` da verdes-plantas) — marca o dia como enviado e evita reenvio.

No Railway (`D:\portilho-agente`) existe `alerta_email.py` (SMTP Gmail) — alternativa ao conector Gmail.

---

## 8. CHECKLIST DE CONFIGURAÇÃO DO AMBIENTE

Perguntas a fazer ao suporte do DKW quando o ambiente de um cliente ainda não força as regras:

1. *"Para cada contato que entra no atendimento inicial, precisamos que gere uma **nova negociação** e siga o fluxo do CRM. Como fazemos isso?"*
2. *"Como **impedir que um card seja movido manualmente** para Venda Efetivada, Venda Perdida, Não Comercial e Incógnita? Queremos que a entrada nessas colunas só aconteça pelo botão Ações."*
3. *"O DKW consegue **criar mensagem agendada automaticamente** quando o card entra em Follow-up 1 e Follow-up 2?"* (os prazos D+2/D+7 caíram em 10/11: o critério é interação, não tempo)
4. *"O card 'Tempo de resposta' (Relatórios › Conversas) mostra segundos rotulados como minutos e conta mensagem automática — podem corrigir e documentar `userIds` na API?"* (mensagem pronta em `comunicacoes/2026-10-21_dkw_tempo-de-resposta.md`).
5. *"É possível tornar a tag de tipo de atendimento obrigatória ao mover o card de Atendimento Inicial?"* (sustenta a regra 8).

Conferir também que os **quatro estados** aparecem em Ações (venda ganha, venda perdida, incógnita, não comercial) e que existe tag para cada tipo de atendimento (em 22/10 faltava PAISAGISMO).

> **Princípio que organiza o checklist:** regra que só serve ao gestor não se sustenta por disciplina. Antes de pedir comportamento novo, procurar o botão que faz aquilo acontecer sozinho. Foi assim que o encerramento por Ações resolveu, numa tarde, o que quatro semanas de cobrança não tinham resolvido — em 21/10, 43 de 56 encerramentos já passaram por ele.

## 4-1000. DECISÕES DE 02/12/2026 (Jhonatan)
- **Dados de cliente no repositório: LIBERADO.** Relatórios, dados_edicao, pendências e coletas com nome, telefone e trecho de conversa de cliente vão para o repositório privado `portilhoconsultoria/portilho`, com commit e push normais. A autorização é do Jhonatan, que assume o risco.
- **Todo PDF gerado vai também para o Jhonatan na conversa**, como anexo para download: `SendUserFile` com `display: "attach"`. Ele não consegue abrir os arquivos .md pelo app. Vale para o diário, as pendências, o semanal, o mensal e as análises avulsas. O PDF também fica salvo no repositório, ao lado do .md.

## DOCUMENTO MESTRE DO PROCESSO COMERCIAL (15/12/2026)

`comunicacoes/2026-11-18_Mapa_Processo_Comercial_VP.md` é o **documento mestre do processo comercial** da Verdes (Jhonatan, 15/12). Toda configuração do CRM, automação, fluxo do Glívan ou pergunta ao Fernando é conferida contra ele antes: o que ele já responde não vira pergunta. Pontos que ele fixa: venda ganha só com comprovante; vendedor encerra a conversa; Venda ganha envia a conversa ao Financeiro (Maria); destino de quem não responde (Incógnita × Follow-up × Venda Perdida); rotina de 1 minuto no follow-up; IA salva nome e sugere tag; card chega ao vendedor já em Atendimento de Vendedores. Confirmação do Fernando sobre a configuração: `comunicacoes/2026-12-15_Briefing_CRM_Confirmacao_Fernando.md`.
