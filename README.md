<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-pt-dark.jpg">
  <img src="assets/banner-pt.jpg" alt="Banner. À esquerda, o nome Por que caiu e a frase: A IA confere se a queda é real, mostra onde ela começou e indica a causa mais provável. À direita, a ursa Chocolat examina uma peça vermelha de dominó, ao lado de uma fila de peças brancas caídas">
</picture>

# Por que caiu

**Descubra por que um resultado de marketing caiu antes de mudar qualquer coisa: se a queda é real, onde e quando começou, que causas foram examinadas e o que fazer, em um relatório claro.**

[English version](README.en.md)

As vendas caem, e a primeira explicação costuma virar decisão: trocar a agência, baixar o preço, aumentar a verba. Se a explicação estiver errada, a empresa paga pela mudança e a queda continua.

Por que caiu é uma skill, um pacote de instruções para agentes de IA. Ela faz um briefing, investiga os números, examina todas as causas que cabem no caso e entrega um relatório. Serve para vendas, contatos, anúncios, e-mail, site e redes sociais, no próprio negócio ou no de um cliente.

## Exemplo

A dona de uma loja de cadernos quer trocar a agência, porque as vendas caíram depois de uma mudança nos anúncios. O caso é fictício.

> **Ela:** "As vendas despencaram em outubro. Acho que é a agência."
>
> **IA:** A queda é real: de 116 para 94 pedidos por semana. Ela está inteira no celular, onde as visitas seguem iguais e menos gente compra. Começou em 05/10, quando entrou no site a janela de desconto, a causa mais provável. A mudança da agência não explica a queda: quem não veio de anúncio caiu mais.
>
> **O que fazer agora:** desligar a janela só no celular, por duas semanas, e não mudar mais nada.

Três casos completos, todos fictícios:

- [A loja de cadernos](skills/por-que-caiu/exemplos/loja-relatorio.md): do briefing ao relatório, com as oito causas examinadas e o resultado do teste.
- [A professora sem planilha](skills/por-que-caiu/exemplos/aulas-sem-planilha.md): só agenda, extrato e memória, com a causa em aberto.
- [O alcance que "caiu 47%"](skills/por-que-caiu/exemplos/alcance-sem-queda.md): um mês normal comparado com um mês excepcional.

## Entregas

<img src="assets/chocolat-cena.jpg" alt="Chocolat, sentada, apoia a pata em uma peça vermelha de dominó, em pé no começo de uma longa fila de peças brancas caídas">

**No começo, a ficha do caso.** O que caiu, o histórico, o que mudou, o que continuou igual, a decisão em jogo e os dados que faltam. As perguntas mudam conforme o resultado: vendas, contatos, anúncios, redes sociais, site, e-mail ou clientes que não voltam.

**No fim, o relatório.** A primeira página diz se caiu mesmo, quanto custou, onde e desde quando, a causa com o grau de certeza e o que fazer. Depois vêm:

- os números, comparados com a variação normal;
- todas as causas examinadas, inclusive as descartadas, com o motivo;
- a linha do tempo;
- o que ainda não se sabe;
- como a investigação foi feita, com fontes, períodos, contas e limites.

Junto vai um resumo de cinco linhas para encaminhar. Se não houve queda, a IA diz isso em um relatório curto.

## Como a causa é avaliada

Cada causa passa por seis provas: começou antes da queda? Atinge o pedaço que caiu? Explica o que não caiu? Tem tamanho para isso? As outras foram descartadas? O número voltou quando ela foi retirada, ou o defeito foi visto acontecer?

As respostas definem o grau: confirmada, provável, possível, descartada ou não verificada. A [tabela completa](skills/por-que-caiu/references/provas.md) diz o que cada grau exige. As contas são feitas por um [programa](skills/por-que-caiu/scripts/contas.py) que acompanha a skill, com o método de um [manual público do NIST](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm), o instituto de padrões dos Estados Unidos.

## Como usar

Envie a planilha, a tabela ou a imagem do painel e adapte um destes pedidos:

