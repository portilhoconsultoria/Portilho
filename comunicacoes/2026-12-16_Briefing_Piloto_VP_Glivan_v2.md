# Briefing do piloto — CRM, automações e agente de IA
### Floricultura Verdes Plantas · para Glívan Gomes dos Santos · versão 2 · 16/12/2026

Glívan, esta versão substitui a de 10/12. Ela junta as definições do processo comercial, o que já existe hoje na produção da Verdes, os pontos do seu plano de migração e os **cuidados para que nada se repita na virada**: dois fluxos fazendo o mesmo trabalho, card duplicado, mensagem enviada duas vezes.

**Regra de leitura:** onde este documento diverge dos prompts antigos da IA, da planilha de perguntas e respostas ou do que está configurado hoje, **vale este documento**. Muita coisa no CRM foi alterada sem registro.

**O que mudou desde a versão 1:** inventário da produção (seção 6), cuidados contra repetição (seção 7), destino do cliente que volta depois da venda, fila Financeiro, Douglas fora da distribuição, limpeza das chaves da API e as decisões que ainda estão com o Fernando (seção 13).

## 1. O PILOTO

**Plataforma.** CRM da Portilho, white label (DKW, pelo que a API mostra, base Whaticket multiempresa): atendimento por WhatsApp, Instagram e Messenger, funil de negociações, automações de coluna, fluxos de automação, agentes de IA, API pública e webhooks.

**Escopo do piloto:**
1. **Agente de atendimento** (SDR) — seção 9.
2. **Fluxos de automação** que substituem os atuais e resolvem os problemas da seção 6, sem repetição (seção 7).
3. **Integrações via n8n** com o SIGECLOUD — seção 11. A primeira é o **cruzamento venda no balcão × negociação aberta**, pelo telefone.
4. **Mensagens por resultado:** agradecimento na venda ganha, Raspinha na venda perdida, mensagem inicial para quem espera sem resposta.

**Fora do piloto:** o assistente de IA que acompanha o vendedor na negociação; dashboards que juntam marketing, comercial, CRM e ERP.

**Setup × suporte:** o piloto é o setup. Ajustes que surgirem das reuniões depois disso são suporte. **Medir as horas reais de cada item** (seção 14), para formar o preço dos próximos clientes.

## 2. A EMPRESA E AS PESSOAS

**Floricultura Verdes Plantas Ltda** — Irati (PR). Atacado e varejo. Grama (maior item), mudas e plantas, eucalipto, buquês e flores, pedras, terra e adubo, vasos e presentes, paisagismo. Público conservador; atendimento humano faz diferença.

| Pessoa | Papel |
|---|---|
| **Fernando** | Dono e gestor comercial. **Aprova toda mudança de configuração** |
| **Douglas** | Coordenador comercial. Cobra a execução dos vendedores. **Não recebe cliente novo** |
| **Carine** | Vendedora — buquês e flores |
| **Edimar** | Vendedor — grama e eucalipto |
| **Jaqueline** | Vendedora — demais produtos |
| **Luana / Maria** | Financeiro e caixa. A Maria dispara avisos de pedido e dá baixa no SIGECLOUD |
| **Portilho (Jhonatan)** | Especifica as regras e mede pelo relatório diário se a mudança funcionou |
| **Você** | Configura a plataforma, os fluxos, o agente e as integrações |

**Caminho de uma mudança:** pedido numerado no grupo "CRM - Verdes Plantas" → aprovação do Fernando no grupo ("aprovado 12") → configuração → **registro no grupo com a data e o que mudou** → verificação no relatório diário. **Nenhum fluxo ou automação é ligado ou desligado sem registro.**

## 3. O PROCESSO COMERCIAL (DOCUMENTO MESTRE DE 18/11)

Toda automação segue este processo. O que ele já define não precisa de nova pergunta ao Fernando.

