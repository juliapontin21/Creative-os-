#!/usr/bin/env python3
"""Confere um plano mensal do Instagram antes de mostrar à Júlia.

Uso:  python checar_plano.py plano.json [--inicio AAAA-MM-DD] [--fim AAAA-MM-DD]

plano.json é uma lista de conteúdos no formato do app (ou {"conteudos": [...]}),
com pelo menos titulo, tipo, pilar, publicacao{data,destino} e, se houver,
gravacao{data,bloco} e status. Imprime um relatório curto em português.
"""
import json, sys, argparse
from collections import Counter, defaultdict
from datetime import date, timedelta

META = {"lifestyle": 40, "estrategia": 30, "validacao": 15, "uti": 15}
NOME = {"lifestyle": "Lifestyle", "estrategia": "Estratégia", "validacao": "Validação", "uti": "Método UTI"}
SEM_EDICAO = {"storie", "live"}
SEM_GRAVACAO = {"carrossel", "estatico"}


def destino(c):
    d = (c.get("publicacao") or {}).get("destino")
    if d:
        return d
    return {"reel": "teste", "storie": "stories", "live": "live"}.get(c.get("tipo"), "feed")


def d(s):
    try:
        return date.fromisoformat(s[:10])
    except Exception:
        return None


def alvo(n):
    """Quantos posts por pilar para n posts no feed (arredondamento que soma n)."""
    bruto = {k: n * v / 100 for k, v in META.items()}
    base = {k: int(x) for k, x in bruto.items()}
    resto = n - sum(base.values())
    for k in sorted(bruto, key=lambda k: bruto[k] - base[k], reverse=True)[:resto]:
        base[k] += 1
    return base


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo")
    ap.add_argument("--inicio")
    ap.add_argument("--fim")
    a = ap.parse_args()
    dados = json.load(open(a.arquivo, encoding="utf-8"))
    C = dados.get("conteudos", dados) if isinstance(dados, dict) else dados
    C = [c.get("data", c) if isinstance(c, dict) and "data" in c and "col" in c else c for c in C]
    C = [c for c in C if not c.get("arquivado")]
    avisos = []

    for c in C:
        falta = [k for k in ("titulo", "tipo", "pilar") if not c.get(k)]
        if not (c.get("publicacao") or {}).get("data"):
            falta.append("data de publicação")
        if c.get("pilar") and c["pilar"] not in META:
            avisos.append(f"Pilar desconhecido em \"{c.get('titulo')}\": {c['pilar']}")
        if falta:
            avisos.append(f"\"{c.get('titulo', '?')}\" sem: {', '.join(falta)}")

    datas = [d((c.get("publicacao") or {}).get("data", "")) for c in C]
    datas = [x for x in datas if x]
    if not datas:
        print("Nenhum conteúdo com data de publicação.")
        return
    ini = d(a.inicio) if a.inicio else min(datas)
    fim = d(a.fim) if a.fim else max(datas)
    dias = [ini + timedelta(i) for i in range((fim - ini).days + 1)]

    feed = defaultdict(list)
    teste = defaultdict(list)
    for c in C:
        x = d((c.get("publicacao") or {}).get("data", ""))
        if not x:
            continue
        (feed if destino(c) == "feed" else teste if destino(c) == "teste" else defaultdict(list))[x].append(c)

    # 1. distribuição do feed planejado (direto no feed) + reels de teste candidatos
    F = [c for L in feed.values() for c in L]
    print(f"Período: {ini.strftime('%d/%m')} a {fim.strftime('%d/%m')} ({len(dias)} dias)")
    print(f"Conteúdos: {len(C)} · direto no feed: {len(F)} · Reels de teste: {sum(len(v) for v in teste.values())}")
    cont = Counter(c.get("pilar") for c in C)
    print("\nVolume total por pilar (inclui testes):")
    for k in META:
        print(f"  {NOME[k]:<11} {cont.get(k, 0):>3}")
    n = len(dias)
    al = alvo(n)
    print(f"\nFeed ideal para {n} dias (1 por dia, 40/30/15/15): " + ", ".join(f"{NOME[k]} {al[k]}" for k in META))
    print("  Os Reels de teste aprovados completam o feed. Confira se cada pilar tem candidatos suficientes:")
    for k in META:
        cand = cont.get(k, 0)
        if cand < al[k]:
            avisos.append(f"{NOME[k]}: só {cand} conteúdo(s) no mês para uma meta de {al[k]} no feed.")

    # 2. calendário
    vazios = [x for x in dias if not feed.get(x) and not teste.get(x)]
    if vazios:
        print(f"\nDias sem nenhuma publicação ({len(vazios)}): " + ", ".join(x.strftime('%d/%m') for x in vazios))
    cheios = [x for x in dias if len(feed.get(x, [])) + len(teste.get(x, [])) >= 2]
    if vazios and cheios:
        avisos.append(f"{len(vazios)} dia(s) vazio(s) ({', '.join(x.strftime('%d/%m') for x in vazios)}) enquanto {len(cheios)} dia(s) têm 2 ou mais conteúdos: "
                      "espalhe primeiro (pelo menos 1 por dia) e só dobre quando houver mais conteúdos do que dias. Datas comemorativas ficam antes da data.")
    for x in dias:
        if len(teste.get(x, [])) > 3:
            avisos.append(f"{x.strftime('%d/%m')}: {len(teste[x])} Reels de teste (máximo 3).")
        if len(feed.get(x, [])) > 1:
            avisos.append(f"{x.strftime('%d/%m')}: {len(feed[x])} posts direto no feed no mesmo dia.")

    # 3. sequência de pilar (por dia, considerando tudo que entra no dia)
    seq, ult = 0, None
    for x in dias:
        P = {c.get("pilar") for c in feed.get(x, []) + teste.get(x, [])}
        if len(P) == 1:
            p = next(iter(P))
            seq = seq + 1 if p == ult else 1
            ult = p
            if seq == 3:
                avisos.append(f"Três dias seguidos só de {NOME.get(p, p)} até {x.strftime('%d/%m')}: intercale os pilares.")
        else:
            seq, ult = 0, None

    # 4. gravação e edição
    blocos = defaultdict(list)
    for c in C:
        g = c.get("gravacao") or {}
        if g.get("data") and (c.get("status") or {}).get("gravacao") != "gravado":
            blocos[(g["data"], g.get("bloco") or "sem bloco")].append(c)
    if blocos:
        print("\nGravações:")
        semanas = defaultdict(int)
        for (dt, b), L in sorted(blocos.items()):
            print(f"  {d(dt).strftime('%d/%m')} · {b}: {len(L)}")
            semanas[d(dt).isocalendar()[1]] += 1
            if len(L) > 5 and "casa" in b.lower():
                avisos.append(f"Bloco {b} ({d(dt).strftime('%d/%m')}) com {len(L)} vídeos: acima de 5 pesa nas 4 a 5 h semanais.")
    for c in C:
        st = c.get("status") or {}
        g = d((c.get("gravacao") or {}).get("data", ""))
        p = d((c.get("publicacao") or {}).get("data", ""))
        if c.get("tipo") in SEM_GRAVACAO or c.get("tipo") in SEM_EDICAO or st.get("edicao") == "editado":
            continue
        if g and p and p < g:
            avisos.append(f"\"{c.get('titulo')}\": publicação ({p.strftime('%d/%m')}) antes da gravação ({g.strftime('%d/%m')}).")
        elif g and p and (p - g).days < 2:
            avisos.append(f"\"{c.get('titulo')}\": só {(p - g).days} dia(s) entre gravar e postar (margem mínima de edição).")

    # 5. roteiro
    pend = [c for c in C if (c.get("status") or {}).get("roteiro") == "pendente"]
    sem_tipo = [c for c in pend if not (c.get("roteiro") or {}).get("tipo")]
    print(f"\nRoteiros pendentes: {len(pend)}")
    for c in sem_tipo:
        avisos.append(f"\"{c.get('titulo')}\": roteiro pendente sem roteiro.tipo definido.")

    print("\nAvisos:" if avisos else "\nNenhum aviso.")
    for x in avisos:
        print("  - " + x)


if __name__ == "__main__":
    main()
