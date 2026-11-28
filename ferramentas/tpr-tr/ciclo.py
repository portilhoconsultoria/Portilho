"""Ciclo da venda por período (semanal/mensal) — pedido do Fernando em 28/11/2026.

Uso: python3 -I ciclo.py <pasta da coleta semanal> <ini AAAA-MM-DD> <fim AAAA-MM-DD>  -> JSON em stdout

Para cada venda ganha no período (status WON na Venda Efetivada):
- ciclo = 1ª mensagem da conversa sobre esta venda (depois do último silêncio de 3 dias) → venda ganha;
  sem conversa na coleta, conta desde a criação do card (aproximação, sinalizada);
- origem do lead, pela 1ª mensagem do cliente: ANÚNCIO (frases prontas de anúncio da Meta/Tintim),
  INSTAGRAM/FACEBOOK (contato sem telefone), WHATSAPP DIRETO (o resto) ou "conversa anterior ao período";
- passou pelo follow-up = na conversa, a loja voltou a escrever depois de 20 h ou mais sem resposta do cliente,
  e o cliente respondeu antes da venda (reativação); ou houve mensagem agendada no período do ciclo.
- o início da conversa só reinicia depois de 7 dias de silêncio (não corta o ciclo onde houve follow-up).
Também: os clientes novos do período por origem e quantos viraram venda (coorte).
Só leitura dos arquivos da coleta.
"""
import json
import os
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conversas import humanas, inicio_conversa, categoria  # noqa: E402
from dados_edicao import ts, BRT, nome  # noqa: E402

EFET = 32318
ANUNCIO = re.compile(r"posso ter mais informa|tenho interesse e queria mais informa|n[aã]o apague essa mensagem|vi o an[uú]ncio|"
                     r"gostaria de um buqu[eê]!|gostaria de grama!|promo[cç][oõ]es de natal|esquenta black", re.I)
FAIXAS = [("mesmo dia", 0, 24), ("1 a 3 dias", 24, 72), ("4 a 7 dias", 72, 168), ("mais de 7 dias", 168, 10 ** 9)]


def med(v):
    return round(statistics.median(v), 1) if v else None


def origem(numero, msgs_cliente, ini_coleta):
    n = re.sub(r"\D", "", numero or "")
    if not (n.startswith("55") and 12 <= len(n) <= 13):
        return "Instagram/Facebook"
    if not msgs_cliente:
        return "sem conversa"
    p = msgs_cliente[0]
    if ANUNCIO.search(p.get("body") or ""):
        return "Anúncio"
    if ts(p["at"]) - ini_coleta < timedelta(hours=6):
        return "conversa anterior ao período"
    return "WhatsApp direto"


def reativou(hs, ini, fim, gap_h=20):
    """A loja escreveu depois de gap_h horas sem o cliente falar, e o cliente respondeu antes da venda."""
    ms = [m for m in hs if ini <= ts(m["at"]) <= fim]
    ult_cli = None
    for i, m in enumerate(ms):
        if not m["fromMe"]:
            ult_cli = ts(m["at"])
            continue
        if ult_cli and ts(m["at"]) - ult_cli >= timedelta(hours=gap_h):
            if any(not x["fromMe"] for x in ms[i + 1:]):
                return True
    return False


def main(d, ini, fim):
    ld = lambda f: json.load(open(os.path.join(d, f)))
    N, CARDS, M, AG, C = ld("negocios.json"), ld("cards.json"), ld("mensagens.json"), ld("agendamentos.json"), ld("contatos.json")
    d0 = datetime.fromisoformat(ini).replace(tzinfo=BRT)
    d1 = datetime.fromisoformat(fim).replace(tzinfo=BRT) + timedelta(days=1)
    ini_coleta = ts(ld("meta.json")["desde"])
    card = {c["id"]: c for c in CARDS}
    agenda = defaultdict(list)
    for a in AG:
        if a.get("createdAt"):
            agenda[a["contactId"]].append(ts(a["createdAt"]))

    def conversa(o):
        c = card.get(o["id"]) or {}
        ms = sorted((m for t in c.get("ticketIds") or [] for m in M.get(str(t), [])), key=lambda m: m["at"])
        return c, humanas(ms)

    def numero(o, c):
        cc = C.get(str(o["contactId"])) or {}
        return cc.get("number") or c.get("number") or ""

    vendas = []
    for o in N:
        w = o.get("wonAt")
        if not (w and o["step"] == EFET and d0 <= ts(w) < d1):
            continue
        c, hs = conversa(o)
        fim_v = ts(w)
        ic = inicio_conversa(hs, fim_v, gap_h=168)
        inicio = ic or ts(o["createdAt"])
        h = round((fim_v - inicio).total_seconds() / 3600, 1)
        cli = [m for m in hs if not m["fromMe"]]
        fu = any(inicio <= a <= fim_v for a in agenda.get(o["contactId"], [])) or reativou(hs, inicio, fim_v)
        vendas.append({"card": o["id"], "vendedor": nome(o["userId"]), "categoria": categoria(c),
                       "valor": float(o["amount"] or 0), "ciclo_horas": h, "pela_conversa": bool(ic),
                       "origem": origem(numero(o, c), cli, ini_coleta), "follow_up": fu})

    def resumo(vs):
        hs = [v["ciclo_horas"] for v in vs]
        fx = {n: sum(1 for x in hs if a <= x < b) for n, a, b in FAIXAS}
        return {"vendas": len(vs), "valor": round(sum(v["valor"] for v in vs), 2), "mediana_horas": med(hs), "faixas": fx}

    agrupa = lambda k: {g: resumo([v for v in vendas if v[k] == g]) for g in sorted({v[k] for v in vendas})}
    # coorte: clientes novos do período por origem
    coorte = defaultdict(lambda: {"novos": 0, "venda": 0})
    for o in N:
        if not (d0 <= ts(o["createdAt"]) < d1):
            continue
        c, hs = conversa(o)
        org = origem(numero(o, c), [m for m in hs if not m["fromMe"]], ini_coleta)
        coorte[org]["novos"] += 1
        coorte[org]["venda"] += int(o.get("status") == "WON")
    return {"periodo": [ini, fim], "total": resumo(vendas), "por_categoria": agrupa("categoria"),
            "por_origem": agrupa("origem"), "follow_up": {"com": resumo([v for v in vendas if v["follow_up"]]),
                                                         "sem": resumo([v for v in vendas if not v["follow_up"]])},
            "coorte_por_origem": dict(coorte), "vendas": vendas,
            "definicao": __doc__.strip().splitlines()[0]}


if __name__ == "__main__":
    print(json.dumps(main(*sys.argv[1:4]), ensure_ascii=False, indent=1))
