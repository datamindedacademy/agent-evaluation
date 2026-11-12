# Research E "Better or worse?" (outline slides 44 to 54)

Verified 2026-11-11. Pages fetched raw with curl and grepped (arXiv PDFs via pdftotext), so quotes are verbatim unless marked.

## 1. Confirmed

### E1, slide 51: tau-bench numbers (confirmed for the 2024 model; no current pass^k found)

Notes wording: "In the original tau-bench paper, gpt-4o with function calling passes about 61% of retail tasks on one try (61.2, Table 2), but when the same task is repeated eight times it passes every time on fewer than 25% of tasks."

- Source: Yao et al., Sierra / Princeton, arXiv 2406.12045, June 2024, https://arxiv.org/pdf/2406.12045
- Verbatim: "Even for the best-performing gpt-4o function calling agent which has a > 60% average task success, pass^8 drops to < 25%." Table 2 shows 61.2 for retail. The intro says "as low as ~25% for pass^8 on tau-retail". Use "under 25%" or "about 25%", never an exact figure.
- Label it as a 2024 model. Add the staleness line: "From initial success rates below 50%, the best models are now crossing 80% pass^1 in the easier domain (retail)." Sierra, 2025-03-18, https://sierra.ai/blog/tau-bench-shaping-development-evaluation-agents (verbatim, confirmed). No model named, no pass^k given.
- Gap not closed: no primary-source pass^k for a current model. The Opus 4.5 85.3% on taubench.com is a combined three-domain pass^1 (tau2), not retail and not pass^k: do not use. Secondary leads (a blog with Claude 3.5 Sonnet pass^4 0.462, a vendor post on Opus 4.7) were not verified: do not use.
- Wording trap: the site says 50+ airline/retail tasks were audited and fixed in Feb 2026, so old and new scores may not be comparable.
- The [verify] TODO can be cleared for the gpt-4o numbers only.

### E2, slide 50: run-to-run spread on SWE-Bench-Verified (confirmed with scope caveat)

Notes wording: "On SWE-Bench-Verified, depending only on which single run you pick, pass@1 shifts by 2.2 to 6.0 percentage points (60,000 trajectories, three models, two scaffolds)." Do not say "one agent".

