# Créditos

## O método

**De quem é:** Matt Pocock, na skill `diagnosing-bugs` ([mattpocock/skills](https://github.com/mattpocock/skills), licença MIT, Copyright (c) 2026 Matt Pocock). O texto da licença está em [diagnosing-bugs.txt](skills/por-que-caiu/licencas/diagnosing-bugs.txt).

**O que é dele:**

- não levantar causas antes de ter um sinal confiável do problema;
- reduzir o problema à menor parte em que ele ainda aparece;
- escrever de três a cinco explicações em ordem, cada uma com uma previsão que possa falhar, e mostrar a lista à pessoa;
- mudar uma coisa por vez;
- conferir de novo com o critério do início e registrar a causa.

**O que é próprio desta skill:**

- o briefing em oito pontos, a ficha do caso e as perguntas por tipo de resultado;
- a conferência da queda contra a variação normal, com "sem queda demonstrada" como resultado completo;
- os desenhos de queda, as seis famílias de causas e a pesquisa fora da empresa;
- as seis provas e os graus de certeza, porque um defeito de programa se repete quando se quer, e uma semana de vendas não;
- o modelo do relatório, o programa das contas e os exemplos.

## As fontes do método

Lidas em 31/12/2026.

| O que usamos | Fonte |
| --- | --- |
| Faixa normal, pelo gráfico de valores individuais | [NIST, e-Handbook of Statistical Methods, 6.3.2.2](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm) |
| Oito períodos seguidos do mesmo lado da média | [NIST, 6.3.2](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm), que descreve as regras da Western Electric |
| Listar todas as hipóteses e procurar o que derruba cada uma | Richards J. Heuer Jr., *Psychology of Intelligence Analysis*, capítulo 8, CIA, 1999 |
| A causa vem antes do efeito, entre outros sinais | [Austin Bradford Hill, 1965](https://pmc.ncbi.nlm.nih.gov/articles/PMC4291332/) |
| Comparar o que caiu com o que não caiu | Análise "é / não é", de Charles Kepner e Benjamin Tregoe, conhecida aqui por fontes secundárias |
| Cuidado com o retorno atribuído a anúncios | [Blake, Nosko e Tadelis](https://www.nber.org/papers/w20171), resumo lido |
| Limite dos testes de publicidade | [Lewis e Rao, 2015](https://econpapers.repec.org/RePEc:oup:qjecon:v:130:y:2015:i:4:p:1941-1973), resumo lido |
| Desenhos de queda na busca | [Google, Debugging drops in Google Search traffic](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) |

A faixa para a média de vários períodos, as seis provas e os limites de cada grau foram montados para esta skill. Ainda não passaram por avaliação de especialistas em estatística. As contas de etapas, pedaços e mistura são de uso comum.

## Skills semelhantes

Consultamos estas no GitHub em 31/12/2026. Uma delas pode atender melhor ao seu caso:

- [performance-drop-diagnosis](https://github.com/zerlinpi/amazon-ads-skills/blob/main/skills/performance-drop-diagnosis/SKILL.md), de zerlinpi (MIT), em inglês: investiga quedas em anúncios da Amazon
- [diagnose-paid-campaign-performance](https://github.com/jeffreytse/grimoire-core/blob/HEAD/skills/marketing/paid-ads/skills/diagnose-paid-campaign-performance/SKILL.md), de jeffreytse (MIT), em inglês: procura o ponto fraco de campanhas pagas, da medição ao atendimento

Nada foi copiado delas.

## Formato

A skill segue a especificação [Agent Skills](https://agentskills.io).
