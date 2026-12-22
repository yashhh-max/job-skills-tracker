"""Track which skills tech job posts ask for. Standard library only.

Usage: python tracker.py
"""
import html
import json
import re
import sys
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple

START, END = "<!-- stats:start -->", "<!-- stats:end -->"
MIN_JOBS, MIN_SOURCES = 30, 2  # below this the numbers would mislead, so fail instead
TOP, TREND_DAYS = 15, 30


class Job(NamedTuple):
    title: str
    company: str
    text: str


def _word(pattern, flags=re.I):
    return re.compile(rf"(?<![\w.+#]){pattern}(?![\w+#])", flags)


# Names that are also English words (React, Go, Rust...) are matched case-sensitively.
SKILLS = {
    "Python": _word("python"),
    "JavaScript": _word("(?:javascript|js)"),
    "TypeScript": _word("typescript"),
    "Java": _word("java"),
    "C++": _word(r"c\+\+"),
    "C#": _word("c#"),
    ".NET": re.compile(r"(?:(?<!\w)|\b(?:asp|ado|vb))\.net\b", re.I),
    # "Go" only counts inside a list ("Go, Rust", "Go or Python") or after "in" ("written in Go.").
    "Go": re.compile(
        r"\b[Gg]olang\b|\bGo\b(?=\s*[,/;)|]|\s+(?:or|and|oder|und|et|ou)\s+[A-Z])"
        r"|\b(?:in|or|and|oder|und|et|ou|en)\s+Go\b(?=\s*(?:[.,;:)]|$))"),
    "Rust": _word("Rust", 0),
    "PHP": _word("php"),
    "Ruby": _word("(?:ruby|rails)"),
    "Kotlin": _word("kotlin"),
    "SQL": _word("sql"),
    "PostgreSQL": _word("postgres(?:ql)?"),
    "MySQL": _word("mysql"),
    "MongoDB": _word("mongo(?:db)?"),
    "Redis": _word("redis"),
    "Kafka": _word("kafka"),
    "React": _word(r"React(?:\.?js)?", 0),
    "Next.js": _word(r"next\.?js"),
    "Angular": _word("angular"),
    "Vue": _word(r"vue(?:\.?js)?"),
    "Node.js": re.compile(r"\b[Nn]ode ?\.?(?:js|JS)\b|\bNode\b(?=\s*[(,/&]|\s+\d)"),
    "Django": _word("django"),
    "FastAPI": _word("fastapi"),
    "Spring Boot": _word("spring ?boot"),
    "GraphQL": _word("graphql"),
    "AWS": _word("aws"),
    "Azure": _word("azure"),
    "GCP": _word("(?:gcp|google cloud)"),
    "Docker": _word("docker"),
    "Kubernetes": _word("(?:kubernetes|k8s)"),
    "Terraform": _word("terraform"),
    "CI/CD": _word("ci ?/ ?cd"),
    "Linux": _word("linux"),
    "LLMs": _word("(?:llms?|large language models?)"),
    "RAG": _word("RAG", 0),
    "LangChain": _word("(?:langchain|langgraph)"),
    "PyTorch": _word("pytorch"),
    "Machine learning": re.compile(r"(?i:machine[ -]learning|maschinelles lernen)|\bML\b"),
}

TECH = re.compile(
    r"software|developer|entwickler|front.?end|back.?end|full.?stack|dev(?:sec)?ops|programmer"
    r"|\bdata (?:scientist|analyst|architect)|\bdata\b.*\bengineer|machine learning"
    r"|\b(?:ml|ai|llm|sre|qa|cloud|sdet)\b|site reliability|(?:platform|security) engineer"
    r"|\b(?:embedded|mobile|android|ios)\b.*\bengineer", re.I)
# Not software roles, even though the title or post may look like one.
NEVER_TECH = re.compile(
    r"business develop|\bsales (?:engineer|develop)|recruiter|account (?:executive|manager)|\bgtm\b|value engineer"
    r"|\basic\b|\bpcb\b|data cent(?:er|re) (?:engineer|technician)", re.I)
