# Briefing do piloto — CRM, automações e agente de IA
### Floricultura Verdes Plantas · para Glívan Gomes dos Santos · 10/12/2026

Glívan, este é o briefing do cliente-piloto que combinamos na conversa de 09/12. Ele junta o que você precisa para avaliar e montar o piloto: as regras de negócio, o estado atual do CRM, o que precisa funcionar e o trabalho manual que queremos eliminar. A ideia é tratar este piloto exatamente como trataremos os próximos clientes: briefing → avaliação técnica → setup → teste medido.

**Regra de leitura:** onde este documento diverge dos prompts antigos da IA, da planilha de perguntas e respostas ou de configurações que você encontrar no sistema, **vale este documento**. Muita coisa no CRM foi alterada sem registro; não presuma que o que está configurado é o que foi decidido.

## 0. O PILOTO

**Plataforma.** O CRM é o da Portilho, uma plataforma white label (DKW): atendimento por WhatsApp, Instagram e Messenger, funil de negociações, automações de coluna, agentes de IA com base de conhecimento, API pública e webhooks.

**Escopo do piloto (MVP):**
1. **Agente de atendimento** (SDR) — seção 9.
2. **Fluxos de automação pré-configurados** que resolvem os problemas da seção 4 e as automações da seção 10.
3. **Integrações que a plataforma não resolve sozinha**, via n8n se for o caso — seção 11. A primeira é o **cruzamento venda na loja × negociação aberta**: o cliente pediu informação no WhatsApp, parou de responder e comprou no balcão; a venda do ERP (SIGCLOUD), localizada pelo telefone, deve encerrar a negociação aberta como venda ganha. Você sugeriu webhook de venda → n8n, ou uma rotina 1 a 2 vezes ao dia comparando vendas e negociações.
4. Mensagens automáticas por resultado: um criativo para **venda ganha**, outro para **venda perdida**, e uma **mensagem inicial** para quem espera alguns minutos sem resposta.

**Fora do piloto, para a próxima etapa:** o assistente de IA que acompanha o vendedor durante a negociação e sugere o próximo passo; dashboards que juntam marketing, comercial, CRM e ERP.

**Setup × suporte.** O piloto é o setup inicial. Ajustes que surgem das reuniões com o cliente depois disso são suporte, e serão tratados à parte.

**Custo.** O cliente não paga a mais pelo piloto. Por isso precisamos de um custo inicial baixo e, principalmente, **das horas reais de cada item** (seção 14), para formar o preço dos próximos clientes.

## 1. A EMPRESA

**Floricultura Verdes Plantas Ltda** — Rua Trajano Grácia, 960, Stroparo, Irati (PR). Atacado e varejo. WhatsApp (42) 99936-5082 · Instagram @verdesplantasoficial · e-mail verdes_plantas@yahoo.com.br.

**O que vende:** grama (maior item; Esmeralda, Sempre Verde/São Carlos, Preta, Azul, Amendoim, Tomilho), mudas e plantas (frutíferas, ornamentais, folhagens, palmeiras, árvores de sombra, eucalipto, cedros), buquês, flores e arranjos, pedras, terra, substrato e adubo, vasos e presentes. Também faz **serviço de jardinagem e paisagismo** com equipe própria.

**Para quem:** consumidor final (loja e online), muitos da área rural, e clientes de atacado. Público conservador; atendimento humano e próximo faz diferença.

## 2. QUEM É QUEM E COMO A CONFIGURAÇÃO ANDA

| Pessoa | Papel |
|---|---|
| **Fernando** | Dono. **Aprova toda mudança de configuração** antes de ir para o sistema |
| **Douglas** | Coordenador comercial. Leva as necessidades da equipe; não deveria receber cliente novo |
| **Carine** | Vendedora — buquês e flores |
| **Edimar** | Vendedor — grama e eucalipto |
| **Jaqueline** | Vendedora — demais produtos |
| **Luana / Maria** | Financeiro e caixa. A Maria dispara avisos de pedido aos clientes |
| **Portilho (Jhonatan)** | Especifica as regras e **mede pelo relatório diário** se a mudança funcionou. Só lê o ambiente da Verdes; não configura |
| **Você (Glívan)** | Configura a plataforma, as automações, o agente de IA e as integrações |

