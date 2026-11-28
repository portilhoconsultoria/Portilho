# Handoff — Comercial (e o que existe de marketing) · Floricultura Verdes Plantas
### Estado em 28/11/2026 · da sessão "Comercial Verdesplantas 2" para outra sessão · INTERNO (Jhonatan/Portilho)

> Este documento resume o que foi definido sobre o comercial da Verdes Plantas até 28/11/2026. É para uma sessão nova se situar sem reler tudo. Onde houver detalhe, ele aponta o arquivo no repositório `portilhoconsultoria/portilho` (branch `main`).

---

## 0. Leia primeiro (nesta ordem)

1. `skills/relatorio-comercial-vp/SKILL.md` — a rotina dos relatórios, as regras e a seção "5-000. Decisões de 24/11/2026".
2. `comunicacoes/2026-11-24_handoff_sessao_comercial_vp.md` — o histórico de 21/10 a 19/11: reuniões, propostas de CRM, pendências antigas.
3. `comunicacoes/2026-11-24_Desenho_Relatorio_Gerencia_VP.md` — o desenho em duas camadas (v2, aprovado).
4. `comunicacoes/2026-11-18_Mapa_Processo_Comercial_VP.md` e `comunicacoes/2026-11-18_Gestor_Comercial_Douglas_VP.md` — o processo e o papel do coordenador.
5. `comunicacoes/2026-11-24_Responsaveis_e_Travas_CRM_VP.md` — rascunho v1, ainda sem revisão do Jhonatan.

---

## 1. Quem é quem

| Pessoa | Papel | Observação |
|---|---|---|
| **Fernando** | Dono e gestor (gerência) | Recebe hoje o diário e o semanal de gerência. Também vende e tem cards no usuário dele. |
| **Luana** | Sócia | Atende loja e Não Comercial. |
| **Douglas** | Coordenador de vendas | Fora do rodízio desde 12/11. Recebe a camada de coordenação, que **ainda não começou** (ver §3). |
| **Carine, Jaqueline, Edimar** | Vendedores do rodízio | Regra de 12/11: Jaqueline 40% · Carine 40% · Edimar 20%. |
| **Thiago** | Suporte DKW | Configuração do CRM (rodízio, automações). O Jhonatan trata direto com ele; a mensagem de 18/11 segue em espera. |
| **Diego** | Responsável pelo sistema | Consta na ficha do cliente. |
| **Jhonatan / Portilho** | Consultoria | Envia tudo pelo DKW da Portilho. |

**Contatos:** ficha do cliente no ClickUp, doc "Ficha do Cliente — Floricultura Verdes Plantas" (`2ky3puuj-6933`), tabela Contatos. **A Carine não está na ficha.** O Jhonatan vai incluir o número.

**IDs no DKW:**
- Usuários: Carine 21035, Douglas 15948, Edimar 12198, Fernando 12152, Luana 28637, Jaqueline 12197, Portilho 12107.
- Pipeline 10541, colunas: Atendimento Inicial 44341 · Inicial (Meta) 132981 · Atendimento de Vendedores 69421 · Follow-up 1 36971 · Follow-up 2 113074 · Venda Efetivada 32318 · Venda Perdida 36613 · Não Comercial 121919 · Incógnita 44334.

---

## 2. Ambiente e limites técnicos

- **CRM:** DKW. O ambiente da Verdes é a **empresa 7078**, acessada **só para leitura**, por personificação a partir da Portilho (**7061**). **Nunca alterar configuração do CRM da Verdes.**
- **Envios:** sempre pelo DKW da Portilho (7061), conexão de trabalho. O ticket do Fernando é o **4719278**; o grupo "CRM - Verdes Plantas" é o **9214242** (só leitura).
- **Kit:** `ferramentas/tpr-tr/`, com Playwright/Chromium. As peças:
  - coleta: `rodar_edicao.sh`, `rodar_semana.sh`;
  - números: `tpr_tr.py`, `dados_edicao.py`, `semana.py`, `gerencia.py`;
  - relatório individual: `vendedor.py` (novo, 28/11);
  - documentos: `gerar_doc.py` (PDF timbrado), `md_html.py` (e-mail);
  - envio e leitura: `enviar.js`, `diag_envio.js`, `le_fernando.js`, `le_grupo.js`.
