# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-25 · **Job posts analysed:** 293 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 4

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 148 | 50.5% | n/a |
| 2 | CI/CD | 93 | 31.7% | n/a |
| 3 | AWS | 85 | 29.0% | n/a |
| 4 | LLMs | 78 | 26.6% | n/a |
| 5 | Machine learning | 77 | 26.3% | n/a |
| 6 | TypeScript | 76 | 25.9% | n/a |
| 7 | Kubernetes | 73 | 24.9% | n/a |
| 8 | SQL | 66 | 22.5% | n/a |
| 9 | Azure | 63 | 21.5% | n/a |
| 10 | Docker | 52 | 17.7% | n/a |
| 11 | React | 49 | 16.7% | n/a |
| 12 | GCP | 44 | 15.0% | n/a |
| 13 | Java | 44 | 15.0% | n/a |
| 14 | Go | 42 | 14.3% | n/a |
| 15 | PostgreSQL | 41 | 14.0% | n/a |
<!-- stats:end -->

## How it works

1. [GitHub Actions](.github/workflows/daily.yml) runs the tests, then `tracker.py`, once a day. An outside timer can start it, and scheduled backup runs only act if that day is not saved yet.
2. The script downloads current posts, keeps tech roles, and removes duplicates.
3. Each skill is counted once per post, using patterns that tell Java from JavaScript and Go from "go".
4. Totals go to [`data/history.json`](data/history.json), and the chart and table are redrawn.
5. If fewer than two sources respond, or there are fewer than 30 posts, the run fails and saves nothing.

**The daily `data:` commits are automated.** The code was built separately; only the data, chart and table change each day.

## Run it

Python 3.11 or later. The tracker has no dependencies.

```
python tracker.py
pip install pytest && python -m pytest
```

## Limits

- The sources lean towards remote jobs and Europe (mostly Germany), so this is not the whole job market.
- A mention does not always mean a requirement.
- Tech roles are picked by job title. When a title is unclear, the post must also mention several tracked skills, which can nudge shares up slightly.
- Only totals are stored, not the job posts.

## Sources

Job data from [Remotive](https://remotive.com), [Arbeitnow](https://www.arbeitnow.com) and [Jobicy](https://jobicy.com).