- "As vendas caíram este mês. Seguem os pedidos por semana. O que aconteceu?"
- "O alcance do perfil despencou. Aqui estão os últimos seis meses:"
- "O custo por contato dobrou, e a agência diz que é o mercado. Faz sentido?"
- "Preciso explicar ao cliente por que a campanha rendeu menos."

Inclua de oito a doze períodos anteriores à queda e conte o que mudou perto dela, como preço, site, frete ou equipe. Sem planilha, use o caderno, o extrato ou a memória: a IA ajusta o grau de certeza. Antes de enviar, remova nomes e contatos de clientes.

## Limites

- **A IA vê os números que você envia.** Um defeito no site ou uma mudança no atendimento só aparece se alguém conferir ou contar.
- **Coincidência de datas não prova a causa.** Sem um teste ou uma comparação, o grau máximo costuma ser "provável".
- **Com poucos dados, a resposta pode ser "não sabemos".** Nesse caso, ela indica o dado que falta.
- **Nada é alterado por conta própria.** Verba, campanha e preço seguem com você.
- **Uma queda pequena pode passar.** Com oito semanas de histórico e oscilação de 10%, a conta percebe metade das quedas de 20%.

Os [testes](TESTES.md) usam dez planilhas fictícias, lidas pela mesma IA que escreveu a skill. Ela chegou ao padrão certo nas dez. Ainda falta o uso em um negócio real.

## Instalação

### No aplicativo Claude, sem terminal

1. Nesta página, clique em **Code** e em **Download ZIP**. Descompacte o arquivo.
2. Abra a pasta `skills` e compacte a pasta `por-que-caiu`, que está dentro dela.
3. No Claude, abra **Plugins**, clique em **Add** e em **Upload plugin** e envie o arquivo compactado. Se o menu exibir **Customize**, acesse Skills, clique em **+**, em **Create skill** e em **Upload a skill**.
4. Inicie uma conversa e envie os números.

A execução de código precisa estar ativada nas configurações. Se o menu for diferente, consulte a [ajuda oficial](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### No Claude Code

```
/plugin marketplace add diegodcisaac/por-que-caiu
/plugin install por-que-caiu@por-que-caiu
```

### Em outros agentes, com terminal

```bash
npx skills add diegodcisaac/por-que-caiu -g
```

Requer [Node.js](https://nodejs.org) 22.20 ou superior. A opção `-g` instala a skill para todos os projetos.

## Skills relacionadas

| Objetivo | Skill |
|---|---|
| Explicar por que um número piorou | Por que caiu |
| Definir qual é o problema, quando o pedido está confuso ou não há número | [problem-framing](https://github.com/diegodcisaac/estrategia-skills/blob/main/skills/problem-framing/SKILL.md) |
| Verificar se uma estatística de terceiros se sustenta | [Básanos](https://github.com/diegodcisaac/basanos) |
| Entender o que os clientes dizem em avaliações e entrevistas | [tension-mining](https://github.com/diegodcisaac/tension-mining) |

A diferença para a problem-framing é o ponto de partida. Ela conversa até descobrir qual é o problema. Esta parte de um número que piorou e investiga os dados.

## Créditos

O método vem da [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/diagnosing-bugs), de Matt Pocock, que investiga defeitos em programas. O arquivo [CREDITOS.md](CREDITOS.md) registra o que é do autor original e o que mudou.

Para apontar um erro, [abra uma issue](https://github.com/diegodcisaac/por-que-caiu/issues). As mudanças estão no [histórico de versões](CHANGELOG.md).

## Autor

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, uma ursa marrom com uma pequena flor branca junto à orelha">

[Diego Isaac](https://diegoisaac.com.br) é estrategista de marcas e desenvolve skills de IA para estratégia, marca e comunicação. A Chocolat, sua assistente pessoal de IA, colaborou no projeto. O conto [A ursa que sabia o norte e quis saber o destino](https://diegoisaac.com.br/chocolat.html) imagina como essa parceria começou.

## Licença

[MIT](LICENSE).
