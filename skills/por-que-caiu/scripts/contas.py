#!/usr/bin/env python3
"""As contas da skill por-que-caiu. Só usa a biblioteca padrão do Python.

Uso:
  python3 contas.py dados.csv --periodo semana --valor pedidos
  python3 contas.py dados.csv --periodo semana --valor pedidos --base visitas \\
      --cortes aparelho,origem --inicio 2026-10-05

--periodo  coluna com a semana, o mês ou o dia
--valor    coluna com o número que caiu (precisa ser algo que se soma)
--base     coluna de onde o valor sai: visitas, contatos, exibições
--cortes   colunas para dividir o resultado, separadas por vírgula.
           Junte duas com +, como em aparelho+origem, para ver a combinação
--inicio   primeiro período ruim, como está escrito na planilha
--so       olhar só um pedaço, como em aparelho=celular
--ignorar  períodos fora da conta, separados por vírgula (incompletos, com promoção)
"""
import argparse
import csv
import datetime
import re
import sys


def numero(texto):
    """Lê 1234, 1.234,56, 1234,56 e R$ 1.234,56. Vazio devolve None."""
    t = re.sub(r"[R$\s%\u00a0]", "", texto or "")
    if t in ("", "-"):
        return None
    if "," in t:
        if "." in t and t.rfind(".") > t.rfind(","):
            t = t.replace(",", "")
        else:
            t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?[1-9]\d{0,2}(\.\d{3})+", t):
        numero.milhar = True
        t = t.replace(".", "")
    return float(t)


numero.milhar = False


def chave(p):
    """Devolve algo ordenável para números e datas, ou None."""
    p = p.strip()
    if re.fullmatch(r"\d+", p):
        return (0, int(p))
    for f in ("%Y-%m-%d", "%d/%m/%Y", "%Y-%m", "%m/%Y"):
        try:
            return (1, datetime.datetime.strptime(p, f).toordinal())
        except ValueError:
            pass
    return None


def ler(caminho):
    bruto = open(caminho, "rb").read()
    try:
        texto = bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = bruto.decode("latin-1")
    cab = texto.splitlines()[0]
    sep = max(";\t,", key=cab.count)
    return list(csv.DictReader(texto.splitlines(), delimiter=sep))


def media(xs):
    return sum(xs) / len(xs)


def faixa(xs):
    """Média e limites do gráfico de valores individuais (NIST, 6.3.2.2)."""
    m = media(xs)
    mr = media([abs(b - a) for a, b in zip(xs, xs[1:])])
    return m, m - 3 * mr / 1.128, m + 3 * mr / 1.128


def f(x, casas=1):
    x = round(x, casas) + 0.0
    s = f"{x:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return s[: -casas - 1] if casas and s.endswith("," + "0" * casas) else s


