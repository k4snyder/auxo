# Contributing to Auxo

A good contribution starts with a question somebody actually asked. Replace the records with invented values that reproduce the problem. Never post private files, personal details or secrets, even in screenshots.

1. Try the question with the current guide in a fresh conversation. Record the assistant, available tools and what went wrong.
2. Explain the expected result with arithmetic or a small reproducible example. Include any assumption that changes the answer.
3. Propose the smallest useful edit to the relevant `SKILL.md`, `AGENTS.md` or document. Keep the guide usable by someone unfamiliar with statistics.
4. Run `python3 tools/check.py --build` to refresh the chat file, then `python3 tools/check.py` to verify the package. Use Python 3.10 or newer. No dependencies are needed.
5. Repeat the failing example and one new variation. Include the results and any remaining limits in your pull request.

[Try the behavior checks](docs/checks.md). Automated checks verify packaging. They cannot tell whether a conclusion is justified.

If the assistant gives an unsafe or misleading answer, [open a report](https://github.com/k4snyder/auxo/issues/new/choose) with fictional data only.
