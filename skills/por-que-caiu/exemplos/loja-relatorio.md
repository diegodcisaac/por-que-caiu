# Exemplo: do briefing ao relatório de uma loja

A loja, as pessoas e os números são fictícios. Os dados estão em `loja-dados.csv` e a conta pode ser refeita com `scripts/contas.py`.

## 1. O pedido

> "Tenho uma loja on-line de cadernos, a Folha Solta. As vendas caíram em outubro. Acho que foi a agência, que trocou o público dos anúncios. Quero trocar de agência na sexta."

## 2. O briefing

A primeira resposta pediu o número com a fonte, o histórico por semana, o que mudou e a decisão em jogo. A segunda pediu a divisão por aparelho e origem, uma segunda fonte e uma compra de teste. A dona da loja mandou a planilha e corrigiu a ficha:

**Ficha do caso**

- **O que caiu:** pedidos pagos por semana, segundo o sistema da loja
- **De quanto para quanto:** de uns 115 para uns 94, desde o começo de outubro
- **Histórico disponível:** 11 semanas, de 10/08 a 25/10/2026
- **Segunda fonte:** repasses do meio de pagamento, na mesma proporção
- **Caminho até o dinheiro:** visita → carrinho → pagamento
- **Dá para dividir por:** aparelho e origem da visita
- **O que mudou:**
  - 28/09: a agência trocou o público dos anúncios
  - 01/10: o frete subiu R$ 4
  - 05/10: entrou no site uma janela de "10% na primeira compra"
- **O que não caiu:** ela não sabia. A planilha mostrou que foi o computador
- **Suspeita de quem pediu:** "foi a agência"
- **Decisão em jogo:** trocar de agência na sexta, 30/10

**O que falta:** outubro do ano passado, que está no sistema antigo.
**Até onde dá para ir com isso:** "provável". Para confirmar, será preciso um teste.

## 3. O relatório

# Por que os pedidos da Folha Solta caíram

Folha Solta · semanas de 10/08 a 25/10/2026 · relatório de 27/10/2026

## Em resumo

Os pedidos caíram de 116 para 94 por semana. A queda está toda no celular e começou na semana de 5 de outubro. Naquele dia entrou no site a janela de "10% na primeira compra", que é a causa mais provável. A troca de público feita pela agência não explica a queda. Desligue a janela no celular antes de decidir sobre a agência.

| | |
| --- | --- |
| **Caiu mesmo?** | Sim |
| **Tamanho** | de 115,6 para 94 pedidos por semana, 18,7% a menos |
| **Quanto custou até agora** | cerca de R$ 5.200 a menos em três semanas, em relação à média anterior |
| **Onde** | no celular, entre a visita e a compra |
| **Desde quando** | semana de 5 de outubro |
| **Causa principal** | janela de desconto no celular, provável |
| **Primeira ação** | desligar a janela no celular na quarta, 28/10 |

## O que fazer

| Ordem | O que | Quem | Até quando | O que esperar |
| --- | --- | --- | --- | --- |
| 1 | Desligar a janela só no celular. No computador, ela continua | Quem cuida do site | 28/10 | Pedidos do celular de volta a uns 80 por semana |
| 2 | Não mexer em anúncio, preço e frete por duas semanas | Dona da loja e agência | até 10/11 | Se algo voltar, dá para saber por quê |
| 3 | Buscar outubro do ano passado no sistema antigo | Dona da loja | 10/11 | Saber se outubro costuma ser mais fraco |

**Como saber se funcionou:** em 11/11, some os pedidos do celular de 28/10 a 10/11. Com 140 ou mais, a janela se sustenta como causa. Com 115 ou menos, ela cai, e a próxima conferência é o pagamento no celular. Entre os dois, espere mais uma semana. No computador, a soma deve ficar perto do que está hoje, uns 79 em duas semanas.

**O que não fazer agora:** trocar de agência por causa desta queda. As vendas que não vieram de anúncio caíram mais do que as que vieram.

## A queda em números

| | Antes, 8 semanas | Depois, 3 semanas | Mudança |
| --- | --- | --- | --- |
| Pedidos por semana | 115,6 | 94 | −18,7% |
| Receita por semana | R$ 9.506 | R$ 7.764 | −18,3% |
| Visitas por semana | 4.502 | 4.460 | −0,9% |
| Pedidos a cada 100 visitas | 2,57 | 2,11 | −17,9% |

Nas oito semanas anteriores, a média de três semanas quaisquer ficaria, pela variação normal, entre 98 e 134 pedidos. As três últimas deram 94. Por isso tratamos a queda como real.

As visitas são as mesmas. Menos gente compra.

## Onde e quando

| Pedidos por semana | Antes | Depois | Mudança |
| --- | --- | --- | --- |
| **Celular** | 79,9 | 54,3 | **−32%** |
| Computador | 35,8 | 39,7 | +11%, dentro da variação normal |
| Vindos de anúncio | 37,5 | 32,3 | −13,8% |
| Vindos de outros lugares | 78,1 | 61,7 | −21,1% |

No celular, a queda aparece nas duas origens: 25,1% entre quem veio de anúncio e 35,8% entre os outros. No computador, nenhuma das duas caiu.

A semana de 28 de setembro ainda foi boa no celular, com 93 pedidos. A seguinte teve 58. Depois vieram 49 e 56. É um degrau: caiu de uma vez e ficou embaixo.