**O caminho de uma mudança** (combinado depois que mudanças feitas sem registro quebraram números e processos em novembro):

1. **Pedido** no grupo "CRM - Verdes Plantas", numerado: *"Pedido 12 — o quê — caso de exemplo com telefone — quem pediu"*.
2. **Especificação** pela Portilho, quando a regra não estiver clara.
3. **Aprovação** do Fernando no grupo ("aprovado 12").
4. **Configuração** por você, com data de entrega combinada no pedido.
5. **Registro** no grupo: *"Pedido 12 feito em DD/MM — o que mudou"*. Sem registro, a mudança é tratada como não feita.
6. **Verificação** no relatório diário dos dias seguintes. Se o número não mudar, o pedido volta aberto.

**Nenhuma automação é ligada ou desligada sem registro no grupo**, com o motivo.

## 3. CANAIS

- **WhatsApp** — principal, conectado ao DKW.
- **Instagram e Messenger** — conectados ao funil em 14/11, mas a conversa fecha após 24 horas (janela da Meta) e há perdas registradas por "janela fechada". A conexão do Instagram tem **mensalidade com vencimento todo dia 10**; sem pagamento, desconecta.
- Origem dos clientes: anúncios pagos (Meta), Google Meu Negócio, rádio, indicação e loja física. A **origem do lead** vem do **Tintim** (com o Matheus, que cuida do tráfego).
- **Responsável pelos canais** (senhas, conexão e administração de Instagram, Facebook e Google): **ainda não definido pelo Fernando.** Em 17/11 o WhatsApp foi removido da página do Facebook e as campanhas travaram; sem dono, isso se repete.

## 4. ESTADO DO CRM EM 09/12

**O que funciona** (medido na base):
- Encerramento pelo botão **Ações**: 34 de 35 encerramentos em 09/12.
- **Motivo da perda** preenchido: 99% das perdas desde 20/10.
- Tags de tipo, notas e mensagens agendadas existem e são usadas (o uso ainda é irregular).
- Automações que disparam: **boas-vindas** (46387), **Raspinha** na Venda Perdida (56000) e **"Obrigado por escolher a Verdes Plantas"** na venda ganha.

**O que está quebrado**, em ordem de impacto:

| # | Problema | Evidência |
|---|---|---|
| 1 | **Cards duplicados**: o mesmo cliente ganha dois ou três cards no mesmo minuto, com o mesmo valor, na venda e na perda. O Fernando confirmou em 08/12: *"conflito de automação"* | Pelo menos 16 clientes com venda em dois ou três cards desde 25/11; 10 cópias nas perdas em um só dia (08/12). O valor vendido no CRM fica maior que o real |
| 2 | **Cliente que volta não gera negociação nova**: fica na mesma coluna, com a conversa encerrada, "perdido no meio" | Relatado no grupo em 12/11 e 16/11 e de novo pelo Fernando em 08/12. As automações que reaproveitavam o card antigo foram desligadas em 14/11 sem substituto |
| 3 | **A fila não segue a regra**: o Douglas recebe cliente novo mesmo com a fila dele pausada, e a Jaqueline quase não recebe | 08/12: Douglas 29 de 53, Jaqueline 0. 09/12: Douglas 12 de 30, Jaqueline 3 |
| 4 | **Automação 55993 nunca disparou** (coluna inicial e venda ganha). Erro: `ERR_NO_DEF_WAPP_FOUND in COMPANY 12198` | 12198 é o ID de um usuário (vendedor), não da empresa: a ação parece buscar a conexão de WhatsApp pelo vendedor. Zero disparos desde o início de novembro |
| 5 | **Duas colunas de entrada**: "Atendimento Inicial" e "Atendimento Inicial (Meta)", criada em 17/11 sem decisão | A decisão de 18/11 é **uma coluna só**; a origem vai por tag, não por coluna |
| 6 | **Transferência**: quando outro vendedor responde, a conversa passa para ele, mas o card fica com o dono antigo | A opção de sincronização foi habilitada em 14/11, mas nunca testada |
| 7 | **Mensagem agendada não é cancelada** quando o cliente responde antes | Pedido do Fernando (03/11) |
| 8 | **Raspinha e avaliação do Google em loop**: quem responde volta como lead novo e recebe a mensagem de perda de novo | Confirmado pelo Fernando |
| 9 | **Arrastar card × botão Ações**: a equipe ainda arrasta para colunas de encerramento | Regra: **arrastar é manutenção; Ações é encerramento**. Bloquear o arrasto para as 4 colunas de encerramento |
| 10 | **Perfis de administrador**: vendedores e financeiro com perfil de administrador | Decidido em 10/11: só o Fernando e o Douglas administram |
| 11 | **Tags do CRM diferentes das categorias do ERP (SIGCLOUD)** e tags novas criadas sem decisão (ex.: ALEATORIO, VAI PASSAR NA LOJA) | Decidido em 10/11 e 28/10: tags = categorias do cadastro de produtos |
| 12 | Clientes no Atendimento Inicial **sem dono** ou parados por dias | 64 cards no Atendimento Inicial em 09/12; houve cliente com 6 dias sem distribuição (16/11) |