- **ERP SIGCLOUD:** não conectado. O que só o ERP confirma vai como lista para o Fernando conferir.
- **Limite do CRM:** guarda só a **última movimentação** de cada card. O caminho completo de um card não existe na base.
- **Áudios no DKW:** a rede da sessão bloqueia o servidor de mídia (`storage.integrador-crm.com`), e o DKW não transcreve. Áudio do Fernando precisa ser ouvido pelo Jhonatan.
- **Feriados:** dia sem expediente entra em `FERIADOS` no `tpr_tr.py` (20/11 já está).

---

## 3. Os relatórios — o que existe, para quem e em que estado

### Desenho em camadas (aprovado em 24/11, ampliado em 28/11)

| Camada | Leitor | Corte | Quando |
|---|---|---|---|
| **Gerência** | Fernando | Equipe inteira, sem nome de vendedor nem de cliente. Mostra se a rotina da coordenação aconteceu. | Sábado 13h (semanal) |
| **Coordenação** | Douglas | Caso a caso: vendedor, cliente, card, pendências | Diário e semanal |
| **Vendedores** (novo, 28/11) | Carine, Jaqueline, Edimar, um por um | Só os números da pessoa, contra a semana anterior dela, e a lista dos cards dela | Segunda 8h30 |

**Regra de corte da gerência:** se, com o número na mão, o Fernando consegue chegar a um vendedor ou a um card, o número não entra no relatório de gerência.

### Estado de cada peça em 28/11

| Peça | Estado |
|---|---|
| **Diário do comercial** (seg–sex, 19h) + **PDF de pendências por vendedor** | **No ar, ao Fernando** (WhatsApp + e-mail verdes_plantas@yahoo.com.br). Última: edição nº 28 (27/11). Pelo desenho, passa a ir ao Douglas; até essa transição, segue ao Fernando sem mudança de formato. |
| **Gerência semanal nº 1** (23–28/11) | **Enviado ao Fernando em 28/11, 12h40**, com legenda explicando a mudança. Arquivo: `relatorios/gerencia/Gerencia_VP_n01_2026-11-23_a_28.md`. |
| **Análise semanal nº 06 — coordenação** (por vendedor) | Pronta: `relatorios/semanal/Analise_Semanal_Verdes_Plantas_n06_2026-11-23_a_28.md`. **Enviada só ao Fernando, para aprovação** (28/11, 12h57). Nada foi ao Douglas. |
| **Relatório individual dos vendedores** | Rascunhos em `relatorios/vendedores/` (gerador `vendedor.py`). **Enviados ao Fernando para aprovação** (28/11, 12h58–12h59). Envio direto aos vendedores só depois da aprovação do Fernando **e** da confirmação do Jhonatan. Falta o número da Carine. |
| **Sinal diário da coordenação** (9h30, uma linha ✓/✗) | Aprovado, não iniciado. ✓ = pelo menos 50% da lista de pendências resolvida em 24 h; o limite sobe 10 pontos a cada 4 semanas no verde. Depende de a camada de coordenação começar. |
| **15 min semanais Fernando × Douglas** | Aprovado, com pauta do Douglas, logo após o relatório de gerência. A reunião de 25/11 preferiu **sábado**. |
| **Ciclo da venda semanal e mensal** | **Pedido do Fernando em 28/11, 13h26:** *"CICLO DA VENDA — preciso de uma análise semanal também e mensal, essa informação será válida pra entendermos o follow-up"*. Proposta ao Jhonatan, **aguardando OK**: seção semanal (por categoria, faixas de dias, vendas com follow-up × diretas) e relatório mensal no 1º dia útil (novembro em 01/12). Base existente: 166 vendas em 30 dias, mediana de 71 h. |
| **Relatório do Douglas** (texto próprio da coordenação) | O Jhonatan quer revisar e aprovar antes de emitir. |

