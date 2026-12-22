# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-22 · **Job posts analysed:** 266 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 1

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 100 | 37.6% | n/a |
| 2 | Kubernetes | 77 | 28.9% | n/a |
| 3 | AWS | 71 | 26.7% | n/a |
| 4 | LLMs | 70 | 26.3% | n/a |
| 5 | CI/CD | 64 | 24.1% | n/a |
| 6 | Docker | 58 | 21.8% | n/a |
| 7 | React | 53 | 19.9% | n/a |
| 8 | TypeScript | 52 | 19.5% | n/a |
| 9 | Java | 48 | 18.0% | n/a |
| 10 | Azure | 47 | 17.7% | n/a |
| 11 | SQL | 43 | 16.2% | n/a |
| 12 | GCP | 39 | 14.7% | n/a |
| 13 | PostgreSQL | 36 | 13.5% | n/a |
| 14 | Terraform | 33 | 12.4% | n/a |
| 15 | Angular | 25 | 9.4% | n/a |
<!-- stats:end -->

## How it works

1. [GitHub Actions](.github/workflows/daily.yml) runs the tests, then `tracker.py`, once a day.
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
- Only totals are stored, not the job posts.

## Sources

Job data from [Remotive](https://remotive.com), [Arbeitnow](https://www.arbeitnow.com) and [Jobicy](https://jobicy.com).