O valor da negociação na aba Conversas, pedido pelo Fernando, **já existe** — é questão de mostrar à equipe.

## 5. O FUNIL — COLUNA POR COLUNA

Funil **"Verdes Plantas – Gestão do atendimento" (ID 10541)**. Esta é a estrutura que deve existir.

**Regras gerais:**
- **Toda conversa nova de um cliente gera uma nova negociação (card)**, sem duplicar card e sem mexer na negociação anterior.
- **Arrastar é manutenção** (Inicial → Vendedores → FU1 → FU2). **Encerrar é só pelo botão Ações** (status, valor e motivo).
- **Toda negociação no follow-up tem mensagem agendada.** O critério para mudar de follow-up é **interação**, não tempo nem produto.
- **A tag de tipo vai no card (negociação)**, não só no contato.

| Coluna (ID) | O que é | Como entra | Como sai | Obrigatório / automações |
|---|---|---|---|---|
| **Atendimento Inicial** (44341) | Cliente que acabou de chegar; onde a IA atua. **Coluna única de entrada** (absorver a "Meta", 132981) | Mensagem nova de cliente, sempre como **negociação nova**; resposta ao funil de disparos (ID 20795) | IA ou vendedor qualifica e move para Vendedores; ou encerra pelo Ações | Boas-vindas (46387), **um envio só na entrada**. Distribuição (seção 6). Tag de origem (WhatsApp, Instagram, Facebook, anúncio) |
| **Atendimento de Vendedores** (69421) | Negociação acontecendo agora | Qualificado no Inicial | Fecha pelo Ações; ou vai para o FU1 quando a decisão do cliente não é para agora | **Tag de tipo obrigatória** para entrar |
| **Follow-up 1** (36971) | Aguardando o cliente | Cliente deixou para depois | Respondeu e renegociou → **FU2**; fechou → Ações; sem retorno depois das tentativas → **Venda Perdida** | **Mensagem agendada obrigatória**. Cancelar o agendamento se o cliente responder antes |
| **Follow-up 2** (113074) | Só quem **respondeu e renegociou** (lead quente). Coluna pequena | Vindo do FU1, após nova interação do cliente | Fecha pelo Ações | **Mensagem agendada obrigatória** |
| **Venda Efetivada** (32318) | Venda ganha — **só com o comprovante do cliente** | **Só pelo Ações** | — (cliente que volta = negociação nova) | **Valor obrigatório**. "Obrigado por escolher a Verdes Plantas"; avaliação do Google (corrigir o loop); automação 55993 (corrigir); **enviar a conversa ao setor financeiro (Maria)** |
| **Venda Perdida** (36613) | Produto identificado e não vendido | **Só pelo Ações** | — | **Motivo e valor (estimado) obrigatórios**. Raspinha (56000): quem responde vira **negociação nova no Follow-up 1 com tag RASPINHA** e mensagem agendada para 1 dia antes de vencer, sem receber de novo a mensagem de perda |
| **Não Comercial** (121919) | Fornecedor, currículo, aviso de pedido da Maria, assunto alheio | **Só pelo Ações** | — | Os avisos da Maria abrem e encerram aqui, de preferência sem gerar negociação. Se o cliente responder querendo comprar, vira negociação nova |
| **Incógnita** (44334) | Cliente **sem interação útil** (produto não identificado) | **Só pelo Ações** | — | Cliente que já disse o produto não vai para cá: vai para Follow-up e, sem retorno, Venda Perdida |