BUILDER = re.compile(
    r"engineer|developer|entwickler|ontwikkelaar|d[ée]veloppeu|ing[ée]nieur|programm(?:er|ier)|programador"
    r"|scientist|researcher|architect|tech lead|dev(?:sec)?ops|\b(?:sre|sdet)\b", re.I)
CONSULTANT = re.compile(r"consultant|berater", re.I)
OTHER_ROLE = re.compile(
    r"\bsales|vertrieb|marketing|customer success|counsel|strategist|chief of staff"
    r"|manager|auditor|scrum master|paid growth|adoption expert", re.I)


def clean_html(text):
    for _ in range(2):  # some feeds escape their HTML twice
        text = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    return " ".join(html.unescape(text).split())


def find_skills(text):
    return {name for name, pattern in SKILLS.items() if pattern.search(text)}


def is_tech_job(title, text=""):
    """Judge by the title first; when the title is unclear, ask for skills in the post as proof."""
    if NEVER_TECH.search(title):
        return False
    tech, builder = bool(TECH.search(title)), bool(BUILDER.search(title))
    if tech and builder:
        return True
    skills = len(find_skills(f"{title} {text}"))
    if builder:  # "Product Engineer" may be software or mechanical
        return skills >= 3
    if not tech or OTHER_ROLE.search(title):
        return False
    return skills >= (5 if CONSULTANT.search(title) else 2)


def dedupe(jobs):
    """Drop repeats, including one job posted per country as "Title (Remote - Ireland)"."""
    def key(job):
        title = re.sub(r"\(remote[^)]*\)", "", job.title, flags=re.I)
        return title.strip().lower(), job.company.strip().lower()
    return list({key(j): j for j in jobs}.values())


def count_skills(jobs):
    return Counter(s for j in jobs for s in find_skills(f"{j.title} {j.text}"))


def fetch_json(url, attempts=3):
    if not url.startswith("https://"):
        raise ValueError(f"only https is allowed: {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "job-skills-tracker/1.0"})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310 - https checked above
                return json.load(response)
        except (OSError, ValueError):  # network errors and invalid JSON
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)


def to_job(post, title, company, description):
    """Build a Job from an API post; missing fields become empty text instead of crashing."""
    tags = ", ".join(map(str, post.get("tags") or []))
    return Job(clean_html(post.get(title)), post.get(company) or "", f"{clean_html(post.get(description))} {tags}")


def remotive():
    data = fetch_json("https://remotive.com/api/remote-jobs?category=software-dev")
    return [to_job(p, "title", "company_name", "description") for p in data["jobs"]]


def arbeitnow():
    pages = [fetch_json(f"https://www.arbeitnow.com/api/job-board-api?page={n}") for n in (1, 2, 3)]
    return [to_job(p, "title", "company_name", "description") for page in pages for p in page["data"]]


def jobicy():
    data = fetch_json("https://jobicy.com/api/jobs?count=100&industry=engineering")
    return [to_job(p, "jobTitle", "companyName", "jobDescription") for p in data["jobs"]]


SOURCES = {"Remotive": remotive, "Arbeitnow": arbeitnow, "Jobicy": jobicy}


def collect(sources):
    jobs, ok, failed = [], [], {}
    for name, fetch in sources.items():
        try:
            found = [j for j in fetch() if is_tech_job(j.title, j.text)]
            if not found:
                raise ValueError("no tech jobs returned")
        except Exception as error:  # one broken source must not stop the others
            failed[name] = repr(error)
            continue
        jobs += found
        ok.append(name)
    return dedupe(jobs), ok, failed


def upsert(history, entry):
    return sorted([d for d in history if d["date"] != entry["date"]] + [entry], key=lambda d: d["date"])


def share(day, skill):
    return 100 * day["skills"].get(skill, 0) / day["jobs"]


def top_skills(day):
    return sorted(day["skills"], key=lambda s: (-day["skills"][s], s))[:TOP]


