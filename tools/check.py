"""Check the portable guides. Use --build to refresh Auxo.md."""
import argparse
import csv
import re
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
TOPICS = "chart compare debug forecast inspect notebook patterns predict tables".split()


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def nested(text):
    return re.sub(r"^#", "##", text.strip(), flags=re.MULTILINE)


def guide():
    intro = read("AGENTS.md")
    start = intro.index("For any data task")
    intro = (intro[:start] + "Use the relevant sections below as needed. "
             "All nine guides are included in this conversation. "
             "No local installation is needed.\n\n" + intro[intro.index("| Request |"):])
    intro = (intro[:intro.index("Use `docs/analysis.md`")] +
             "Use the analysis record below for work the user will repeat. "
             "If asked to remember something, provide a note they can save. "
             "Never promise future recall.")
    sections = [intro]
    expected = {"auxo-" + name for name in TOPICS}
    assert {p.name for p in SKILLS.iterdir() if p.is_dir()} == expected
    for topic in TOPICS:
        name = "auxo-" + topic
        header, body = read(SKILLS / name / "SKILL.md").split("---\n\n", 1)
        assert header.startswith(f"---\nname: {name}\ndescription: ")
        assert header.split("description: ", 1)[1].strip()
        assert f"`{topic}`" in intro and body.startswith("# ")
        sections.append(nested(body))
    analysis = read("docs/analysis.md")
    analysis = analysis[:analysis.index("Otherwise give")] + "Otherwise provide a copyable note. " + analysis[analysis.index("Skip empty"):]
    memory = read("docs/memory.md")
    memory = (memory[:memory.index("In their separate")] +
              "Provide a short note to paste next time. Do not claim it has been stored." +
              memory[memory.index("\n\nKeep the scope"):])
    text = "\n\n".join(sections + [nested(analysis), nested(memory)]) + "\n"
    assert all(x not in text for x in (".agents/", "docs/", ".auxo/", "AGENTS.md"))
    return text


def rows(name):
    with (ROOT / "examples" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def examples():
    times = rows("deliveries.csv")
    for week, middle, average in [("previous", 22, 22), ("current", 16, 30)]:
        values = [int(r["minutes"]) for r in times if r["week"] == week]
        assert (len(values), median(values), mean(values)) == (5, middle, average)
    pies = rows("pies.csv")
    assert sum(int(r["sold"]) for r in pies) == 37
    assert sum(r["sold_out_by_noon"] == "yes" for r in pies) == 3
    payments = rows("refunds.csv")
    assert sum(int(r["amount"]) for r in payments) == 52
    assert sum(int(r["amount"]) for r in payments if r["day"] == "Wednesday") == 11


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without Python optimization")
    text = guide()
    if args.build:
        (ROOT / "Auxo.md").write_text(text, encoding="utf-8")
    assert read("Auxo.md") == text, "Run python3 tools/check.py --build"
    examples()
    for doc in (ROOT / "README.md", ROOT / "CONTRIBUTING.md", *(ROOT / "docs").glob("*.md")):
        for target in re.findall(r"\]\(([^)]+)\)", read(doc)):
            if not target.startswith(("https://", "#")):
                assert (doc.parent / target).is_file(), (doc.name, target)
    print("Verified 9 skills, chat edition, examples and local links.")