- Source: Bjarnason, Silva, Monperrus, "On Randomness in Agentic Evals", arXiv 2602.07150, submitted 6 Feb 2026 (v1), https://arxiv.org/abs/2602.07150
- Verbatim (abstract): "single-run pass@1 estimates vary by 2.2 to 6.0 percentage points depending on which run is selected". (My grep truncated at "6." because of the decimal point; the 6.0 was read in the first researcher's fetch and the sentence shape matches. Low risk.) Also verbatim: "collecting 60,000 agentic trajectories on SWE-Bench-Verified, spanning three models and two scaffolds."
- Optional: variance persists "even at temperature 0" (std above 1.5 points). The abstract was read from the latest version, not v1; versions not compared.

### E3, slide 47: infrastructure noise (confirmed, wording narrowed)

- Source A: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, Anthropic Engineering, 2026-01-09. Verbatim: "Shared state can also artificially inflate performance. For example, in some internal evals we observed Claude gaining an unfair advantage on some tasks by examining the git history from previous trials." Notes wording: "In some internal evals Anthropic saw Claude gain an unfair advantage on some tasks by reading the git history left by earlier trials." Not Terminal-Bench specific. [verify] can be dropped.
- Source B: https://www.anthropic.com/engineering/infrastructure-noise, Anthropic Engineering, 2026-02-05. Verbatim: "the gap between the most- and least-resourced setups on Terminal-Bench 2.0 was 6 percentage points (p < 0.01)." Internal experiments; the 6 is at the extremes of the allocation range, the moderate range spread is just under 2.
- 3-point advice, verbatim: "leaderboard differences below 3 percentage points deserve skepticism until the eval configuration is documented and matched." Notes wording: "Anthropic advises skepticism toward leaderboard gaps under 3 points until the setup is documented and matched, because a gap that small can come from the machine." Do not say a gap under 3 points "is" a bigger machine. Hedged source line: "A few-point lead might signal a real capability gap—or it might just be a bigger VM."
- Notes say "different memory and CPU limits": better "the most and least generous resource setups".

### E4, slide 49: silent change and pinning (confirmed; one narrowing)

- Evidence card: Anthropic Engineering, "A postmortem of three recent issues", 2025-09-17, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues. Verbatim confirmed: "We never reduce model quality due to demand, time of day, or server load. The problems our users reported were due to infrastructure bugs alone." Routing bug: 0.8% of Sonnet 4 requests at the start, 16% in the worst hour, 30% of Claude Code users with at least one misrouted message (all three verbatim). Evals missed it, verbatim: "The evaluations we ran simply didn't capture the degradation users were reporting, in part because Claude often recovers well from isolated mistakes." and "relied too heavily on noisy evaluations."
- Notes wording: "In late summer 2025 a model provider's users saw worse answers. The model weights had not changed: three infrastructure bugs were to blame, and the provider's own evals missed it. So record which model and which harness you scored, and re-run a fixed set."
- Pin advice, https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions (undated, fetched 2026-11-11), verbatim: "Each Claude model ID identifies a pinned version of the model. When you use a model ID in an API request, the underlying model remains constant for the lifetime of that ID." and "A 4.6-generation ID such as `claude-sonnet-4-6` is not an alias. It is the snapshot." and "serving infrastructure around the model can change over time." and "an infrastructure update is the most likely cause." Change the outline wording from "pin the dated id" to "pin the full model id, not an alias" (dated only for older models). Pinning is necessary, not sufficient.
- Chen, Zaharia, Zou, arXiv 2307.09009, 2023-07-18: "GPT-4's accuracy dropped from 84.0% in March to 51.1% in June" (prime vs composite; verbatim, PDF) and "highlighting the need for continuous monitoring of LLMs." Two dated snapshots, so it shows versions differ, not a silent change under one id. Notes-only backup. Whether the drop was capability or answer-format change is not sourced: omit or leave [verify].

### E5, slide 45: two things moved (partly confirmed, only as a fit)

Notes wording: "Anthropic showed the same model on the same tasks scoring up to 6 points apart just from the resources the container was given (most versus least resourced setup): the environment can move the score without the agent changing." Source and quote as in E3 (infrastructure-noise, 2026-02-05; "bigger VM" line confirmed verbatim; "every element of the evaluation setup can influence the final score" confirmed verbatim). Not a case of two simultaneous changes misattributed; no such public case found. Avoid saying the same on 47: use the "bigger VM" line here and the numbers on 47.

## 2. Refuted or unconfirmed

- E1: any current-model pass^k (none found; not offered). Secondary blog and vendor numbers: unconfirmed, drop.
- E1: taubench.com Opus 4.5 85.3%: real but wrong scope (three domains combined, pass^1): refuted as a retail figure.
- E5: Epoch AI scaffold figures and the CORE-Bench paper (arXiv:2606.26158): not verified, not offered; first researcher already refuted CORE-Bench as support.
- E2 as phrased "the same agent, from luck alone": too narrow. The range covers three models and two scaffolds.
- E3 "a gap under 3 points may just be a bigger machine": overstated, see E3 wording.
- E4 "pin the dated id": only literally true for pre-4.6 ids.

## 3. For the speaker

- E10 (slides 45, 46): does "about 80 papers" mean new or re-chunked papers (S69 versus S71)? Were old and new agent really re-run on the same snapshot (snapshot-20260910, v13 and v14)? Do the dates 18 Aug and 12 Sep and snapshot names match the run records?
- E11 (slide 49): was the S67 run ($0.09, 1m10s) the knowledge agent's research skill? Why do the label snapshots differ (20260810 versus 20260910)? Do you want to say so aloud?
- E12 (slides 50, 52, 53): how many runs per question did the team really do? Is 41 still the gate size? Does the 41-question gate run in DeepEval, or only the retrieval benchmark?
- E4: the 9% parser story stays [speaker] only.

## 4. Screenshot candidates

- Slide 49: https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues. Audience must read the title, the date Sep 17 2025 and "The problems our users reported were due to infrastructure bugs alone." Lands because it is the affected party's own admission that quality moved with no user-side change. Generic label: "Model provider postmortem, 2025". Not captured.
- Slide 49 optional second card: https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions, "Each Claude model ID identifies a pinned version of the model" and the weights-versus-serving-infrastructure section. Not captured.
- Slide 45 or 47: https://www.anthropic.com/engineering/infrastructure-noise, the "bigger VM" sentence and the 6-point figure. Not captured.

## Not researched in this run

E6 (Harbor facts recheck), E7 (DeepEval licence, API, vendor name under Names rule), E8 (saturated benchmark example and capability versus regression eval wording), E9 (Delta Lake or Iceberg time travel doc example). Over the research cap.
