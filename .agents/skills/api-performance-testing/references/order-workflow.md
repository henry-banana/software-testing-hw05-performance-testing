# Worked example, EShop order workflow

## Inputs

| Input | Value |
| --- | --- |
| SUT | `tkob-team/eshop-sut@de0f48f5b40939692e7029943295d44788f617ea` |
| Base URL | `http://127.0.0.1:3000` |
| Runtime | Node.js 24.16.0, JMeter 5.6.3, Java 21 |
| Fixture | 384 synthetic accounts in `data/workflow.csv` |
| Threshold | p95 per sampler at most 250 ms, error rate at most 1% |
| Reset | Restart disposable backend and reseed SQLite |

## Workflow contract

| Step | Request purpose | Assertion |
| --- | --- | --- |
| 1 | Login | Token exists and returned user matches the CSV row |
| 2 | Product list | Fixture product ID appears |
| 3 | Product detail | Product ID and price match the verified seed |
| 4 | Add to cart | Cart confirms the intended product and quantity |
| 5 | Checkout | Response contains a positive new `orderId` |
| 6 | Order history | The same user sees that `orderId` as the newest pending order |

One active VU owns one CSV row. The plan does not retry write requests. An invalid-login probe uses a different account and stays outside the measured workload.

## Smoke findings

The first fixture check found product ID 5 priced at 2.500.000 while the SUT seed returned 4.000.000. The generator was corrected before measurement. JMeter then printed its version on Java 25 but Groovy assertion compilation failed. The verified run used Java 21.

The successful smoke used two accounts and completed 1.194 HTTP samples across six sampler labels with 0 errors. This verified fixture, correlation and assertions before full load.

## Measured profiles

| Profile | Shape |
| --- | --- |
| Load | 16 VU baseline |
| Stress | 16, 48, 96, 192 and 384 VU stages |
| Spike | 16 VU baseline, 128 VU peak, return to 16 VU |
| Endurance | 96 VU with a 12-minute plateau |

Run01 supplies primary quantitative results. Run02 checks variability and supplies Playwright screenshots. The highest Stress point that met the threshold in both runs was 96 VU. The 192 VU stage passed run01 but failed run02. The 384 VU stage failed the latency criterion in both runs despite 0 HTTP or assertion errors.

## Raw-result review

Use `scripts/analyze_jtl.py` for measured directories. It reconciles JTL sample and error counts with JMeter HTML statistics. Compute p95 by nearest rank on the selected `elapsed` values. Label the sample window as whole-run, phase or sampler-specific.

The analysis initially called `pct1ResTime` p95. On Load it was p90 9 ms, while p95 from all 8.622 samples was 11 ms. The correction is kept as the misinterpretation example.

## Demo sequence

1. Show the pinned commit and synthetic CSV.
2. Explain the six assertions and per-VU identity.
3. Run smoke and show six labels with 0 errors.
4. Open a raw JTL row and the corresponding HTML report.
5. Explain why 96 VU is the repeated stable point.
6. Show the p90 versus p95 correction.
7. State that index and WAL need controlled comparison before claiming improvement.