def render_chart(history):
    today, recent = history[-1], history[-TREND_DAYS:]
    skills = top_skills(today)
    biggest = max((share(today, s) for s in skills), default=1)
    height = 84 + 30 * len(skills)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" role="img" '
        f'aria-label="Most requested skills on {today["date"]}" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
        f'<rect width="760" height="{height}" rx="8" fill="#ffffff" stroke="#d0d7de"/>',
        '<text x="24" y="32" font-size="17" font-weight="600" fill="#1f2328">Most requested skills</text>',
        f'<text x="24" y="52" font-size="12" fill="#59636e">Share of {today["jobs"]} tech job posts, {today["date"]}</text>',
        f'<text x="736" y="52" font-size="12" fill="#59636e" text-anchor="end">Last {TREND_DAYS} days</text>',
    ]
    for i, skill in enumerate(skills):
        y, value = 68 + 30 * i, share(today, skill)
        width = 330 * value / biggest
        out += [
            f'<text x="140" y="{y + 15}" font-size="13" fill="#1f2328" text-anchor="end">{html.escape(skill)}</text>',
            f'<rect x="152" y="{y + 2}" width="{width:.1f}" height="18" rx="3" fill="#0969da"/>',
            f'<text x="{160 + width:.1f}" y="{y + 15}" font-size="12" fill="#59636e">{value:.0f}%</text>',
        ]
        if len(recent) > 1:
            values = [share(d, skill) for d in recent]
            low, span = min(values), (max(values) - min(values)) or 1
            points = " ".join(f"{600 + 136 * n / (len(values) - 1):.1f},{y + 19 - 16 * (v - low) / span:.1f}"
                              for n, v in enumerate(values))
            out.append(f'<polyline points="{points}" fill="none" stroke="#1a7f37" stroke-width="1.5"/>')
    if len(recent) < 2:
        out.append('<text x="736" y="83" font-size="12" fill="#59636e" text-anchor="end">Starts on day 2</text>')
    return "\n".join(out + ["</svg>"]) + "\n"


def render_stats(history):
    today = history[-1]
    week_ago = history[-8] if len(history) >= 8 else None
    rows = []
    for rank, skill in enumerate(top_skills(today), 1):
        change = f"{share(today, skill) - share(week_ago, skill):+.1f} pts" if week_ago else "n/a"
        rows.append(f"| {rank} | {skill} | {today['skills'][skill]} | {share(today, skill):.1f}% | {change} |")
    return "\n".join([
        f"**Last update:** {today['date']} · **Job posts analysed:** {today['jobs']} · "
        f"**Sources that responded:** {', '.join(today['sources'])} · **Days tracked:** {len(history)}",
        "", "| # | Skill | Posts | Share | vs 7 updates ago |", "|--:|---|--:|--:|--:|", *rows])


def run(root, date, sources):
    jobs, ok, failed = collect(sources)
    for name, error in failed.items():
        print(f"WARNING: {name} failed: {error}", file=sys.stderr)
    if len(ok) < MIN_SOURCES or len(jobs) < MIN_JOBS:
        print(f"ERROR: only {len(jobs)} jobs from {len(ok)} sources, nothing saved", file=sys.stderr)
        return 1

    history_file = root / "data" / "history.json"
    history = json.loads(history_file.read_text(encoding="utf-8")) if history_file.exists() else []
    entry = {"date": date, "jobs": len(jobs), "sources": ok, "skills": dict(sorted(count_skills(jobs).items()))}
    history = upsert(history, entry)

    readme_file = root / "README.md"
    before, rest = readme_file.read_text(encoding="utf-8").split(START)
    after = rest.split(END)[1]

    history_file.parent.mkdir(exist_ok=True)
    history_file.write_text(json.dumps(history, indent=1) + "\n", encoding="utf-8", newline="\n")
    (root / "chart.svg").write_text(render_chart(history), encoding="utf-8", newline="\n")
    readme_file.write_text(f"{before}{START}\n{render_stats(history)}\n{END}{after}", encoding="utf-8", newline="\n")
    print(f"{date}: {len(jobs)} jobs from {', '.join(ok)}")
    return 0


if __name__ == "__main__":
    sys.exit(run(Path(__file__).resolve().parent, datetime.now(timezone.utc).date().isoformat(), SOURCES))
