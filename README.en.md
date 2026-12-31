<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.jpg">
  <img src="assets/banner-en.jpg" alt="Banner. On the left, the name Por que caiu and the line: The AI checks whether the drop is real, shows where it began and points to the most likely cause. On the right, Chocolat the bear examines a red domino beside a line of fallen white ones">
</picture>

# Por que caiu

**Find out why a marketing result dropped before you change anything: whether the drop is real, where and when it began, the most likely cause and the test to confirm it.**

[Versão em português](README.md)

> **Language note.** The name means "why it dropped". The skill and its examples are written in Brazilian Portuguese. It has not been tested in English.

Sales drop, and the first explanation tends to become a decision: change agencies, cut the price, raise the budget. If the explanation is wrong, the company pays for the change and the drop continues.

Por que caiu is a skill, a package of instructions for AI agents. You send the numbers, and the AI investigates in the right order: first the drop, then the place, then the date, and only then the causes. It works for sales, leads, ads, email, websites and social media, in your own business or a client's.

## Example

The owner of a notebook store wants to change agencies, because sales dropped after a change in the ads. The case is fictional.

> **Owner:** "Sales plunged in October. I think it's the agency."
>
> **AI:** The drop is real: from 41 to about 31 orders a week. All of it is on mobile, where visits are unchanged and fewer people buy. It began on October 5, when the discount pop-up went live. The agency's change came a week earlier, and that week was normal.
>
> **What to do now:** turn the pop-up off on mobile only, for two weeks, and change nothing else.

The [full case](skills/por-que-caiu/exemplos/loja-queda-real.md) includes the table, the discarded explanations and the result of the test. The [second case](skills/por-que-caiu/exemplos/alcance-sem-queda.md) shows a reach that "dropped 47%" in a normal month. Both are in Portuguese.

## Deliverables

<img src="assets/chocolat-cena.jpg" alt="Chocolat sits with a paw on a red domino, standing at the start of a long line of fallen white ones">

1. The drop in one sentence, compared with the number's normal variation.
2. The place and date where it began, and what did not drop.
3. Three to five explanations, with what each one should show in the numbers and what appeared.
4. The cause with its degree of certainty: confirmed, probable, possible or "we don't know".
5. A test with a single change, the expected number and the date to check it.

If there was no drop, the AI says so and stops.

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

The [test](TESTES.md) so far is small: four fictional spreadsheets with a randomly drawn cause, all identified. Use in a real business is still to come.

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
