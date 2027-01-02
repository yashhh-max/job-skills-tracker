# Job Skills Tracker

Which skills do tech job posts ask for right now? A scheduled Python script checks three public job APIs every day, counts the skills mentioned, and updates this page.

![Most requested skills](chart.svg)

<!-- stats:start -->
**Last update:** 2027-01-02 · **Job posts analysed:** 270 · **Sources that responded:** Remotive, Arbeitnow, Jobicy · **Days tracked:** 12

| # | Skill | Posts | Share | vs 7 updates ago |
|--:|---|--:|--:|--:|
| 1 | Python | 140 | 51.9% | +2.9 pts |
| 2 | AWS | 79 | 29.3% | +0.1 pts |
| 3 | CI/CD | 77 | 28.5% | -3.2 pts |
| 4 | Kubernetes | 75 | 27.8% | +3.7 pts |
| 5 | Machine learning | 67 | 24.8% | -3.3 pts |
| 6 | TypeScript | 65 | 24.1% | -0.0 pts |
| 7 | React | 55 | 20.4% | +4.3 pts |
| 8 | LLMs | 51 | 18.9% | -5.9 pts |
| 9 | Azure | 49 | 18.1% | -4.8 pts |
| 10 | Linux | 49 | 18.1% | +6.5 pts |
| 11 | GCP | 48 | 17.8% | +2.8 pts |
| 12 | Docker | 47 | 17.4% | +3.5 pts |
| 13 | Java | 45 | 16.7% | -0.9 pts |
| 14 | PostgreSQL | 44 | 16.3% | +1.0 pts |
| 15 | SQL | 43 | 15.9% | -6.0 pts |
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