### Tarefas agendadas desta sessão

| Tarefa | Horário | ID |
|---|---|---|
| Diário | seg–sex 18h31 BRT | `trig_012FhxhqbVBgd6ND8BN1VfK9` |
| Semanal | sábado 12h07 | `trig_01GUosw1Wr5VS7siQMY47WR3` |

Há duas duplicadas desativadas (`trig_0125oZPQ89wRVND42Dh5FL2s`, `trig_01Kaxeicoir49XdNXwJknnrA`), que podem ser excluídas se o Jhonatan confirmar.

---

## 4. Regras do processo comercial em vigor (o que os relatórios cobram)

- **Encerrar sempre pelo botão Ações:** status, motivo da perda e valor. Arrastar card é erro.
- **Venda ganha** = status WON na coluna Venda Efetivada. O valor é obrigatório.
- **Motivo da perda tem que explicar a perda.** "Não tive retorno" é preenchido, mas não explica.
- **Produto que não trabalhamos ou entrega fora da área** → **Venda Perdida**, não Incógnita (regra de 28/10).
- **Nenhuma conversa encerrada com o cliente como último a falar.** Cliente que perguntou o preço tem que receber a resposta antes de o card ser encerrado.
- **"Vou passar na loja" e mensagem agendada para daqui a X dias** = follow-up, não perda.
- **Follow-up 1:** primeira reativação de quem parou de responder. **Follow-up 2:** cliente que respondeu e renegocia. Os dois exigem **mensagem agendada com dia e hora** (regra de 10/11; a meta de 100% vale depois do treinamento).
- **Rotina de 1 minuto ao mover para follow-up:** tag de tipo, valor, mensagem agendada e nota.
- **Tag de tipo** (buquê, grama, forração…) em todo atendimento novo.
- **Processo da venda (18/11):** pedido com Pix ou PDF do pedido, comprovante do cliente na conversa, ou anotar que o cliente paga na loja.
- **Retorno do vendedor** vai na nota do card, começando com "Retorno:" (decisão de 24/11).
- **Um card ativo por contato.** Card duplicado deve ser arquivado.

---

## 5. Retrato da semana de 23 a 28/11 (para calibrar)

- **259** clientes novos · **281** encerramentos (279 pelo Ações) · **90 vendas, R$ 36.793,25**. Desse valor, R$ 18.700,59 são duas vendas do Fernando; o atendimento da equipe vendeu **R$ 18.092,66** (semana anterior R$ 8.181,91).
- **1ª resposta ao cliente novo:** mediana **28 min** (semana anterior 78). Buraco persistente às **13h** (61 min), quarta semana seguida.
- **Clientes novos sem resposta:** 64. Deles, 30 estavam em cards fora do rodízio (Fernando 18, Douglas 12).
- **Rodízio real:** Carine 47% · Edimar 37% · Jaqueline 16%, contra a regra 40/20/40. Ajuste pendente com o Thiago.
- **Atendimento Inicial:** foi de 22 para **80 cards** (na sexta, 50 eram do Edimar). Dos 259 clientes da semana, 150 seguem em aberto.
- **Lista de pendências:** a parte resolvida em 24 h caiu de 57% na segunda para 30% na sexta; a lista fechou com **183** itens.
- **Cards de venda possivelmente duplicados** (Carine): Cassiano, Luis Henrique de Assis, Sabrina Coltro Musial — R$ 360,00.
- **Automação 55993** (coluna inicial / venda ganha): **0 disparos** desde sempre. Segue com o Thiago.

Série completa: `relatorios/semanal/serie_semanal.json`. Diários: `relatorios/diario/` (`dados_edicao_*.json`). Pendências: `relatorios/pendencias/`.

---

## 6. Marketing — o que existe até aqui

