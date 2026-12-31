# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-31 · **Job posts analysed:** 269 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 10

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 137 | 50.9% | +5.0 pts |
| 2 | CI/CD | 78 | 29.0% | +1.6 pts |
| 3 | AWS | 76 | 28.3% | +0.5 pts |
| 4 | Kubernetes | 65 | 24.2% | -4.3 pts |
| 5 | LLMs | 64 | 23.8% | +2.4 pts |
| 6 | TypeScript | 61 | 22.7% | +1.3 pts |
| 7 | Machine learning | 60 | 22.3% | -1.5 pts |
| 8 | SQL | 55 | 20.4% | +0.2 pts |
| 9 | React | 54 | 20.1% | +6.6 pts |
| 10 | PostgreSQL | 49 | 18.2% | +2.9 pts |
| 11 | Docker | 45 | 16.7% | -3.9 pts |
| 12 | GCP | 43 | 16.0% | +2.8 pts |
| 13 | Azure | 40 | 14.9% | -5.1 pts |
| 14 | Kotlin | 38 | 14.1% | +8.8 pts |
| 15 | Java | 34 | 12.6% | -0.9 pts |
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
