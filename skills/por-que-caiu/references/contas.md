# As contas

O programa `scripts/contas.py` faz todas elas a partir de uma planilha em CSV. Ele só precisa do Python, sem instalar mais nada.

```bash
# a queda e a faixa normal
python3 scripts/contas.py dados.csv --periodo semana --valor pedidos --inicio 2026-10-05

# etapas e pedaços
python3 scripts/contas.py dados.csv --periodo semana --valor pedidos --base visitas \
    --cortes aparelho,origem,aparelho+origem --inicio 2026-10-05

# um pedaço sozinho
python3 scripts/contas.py dados.csv --periodo semana --valor pedidos --so aparelho=celular --inicio 2026-10-05
```

Se a pessoa mandar foto ou texto, monte o CSV, mostre a tabela lida e peça para conferir antes de calcular. Leia os avisos no fim do resultado. Sem poder executar código, faça as contas abaixo e mostre cada uma.

Os números desta página são inventados.

## 1. A faixa normal

Todo número sobe e desce. A faixa mostra até onde ele costumava ir antes da queda.

1. Separe de oito a doze períodos anteriores, comparáveis entre si.
2. Calcule a média.
3. Calcule a diferença entre cada período e o seguinte, sem o sinal. Tire a média dessas diferenças.
4. Multiplique essa média por 2,66. Some à média do passo 2 e subtraia dela.

Exemplo, com 41, 38, 44, 40, 43, 39, 42 e 41 pedidos: a média é 41, e a diferença média é 3,43. A faixa vai de 31,9 a 50,1.

É o cálculo do gráfico de controle para valores individuais, usado na indústria desde o século passado. O manual do [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm), instituto de padrões dos Estados Unidos, escreve o 2,66 como 3 ÷ 1,128.

### Quando dizer que caiu

| O que se vê | O que concluir |
| --- | --- |
| Dois ou mais períodos abaixo da faixa | Queda confirmada |
| A média dos períodos novos abaixo da faixa para a média, que o programa calcula | Queda confirmada, mesmo que cada período caiba na faixa |
| Oito períodos seguidos abaixo da média antiga | Queda confirmada, do tipo ladeira. A regra dos oito pontos é uma das [regras da Western Electric](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm) |
| Um período abaixo da faixa | Alerta. Confira a medição e espere mais um, se a espera for barata |
| Tudo dentro da faixa | Sem queda demonstrada |

Isso vale depois de conferir a medição e a comparação, no passo 1 da investigação.

**O que a faixa deixa passar.** Simulamos 20 mil séries com oito semanas antes, três depois e oscilação típica de 10%. Sem queda nenhuma, a regra deu alarme falso em cerca de 1% delas. Com uma queda verdadeira de 20%, ela percebeu metade. Com 30%, percebeu 85%. Por isso, "sem queda demonstrada" não garante que está tudo bem. Se a pessoa sente a queda no caixa, junte mais semanas.

A faixa para a média é uma extensão nossa, com a mesma medida de variação. Ela supõe que um período não puxa o outro. Com menos de oito períodos de referência, as faixas são fracas. Escreva isso no relatório.

### Onde a faixa engana

- **Época do ano.** Se dezembro é sempre o dobro, compare com dezembro. Use a variação em relação ao mesmo mês do ano anterior.
- **Tendência.** Se o número já vinha subindo ou caindo, a média fica velha. Diga qual era a direção.
- **Períodos misturados.** Promoção, feriado e semana incompleta saem da referência, com `--ignorar`, e o relatório registra quais saíram.
- **Data escolhida a dedo.** Quem escolhe o início olhando o pior ponto exagera a queda. Na mesma simulação, o alarme falso passou de 1% para quase 4%. Teste um período antes e um depois.

### Quando os números são pequenos

Com menos de uns vinte casos por período, some períodos. Regra de bolso para contagens: a oscilação por acaso vai até cerca de duas vezes a raiz quadrada do valor esperado.

| Esperado | Oscila por acaso entre, mais ou menos |
| --- | --- |
| 16 | 8 e 24 |
| 49 | 35 e 63 |
| 100 | 80 e 120 |
| 400 | 360 e 440 |

Passar de 16 para 11 contatos dá 31% a menos e cabe no acaso.

## 2. A etapa que piorou

Escreva o resultado como uma multiplicação. A conta de cada tipo está em `resultados.md`.

O programa separa duas coisas: quanto da mudança veio da **quantidade**, porque chegou menos gente, e quanto veio da **proporção**, porque quem chegou comprou menos. As duas somadas dão a mudança inteira.

Exemplo: de 10.000 visitas com 2,0% de compra para 9.500 com 1,5%. Os pedidos caem de 200 para 142,5.

- Quantidade: 500 visitas a menos × 2,0% = 10 pedidos a menos.
- Proporção: 9.500 × 0,5 ponto = 47,5 pedidos a menos.

A soma é 57,5. A compra é a etapa a investigar.

## 3. O pedaço que caiu

> parte da queda = (antes do pedaço − depois do pedaço) ÷ (antes do total − depois do total)

Total de 200 para 150 pedidos. Instagram de 80 para 40. Ele explica 40 dos 50 perdidos, ou 80%, e pesava 40% das vendas. O Instagram perdeu o dobro do que o peso dele explicaria: é uma pista.

Se ele já pesasse 80%, teria caído como todo o resto, e a pista seria nenhuma. Compare sempre as duas colunas.

Quando outro pedaço cresce, a parte passa de 100%. Está certo. Mostre os números absolutos junto.

Olhe de novo a faixa normal dentro do pedaço, com `--so`. No total, uma queda forte em um pedaço aparece fraca.

**Cuidado com muitos cortes.** Quem olha vinte pedaços vai achar um ruim por acaso. Fique com o corte que tem motivo, base grande e data que combina.

## 4. A mistura

| | Visitas antes | Compra | Visitas depois | Compra |
| --- | --- | --- | --- | --- |
| Já conhece a marca | 5.000 | 4,0% | 5.000 | 4,0% |
| Chega por anúncio | 5.000 | 1,0% | 15.000 | 1,0% |
| **Total** | **10.000** | **2,5%** | **20.000** | **1,75%** |

A proporção geral caiu, e nenhum grupo piorou. Os pedidos subiram de 250 para 350. A pergunta passa a ser se as visitas novas pagam o que custaram.

O programa mostra o efeito da mistura em cada corte quando recebe `--base`.

## 5. Quanto custou

> custo da queda por período = receita média antes − receita média depois

Multiplique pelos períodos que já passaram. Diga "receita que deixou de entrar em relação à média anterior". É uma estimativa: ninguém sabe o que teria acontecido sem a queda. Se a pessoa informar a margem, mostre também o lucro que deixou de entrar.

Compare esse valor com o preço de cada saída. Uma queda de R$ 300 por mês não justifica refazer o site.

## 6. Períodos que ainda não fecharam

Os últimos dias quase sempre parecem piores. O pedido ainda não foi pago, a proposta ainda está aberta, a ferramenta ainda está processando. O Google Analytics avisa que o processamento pode levar de [24 a 48 horas](https://support.google.com/analytics/answer/11198161?hl=en) e que os dados podem mudar nesse prazo.

Compare períodos com a mesma idade ou deixe os recentes fora.
