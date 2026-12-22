# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2026-12-22 · **Job posts analysed:** 258 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 1

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 99 | 38.4% | n/a |
| 2 | Kubernetes | 76 | 29.5% | n/a |
| 3 | LLMs | 69 | 26.7% | n/a |
| 4 | AWS | 68 | 26.4% | n/a |
| 5 | CI/CD | 60 | 23.3% | n/a |
| 6 | Docker | 57 | 22.1% | n/a |
| 7 | React | 52 | 20.2% | n/a |
| 8 | TypeScript | 50 | 19.4% | n/a |
| 9 | Java | 47 | 18.2% | n/a |
| 10 | Azure | 44 | 17.1% | n/a |
| 11 | SQL | 40 | 15.5% | n/a |
| 12 | GCP | 37 | 14.3% | n/a |
| 13 | PostgreSQL | 35 | 13.6% | n/a |
| 14 | Terraform | 32 | 12.4% | n/a |
| 15 | Angular | 25 | 9.7% | n/a |
<!-- stats:end -->

## How it works

1. [GitHub Actions](.github/workflows/daily.yml) runs the tests, then `tracker.py`, once a day. A second run later in the day only acts if the first was missed.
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
