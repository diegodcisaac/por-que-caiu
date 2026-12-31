<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.jpg">
  <img src="assets/banner-en.jpg" alt="Banner. On the left, the name Por que caiu and the line: The AI checks whether the drop is real, shows where it began and points to the most likely cause. On the right, Chocolat the bear examines a red domino beside a line of fallen white ones">
</picture>

# Por que caiu

**Find out why a marketing result dropped before you change anything: whether the drop is real, where and when it began, which causes were examined and what to do, in a clear report.**

[Versão em português](README.md)

> **Language note.** The name means "why it dropped". The skill and its examples are written in Brazilian Portuguese. It has not been tested in English.

Sales drop, and the first explanation tends to become a decision: change agencies, cut the price, raise the budget. If the explanation is wrong, the company pays for the change and the drop continues.

Por que caiu is a skill, a package of instructions for AI agents. It runs a briefing, investigates the numbers, examines every cause that fits the case and delivers a report. It works for sales, leads, ads, email, websites and social media, in your own business or a client's.

## Example

The owner of a notebook store wants to change agencies, because sales dropped after a change in the ads. The case is fictional.

> **Owner:** "Sales plunged in October. I think it's the agency."
>
> **AI:** The drop is real: from 116 to 94 orders a week. All of it is on mobile, where visits are unchanged and fewer people buy. It began on October 5, when the discount pop-up went live, the most likely cause. The agency's change does not explain the drop: orders that did not come from ads fell further.
>
> **What to do now:** turn the pop-up off on mobile only, for two weeks, and change nothing else.

Three full cases, all fictional and in Portuguese:

- [The notebook store](skills/por-que-caiu/exemplos/loja-relatorio.md): from briefing to report, with the eight causes examined and the result of the test.
- [The teacher with no spreadsheet](skills/por-que-caiu/exemplos/aulas-sem-planilha.md): only a diary, a bank statement and memory, with the cause left open.
- [The reach that "dropped 47%"](skills/por-que-caiu/exemplos/alcance-sem-queda.md): a normal month compared with an exceptional one.

## Deliverables

<img src="assets/chocolat-cena.jpg" alt="Chocolat sits with a paw on a red domino, standing at the start of a long line of fallen white ones">

**At the start, the case file.** What dropped, its history, what changed, what stayed the same, the decision at stake and the missing data. The questions change with the result: sales, leads, ads, social media, website, email or customers who do not return.

**At the end, the report.** The first page says whether it really dropped, what it cost, where and since when, the cause with its degree of certainty and what to do. Then come:

- the numbers, compared with their normal variation;
- every cause examined, including the discarded ones, with the reason;
- the timeline;
- what is still unknown;
- how the investigation was done, with sources, periods, calculations and limits.

A five-line summary to forward comes with it. If there was no drop, the AI says so in a short report.

## How a cause is judged

Each cause goes through six checks: did it start before the drop? Does it affect the part that dropped? Does it explain what did not drop? Is it big enough? Were the others discarded? Did the number recover when it was removed, or was the fault seen happening?

The answers set the degree: confirmed, probable, possible, discarded or not verified. The [full table](skills/por-que-caiu/references/provas.md), in Portuguese, says what each degree requires. The calculations are done by a [program](skills/por-que-caiu/scripts/contas.py) that comes with the skill, using the method in a [public NIST handbook](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm).

## How to use it

Send the spreadsheet, the table or a screenshot of the dashboard and adapt one of these requests:

- "Sales dropped this month. Here are the orders by week. What happened?"
- "The profile's reach plunged. Here are the last six months:"
- "The cost per lead doubled, and the agency says it's the market. Does that make sense?"
- "I need to explain to the client why the campaign brought in less."

Include eight to twelve periods from before the drop and mention what changed around it, such as price, site, shipping or team. Without a spreadsheet, use a notebook, a bank statement or memory: the AI adjusts the degree of certainty. Before you send it, remove customers' names and contact details.

## Limits

- **The AI sees the numbers you send.** A fault on the site or a change in service only appears if someone checks or mentions it.
- **Matching dates do not prove the cause.** Without a test or a comparison, the highest degree is usually "probable".
- **With little data, the answer may be "we don't know".** In that case, it names the missing data.
- **Nothing is changed on its own.** Budget, campaign and price stay with you.
- **A small drop can go unnoticed.** With eight weeks of history and 10% variation, the calculation catches half of all 20% drops.

The [tests](TESTES.md) use ten fictional spreadsheets, read by the same AI that wrote the skill. It reached the right pattern in all ten. Use in a real business is still to come.

## Installation

### In the Claude app, without a terminal

1. On the [main page of the repository](https://github.com/diegodcisaac/por-que-caiu), click **Code**, then **Download ZIP**. Unzip the file.
2. Open the `skills` folder and compress the `por-que-caiu` folder inside it.
3. In Claude, open **Plugins**, click **Add**, then **Upload plugin**, and send the compressed file. If the menu shows **Customize**, go to Skills, click **+**, then **Create skill** and **Upload a skill**.
4. Start a conversation and send the numbers.

Code execution must be enabled in the settings. If the menu differs, see the [official help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### In Claude Code

```
/plugin marketplace add diegodcisaac/por-que-caiu
/plugin install por-que-caiu@por-que-caiu
```

### In other agents, with a terminal

```bash
npx skills add diegodcisaac/por-que-caiu -g
```

Requires [Node.js](https://nodejs.org) 22.20 or later. The `-g` option installs the skill for all projects.

## Related skills

| Goal | Skill |
|---|---|
| Explain why a number got worse | Por que caiu |
| Define the problem, when the request is unclear or there is no number | [problem-framing](https://github.com/diegodcisaac/estrategia-skills/blob/main/skills/problem-framing/SKILL.md) |
| Check whether a third-party statistic holds up | [Básanos](https://github.com/diegodcisaac/basanos) |
| Understand what customers say in reviews and interviews | [tension-mining](https://github.com/diegodcisaac/tension-mining) |

## Credits

The method comes from [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/diagnosing-bugs), by Matt Pocock, which investigates defects in software. [CREDITOS.md](CREDITOS.md) (in Portuguese) records what belongs to the original author and what changed.

To report an error, [open an issue](https://github.com/diegodcisaac/por-que-caiu/issues). Changes are in the [version history](CHANGELOG.md).

## Author

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, a brown bear with a small white flower by her ear">

[Diego Isaac](https://diegoisaac.com.br) is a brand strategist who develops AI skills for strategy, branding and communication. Chocolat, the author's personal AI assistant, collaborated on the project. The tale [A ursa que sabia o norte e quis saber o destino](https://diegoisaac.com.br/chocolat.html), in Portuguese, imagines how that partnership began.

## License

[MIT](LICENSE).
