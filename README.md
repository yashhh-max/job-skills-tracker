# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2027-01-01 · **Job posts analysed:** 287 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 11

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 172 | 59.9% | +9.4 pts |
| 2 | AWS | 83 | 28.9% | -0.1 pts |
| 3 | Machine learning | 81 | 28.2% | +1.9 pts |
| 4 | CI/CD | 80 | 27.9% | -3.9 pts |
| 5 | Kubernetes | 76 | 26.5% | +1.6 pts |
| 6 | TypeScript | 69 | 24.0% | -1.9 pts |
| 7 | LLMs | 65 | 22.6% | -4.0 pts |
| 8 | PostgreSQL | 60 | 20.9% | +6.9 pts |
| 9 | React | 56 | 19.5% | +2.8 pts |
| 10 | SQL | 54 | 18.8% | -3.7 pts |
| 11 | GCP | 52 | 18.1% | +3.1 pts |
| 12 | Azure | 49 | 17.1% | -4.4 pts |
| 13 | Docker | 49 | 17.1% | -0.7 pts |
| 14 | Terraform | 47 | 16.4% | +2.7 pts |
| 15 | Linux | 40 | 13.9% | +4.0 pts |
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