1. **Entrada:** a IA atende, chama pelo nome (salva no cadastro; não trava se o cliente não disser), identifica o produto e **sugere a tag**. O vendedor revisa nome e tag. O card chega ao vendedor **já em Atendimento de Vendedores**. Nenhum card parado no Atendimento Inicial.
2. **Negociação:** o vendedor aplica o processo da categoria (data, quantidade ou metragem, retirada ou entrega, forma de pagamento).
3. **Não fechou na hora — rotina de 1 minuto:** confere nome e tag, põe valor aproximado, **agenda a mensagem** (sempre termina em pergunta), escreve a nota e move para Follow-up.
4. **Quem não responde:** não respondeu desde o início → **Incógnita**; começou e parou, ou já disse o produto → **Follow-up**; esgotou as tentativas → **Venda Perdida**.
5. **Fechou:** PDF do pedido e Pix (no cartão, link) → *"faça o pagamento e me mande o comprovante"* → **com o comprovante, Ações → Venda ganha e o vendedor encerra a conversa** → **a conversa vai para o Financeiro (Maria)**, que dá baixa no SIGECLOUD. **Venda só é ganha com comprovante.**
6. **Grama:** pode ser faturada só na retirada; cobra-se o valor integral ou parte como reserva.
7. **Cliente que paga na loja:** o caixa finaliza no SIGECLOUD; a conversa fica aberta no CRM (é o caso do cruzamento da seção 11).

## 4. O FUNIL — COLUNA POR COLUNA

Funil **"Verdes Plantas – Gestão do atendimento" (ID 10541)**.

**Regras gerais:**
- **Toda conversa nova de cliente gera uma negociação nova**, sem duplicar card e sem mexer na negociação anterior.
- **Quem volta só para tirar dúvida sobre um pedido já vendido vai para Não Comercial, sem valor.** Venda Efetivada só com compra nova.
- **Arrastar é manutenção** (Inicial → Vendedores → FU1 → FU2). **Encerrar é só pelo botão Ações.** Bloquear o arrasto para as 4 colunas de encerramento (seu fluxo "Arrasto - devolve card aberto").
- **Tag de tipo obrigatória** para sair do Atendimento Inicial. **A tag fica no contato**, não só no negócio. Tags = categorias do SIGECLOUD.

| Coluna (ID) | O que é | Obrigatório / automações |
|---|---|---|
| **Atendimento Inicial** (44341) | Entrada única. **Absorver a coluna "META" (132981)**; a origem vai por tag | Boas-vindas, **um envio só por negociação**. Distribuição (seção 5) |
| **Atendimento de Vendedores** (69421) | Negociação acontecendo | Tag de tipo presente |
| **Follow-up 1** (36971) | Cliente deixou para depois | **Mensagem agendada obrigatória**; cancelar o agendamento se o cliente responder antes |
| **Follow-up 2** (113074) | Só quem respondeu e renegociou | **Mensagem agendada obrigatória** |
| **Venda Efetivada** (32318) | Venda ganha, só pelo Ações, com comprovante | Valor obrigatório. Agradecimento + transferir a conversa para a **fila Financeiro (criar)** |
| **Venda Perdida** (36613) | Produto identificado e não vendido | Motivo e valor estimado. Raspinha: quem responde vira negociação nova no **Follow-up 1 com a tag RASPINHA** e mensagem agendada 1 dia antes de vencer, sem receber de novo a mensagem de perda |
| **Não Comercial** (121919) | Fornecedor, currículo, aviso de pedido da Maria, dúvida pós-venda | Avisos da Maria abrem e encerram aqui, sem negociação. Se o cliente responder querendo comprar, vira negociação nova |
| **Incógnita** (44334) | Cliente sem interação útil | Se a nota diz que comprou ou retirou, o card está no lugar errado |

**Mensagens prontas** para o vendedor: chave Pix; *"faça o pagamento e me mande o comprovante"*; envio do PDF do pedido; link do cartão. Os criativos de campanha já estão em Recursos > Criativos.

## 5. DISTRIBUIÇÃO DOS CLIENTES

- **Por produto:** grama e eucalipto → Edimar; buquês e flores → Carine; demais → Jaqueline. Anúncio de grama direto ao Edimar e de buquê à Carine (o fluxo 13523 já faz isso pelo ID do anúncio).
- **Sem produto identificado:** rodízio **Jaqueline 40% · Carine 40% · Edimar 20%**.
- **Douglas, Fernando, Luana e Maria não recebem cliente novo.** O fluxo novo transfere só para filas, nunca para o Douglas.
- **Carine:** não tem fila própria; recebe pela fila Vendedores (ou criar a fila dela, se o rodízio por fila exigir).
- **Conversa que ninguém pegou** e **regra de almoço**: decisões pendentes (seção 13). **Até a resposta, configure o padrão:** a conversa fica na fila Vendedores e o Douglas é avisado para redistribuir, sem atender; a regra de almoço atual é mantida (Carine e Jaqueline fora das 11h30 às 13h; Edimar das 13h às 14h30).
- **Fora do expediente** (depois das 18h, sábado à tarde, domingo): a IA atende e deixa o card para o vendedor da regra no dia seguinte. Já perdemos vendas de buquê para sábado à tarde por falta de atendimento.