Esta sessão **não trabalhou estratégia de marketing**. O que se sabe vem do CRM:

- **Entrada de leads:** a coluna "Atendimento Inicial (Meta)" recebe os leads de anúncio da Meta. Ficou vazia de 24 a 26/11 e teve 2 cards em 27/11. Também chegam leads do Instagram e comentários em post; vários viram card "sem conversa", que vai para a Incógnita.
- **Automações de mensagem no DKW:**
  - boas-vindas (46387): 28 a 49 disparos por dia;
  - "Obrigado por escolher a Verdes Plantas", na venda efetivada;
  - Raspinha (56000), após a perda: 7 a 22 por dia;
  - 55993: quebrada.
- **Campanhas por mensagem de reativação:** por exemplo, grama com a mensagem *"estou fechando os pedidos de grama para vir semana que vem"*, e Black Friday (cliente perguntou *"quais caixas estão na Black?"*). Não há medição de campanha.
- **Tags de tipo** dão o mix de procura. Na semana, buquê lidera: 36 cards, 16 vendas.
- **Ciclo da venda** (pedido do Fernando) serve tanto para o follow-up quanto para planejar campanha.

Se a outra sessão vai tratar marketing, ainda não existe aqui nenhuma regra, meta ou desenho aprovado sobre isso.

---

## 7. Decisões da reunião de 25/11 (Fireflies `01M89CW4HE4Q92TSBDC2JQQJYY`, 94 min) — a processar

- Reconfigurar os relatórios: Douglas (coordenação) e Fernando (gerência). **Feito em parte em 28/11** (ver §3).
- O Douglas monitora as mensagens.
- Formalizar os limites do papel do Douglas.
- Reunião semanal do comercial, de preferência aos sábados.
- O Jhonatan conclui o relatório gerencial para essa reunião.
- Revisão com a Sabrina na semana do dia 9, com checkpoints de 15 min.

---

## 8. Pendências e com quem estão

| Pendência | Com quem |
|---|---|
| Aprovar os rascunhos do relatório do Douglas e dos vendedores | **Fernando** (enviados em 28/11) e confirmação do **Jhonatan** |
| Ouvir o áudio do Fernando de 28/11, 12h34 (canal de envio aos vendedores e telefone da Carine) | **Jhonatan** |
| Número da Carine na ficha do ClickUp | Jhonatan |
| OK para o ciclo da venda semanal e mensal | Jhonatan |
| Pedido do Fernando (24/11): pendências "vendedor por vendedor, sem a parte de resolvidas" | Jhonatan decide. O relatório individual dos vendedores atende parte disso. |
| Rodízio fora da regra, Douglas ainda recebendo cards, automação 55993 | Thiago |
| Revisão do rascunho "Responsáveis e travas do CRM" | Jhonatan |
| Excluir as duas tarefas agendadas duplicadas | Jhonatan |
| Pergunta das ligações (a, b ou c) e checklist dos relatórios de 18/11 | Fernando (sem resposta) |

---

## 9. Regras de conduta (valem para qualquer sessão)

- **O CRM da Verdes (7078) é só leitura.** Nunca mudar configuração.
- **Envios só pelo DKW da Portilho (7061).** Nada vai ao grupo do CRM. Ao Douglas ou aos vendedores, só com autorização expressa do Jhonatan, e por ora tudo passa antes pelo Fernando.
- **Mudança de formato de relatório só com aprovação do Jhonatan.** Os relatórios crescem até o Fernando responder o checklist; nada é cortado antes disso.
- **Regra zero dos números:**
  - `empresaAoFinal = 7061` em toda coleta;
  - nenhum 0% ou 100% e nenhum salto sem explicação;
  - na dúvida sobre o instrumento, não enviar e avisar o Jhonatan.
