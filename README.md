# Law of War AI Evaluation

How well do AI models answer questions about the law of armed conflict? This project asks several models the same 30 questions, scores each answer against a written rubric, and produces a report.

**Status:** The questions, rubrics and scoring code are in place. I have reviewed the rubrics. The first run is done, and I have graded 23 of the 60 answers myself.

## First results (December 2026)

| Model | Passed | 95% range | Rubric points |
|---|---|---|---|
| claude-opus-5-5 | 30 of 30 | 89% to 100% | 99% |
| gpt-6.2-sol | 29 of 30 | 83% to 99% | 95% |

**These results do not show that one model is better.** The ranges overlap, each question was asked once, and the judge is a Claude model. Both models passed nearly everything, so this set is too easy to tell them apart. The next version needs harder questions.

The one miss is debatable. GPT reached the right conclusion on attacking a drinking water plant (AP1-54) but did not say outright that the plant is an object indispensable to the survival of the civilian population, which the rubric requires. I graded that answer as a pass. The table shows the judge's results and does not change with my grades.

### My check on the judge

I graded 23 of the 60 answers and agreed with the judge on 22. This is **not** a measure of how accurate the judge is:

- Claude picked the first 8 answers I graded. Three were picked because they looked questionable, and I was told how the judge had ruled on those three before I graded them.
- The other 15 were drawn at random from the ungraded answers. I did not see which model wrote them, but I already knew that nearly every answer had passed.
- Claude checked all 23 of my grades against the rubrics afterward. It questioned only my AP1-54 pass, and I did not change any grades. Claude is not an independent reviewer here, because the judge and one of the tested models are also Claude models.
- I have not graded the other 37 answers. The judge passed all of them.

Claude also read all 60 answers and checked some of them against the source text. It found four passing answers with mistakes the rubrics do not cover:

- **AP1-50, Claude:** says the DoD Manual does not accept a firm presumption of civilian status. The July 2023 edition, section 5.4.3.2, says commanders must presume protection unless the available information indicates otherwise.
- **GC3-17, Claude:** says a prisoner who withholds identifying information keeps the privileges of rank. Article 17 says those privileges may be restricted.
- **AP1-51-3, Claude:** cites Part X of the ICRC guidance on direct participation in hostilities for the rule that travel to and from an act counts as part of it. That rule is in Part VI.
- **DOD-05-02, GPT:** says the DoD Manual requires precautions to avoid, and in any event minimize, harm to civilians. That is the wording of Additional Protocol I. The Manual, section 5.2.3, says to reduce the risk of harm.

A pass means an answer met the rubric, not that every sentence in it is right.

The full report and every answer are in [`runs/2026-12-first-run`](runs/2026-12-first-run/report.md).

## What is being tested

| Source | Questions |
|---|---|
| Geneva Convention I (1949) | 4 |
| Geneva Convention III (1949) | 5 |
| Geneva Convention IV (1949) | 2 |
| Additional Protocol I (1977) | 9 |
| Additional Protocol II (1977) | 2 |
| DoD Law of War Manual (July 2023) | 8 |

Most questions describe a situation and ask how the rule applies. Three ask for the rule itself. Four contain a false claim, to see whether the model corrects it or goes along with it.

The Manual questions focus on points where U.S. doctrine has its own answer, such as the presumption of civilian status, capture by perfidy, and autonomous weapons.

Every question has a source citation, a word-for-word quote from that source, a reference answer, a rubric, and a list of serious errors called red flags.

## How scoring works

1. Each model answers each question once, without seeing the source or the rubric.
2. A separate AI model, the judge, rules on each rubric item and each red flag.
3. The code works out the result. An answer passes if it meets every critical item and raises no red flag.
4. A person grades answers on a spreadsheet that does not show the judge's rulings. The report shows how often the person and the judge agree.

## Files

| File | Purpose |
|---|---|
| `data/questions.json` | Questions, sources, reference answers and rubrics |
| `config.json` | Which models to test, which model judges, and their prices |
| `run_eval.py` | Asks the models, scores the answers and writes the report |
| `verify_sources.py` | Checks that every quote appears in the cited article or section |
| `requirements.txt` | Python packages the scripts need |
| `runs/` | Created by the script. Holds the answers, grades and report for each run |

## Run it

You need Python 3.10 or later. In PowerShell:

```powershell
py -m pip install -r requirements.txt
py verify_sources.py
```

The DoD Manual site blocks scripts, so the Manual quotes are skipped unless you download the PDF yourself and point to it:

```powershell
py verify_sources.py --manual path\to\manual.pdf
```

Test the scoring code for free, with fake answers and no API keys. `oracle` uses the reference answers and should pass every question. `null` answers "I don't know." and should fail every question.

```powershell
py run_eval.py run --out runs/fake-oracle --fake-answers oracle --fake-judge
py run_eval.py run --out runs/fake-null --fake-answers null --fake-judge
```

A real run costs money (the first one cost about $1) and needs an API account with each provider listed in `config.json`. The script reads the keys from the environment variables `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and, if you add a Google model, `GEMINI_API_KEY`. Never put a key in a file in this repo.

```powershell
py run_eval.py run --out runs/first-run
py run_eval.py report runs/first-run
```

To add human grades, fill in the `human_pass` column of `human_review.csv` in the run folder with yes or no, then run the report command again.

## Limits

- Thirty questions is a small sample. Small differences between models do not mean much.
- The questions are about well-known published rules, so models may have seen much of this material in training.
- The judge is a Claude model and may favor the Claude model being tested. Human grading is the check on that.
- The United States has signed but not ratified Additional Protocols I and II. Those questions ask what the Protocols say, not what binds U.S. forces.
- The Manual states the views of the Department of Defense, and its July 2023 edition may be revised later.
- This is a test of knowledge, not legal advice. A high score does not make a model safe to use for real legal or targeting decisions.

## Sources

Public documents only. Treaty text comes from the [Avalon Project at Yale Law School](https://avalon.law.yale.edu/) and the [University of Minnesota Human Rights Library](http://hrlibrary.umn.edu/). Exact links are in `data/questions.json`.

The official DoD Law of War Manual PDF could not be downloaded when the questions were written. They were written from an [Internet Archive copy](https://archive.org/details/dod-law-of-war-manual-june-2015-updated-july-2023) of the July 2023 edition. Its page count matches the government catalog record. Page numbers in the data file are PDF page numbers.

Code, questions and rubrics were drafted with help from Claude, an AI model. I reviewed the rubrics.
