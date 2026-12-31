# Testes

Um teste pequeno, feito em 31/12/2026, para saber se o método chega à causa certa quando ela está escondida.

## Como foi feito

Um programa criou quatro planilhas fictícias de uma loja, com 13 semanas de visitas e pedidos por aparelho, origem e produto. Para cada uma, sorteou uma causa entre oito e a semana de início, e guardou a resposta em outro arquivo. A IA seguiu os passos da skill, escreveu o diagnóstico e só depois abriu a resposta.

## Resultado

| Caso | O que os números mostravam | Diagnóstico | Causa sorteada |
| --- | --- | --- | --- |
| 1 | A proporção que compra caiu, e os pedidos subiram | Mistura: entrou mais gente de anúncio, desde a semana 10 | A mesma |
| 2 | Visitas menores em todos os cortes | Mercado, desde a semana 9 | A mesma |
| 3 | Pedidos menores só no celular, com visitas iguais | Defeito no celular, desde a semana 10 | A mesma |
| 4 | Pedidos menores só em quem veio de anúncio, com visitas iguais | Público do anúncio, desde a semana 11 | A mesma |

## Limites

- São quatro casos, e a mesma IA que escreveu a skill fez o teste. Ela conhecia a lista das oito causas possíveis.
- Os dados eram limpos, com uma causa por caso. Negócios reais têm dados incompletos e causas que se somam.
- Dados de venda separam o lugar da queda, e nem sempre a causa. No caso 2, "mercado" é o nome do sorteio: em uma loja real, visitas menores em tudo também combinariam com outras explicações, e o grau seria "possível".
- Não comparamos com a mesma IA sem a skill, nem testamos com um negócio real, com imagens de painel ou com o acionamento automático.
