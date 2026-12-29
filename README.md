# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-29 · **Job posts analysed:** 259 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 8

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 135 | 52.1% | +4.8 pts |
| 2 | AWS | 82 | 31.7% | +4.1 pts |
| 3 | Machine learning | 76 | 29.3% | +4.3 pts |
| 4 | CI/CD | 72 | 27.8% | +2.0 pts |
| 5 | Kubernetes | 71 | 27.4% | -3.0 pts |
| 6 | LLMs | 61 | 23.6% | -4.0 pts |
| 7 | Azure | 58 | 22.4% | +5.8 pts |
| 8 | SQL | 53 | 20.5% | +5.3 pts |
| 9 | GCP | 50 | 19.3% | +4.8 pts |
| 10 | TypeScript | 49 | 18.9% | -1.9 pts |
| 11 | Docker | 46 | 17.8% | -5.9 pts |
| 12 | PostgreSQL | 44 | 17.0% | +0.7 pts |
| 13 | React | 42 | 16.2% | -5.3 pts |
| 14 | Terraform | 36 | 13.9% | +2.2 pts |
| 15 | Java | 35 | 13.5% | -5.2 pts |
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