**Decisão pendente do Fernando:** em 08/12 ele escreveu que o cliente que volta depois de uma venda, *"nem que seja pra perguntar algo simples"*, é devolvido à Venda Efetivada — o que gera o segundo valor. A regra deste documento é negociação nova para quem volta; a dúvida simples pós-venda precisa de um destino definido (proposta: Não Comercial, sem valor). Confirme com ele antes de configurar.

## 6. DISTRIBUIÇÃO DOS CLIENTES

**Regra escrita (Fernando, 12/11, no grupo):** rodízio **Jaqueline 40% · Carine 40% · Edimar 20%**. O Douglas fica como coordenador, **fora do rodízio**. Fernando, Luana, Maria e cards sem dono não recebem cliente novo.

**Modelo que o Fernando quer (28/11 e 02/12): por produto.** Edimar com grama e eucalipto; Carine com buquês e flores; Jaqueline com os demais. Ideia dele: **anúncio de grama direto ao Edimar e anúncio de buquê direto à Carine.** Hoje isso depende de repasse manual, e ninguém confere.

**Proposta para configurar, a confirmar com o Fernando:** direcionar por produto quando a origem ou a IA identificar a categoria, e usar o rodízio 40/40/20 para o restante. Medida de aceite: a divisão diária de clientes novos no relatório da Portilho bate com a regra.

## 7. INFORMAÇÕES PARA O ORÇAMENTO

Não existe padrão único: **cada categoria tem a sua especificidade**. O que vale para todas: **produto, quantidade, cidade, data, retirar ou entregar** (se entregar: endereço e o que deve ser feito).

| Categoria | O que perguntar |
|---|---|
| **Grama** | Variedade (ou onde vai plantar, para indicar), **metragem em m²**, cidade, data, retirada ou entrega. Na retirada, o veículo (seção 8) |
| **Buquês e flores** | Ocasião, modelo ou estilo (catálogo), cores, data, retirada ou entrega |
| **Frutíferas** | Espécie e variedade, quantidade, **plantio doméstico ou comercial** |
| **Demais** | Produto e quantidade; o vendedor detalha |

## 8. REGRAS COMERCIAIS

Não há documento de regras rígidas: prazos, pedido mínimo e condições **dependem do produto e da negociação** e ficam com o vendedor. O que já está definido:

- **Horário:** segunda a sexta, 8h às 18h; sábado, 8h às 15h; domingo fechado.
- **Entrega:** Irati e região (Fernandes Pinheiro, Rebouças, Imbituva, Teixeira Soares, Mallet, Prudentópolis, Rio Azul, Guamiranga, Inácio Martins, Palmeira, Ponta Grossa, Guarapuava, São João do Triunfo). **Grama vai mais longe** (já foi até Curitiba). Frete calculado pelo vendedor. **Sem transportadora.** A IA não recusa cidade: coleta o endereço e passa ao vendedor.
- **Preço da grama:** a IA pode citar o "a partir de", **só de uma fonte atualizada no dia** (seção 11). Os demais preços ficam com o vendedor.
- **Grama — dados técnicos:** 20 a 25 kg por m²; 4 blocos por m²; palete de 50 a 55 m². Capacidade por veículo: Gol 10 m² · Strada 30 m² · VUC/HR 70 m² · F4000 160 m² · Cargo 1319 350–400 m² · Cargo 2429 550 m² · Bitruck 760 m².
- **Citros:** só mudas certificadas e autorizadas no Paraná. Variedades não autorizadas (ex.: Laranja Champanhe, Açúcar, Bahia) não se vendem, encomendam nem indicam.
- **Frutíferas para plantio comercial:** encaminhar ao **Fernando**.
- **Buquês:** linhas simples, intermediário, luxo e personalizado; flores de Holambra; oferecer galhos adicionais; no Mix Colorido, avisar que flores e cores variam; foto antes de finalizar, quando combinado. A tabela de preços dos buquês foi atualizada em dezembro (com a equipe).
- **Fechamento (18/11):** venda só é ganha **com o comprovante do cliente**. O vendedor envia o PDF do pedido e o Pix (no cartão, o link) e pede o comprovante.

