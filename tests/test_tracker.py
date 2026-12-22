import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tracker as t


def job(title="Software Engineer", company="Acme", text=""):
    return t.Job(title, company, text)


@pytest.mark.parametrize("text,expected", [
    ("We use JavaScript daily", {"JavaScript"}),
    ("Java and Spring Boot", {"Java", "Spring Boot"}),
    ("C++, C# and .NET", {"C++", "C#", ".NET"}),
    ("You react to change and go to market", set()),
    ("Backend in Go, Rust", {"Go", "Rust"}),
    ("PostgreSQL and NoSQL", {"PostgreSQL"}),
    ("node.js / k8s", {"Node.js", "Kubernetes"}),
    ("", set()),
])
def test_find_skills(text, expected):
    assert t.find_skills(text) == expected


def test_clean_html_handles_double_escaping():
    assert t.clean_html("&lt;p&gt;C++ &amp;amp; Python&lt;/p&gt;") == "C++ & Python"


@pytest.mark.parametrize("title,expected", [
    ("Senior Backend Developer", True), ("Data Engineer", True),
    ("Business Developer", False), ("Robotics Technician", False),
])
def test_is_tech_job(title, expected):
    assert t.is_tech_job(title) is expected


def test_skill_counted_once_per_job_and_duplicates_removed():
    jobs = [job(text="Python Python"), job(company="ACME ", text="Python"), job(company="B", text="SQL")]
    unique = t.dedupe(jobs)
    assert len(unique) == 2
    assert t.count_skills(unique)["Python"] == 1


def test_collect_survives_one_failed_source():
    def bad():
        raise OSError("down")
    jobs, ok, failed = t.collect({"a": lambda: [job()], "b": bad})
    assert (len(jobs), ok, list(failed)) == (1, ["a"], ["b"])


def test_empty_source_counts_as_failed():
    assert "a" in t.collect({"a": lambda: []})[2]


def test_same_day_rerun_replaces_entry():
    old = [{"date": "2026-01-01", "jobs": 1}, {"date": "2026-01-02", "jobs": 2}]
    new = t.upsert(old, {"date": "2026-01-02", "jobs": 9})
    assert [d["jobs"] for d in new] == [1, 9]


def sources(n, text="Python"):
    return {s: (lambda s=s: [job(company=f"{s}{i}", text=text) for i in range(n)]) for s in ("a", "b")}


def make_root(tmp_path):
    (tmp_path / "README.md").write_text(f"top\n{t.START}\n{t.END}\nend", encoding="utf-8")
    return tmp_path


def test_run_writes_history_chart_and_readme(tmp_path):
    root = make_root(tmp_path)
    assert t.run(root, "2026-01-01", sources(20)) == 0
    assert t.run(root, "2026-01-02", sources(20)) == 0
    history = json.loads((root / "data/history.json").read_text(encoding="utf-8"))
    assert [d["jobs"] for d in history] == [40, 40]
    readme = (root / "README.md").read_text(encoding="utf-8")
    assert "Python" in readme and readme.startswith("top") and readme.endswith("end")
    assert "<polyline" in (root / "chart.svg").read_text(encoding="utf-8")


@pytest.mark.parametrize("bad", [sources(2), {"a": sources(50)["a"]}])
def test_run_fails_without_writing_when_data_is_thin(tmp_path, bad):
    root = make_root(tmp_path)
    assert t.run(root, "2026-01-01", bad) == 1
    assert not (root / "data/history.json").exists()