## 6. O QUE EXISTE HOJE NA PRODUÇÃO (LEITURA DE 12/12)

**Fluxos de automação ativos (9)** e o que fazer com cada um na virada:

| ID | Fluxo | O que faz hoje | Na virada |
|---|---|---|---|
| 12060 | Distribuição comercial por horário e plantão | Regra de almoço; fora do expediente sorteia 20/40/40; **no expediente, conversa sem vendedor vai para o Douglas** | Substituir pelo fluxo novo de entrada (levar a regra de almoço, se mantida) |
| 12259 | Plantão de conversas pendentes da Meta | Lead com a tag 154520 sem dono após 15 s → **Douglas** | Desligar |
| 12469 | Distribuição de mensagens no Instagram e Facebook | 15 s sem atendente → fila Atendimento Inicial; mais 15 s → **Douglas** | Desligar / substituir |
| 12256 | Distribuição de conversas pendentes no WhatsApp | 15 s sem atendente → fila Atendimento Inicial WhatsApp | Desligar / substituir |
| 12032 · 12033 | Nova oportunidade no retorno (WhatsApp · Instagram/Facebook) | Busca negócio aberto; **se não acha, cria** (gatilho a cada mensagem, inclusive na reabertura) | **Desligar antes de ligar o novo** (seção 7) |
| 13523 | Campanhas Meta · Buquês Carine · Grama Edimar | Lê o anúncio de origem e transfere ao vendedor | Manter a lógica no fluxo novo; **trocar a chave da API do nó HTTP** (seção 11) |
| 12254 · 12257 | Comentários do Instagram / Facebook | Responde o comentário, chama no direct, marca origem, transfere à fila | Manter, apontando para a fila nova |

Inativos úteis: **12273 "Agente de IA → atendente humano"** (base do transbordo da Luna). Inativo para apagar: 13791 (teste com a chave antiga).

**Automações de coluna ativas (5):**

| ID | Coluna | O que faz | Na virada |
|---|---|---|---|
| 46387 ENTRADA CARD INSTAGRAM | Atendimento Inicial | 2 criativos a todo contato novo (é a boas-vindas) | Manter **só um** envio de boas-vindas: ou esta, ou o fluxo novo |
| **18668 REMOVER AGENTE** | Atendimento Inicial | **Tira o agente de IA de toda conversa nova** | **Desligar** quando a Luna entrar |
| 36135 AVALIAÇÃO DO GOOGLE | Venda Efetivada | Pedido de avaliação ao entrar na coluna | Desligar quando o workflow 06 (SIGE) ligar |
| 56000 RASPINHA DIGITAL | Venda Perdida | Mensagem da Raspinha ao entrar na coluna (15 erros em uma semana: Instagram fora da janela) | Desligar quando o fluxo novo ligar |
| 32728 Remover tag follow-up | Venda Perdida | Remove a tag 77222 | Avaliar se ainda serve |

Há 25 automações de coluna inativas (campanhas e réguas antigas). Podem ser apagadas depois da virada, com registro no grupo.

**Filas:** Atendimento Luna Verde, Atendimento Inicial, Vendedores, Atendimento Inicial WhatsApp, Vendedora Jaqueline, Vendedor Edimar, Fernando Fernandes. **Criar: Financeiro.**

**Tags:** 70, misturando categorias, campanhas e preços. Trocar pelas categorias do SIGECLOUD (seu workflow 04).

## 7. CUIDADOS NA VIRADA — PARA NADA SE REPETIR