## 9. O AGENTE DE IA

**Histórico.** A IA "Luna Verde" funcionou no atendimento e foi **desligada** porque exigia uma atenção que ninguém conseguiu dar. Existe um agente de teste da Luna, revisado em 14/11 (formato das respostas, saudação repetida); **não está no ar.**

**Papel: SDR (pré-atendimento).**
- **Faz:** acolhe; **chama o cliente pelo nome e salva o nome no cadastro** (se o cliente não disser, não trava a conversa); identifica o produto (inclusive por foto); **sugere a tag de tipo** para o vendedor revisar; coleta as informações da seção 7; responde dúvidas com a base; move o card para **Atendimento de Vendedores** e entrega ao vendedor da regra (seção 6).
- **Não faz:** não fecha venda, não negocia, não passa preço (exceto o "a partir de" da grama, de fonte do dia). Não pergunta o número de WhatsApp. **Nem nega nem confirma estoque:** "vou verificar com o vendedor".
- **Chama uma pessoa quando:** o cliente pede, tem urgência, termina a qualificação, pergunta algo fora da base, atacado ou volume grande de grama, plantio comercial de frutíferas.
- **Tom:** curto, humano, uma pergunta por mensagem, sem repetir o que o cliente já disse.

**O que atualizar nos prompts antigos:**

| No prompt antigo | Como deve ficar |
|---|---|
| Flores → Jaqueline; grama e outros → Edimar | Distribuição da seção 6 |
| Move para a coluna "ATENDIMENTO HUMANO" | Coluna não existe: mover para **Atendimento de Vendedores** |
| Horários e catálogo da campanha de março | Horário da seção 8 e catálogo vigente |
| Entrega só em Irati, Fernandes Pinheiro e Rebouças | Irati e região; grama vai mais longe; nunca recusar cidade |
| "Temos sim! … incluindo essa que você procurou" | "Vou verificar com o vendedor" — produto em falta é a 2ª maior causa de perda |
| Nunca falar preço; planilha com preço fixo da grama | "A partir de" da grama, de fonte do dia — nunca valor fixo |

**Onde a IA ajuda, pelos dados:** a 1ª resposta ao cliente novo fica entre 20 e 30 min de mediana, e **ninguém responde depois das 18h** (4,5% das mensagens chegam nesse horário; já houve buquê pedido às 18h06 respondido às 9h22). A maior perda, porém, é depois do vendedor: **cerca de metade das perdas é "o cliente parou de responder"** depois de preço ou foto. O Fernando quer medir o sucesso da IA **pelo que acontece na fase do vendedor**, não só pela velocidade.

**Piloto de menor risco:** começar onde hoje ninguém atende — depois das 18h, sábado à tarde, domingo, Instagram e Messenger.

## 10. O QUE DEVE ACONTECER AUTOMATICAMENTE

1. Nova negociação sempre que o cliente volta a escrever, **sem card duplicado**.
2. Ao assumir a conversa, o vendedor assume também a negociação.
3. Cancelar a mensagem agendada quando o cliente responde antes.
4. Exigir (ou lembrar) mensagem agendada ao entrar no Follow-up 1 e 2.
5. Bloquear o arrasto para as colunas de encerramento.
6. Não sair do Atendimento Inicial sem tag de tipo.
7. Tag automática de origem para Instagram, Facebook e anúncio, com prioridade dentro da janela de 24 horas.
8. Corrigir os loops da Raspinha e da avaliação do Google.
9. Corrigir a automação 55993.
10. Venda ganha envia a conversa ao setor financeiro (Maria).
11. **Mensagens prontas** para o vendedor: chave Pix; "faça o pagamento e me mande o comprovante"; envio do PDF do pedido; link de cartão.

## 11. SISTEMAS, INTEGRAÇÕES E INFRAESTRUTURA

**SIGCLOUD (ERP)** — o principal. **A chave entre os sistemas é o telefone.** O que se quer, depois dos itens do CRM:
1. Lista de preços do SIGCLOUD disponível para a IA consultar.
2. Relatório de orçamentos e pedidos parados, com a justificativa.
3. **Cruzar ERP × CRM**: o cliente que parou de responder no WhatsApp e comprou na loja vira venda ganha automaticamente.
4. Tags do CRM = categorias do SIGCLOUD.

