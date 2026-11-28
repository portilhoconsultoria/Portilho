"""Relatório individual do vendedor (Verdes Plantas) — segunda 8h30, um por vendedor.

Uso: python3 -I vendedor.py <pendencias.json> <semana_atual_dir> <semana_anterior_dir> <Nome> <textos.json> <periodo> > saida.md

- Seção 1: números só do vendedor, contra a semana anterior dele (nunca contra colegas).
- Seções 2 e 3: "o que foi bem" e "o foco da semana" — escritos pela sessão (textos.json: {"Nome": {"bem": "...", "foco": "..."}}).
- Seção 4: a lista de pendências dos cards dele, com o que fazer.
Só leitura dos arquivos de coleta.
"""
import json
import sys

U = {21035: "Carine", 15948: "Douglas", 12198: "Edimar", 12152: "Fernando", 28637: "Luana", 12197: "Jaqueline"}
WON_STEP, LOST_STEP = 32318, 36613
ROTULO = {
    "venda_reaberta": ("Venda que voltou ao atendimento", "responder e devolver para Venda Efetivada (Ações → Venda ganha)"),
    "fu2_sem_agenda": ("Follow-up 2 sem mensagem agendada", "agendar a próxima mensagem com dia e hora"),
    "venda_fora": ("Venda ganha fora da Venda Efetivada", "mover para Venda Efetivada"),
    "encerrar_acoes": ("Card arrastado", "encerrar pelo Ações (status, motivo e valor); se for duplicado, arquivar"),
    "encerrar_conversa": ("Card encerrado com a conversa aberta", "finalizar o atendimento em Conversas"),
    "parado_inicial": ("Parado no Atendimento Inicial", "atender ou repassar hoje"),
    "fu1_sem_agenda": ("Follow-up 1 sem mensagem agendada", "agendar a próxima tentativa; sem contato nenhum, encerrar como Venda Perdida"),
    "sem_tag": ("Sem tag de tipo", "classificar o card"),
}


def brl(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mins(v):
    if v is None:
        return "—"
    return f"{v:.0f} min" if v < 90 else f"{v / 60:.1f} h".replace(".", ",")


def numeros(pasta, nome):
    s = json.load(open(f"{pasta}/semana.json"))
    neg = json.load(open(f"{pasta}/negocios.json"))
    ini = s["ini"] + "T03"
    fim_d = s["fim"]
    import datetime as dt
    fim = (dt.date.fromisoformat(fim_d) + dt.timedelta(days=1)).isoformat() + "T03"
    vendas = valor = perdas = 0
    for x in neg:
        if U.get(x["userId"]) != nome:
            continue
        if x.get("wonAt") and ini <= x["wonAt"] < fim and x["step"] == WON_STEP:
            vendas += 1
            valor += float(x["amount"] or 0)
        if x.get("lostAt") and ini <= x["lostAt"] < fim and x["step"] == LOST_STEP:
            perdas += 1
    tpr = s["tempo_resposta"]["semana"]["TPR"].get(nome, {})
    entrada = dict(s["entrada"]["por_vendedor"])
    carga = dict(s["carga"].get("agora", []))
    enc = s["encerramentos"]["por_vendedor"].get(nome, [0, 0])
    return {
        "recebidos": entrada.get(nome, 0), "tpr": tpr.get("mediana_min"), "sem_resp": tpr.get("sem_resposta", 0),
        "vendas": vendas, "valor": valor, "perdas": perdas,
        "conv": round(100 * vendas / (vendas + perdas)) if vendas + perdas >= 5 else None,
        "encerr": enc[0], "acoes": enc[1], "carteira": carga.get(nome, 0),
    }


def main():
    pend, atual, anterior, nome, textos, periodo = sys.argv[1:7]
    p = json.load(open(pend))
    t = json.load(open(textos)).get(nome, {})
    a, b = numeros(atual, nome), numeros(anterior, nome)
    itens = [i for i in p["itens"] if i["vendedor"] == nome]
    feitos = [i for i in p.get("feitos_hoje", []) if i["vendedor"] == nome]

    o = [f"# Sua semana no comercial", f"### Floricultura Verdes Plantas · {nome} · {periodo}", ""]
    o.append(f"{nome}, bom dia! Aqui estão os seus números da semana passada e a sua lista para hoje. "
             "Os números são só seus e comparam você com você mesma na semana anterior." if nome != "Edimar" else
             f"{nome}, bom dia! Aqui estão os seus números da semana passada e a sua lista para hoje. "
             "Os números são só seus e comparam você com você mesmo na semana anterior.")
    o += ["", "## 1. SEUS NÚMEROS", "", "| | Semana anterior | Semana passada |", "|---|---|---|"]
    o.append(f"| Clientes novos que chegaram para você | {b['recebidos']} | **{a['recebidos']}** |")
    o.append(f"| 1ª resposta ao cliente novo (mediana) | {mins(b['tpr'])} | **{mins(a['tpr'])}** |")
    o.append(f"| Clientes novos que ficaram sem resposta | {b['sem_resp']} | **{a['sem_resp']}** |")
    o.append(f"| Vendas · valor | {b['vendas']} · {brl(b['valor'])} | **{a['vendas']} · {brl(a['valor'])}** |")
    o.append(f"| Perdas | {b['perdas']} | **{a['perdas']}** |")
    cv = lambda x: f"{x}%" if x is not None else "—"
    o.append(f"| Conversão (venda ÷ venda + perda) | {cv(b['conv'])} | **{cv(a['conv'])}** |")
    o.append(f"| Encerramentos pelo botão Ações | {b['acoes']} de {b['encerr']} | **{a['acoes']} de {a['encerr']}** |")
    o.append(f"| Cards ativos com você (carteira) | {b['carteira']} | **{a['carteira']}** |")
    if t.get("bem"):
        o += ["", "## 2. O QUE FOI BEM", "", t["bem"]]
    if t.get("foco"):
        o += ["", "## 3. O FOCO DA SEMANA", "", t["foco"]]
    o += ["", f"## 4. SUA LISTA PARA HOJE — {len(itens)} cards", ""]
    if feitos:
        o.append(f"Você resolveu **{len(feitos)}** desde a leitura anterior. Cada card sai da lista assim que for feito.")
        o.append("")
    for tipo, (rot, fazer) in ROTULO.items():
        g = [i for i in itens if i["tipo"] == tipo]
        if not g:
            continue
        o += [f"### {rot} — {len(g)}", "", f"*O que fazer: {fazer}.*", "", "| Cliente | Telefone | Coluna | Desde |", "|---|---|---|---|"]
        for i in sorted(g, key=lambda i: i.get("desde") or ""):
            d = (i.get("desde") or "")[8:10] + "/" + (i.get("desde") or "")[5:7]
            cli = (i.get("cliente") or "").replace("|", "/").strip() or "—"
            o.append(f"| {cli} | {i['telefone']} | {i['coluna']} | {d} |")
        o.append("")
    o += ["## COMO ESTE RELATÓRIO É FEITO", "",
          f"Leitura direta do CRM. A lista é a da última leitura ({p['coleta']}). Dúvida sobre um card: fale com o Douglas."]
    print("\n".join(o))


if __name__ == "__main__":
    main()
