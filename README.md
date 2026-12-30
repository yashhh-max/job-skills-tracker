# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-30 · **Job posts analysed:** 250 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 9

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 135 | 54.0% | +7.0 pts |
| 2 | AWS | 87 | 34.8% | +2.7 pts |
| 3 | CI/CD | 84 | 33.6% | +4.1 pts |
| 4 | Kubernetes | 65 | 26.0% | -3.1 pts |
| 5 | Machine learning | 64 | 25.6% | -1.3 pts |
| 6 | LLMs | 61 | 24.4% | -4.0 pts |
| 7 | TypeScript | 57 | 22.8% | +1.2 pts |
| 8 | SQL | 53 | 21.2% | +3.3 pts |
| 9 | Azure | 50 | 20.0% | -0.9 pts |
| 10 | React | 50 | 20.0% | +4.3 pts |
| 11 | GCP | 49 | 19.6% | +3.2 pts |
| 12 | PostgreSQL | 45 | 18.0% | +4.2 pts |
| 13 | Docker | 44 | 17.6% | -1.4 pts |
| 14 | Terraform | 32 | 12.8% | -3.2 pts |
| 15 | Java | 27 | 10.8% | -5.2 pts |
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
