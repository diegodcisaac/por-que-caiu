# Testes

Todos foram feitos em 31/12/2026, com dados fictícios, pela mesma IA que escreveu a skill.

## Versão 0.2.0: seis casos difíceis

Um programa criou seis planilhas com 14 semanas de visitas e pedidos, por canal e aparelho. Embaralhou seis situações e sorteou o canal, o aparelho e a semana de cada uma. A IA leu os números por semana, formou a leitura e só depois abriu a resposta. A leitura não foi registrada em arquivo antes disso.

| Caso | Leitura | Resposta |
| --- | --- | --- |
| 1 | Sem queda | A mesma |
| 2 | Duas causas: metade das visitas da rede social, e menos compra no celular | A mesma |
| 3 | Fim de um pico de duas semanas | A mesma |
| 4 | Entrou mais gente da rede social. Os pedidos subiram, e a proporção caiu | A mesma |
| 5 | Queda aos poucos, só em quem chega direto | A mesma |
| 6 | A última semana não tinha fechado | A mesma |

**O que o teste mudou na skill.** No caso 5, o total parecia normal pela regra, e só o corte por canal mostrou a queda. A skill agora manda ver os cortes principais antes de dizer que não houve queda. No caso 6, o programa não avisava sobre a semana incompleta. Agora avisa.

**O que ele não mostra.** A IA conhecia as seis situações possíveis. O teste avalia a leitura dos números. A causa de verdade, como uma janela no site ou um preço novo, depende do briefing.

## Versão 0.2.0: a regra que confirma a queda

Simulação de 20 mil séries por linha, com oito semanas antes, três depois e oscilação típica de 10% entre semanas.

| Queda verdadeira | Vezes em que a regra apontou queda |
| --- | --- |
| Nenhuma | 1,2% |
| 20% | 50,2% |
| 30% | 84,7% |
| 40% | 97,5% |

Quando se testam cinco datas de início e se fica com a pior, o alarme falso sobe para 3,6%. A simulação supõe semanas independentes. Dados reais podem dar mais alarmes falsos.

O programa também foi conferido com o exemplo publicado pelo NIST: média de 50,81 e faixa de 45,8 a 55,8. Os resultados bateram.

## Versão 0.1.0: quatro causas sorteadas

### Como foi feito

Um programa criou quatro planilhas fictícias de uma loja, com 13 semanas de visitas e pedidos por aparelho, origem e produto. Para cada uma, sorteou uma causa entre oito e a semana de início, e guardou a resposta em outro arquivo. A IA seguiu os passos da skill, escreveu o diagnóstico e só depois abriu a resposta.

### Resultado

| Caso | O que os números mostravam | Diagnóstico | Causa sorteada |
| --- | --- | --- | --- |
| 1 | A proporção que compra caiu, e os pedidos subiram | Mistura: entrou mais gente de anúncio, desde a semana 10 | A mesma |
| 2 | Visitas menores em todos os cortes | Mercado, desde a semana 9 | A mesma |
| 3 | Pedidos menores só no celular, com visitas iguais | Defeito no celular, desde a semana 10 | A mesma |
| 4 | Pedidos menores só em quem veio de anúncio, com visitas iguais | Público do anúncio, desde a semana 11 | A mesma |

### Limites

- São quatro casos, e a mesma IA que escreveu a skill fez o teste. Ela conhecia a lista das oito causas possíveis.
- Os dados eram limpos, com uma causa por caso. Negócios reais têm dados incompletos e causas que se somam.
- Dados de venda separam o lugar da queda, e nem sempre a causa. No caso 2, "mercado" é o nome do sorteio: em uma loja real, visitas menores em tudo também combinariam com outras explicações, e o grau seria "possível".
- Não comparamos com a mesma IA sem a skill, nem testamos com um negócio real, com imagens de painel ou com o acionamento automático. Isso vale também para a 0.2.0.