**Linha do tempo**

| Data | O que aconteceu | Quem informou |
| --- | --- | --- |
| 28/09 | A agência troca o público dos anúncios | Dona da loja, por mensagem da agência |
| 28/09 a 04/10 | 125 pedidos, 93 deles no celular. Semana normal | Sistema da loja |
| 01/10 | O frete sobe R$ 4 | Dona da loja |
| 05/10 | A janela de desconto entra no site | Registro de mudanças do site |
| 05/10 a 11/10 | O celular cai para 58 pedidos | Sistema da loja |

## Todas as causas examinadas

| Causa | O que deveria aparecer | O que apareceu | Grau |
| --- | --- | --- | --- |
| **Janela de desconto atrapalha no celular** | Queda só no celular, de qualquer origem, a partir de 05/10 | Foi o que apareceu | **Provável** |
| Pagamento com defeito no celular | Compra de teste falha com a janela fechada | Duas compras de teste, em aparelhos diferentes, foram até o fim | Descartada nos aparelhos testados |
| Agência trocou o público | Queda em quem vem de anúncio, nos dois aparelhos, já na semana de 28/09 | Os outros caíram mais, e o anúncio no computador não caiu | Descartada como causa principal |
| Frete mais caro | Queda no celular e no computador, porque o valor é igual | O computador não caiu | Descartada |
| Contagem errada | Menos pedidos no sistema, e o mesmo dinheiro na conta | Os repasses caíram na mesma proporção | Descartada |
| Chegou menos gente | Menos visitas | 0,9% a menos | Descartada |
| Outubro costuma ser mais fraco | Queda nos dois aparelhos | O computador não caiu. Falta ver o ano passado | Descartada como causa principal |
| Concorrente ou mercado | Queda nos dois aparelhos | O computador não caiu | Descartada como causa principal |

**Por que a janela ficou na frente**

| Prova | Resposta | Em que se apoia |
| --- | --- | --- |
| Data | Sim | Entrou em 05/10, primeira semana ruim |
| Lugar | Sim | A janela ocupa quase a tela inteira do celular |
| Contraste | Sim | No computador ela fica no canto, e lá não houve queda |
| Tamanho | Sim | Aparece para todas as visitas, e o celular tinha 69% dos pedidos |
| Concorrência | Sim | As outras sete foram descartadas, como causa principal ou por inteiro |
| Demonstração | Falta | A janela ainda não foi desligada |

**O que faria a conclusão mudar:** outra mudança feita no celular na mesma semana, que ninguém tenha contado. O registro do site mostra só a janela.

## O que ainda não sabemos

- **O que exatamente a janela atrapalha.** Quem cuida do site pode ver isso em aparelhos de tamanhos diferentes.
- **Como foi outubro do ano passado.** O sistema antigo tem o dado. Ele pode mostrar que uma parte pequena da queda é da época.
- **Se o público novo é melhor ou pior.** O anúncio caiu 13,8%, dentro da variação normal. Três semanas são pouco para julgar.

## Como a investigação foi feita

- **Dados:** planilha exportada do sistema da loja, com visitas, pedidos pagos e receita por semana, aparelho e origem. Repasses do meio de pagamento, só o total, informados pela dona.
- **Comparação:** oito semanas, de 10/08 a 04/10, contra três, de 05/10 a 25/10. Todas completas, de segunda a domingo.
- **Ficou de fora:** nada.
- **Contas:** faixa normal pelo gráfico de controle para valores individuais. Testamos três cortes: aparelho, origem e os dois juntos. Os três estão neste relatório.
- **Relatos:** as datas da agência e do frete vieram da dona da loja.
- **Pesquisa externa:** não foi feita. O computador não caiu, e isso já enfraquece as causas de fora.
- **Limites:** oito semanas mostram a variação recente e não mostram a época do ano. O custo é uma comparação com a média anterior. Ninguém sabe quanto a loja teria vendido sem a queda.

## Acompanhamento

Olhar os pedidos do celular toda segunda. Duas semanas seguidas abaixo de 53 pedem nova conferência.

| Data | O que mudou | Resultado | Novo grau |
| --- | --- | --- | --- |
| 28/10 | Janela desligada no celular | conferir em 11/11 | |

## 4. O resumo para encaminhar

> Os pedidos caíram de 116 para 94 por semana desde 5 de outubro. A queda está toda no celular. O computador ficou igual.
> A causa mais provável é a janela de desconto, que entrou no site naquele dia e cobre a tela do celular.
> Descartamos a troca de público como causa principal, porque quem não veio de anúncio caiu mais.
> Vamos desligar a janela no celular na quarta, 28/10.
> Em 11/11 conferimos se o celular voltou a pelo menos 140 pedidos em duas semanas.

## 5. Duas semanas depois

O celular teve 156 pedidos de 28/10 a 10/11. O computador, onde a janela continuou, teve 74 e ficou no normal. Quem cuida do site achou o defeito: em telas menores, o X da janela ficava atrás da barra do navegador, e a pessoa não conseguia fechar.

| Data | O que mudou | Resultado | Novo grau |
| --- | --- | --- | --- |
| 11/11 | Janela desligada no celular por duas semanas | 156 pedidos no celular, 74 no computador | **Confirmada** |

A janela pode voltar ao celular depois do conserto. A agência continuou, e o público novo será avaliado com mais semanas.
