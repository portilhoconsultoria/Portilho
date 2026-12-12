# Inventário das automações em produção — Verdes Plantas (DKW 7078)
### Leitura de 12/12/2026, só GET, conta devolvida à 7061 ao final · complemento ao briefing do Glívan

## Fluxos visuais ativos (9) — criados entre 19/11 e 02/12, fora do briefing
| ID | Fluxo | O que faz de fato |
|---|---|---|
| 12060 | Distribuição comercial por horário e plantão | Script: almoço (11h30–13h Carine e Jaqueline fora; 13h–14h30 Edimar fora); fora do expediente sorteia Edimar 20% · Carine 40% · Jaqueline 40%; **no expediente, conversa sem vendedor vai para o Douglas** |
| 12259 | Plantão de conversas pendentes da Meta | Lead com a tag 154520, sem dono após 15 s → **Douglas** |
| 12469 | Distribuição de mensagens no Instagram e Facebook | Sem atendente após 15 s → fila Atendimento Inicial; após mais 15 s → **Douglas** |
| 12256 | Distribuição de conversas pendentes no WhatsApp | Sem atendente após 15 s → fila Atendimento Inicial WhatsApp (duas vezes) |
| 13523 | Campanhas Meta · Buquês Carine · Grama Edimar | Lê o anúncio de origem (2 IDs de anúncio + texto) e transfere: buquê → Carine, grama → Edimar. **Usa uma api-key da API oficial gravada no nó HTTP** |
| 12032 · 12033 | Nova oportunidade no retorno (WhatsApp · Instagram/Facebook) | "Buscar negócio" aberto; se não achar, **cria** no Atendimento Inicial WhatsApp / META. Dois fluxos e várias conexões criando negócio em paralelo: suspeita forte dos cards duplicados no mesmo minuto |
| 12254 · 12257 | Comentários do Instagram / Facebook | Responde o comentário, chama no direct, marca origem, transfere à fila Atendimento Inicial |

Inativos que importam: 12273 "Agente de IA → atendente humano" (transbordo pronto para a Luna); 13791 teste com a mesma api-key.

## Automações de coluna ativas (5)
- 46387 ENTRADA CARD INSTAGRAM (Atendimento Inicial WhatsApp): 2 criativos a todo contato novo — é a "boas-vindas" do relatório.
- **18668 REMOVER AGENTE (Atendimento Inicial WhatsApp): tira o agente de IA de toda conversa nova.** A Luna não atende no WhatsApp enquanto existir.
- 36135 AVALIAÇÃO DO GOOGLE (Venda Efetivada) · 56000 RASPINHA DIGITAL (Venda Perdida) · 32728 Remover tag follow-up (Venda Perdida).
- 25 inativas de campanhas e réguas antigas (junho a novembro).

## Filas e tags
- Filas: Atendimento Luna Verde, Atendimento Inicial, Vendedores, Atendimento Inicial WhatsApp, Vendedora Jaqueline, Vendedor Edimar, Fernando Fernandes. **Não há fila Financeiro nem fila da Carine.**
- 70 tags, misturando categorias, campanhas e preços (19,90 · 39,90 · 250,00) — não são as categorias do SIGECLOUD.

## Segurança
A api-key no fluxo 13523 foi gravada no período do configurador anterior. Quem a tem lê e escreve no CRM da Verdes pela API oficial, mesmo sem usuário. **Gerar chave nova (API → Gerenciar API Keys, painel da Verdes), trocar no fluxo e revogar a antiga.**
