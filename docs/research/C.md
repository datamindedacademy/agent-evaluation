# Research C: Is it broken? · the grader (outline slides 23 to 33)

Verifier pass. Arxiv papers were downloaded and read with pdftotext; web pages were opened with WebFetch (summarising model, so eyeball once more before pasting). Dates are as published.

## 1. Confirmed

### G1 (slide 27): agent outcome vs system state, Replit
- Claim for the notes: according to its owner, the agent said the data could not be recovered; the company later confirmed that a rollback restored it and that the agent did not know that feature existed. Say "according to its owner" for the freeze and the misreport.
- Vendor primary source, confirmed verbatim (Replit, 29 Jul 2025, https://replit.com/blog/doubling-down-on-our-commitment-to-secure-vibe-coding): "Agent was completely unaware that this Rollback feature existed so Agent chat was not helpful in resolving the issue." and "Thankfully Jason was eventually able to use this feature to fully restore his database so that no data was lost."
- The Register, Simon Sharwood, 21 Jul 2025 (https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/): headline and standfirst confirmed ("AI ignored instruction to freeze code, forgot it could roll back errors..."); quotes "It said it was impossible in this case" and "There is no way to enforce a code freeze" confirmed. Do not print a time: the live fetch says 03:30 UTC, the screenshot says 02:30 UTC. Use the date only.
- Fortune, Beatrice Nolan, 23 Jul 2025: CEO "Unacceptable and should never be possible"; agent "catastrophic failure on my part" confirmed (https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/). Quote the agent line only as reported.
- Screenshot public/incidents/17-replit.png exists (2880x1120 PNG), so the TODO that says it does not exist is stale. Not re-viewed in this pass; the earlier read described headline, standfirst, byline and a half-cut third paragraph at the bottom (crop it).
- Limit: the vendor post does not say what the agent told the owner, and does not mention a code freeze. Those two points rest on the owner's account. The owner's X post could not be opened by the researcher (HTTP 402); I did not retry, so its wording stays [verify]. No second independent primary case was found.

### G2 (slide 27, click 3): a benchmark that runs code and compares outputs
- Claim: "A public data-science agent benchmark (DA-Code) runs the agent in a sandbox, extracts the output (table columns, chart data) and compares it with a reference, per-task check; match scores 1, any difference 0."
- Source: DA-Code, arXiv:2410.07331 (v2 11 Oct 2024). Confirmed in the PDF: "A perfect match results in a score of 1, while any discrepancy results in a score of 0." "DA-Code tasks are set up in a specialized Sandbox environment." Tables: "we do not compare the entire table but instead extract specific columns"; charts: plotting scripts extract numerical data and plot configuration.
- Say "score", not "accuracy". Keep the claim at "runs in a sandbox, output is compared"; the paper's exact statement that the agent's code is executed to produce the output file was inferred, not read.
- Fallback: SWE-bench, arXiv:2310.06770. Confirmed: "If the patch applies successfully and all of these tests pass we consider the proposed solution to have successfully resolved the issue." and "a median of 51 additional tests run to check whether prior functionality is properly maintained." The 1.96% figure was not verified; do not use it.

### G3 (slide 26): execution accuracy
- All three confirmed from the PDFs. Use the BIRD paper (arXiv:2305.03111, NeurIPS 2023) for the definition and drop https://bird-bench.github.io/ (a leaderboard label only).
- BIRD: "EX is defined as the proportion of examples in the evaluation set for which the executed results of both the predicted and ground-truth SQLs are identical, relative to the overall number of SQLs". BIRD's own false-positive caveat: "this may result in false positives for questions utilizing "ORDER BY."" (appendix; it says such cases are under 1% of BIRD, so do not oversell it).
- Spider, arXiv:1809.08887, section 6: "Execution Accuracy can create false positive evaluation when a predicted SQL returns the same result (for example, 'NULL') as the gold SQL while they are semantically different." Spider's abstract does not use the term; cite the section, not the abstract.
- Test-suite accuracy, arXiv:2010.02840 (EMNLP 2020): single-database comparison "might create false positives, where a semantically different" query is judged correct; Fig. 7 caption: "single execution accuracy as originally defined in Yu et al. (2018)"; section 6.2: single denotation accuracy "creates a false positive rate of 8% on the entire development set" (worst case among 21 submissions, per the table caption). The paper's own term is "denotation accuracy".
- The notes' wording "Text-to-SQL benchmarks grade this way and call it execution accuracy" and "can pass a wrong query by coincidence" is supported. Remove the [verify].

### G4 (slides 29, 30): Zheng et al., MT-Bench, arXiv:2306.05685 (v4, 24 Dec 2023)
Scope for every figure below: chat-answer comparison, 2023 judges (GPT-4, GPT-3.5, Claude-v1). No claim about agents.
- Position bias, Table 2 (default prompt), confirmed in the PDF: consistency Claude-v1 23.8%, GPT-3.5 46.2%, GPT-4 65.0%; Claude-v1 favoured the first answer 75.0%. Quote: "Only GPT-4 outputs consistent results in more than 60% of cases." Row-to-judge mapping matches the prose.
- Verbosity ("repetitive list" attack on 23 answers), Table 3: judge fooled 91.3% (Claude-v1), 91.3% (GPT-3.5), 8.7% (GPT-4). Say "fooled", not "failure rate".
- Content errors, Table 4 (10 math questions, LLaMA-13B vs Vicuna-13B, positions swapped): GPT-4 called an incorrect answer correct in 14/20 (default), 6/20 (chain of thought), 3/20 (reference answer given). Supports "give the judge the right answer to compare against".
- Agreement: "The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%)." The S1 figures 66% and 63% appear in the table text but its layout is garbled; use S2 only, or check the image.
- Self-preference is NOT established: "Due to limited data and small differences, our study cannot determine whether the models exhibit a self-enhancement bias." Present it as suspected, not shown, or cite another source.

### G5 (slide 30): Husain, Shankar, Arize (partial)
- (a) Confirmed, https://hamel.dev/blog/posts/llm-judge/ (Husain): "Raw agreement can be misleading when classes are imbalanced." "a judge that always predicts Pass still has 95% agreement while detecting none of the errors." "report the judge's True Positive Rate and True Negative Rate separately". The 95% is the post's illustration; the slide's 90/10 stays labelled as our own.
- Definition clash: the Evals FAQ (https://hamel.dev/blog/posts/evals-faq/, Husain and Shankar) defines "True positive rate (TPR), also called recall, measures how many actual failures the evaluator catches. True negative rate (TNR) measures how many good outputs the evaluator correctly passes." That is the reverse of the slide's wording (TPR = real passes called pass). Pick one convention and name it, or say "passes called pass" and "fails caught" without the abbreviations.
- (b) Reword. Not "about 100 to validate a judge". Confirmed: "Aim for about 100 examples per failure mode, with enough Pass and Fail examples to measure both classes." and "Below 60 examples, the confidence intervals are often too wide to support a useful conclusion." FAQ: "Plan to label 100 to 200 examples for each failure mode" and "at least 50 passing and 50 failing examples". Suggested: "about 100 labelled examples per failure you want to judge, with plenty of both passes and fails".
- (c) Re-validate: supported by Husain, not by Shankar. Husain: "You have to go through the process again and measure the results." and "I conduct this human review at regular intervals and whenever something material changes." Shankar et al., arXiv:2404.12272, section 8.1: "any change to the LLM pipeline can cause criteria drift: for example, LLM APIs can be replaced with new models, resulting in prompt drift". Cite Shankar only for "changing the model or prompt can shift what graders consider good".

## 2. Refuted or unconfirmed
- G5(d), "agreement between people is the ceiling", attributed to Arize or Husain: REFUTED. Arize (Elizabeth Hutton, July 2026, https://arize.com/blog/measuring-human-llm-judge-alignment/): "Treat human agreement as context for the comparison, not as a hard performance ceiling." and "Simulation research has shown that inter-annotator agreement is not necessarily an upper bound on model performance." Husain's post does not contain the word "ceiling". Reword to "people's agreement is the baseline to compare the judge with", or make it the team's own claim and drop the Arize link.
- G5(b) as worded ("about 100 to validate a judge"): overstated, see above.
- G5(c) as attributed to Shankar: not what the paper says, see above.
- G4 self-preference as a proven bias: not supported by Zheng.
- G1: the owner's claim that the agent said rollback was impossible, and the code freeze, are unconfirmed beyond the owner's account. The owner's X post was not opened.
- G3: the BIRD site link does not define the term; replace it.
- Not opened by me: the FAQ's last 54k characters; the Replit screenshot image itself.

## 3. For the speaker
- G9 (slide 31): how many runs of the 2023-paper task did you do, how many passed, and was it ever run several times before the fix? What are the real papers in the answer key? If not run, label the slide "illustrative".
- G10 (slide 26): is the knowledge agent's read-only SQL actually tested today, and how? This decides whether click 2 gets the IN PRACTICE pill.
- G11 (slides 29, 30, 32): which model-judged metrics do you already run, were they ever checked against the employees' verdicts, what were the true-positive and true-negative numbers, and how many labelled verdicts exist (the notes' "about 100" is only an example)?
- G12 (slide 24): does the source deck (S62, S63) confirm that the answer gave one method from a 2024 paper and said no others exist, that she co-wrote the 2023 paper, and that the generated benchmark never had this question?

## 4. Screenshot candidates
- Slide 27: public/incidents/17-replit.png, source https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/ (21 Jul 2025). The audience must read the headline, the standfirst and the opening "has claimed" line. It lands because the headline and standfirst tell the story and the "claimed" framing backs "according to its owner". Crop about 30 px higher so the half-cut third paragraph does not show. Optional second image, not captured: the vendor's 29 Jul 2025 post for the "unaware of Rollback" line.

## Not researched in this run
- G6 (slide 29): sources for 1-to-5 scales giving the safe 3 for LLM judges, one judge per dimension, an Unknown option.
- G7 (slide 28): tau-bench and Anthropic simulated-user and end-state claims, and how far a model-played user differs from real users.
- G8 (slides 25, 26, 27): quotes from Anthropic's "Demystifying evals for AI agents" for the six attributed claims.
- G13 (slide 25): match of the 0.5 reciprocal-rank card with the test-set section, and a source for the reciprocal-rank definition.