def pct(a, b):
    return "sem base" if a == 0 else f((b / a - 1) * 100) + "%"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("--periodo", required=True)
    ap.add_argument("--valor", required=True)
    ap.add_argument("--base")
    ap.add_argument("--cortes", default="")
    ap.add_argument("--inicio")
    ap.add_argument("--ignorar", default="")
    ap.add_argument("--so", default="")
    a = ap.parse_args()

    linhas = ler(a.arquivo)
    if not linhas:
        sys.exit("A planilha está vazia.")
    if a.so:
        col, _, val = a.so.partition("=")
        if col not in linhas[0]:
            sys.exit(f"Não achei a coluna '{col}'.")
        linhas = [l for l in linhas if (l[col] or "").strip() == val.strip()]
        if not linhas:
            sys.exit(f"Nenhuma linha com {a.so}.")
    cortes = [c.strip() for c in a.cortes.split(",") if c.strip()]
    for c in [a.periodo, a.valor] + ([a.base] if a.base else []) + [x for c in cortes for x in c.split("+")]:
        if c not in linhas[0]:
            sys.exit(f"Não achei a coluna '{c}'. As colunas são: {', '.join(linhas[0])}")

    avisos, vistos, vazias, dados = [], set(), 0, []
    repetidas = 0
    fora = {p.strip() for p in a.ignorar.split(",") if p.strip()}
    for l in linhas:
        p = (l[a.periodo] or "").strip()
        if not p or p in fora:
            continue
        t = tuple(l.values())
        repetidas += str(t) in vistos
        vistos.add(str(t))
        try:
            v = numero(l[a.valor])
            b = numero(l[a.base]) if a.base else None
        except ValueError:
            sys.exit(f"Não consegui ler um número na linha do período {p}: {l}")
        if v is None or (a.base and b is None):
            vazias += 1
            continue
        dados.append((p, v, b, {c: " / ".join(l[x] or "(vazio)" for x in c.split("+")) for c in cortes}))
    if not dados:
        sys.exit("Nenhuma linha com número.")
    if vazias:
        avisos.append(f"{vazias} linha(s) sem número ficaram fora. Vazio não é zero: confira.")
    if repetidas:
        avisos.append(f"{repetidas} linha(s) idênticas a outra. Confira se há dado duplicado.")
    if numero.milhar:
        avisos.append("Li '1.234' como mil duzentos e trinta e quatro. Confira se é isso.")

    periodos = list(dict.fromkeys(d[0] for d in dados))
    ks = [chave(p) for p in periodos]
    if all(ks) and len({k[0] for k in ks}) == 1:
        periodos = [p for _, p in sorted(zip(ks, periodos))]
        saltos = [chave(q)[1] - chave(p)[1] for p, q in zip(periodos, periodos[1:])]
        if saltos and max(saltos) > 1.5 * min(saltos) and not fora:
            avisos.append("Há período faltando no meio da série, ou o intervalo muda.")
    else:
        avisos.append("Não reconheci as datas. Usei a ordem da planilha.")
    cont = {p: sum(d[0] == p for d in dados) for p in periodos}
    if cont[periodos[-1]] < 0.7 * media(list(cont.values())):
        avisos.append(f"O último período ({periodos[-1]}) tem menos linhas. Pode estar incompleto.")

    i_vol = 2 if a.base else 1
    vol = [sum(d[i_vol] for d in dados if d[0] == p) for p in periodos]
    if len(vol) > 3 and vol[-1] < 0.7 * media(vol[-4:-1]):
        avisos.append(f"{a.base or a.valor}: o último período ({periodos[-1]}) é bem menor que os três anteriores. Confirme se ele já fechou.")

    def soma(ps, i, filtro=lambda d: True):
        ps = set(ps)
        return sum(d[i] for d in dados if d[0] in ps and filtro(d))

    serie = [soma([p], 1) for p in periodos]
    if a.inicio:
        if a.inicio not in periodos:
            sys.exit(f"Não achei o período '{a.inicio}'. Os períodos são: {', '.join(periodos)}")
        corte = periodos.index(a.inicio)
    else:
        corte = min(8, len(periodos) - 1)
        avisos.append(f"Sem --inicio, usei os {corte} primeiros períodos como referência. Ache o primeiro período ruim e rode de novo.")
    if corte < 2:
        sys.exit("Preciso de pelo menos dois períodos antes da queda.")
    antes, depois = periodos[:corte], periodos[corte:]
    m, li, ls = faixa(serie[:corte])
    if corte < 8:
        avisos.append(f"Só {corte} períodos de referência. A faixa normal é fraca com menos de 8.")

    print("## A queda" + (f" ({a.so})" if a.so else ""))
    print(f"Referência: {antes[0]} a {antes[-1]} ({len(antes)} períodos)")
    print(f"Média: {f(m)}. Faixa normal: {f(max(li, 0) if min(serie) >= 0 else li)} a {f(ls)}")
    print("\n| Período | Valor | Em relação à média | Faixa |\n|---|---|---|---|")
    for i, (p, v) in enumerate(zip(periodos, serie)):
        s = "abaixo" if v < li else "acima" if v > ls else "dentro"
        print(f"| {p}{' (depois)' if i >= corte else ''} | {f(v)} | {pct(m, v)} | {s} |")
    md = media(serie[corte:])
    n = len(depois)
    abaixo = sum(v < li for v in serie[corte:])
    print(f"\nDepois: média de {f(md)}, variação de {pct(m, md)}. {abaixo} de {n} períodos abaixo da faixa.")
    if n > 1:
        folga = (ls - m) * (1 / n + 1 / corte) ** 0.5
        onde = "abaixo" if md < m - folga else "acima" if md > m + folga else "dentro"
        print(f"Faixa para a média de {n} períodos: {f(m - folga)} a {f(m + folga)}. A média nova está {onde}.")
    print(f"Diferença acumulada: {f(md * n - m * n)} em {n} período(s).")

    if a.base:
        ba, bd = soma(antes, 2), soma(depois, 2)
        va, vd = soma(antes, 1), soma(depois, 1)
        if ba and bd:
            r0, r1 = va / ba, vd / bd
            print(f"\n## Quantidade ou proporção\n{a.base}: de {f(ba / corte)} para {f(bd / n)} por período ({pct(ba / corte, bd / n)})")
            print(f"{a.valor} por 100 {a.base}: de {f(r0 * 100, 2)} para {f(r1 * 100, 2)} ({pct(r0, r1)})")
            print(f"Efeito da quantidade: {f((bd / n - ba / corte) * r0)} por período")
            print(f"Efeito da proporção: {f(bd / n * (r1 - r0))} por período")

    for c in cortes:
        total = m - md
        print(f"\n## Por {c}")
        print(f"| {c} | Antes | Depois | Mudança | Diferença | Parte da diferença | Peso antes |" + (" Proporção antes | Depois |" if a.base else ""))
        print("|---|---|---|---|---|---|---|" + ("---|---|" if a.base else ""))
        mist = prop = 0.0
        completo = True
        for g in sorted({d[3][c] for d in dados}):
            fl = lambda d, g=g: d[3][c] == g
            x0, x1 = soma(antes, 1, fl) / corte, soma(depois, 1, fl) / n
            parte = f((x0 - x1) / total * 100, 0) + "%" if abs(total) > 1e-9 else "-"
            lin = f"| {g} | {f(x0)} | {f(x1)} | {pct(x0, x1)} | {f(x1 - x0)} | {parte} | {f(x0 / m * 100, 0) if m else '-'}% |"
            if a.base:
                b0, b1 = soma(antes, 2, fl), soma(depois, 2, fl)
                if b0 and b1:
                    q0, q1 = soma(antes, 1, fl) / b0, soma(depois, 1, fl) / b1
                    mist += bd / n * (b1 / bd - b0 / ba) * q0
                    prop += bd / n * (b1 / bd) * (q1 - q0)
                    lin += f" {f(q0 * 100, 2)}% | {f(q1 * 100, 2)}% |"
                else:
                    completo = False
                    lin += " - | - |"
            print(lin)
        if a.base and completo and ba and bd:
            print(f"Dentro do efeito da proporção: mistura entre os grupos {f(mist)}, mudança dentro dos grupos {f(prop)} por período.")

    if avisos:
        print("\n## Avisos")
        for x in avisos:
            print(f"- {x}")


if __name__ == "__main__":
    main()