**Card duplicado.** É o problema mais visível hoje: o mesmo cliente com dois ou três cards no mesmo minuto, com o mesmo valor, na venda e na perda. Só em 15/12 foram quatro clientes com venda repetida. A causa provável são os fluxos 12032/12033: disparam a cada mensagem e criam negócio quando não acham um aberto; mensagens em sequência disparam várias buscas antes de o primeiro card ser gravado.
- **No fluxo novo:** disparar só na primeira mensagem da conversa, ou esperar alguns segundos e buscar de novo antes de criar. Um fluxo só para todos os canais.
- **Desligar 12032 e 12033 no mesmo momento** em que o novo for ligado.
- `triggerOnReopen` está ligado nos fluxos atuais: a reabertura de uma conversa dispara tudo de novo. Avaliar no novo.

**Venda repetida de cliente que volta.** Hoje o cliente que volta depois da venda, mesmo para perguntar algo simples, é devolvido à Venda Efetivada, e a venda é registrada de novo (um cliente teve venda registrada quatro vezes em uma semana). Regra nova: **dúvida sobre pedido já vendido → Não Comercial, sem valor**.

**Dois fluxos fazendo o mesmo trabalho.** Em cada par abaixo, só um pode ficar ligado:
- distribuição: fluxo novo de entrada × 12060, 12259, 12469, 12256;
- boas-vindas: fluxo novo × coluna 46387;
- Raspinha: fluxo novo × coluna 56000;
- avaliação do Google: workflow 06 × coluna 36135;
- agradecimento da venda ganha: um só envio.

**Ordem de ligar.** Criar tudo desligado; num horário de pouco movimento, desligar os antigos e ligar os novos no mesmo momento; registrar no grupo. Acompanhar as execuções por alguns dias.

**Tag de exceção.** A exceção `TAG_PRESENT` barra a automação inteira, inclusive o roteamento, e a tag é do contato, permanente. Nunca usar a mesma tag para calar mensagem e para rotear. A tag RASPINHA precisa ser removida quando o cliente volta (seu fluxo já faz).

**Venda ganha e Financeiro.** O vendedor encerra a conversa ao marcar a venda; a transferência para o Financeiro não pode reabrir a negociação nem gerar card novo.

**Instagram e Facebook.** Fora da janela de 24 horas a mensagem falha. Raspinha e agradecimento só para quem está dentro da janela.

**Erros que o relatório já mede** e que servem de teste: cards duplicados, vendas encerradas como Incógnita, clientes novos sem resposta, follow-up sem mensagem agendada.

## 8. INFORMAÇÕES PARA O ORÇAMENTO E REGRAS COMERCIAIS

- **Para todas as categorias:** produto, quantidade, cidade, data, retirar ou entregar (se entregar: endereço).
- **Grama:** variedade (ou onde vai plantar), **metragem em m²**, cidade, data, retirada ou entrega; na retirada, o veículo. 20 a 25 kg por m²; 4 blocos por m²; palete de 50 a 55 m². Capacidade: Gol 10 m² · Strada 30 · VUC/HR 70 · F4000 160 · Cargo 1319 350–400 · Cargo 2429 550 · Bitruck 760.
- **Buquês e flores:** ocasião, modelo (catálogo), cores, data, retirada ou entrega. Linhas simples, intermediário, luxo e personalizado; oferecer galhos adicionais.
- **Frutíferas:** espécie, variedade, quantidade, doméstico ou comercial (comercial vai para o Fernando). Citros só certificados e autorizados no Paraná.
- **Horário:** segunda a sexta, 8h às 18h; sábado, 8h às 15h; domingo fechado.
- **Entrega:** Irati e região; grama vai mais longe. Sem transportadora. Nunca recusar cidade: coletar o endereço e passar ao vendedor.

## 9. O AGENTE DE IA (LUNA)

- **Faz:** acolhe, salva o nome, identifica o produto (inclusive por foto), sugere a tag, coleta as informações da seção 8, responde dúvidas com a base, passa o card para Atendimento de Vendedores com o vendedor da regra.
- **Ao terminar:** sai da conversa, avisa o cliente que um vendedor vai continuar e transfere (base: fluxo 12273). Desligar a coluna REMOVER AGENTE.
- **Não faz:** não fecha venda, não negocia, não passa preço — exceto *"grama a partir de R$ X"*, lido do SIGECLOUD no dia (workflow 02); sem fonte do dia, não cita valor. Não confirma estoque: *"vou verificar com o vendedor"*. Não pergunta o número de WhatsApp.
- **Chama uma pessoa na hora:** o cliente pede, urgência, atacado ou volume grande de grama, frutíferas para plantio comercial (Fernando).
- **Tom:** curto, humano, uma pergunta por mensagem.
- **Piloto de menor risco:** começar fora do expediente, sábado à tarde, domingo, Instagram e Messenger.
- **Medida de sucesso:** o que acontece na fase do vendedor (conversão e perdas "sem retorno"), não só a velocidade.