**Preço da grama, que muda quase todo dia.** Caminhos, do melhor para o mais simples: (1) a IA consulta o SIGCLOUD na hora; (2) uma fonte única atualizada pela empresa, com data — se a data não for de hoje, a IA não cita valor; (3) sem fonte confiável, a IA não cita valor.

**Servidor e n8n.** A Verdes tem uma **VPS na Hostinger** (KVM 2, em nome da Verdes, renovação em 30/12/2026), contratada para rodar o **n8n** das automações. O trabalho anterior nesse servidor **não foi entregue de forma verificável**: o endereço do n8n não está publicado corretamente (certificado padrão, sem HTTPS válido). Trate o servidor como **a auditar antes de usar**: o que está instalado, usuários, credenciais e workflows. **Onde rodar o n8n ainda está em aberto:** na VPS da Verdes ou numa estrutura da Portilho, como você recomendou. Decidimos depois da sua avaliação.

**Tintim** — origem do lead; o Fernando quer espelhar CRM × Tintim (alinhar com o Matheus). **Power BI** — já conectado ao SIGCLOUD.

**Prioridade:** primeiro o que depende só do CRM (seções 4, 5, 6 e 10); depois integrações.

## 12. PRIMEIRAS ENTREGAS ESPERADAS

Cada item tem um teste objetivo, que a Portilho confere no relatório diário.

| # | Entrega | Como saber que funcionou |
|---|---|---|
| 1 | Fim dos cards duplicados | Nenhum cliente com dois cards no mesmo minuto, por 5 dias úteis |
| 2 | Cliente que volta gera negociação nova | Nenhuma conversa nova de cliente sem card aberto no Atendimento Inicial |
| 3 | Distribuição pela regra (seção 6), Douglas fora | Divisão diária de clientes novos dentro da regra |
| 4 | Coluna única de entrada | Coluna "Atendimento Inicial (Meta)" vazia e removida; origem por tag |
| 5 | Automação 55993 corrigida | Disparos acima de zero no dia seguinte |
| 6 | Mensagens prontas (Pix, comprovante, PDF, link) | Cadastradas e usadas nas vendas do dia |
| 7 | Perfis: só Fernando e Douglas administradores | Lista de usuários conferida |
| 8 | Loops da Raspinha e do Google | Nenhum cliente recebendo a mensagem de perda duas vezes |
| 9 | Cronograma por escrito dos itens 1 a 11 da seção 10 e do agente de IA | Datas por item, no grupo |

## 13. MATERIAIS

| Material | Situação |
|---|---|
| Planilha de perguntas e respostas da IA (geral, grama, buquês, frutíferas) | Existe — usar como base, com as correções deste documento |
| Dois prompts antigos da Luna Verde e o agente de teste no DKW | Existem — ponto de partida |
| Catálogo de buquês (PDF) | Existe no Drive; conferir se é o vigente |
| Manual de movimentação de colunas do CRM e mapa de automação (setembro) | Existem (Fernando); conferir contra este documento |
| Mapa do processo comercial (18/11) | Existe (Portilho) |
| Lista de preços | **Não existe fora do SIGCLOUD** |
| Fichas de pedras, terra, mudas ornamentais, palmeiras e paisagismo | **Não existem** — montar a partir da análise das conversas por categoria |

## 14. O QUE PRECISO DE VOCÊ DE VOLTA

1. **O briefing está completo?** O que faltou para você configurar, item por item.
2. **Por item das seções 4, 10 e 11:** se dá para fazer **nativo na plataforma** ou se precisa de **n8n**, e por quê.
3. **O agente:** se dá para construí-lo dentro da plataforma (ambiente de agentes e base de conhecimento) ou se vai por fora.
4. **Estimativa de horas por item** e o custo do piloto.
5. **A estrutura que você recomenda** (VPS, n8n, domínio) e o custo mensal dela.

**Acessos que vou te passar:** usuário na plataforma da Portilho com acesso ao ambiente da Verdes, documentação da API e os materiais da seção 13. Me mande o seu e-mail para eu compartilhar a pasta no Drive.
