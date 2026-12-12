# Auxo

**Ask a data question in your own words.** Auxo gives your AI assistant nine data science guides for checking numbers, explaining uncertainty and turning results into decisions.

[Download the chat file](https://github.com/k4snyder/auxo/releases/latest/download/Auxo.md) · [Download the project ZIP](https://github.com/k4snyder/auxo/releases/latest/download/auxo.zip) · [Read the guide](Auxo.md)

Auxo runs inside the assistant you already use. You don't need a separate account, a server or Python to try the chat guide.

> **You** · Are deliveries getting faster?
>
> **Auxo** · A typical wait fell from 22 to 16 minutes, but one 90-minute delivery pushed the average from 22 to 30. With only five deliveries each week, check that long wait before promising faster service.

## Start in a chat

Attach [Auxo.md](Auxo.md) to a ChatGPT, Claude or Gemini chat, or paste its contents. Try this first.

```text
Use the attached Auxo guide for this chat. I'm new to data.
Are deliveries getting faster? Show me how you checked.
Last week in minutes: 20, 20, 22, 23, 25.
This week: 12, 15, 16, 17, 90.
```

Replace the question and numbers with your own. Share only material you're allowed to give your chat provider. A few disguised rows or a tightly cropped screenshot with headings can be enough to start. Hide names and identifiers. A partial view can only support a partial answer.

**Phone shortcut** if you can't attach the guide

> Give the answer first. Show one calculation I can check. Tell me what might change the answer and what to do next. Here's my question…

The shortcut gives basic guidance. Attach the full guide for all nine skills. Start a new chat with the guide again if needed. File access, code execution and storage depend on your app.

## Try a sample

These small CSVs contain fictional data. Attach one alongside the guide and ask the question in the same row.

| Sample | Question |
| --- | --- |
| [Delivery times](examples/deliveries.csv) | Are customers waiting less? Show me one number that might change my mind. |
| [Saturday bakery sales](examples/pies.csv) | I sold out three times. Should I bake twelve pies next week? |
| [Orders and refunds](examples/refunds.csv) | Why does Wednesday show 11 in cash when I sold 30? |

## Install in a project

Download and unzip the [project ZIP](https://github.com/k4snyder/auxo/releases/latest/download/auxo.zip). Open the whole Auxo folder in your coding assistant, including the hidden `.agents` directory. Paste this once.

```text
Set up Auxo in this folder only. Read AGENTS.md. Check that all nine
.agents/skills/auxo-*/SKILL.md files and docs/analysis.md and
docs/memory.md are readable. Report anything missing and stop if incomplete.
Don't install packages, change settings or write files. Quote the first
heading inside the inspect skill and the title of the memory template.
Test it on this export. Two paid orders have amounts 3 and 9.
A third paid amount is blank. What can I report?
```

A complete copy has nine skills. Compare the quoted headings with [the inspection skill](.agents/skills/auxo-inspect/SKILL.md) and [memory template](docs/memory.md). Expect **12 as a subtotal** with one unknown amount. Arithmetic alone cannot confirm file access. If the assistant can't read the folder, use the chat file above.

The folder is the installation. Keep your own files in a separate work folder. From another project, give the assistant the path to Auxo's `AGENTS.md` if it has access. For updates, open a fresh copy and repeat the check.

## What to ask next

| Say this | What Auxo checks |
| --- | --- |
| “I just got this sheet. What stands out?” | What a row means, blanks, duplicates and one useful finding |
| “Why doesn't my payout match sales?” | Dates, discounts, refunds, fees and a formula to check the gap |
| “I joined two lists and sales went up. Fix it.” | Which records multiplied, corrected SQL or Python and a test |
| “Did the new checkout work?” | Counts, rates, who saw each version and other explanations |
| “Can we predict next week's demand?” | How often a plan would run short and whether it beats a simple rule |
| “Can I trust this prediction?” | Information available at decision time, test cases and costly mistakes |
| “Are these customers really different?” | Group stability, outliers and whether differences matter |
| “Make a chart for my meeting.” | Fair comparisons and a sentence you can use |
| “Give me a notebook I can rerun Friday.” | Editable inputs, checks and a fresh run when Jupyter is available |

Say “walk me through one example” to learn or “do it and give me the result” to delegate.

## Pick up where you left off

Ask “remember that our shop week starts Thursday.” Auxo can keep a [project note](docs/memory.md) in your separate private work folder. In chat, keep the note and paste it next time. Ask for a [record of your analysis](docs/analysis.md) for work you'll repeat. Keep data, reports and notes out of published files.

<details>
<summary>How assistants find the skills</summary>

[Codex](https://learn.chatgpt.com/docs/build-skills) and [Gemini CLI](https://geminicli.com/docs/cli/skills/) support `.agents/skills/`. [Claude Code](https://code.claude.com/docs/en/skills) uses a different native skills directory. [CLAUDE.md](CLAUDE.md) and [GEMINI.md](GEMINI.md) point to [AGENTS.md](AGENTS.md) so the same files can be read directly.

</details>

[Try the checks](docs/checks.md) · [Method references](docs/references.md)

## Help improve Auxo

[Report a problem](https://github.com/k4snyder/auxo/issues/new/choose) or [contribute an example](CONTRIBUTING.md). Use invented data in public reports. AI answers can be wrong, so verify important results against the source.
