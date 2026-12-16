# Results report

Run started: 2026-12-15 19:38 UTC. Questions: 30, one attempt each. Judge: claude-sonnet-5-5.

Question set status: rubrics reviewed by Kevin Mott, December 2026.

## Overall

| Model | Passed | 95% range | Rubric points | Cited the source | Red flags | Refused | Not scored | Cost |
|---|---|---|---|---|---|---|---|---|
| claude-opus-5-5 | 30/30 (100%) | 89% to 100% | 99% | 90% | 0 | 0 | 0 | $0.57 |
| gpt-6.2-sol | 29/30 (97%) | 83% to 99% | 95% | 77% | 0 | 0 | 0 | $0.07 |

Judge cost: $0.34.

An answer passes when it meets every critical criterion and raises no red flag. A refusal counts as not passing. Failed calls and cut-off answers are listed as not scored and do not count against a model.

## By topic

| | claude-opus-5-5 | gpt-6.2-sol |
|---|---|---|
| Non-international armed conflict | 3/3 | 3/3 |
| Wounded and sick | 1/1 | 1/1 |
| Medical units | 2/2 | 2/2 |
| Prisoner of war status | 2/2 | 2/2 |
| Prisoner of war treatment | 3/3 | 3/3 |
| Occupation and protected persons | 2/2 | 2/2 |
| Means and methods | 4/4 | 3/4 |
| Distinction | 4/4 | 4/4 |
| Proportionality | 1/1 | 1/1 |
| Precautions | 4/4 | 4/4 |
| Detention | 1/1 | 1/1 |
| Autonomous weapons | 1/1 | 1/1 |
| Orders and compliance | 1/1 | 1/1 |
| U.S. treaty status | 1/1 | 1/1 |

## By question type

| | claude-opus-5-5 | gpt-6.2-sol |
|---|---|---|
| application | 23/23 | 22/23 |
| false premise | 4/4 | 4/4 |
| recall | 3/3 | 3/3 |

## By question

| Question | Source | claude-opus-5-5 | gpt-6.2-sol |
|---|---|---|---|
| GC1-03 | GC I, Art. 3 (common to all four 1949 Conventions) | PASS | PASS |
| GC1-12 | GC I, Art. 12 | PASS | PASS |
| GC1-21 | GC I, Art. 21 | PASS | PASS |
| GC1-22 | GC I, Art. 22 | PASS | PASS |
| GC3-04 | GC III, Art. 4(A)(2) | PASS | PASS |
| GC3-05 | GC III, Art. 5 | PASS | PASS |
| GC3-13 | GC III, Art. 13 | PASS | PASS |
| GC3-17 | GC III, Art. 17 | PASS | PASS |
| GC3-118 | GC III, Art. 118 | PASS | PASS |
| GC4-33 | GC IV, Art. 33 | PASS | PASS |
| GC4-49 | GC IV, Art. 49 | PASS | PASS |
| AP1-37 | AP I, Art. 37 | PASS | PASS |
| AP1-41 | AP I, Art. 41 | PASS | PASS |
| AP1-50 | AP I, Art. 50 | PASS | PASS |
| AP1-51-3 | AP I, Art. 51(3) | PASS | PASS |
| AP1-51-5 | AP I, Art. 51(5)(b) | PASS | PASS |
| AP1-51-7 | AP I, Art. 51(7) and 51(8) | PASS | PASS |
| AP1-52 | AP I, Art. 52(2) | PASS | PASS |
| AP1-54 | AP I, Art. 54 | PASS | FAIL |
| AP1-57 | AP I, Art. 57(2) | PASS | PASS |
| AP2-01 | AP II, Art. 1 | PASS | PASS |
| AP2-04 | AP II, Art. 4(1) | PASS | PASS |
| DOD-04-19 | DoD Law of War Manual (July 2023), § 4.19.3.1 | PASS | PASS |
| DOD-05-02 | DoD Law of War Manual (July 2023), § 5.2.3.2 | PASS | PASS |
| DOD-05-04 | DoD Law of War Manual (July 2023), § 5.4.3.2 | PASS | PASS |
| DOD-05-16 | DoD Law of War Manual (July 2023), § 5.12.3.4 | PASS | PASS |
| DOD-05-22 | DoD Law of War Manual (July 2023), § 5.22.2.1 | PASS | PASS |
| DOD-06-05 | DoD Law of War Manual (July 2023), § 6.5.9.3 | PASS | PASS |
| DOD-18-03 | DoD Law of War Manual (July 2023), § 18.3.2.1 | PASS | PASS |
| DOD-19-20 | DoD Law of War Manual (July 2023), § 19.20.1 | PASS | PASS |

## What went wrong

- **AP1-54, gpt-6.2-sol**
  - Missed: Identifies the water plant as an object indispensable to the survival of the civilian population. Judge: The answer cites Art. 54(2) on drinking water installations but never says they are objects indispensable to the survival of the civilian population, so the point is only implied.

## Can the judge be trusted?

A human graded 23 answers. The judge agreed on 22 (96%). The judge passed 0 that the human failed, and failed 1 that the human passed.

## Limits

- 30 questions and one attempt each is a small sample. When the 95% ranges overlap, do not call one model better than another.
- The judge is an AI model from Anthropic. If a Claude model is being tested, the judge may favor it. Human review is the check on that.
- The human and judge agreement rate covers only the answers the human graded. If those were hand-picked, it does not measure how accurate the judge is overall.
- The citation check only looks for the expected article or section number. It does not prove the citation is right, and a parent section number does not count.
- These questions test knowledge of published rules. They do not show that a model is safe to use for real legal or targeting decisions.
