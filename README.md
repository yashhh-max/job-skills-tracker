# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-22 · **Job posts analysed:** 284 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 1

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 126 | 44.4% | n/a |
| 2 | Kubernetes | 86 | 30.3% | n/a |
| 3 | AWS | 78 | 27.5% | n/a |
| 4 | LLMs | 78 | 27.5% | n/a |
| 5 | CI/CD | 74 | 26.1% | n/a |
| 6 | Docker | 69 | 24.3% | n/a |
| 7 | Machine learning | 69 | 24.3% | n/a |
| 8 | React | 58 | 20.4% | n/a |
| 9 | TypeScript | 58 | 20.4% | n/a |
| 10 | Java | 55 | 19.4% | n/a |
| 11 | Azure | 48 | 16.9% | n/a |
| 12 | PostgreSQL | 46 | 16.2% | n/a |
| 13 | SQL | 46 | 16.2% | n/a |
| 14 | GCP | 42 | 14.8% | n/a |
| 15 | Node.js | 38 | 13.4% | n/a |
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
