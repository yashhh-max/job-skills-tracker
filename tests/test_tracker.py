import io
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


@pytest.mark.parametrize("text,skill,expected", [
    ("Kubernetes, and Go or Python", "Go", True),
    ("Services are written in Go. Join us", "Go", True),
    ("C++, Java, Go oder C#", "Go", True),
    ("Go Above & Beyond", "Go", False),
    ("bis zum Go-live", "Go", False),
    ("Vinted Go enhances the shipping", "Go", False),
    ("Angular, Node (Nest), React", "Node.js", True),
    ("upgrade to Node 20", "Node.js", True),
    ("single-node installations", "Node.js", False),
    ("integrating AI/ML models", "Machine learning", True),
    ("500 ml bottle", "Machine learning", False),
    ("ASP.NET Core", ".NET", True),
    ("visit example.net today", ".NET", False),
])
def test_skill_edge_cases_from_real_posts(text, skill, expected):
    assert (skill in t.find_skills(text)) is expected


@pytest.mark.parametrize("title,expected", [
    ("Senior Legal Counsel - Product & AI", False),
    ("Chief of Staff (100%, AI operations)", False),
    ("Mitarbeiter Vertrieb landwirtschaftliche Software", False),
    ("AI Product Manager", False),
    ("Sales Engineer, Cloud", False),
    ("Salesforce Developer", True),
    ("Software Engineer, Marketing Platform", True),
    ("DevSecOps Engineer", True),
    ("Embedded Engineer", True),
    ("Senior Mobile Product Engineer: Kotlin", True),
    ("Junior Data & Automation Engineer", True),
    ("Lead SRE / DevOps", True),
])
def test_job_filter_on_real_titles(title, expected):
    assert t.is_tech_job(title) is expected


def test_malformed_post_does_not_lose_the_source(monkeypatch):
    posts = [{"title": None}, {"title": "Data Engineer", "company_name": "A", "description": "SQL"}]
    monkeypatch.setattr(t, "fetch_json", lambda url: {"jobs": posts})
    jobs, ok, _ = t.collect({"Remotive": t.remotive})
    assert (len(jobs), ok) == (1, ["Remotive"])


def test_fetch_retries_then_succeeds(monkeypatch):
    calls = []

    def flaky(request, timeout):
        calls.append(1)
        if len(calls) < 3:
            raise OSError("temporary")
        return io.BytesIO(b'{"jobs": []}')
    monkeypatch.setattr(t.urllib.request, "urlopen", flaky)
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    assert t.fetch_json("https://example.com") == {"jobs": []}
    assert len(calls) == 3


STACK = "Python, Java, AWS, Docker, SQL"


@pytest.mark.parametrize("title,text,expected", [
    ("Senior Java/Angular Engineer", STACK, True),
    ("Tech Lead - Terminal", STACK, True),
    ("Product Engineer", STACK, True),
    ("Product Engineer", "Mechanical parts", False),
    ("Machine Learning Consultant", STACK, True),
    ("AI Consultant", "Workshops for clients", False),
    ("IT Specialist Backend Platform", "", False),
    ("Junior Data Analyst", "SQL and Python", True),
    ("LLM Engineer", "", True),
    ("Développeur Senior", STACK, True),
    ("Enterprise Account Executive", STACK, False),
    ("Senior Technical Account Manager", STACK, False),
    ("GTM Engineer", STACK, False),
    ("Senior Product Manager, AI", STACK, False),
    ("Graduate ASIC Front-End Design Engineer", "", False),
    ("Data Center Engineer", "", False),
])
def test_job_filter_uses_title_and_post_text(title, text, expected):
    assert t.is_tech_job(title, text) is expected


def test_same_job_in_many_countries_counts_once():
    jobs = [job(title=f"LLM Engineer (Remote - {c})") for c in ("Ireland", "Greece")]
    assert len(t.dedupe(jobs + [job(title="LLM Engineer (Senior)")])) == 2


def test_fetch_refuses_anything_but_https():
    with pytest.raises(ValueError):
        t.fetch_json("file:///etc/passwd")