## 10. O QUE DEVE ACONTECER AUTOMATICAMENTE

1. Negociação nova quando o cliente volta, **sem card duplicado**.
2. Ao assumir a conversa, o vendedor assume também a negociação.
3. Cancelar a mensagem agendada quando o cliente responde antes.
4. Lembrete ou exigência de mensagem agendada no Follow-up 1 e 2.
5. Bloquear o arrasto para as colunas de encerramento.
6. Não sair do Atendimento Inicial sem tag de tipo.
7. Tag de origem (WhatsApp, Instagram, Facebook, anúncio).
8. Raspinha e avaliação do Google sem loop e sem envio duplo.
9. Venda ganha: agradecimento + conversa para a fila Financeiro.
10. Automação 55993 (coluna inicial e venda ganha, erro `ERR_NO_DEF_WAPP_FOUND`): corrigir ou apagar, se o fluxo novo a substituir.

## 11. SIGECLOUD, n8n E CHAVES

**SIGECLOUD.** A chave entre os sistemas é o **telefone**. O acesso e a documentação da API foram enviados no grupo do CRM em 11/12. Seus workflows: 01 venda no SIGE vira ganho no CRM · 02 preço da grama para a Luna · 03 pedidos parados · 04 categorias viram tags · 05 confirmação do pedido · 06 avaliação no Google (3 dias após faturar).

**Servidor.** A Verdes tem uma VPS na Hostinger, contratada para o n8n. Onde rodar o n8n (VPS da Verdes ou estrutura da Portilho) será decidido com você.

**Chaves da API.** A chave gravada no nó HTTP do fluxo 13523 foi criada pelo configurador anterior. Ordem combinada: gerar uma chave nova → trocar no fluxo 13523 → apagar as antigas → criar uma chave só para o n8n ("n8n Verdes Plantas"). Nenhuma chave em texto de grupo, documento ou repositório.

## 12. CRITÉRIOS DE ACEITE

Cada entrega é conferida no relatório diário da Portilho:

| Entrega | Como saber que funcionou |
|---|---|
| Fim do card duplicado | Nenhum cliente com dois cards no mesmo minuto, por 5 dias úteis |
| Cliente que volta | Negociação nova no Atendimento Inicial; dúvida pós-venda em Não Comercial |
| Distribuição | Divisão diária de clientes novos dentro da regra; nenhum para o Douglas |
| Coluna única de entrada | Coluna "META" vazia e removida; origem por tag |
| Envio único | Nenhum cliente com boas-vindas, Raspinha ou avaliação em dobro |
| Venda ganha → Financeiro | Conversa na fila Financeiro após cada venda |
| Luna | Atende fora do expediente; cliente chega ao vendedor qualificado e com tag |
| Venda no balcão | Negociação aberta fechada como ganha pelo cruzamento com o SIGECLOUD |

## 13. DECISÕES AINDA COM O FERNANDO

O briefing de confirmação foi enviado a ele em 15/12. **Até a resposta, configure o padrão indicado:**

| Decisão | Padrão até a resposta |
|---|---|
| Conversa que ninguém pegou | Fica na fila Vendedores; o Douglas é avisado e redistribui, sem atender |
| Regra de almoço | Manter a atual (Carine e Jaqueline 11h30–13h; Edimar 13h–14h30) |
| Avaliação do Google | Pelo SIGECLOUD (workflow 06), 3 dias após o faturamento |
| Responsável pelos canais (Instagram, Facebook, Google) | Sem nome; não depende de você |

O que o processo de 18/11 já responde e **não depende** do Fernando: fila Financeiro (criar), transbordo da Luna (fluxo 12273 como base), destino de quem não responde, venda só com comprovante.

## 14. O QUE PRECISO DE VOCÊ DE VOLTA

1. Este briefing cobre tudo o que você precisa? O que falta, item por item.
2. Por item das seções 6, 7 e 10: nativo na plataforma ou n8n, e por quê.
3. Estimativa de horas por item e custo do piloto.
4. Data proposta para a virada e o plano de volta atrás, se algo falhar.