- **Confidencialidade:** a origem das diretrizes de gestão (a presidência/O Conselho) **não é citada** em nada que vá ao Fernando, à equipe ou ao Thiago. Também nunca imprimir credenciais (`VP_ROBO_EMAIL`/`VP_ROBO_SENHA`) nem o token do DKW.
- **Relatório de gerência sem nome de vendedor ou cliente.** Relatório individual de vendedor sem comparação com colegas.
- **O motor precisa ser portável** para virar skill no GPT da empresa. O trabalho da Portilho complementa o que o Fernando faz no ChatGPT dele, não o substitui.

---

## 10. Delta recebido da mesa (28/11, noite) — INTERNO, não citar a origem

- **Leitura corrigida:** a queda de 24/11 (1ª resposta 38 → 78 min) foi oscilação da transição de comando. A semana de 23–28/11 fechou em 28 min e com R$ 18.092,66 de atendimento da equipe. Seguem como sinais o buraco das 13h e a lista de pendências resolvida caindo na semana.
- **Calendário em conflito:** na reunião de 27/11, marketing e comercial passaram a usar o mesmo período (sábado a sexta), com entrega na sexta. A gerência comercial hoje sai no sábado às 13h, e a reunião Fernando × Douglas ficou no sábado de manhã. **Decisão do Jhonatan:** os dois relatórios na sexta, ou os dois no sábado.
- **Terceira camada (vendedores):** a mesa não tinha conhecimento dela; registrada, sem objeção de conteúdo. A leitura de cultura da semana do dia 9 precisa considerar três canais.
- **Tintim:** meta de marketing para dezembro de ≥ 70% das vendas vindas de anúncio lançadas no Tintim (90% em janeiro). Falta, do lado do comercial, uma **mensagem padrão de confirmação de venda** que o Tintim reconheça, com quem envia e quem confere definidos. O lugar natural é o processo da venda de 18/11.
- **Papel do Douglas (decisão do Fernando, 25/11; lista "sim" sendo escrita pelo Fernando):**
  - Passa ao Douglas: indicadores diários do CRM, cobrar e orientar os vendedores no fluxo, redistribuir atendimento e **todo o conteúdo orgânico** (gravação, edição de imagem e vídeo).
  - Fica com o Fernando: preço, desconto, pessoas, feedback disciplinar e **decidir sobre o encerramento e a classificação de conversas**.
- **Calendário do cliente:** 04/12 concentra cinco entregas do Fernando:
  - verba de dezembro;
  - cartão da empresa na conta de anúncios;
  - produtos e preços do Natal;
  - histórico de 12 meses do ERP;
  - mensagem padrão no Tintim.
  
  Também é o dia do **anúncio da coordenação à equipe**. Não pôr cobrança comercial nesse dia.
- **A mesa pediu de volta:**
  - o dia de entrega;
  - se o ciclo da venda terá corte por origem de lead;
  - quando a camada de coordenação começa de fato.

## 11. Decisões do Jhonatan em 28/11 (depois do delta)

- **Relatório semanal na sexta, período sábado a sexta** (igual ao marketing). A tarefa `trig_01GUosw1Wr5VS7siQMY47WR3` foi remarcada para **sexta às 19h41 BRT**; a primeira é em **04/12**.
- **Ciclo da venda aprovado**, no semanal (gerência e coordenação) e em um relatório **mensal**. O de novembro sai em **01/12**. Vem com **corte por origem do lead**: anúncio (coluna Meta ou prévia de anúncio na conversa), Instagram e WhatsApp direto.
- **Tintim (sugestão aceita):**
  - o vendedor envia a mensagem padrão ao confirmar a venda (processo de 18/11);
  - o diário mede "venda ganha com mensagem padrão";
  - a ausência da mensagem vira pendência, que o Douglas confere;
  - o texto sai do Fernando com o gestor de tráfego em 04/12.
- **Camadas de coordenação e de vendedores começam em 07/12**, depois do anúncio de 04/12, e só com a aprovação do Fernando.
- **04/12 sem cobrança comercial.**
- **Classificação de conversa com o Fernando:** a coordenação passa os casos a ele, não cobra.
