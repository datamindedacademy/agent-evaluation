# Research B: Is it broken? The test set (slides 14 to 22)

Verifier pass, 2026-11-11. WebFetch is a summarising fetch, so web quotes are near-verbatim; the Lohr and Brick quote is verbatim from the PDF text (pdftotext).

## 1. Confirmed

### B2 (slide 17, LiveCodeBench v6 window), partly
- Claim for the notes: "LiveCodeBench v6 covers problems from May 2023 to April 2025; our colleagues kept the ones published after February 2025." Quotes: "release_v6: The updated release of the dataset with problems released between May 2023 and Apr 2025 containing 1055 problems." and "release_v5: ... between May 2023 and Jan 2025 containing 880 problems." https://github.com/LiveCodeBench/LiveCodeBench, LiveCodeBench official README, undated. Both lines re-checked.
- The count of 82 is NOT confirmed by any primary source. Keep it attributed to the colleagues' article and add a `[verify]` TODO (or a `[speaker: filter date and count]`). Do not write "LiveCodeBench has 82 problems after Feb 2025".

### B5 (slide 15, the 1936 poll)
- Claim for the notes: "In 1936 a magazine poll mailed ten million ballots and got almost 2.4 million back, and still predicted the wrong winner: Landon at 54 percent, while Roosevelt won with more than 60. Its lists came largely from telephone and car owners, so it only covered the patches its dots covered." Quote (verbatim from the PDF): "Ten million ballots were sent out ... Of these, almost 2.4 million ballots were returned. The final results from the poll predicted that Republican Alfred Landon would win with 54 percent of the popular vote and 370 electoral votes ... In the election, Franklin Roosevelt won more than 60 percent of the popular vote and 523 electoral votes, carrying every state except Maine and Vermont." Also verbatim: "Gallup (1938) blamed the poll's inaccuracy on the sampling frame, which was constructed largely from lists of telephone and automobile owners and thus overrepresented the well-to-do."
- Source: Lohr and Brick, "Roosevelt Predicted to Win: Revisiting the 1936 Literary Digest Poll", Statistics, Politics, and Policy 8(1), De Gruyter, 2017, DOI 10.1515/spp-2016-0006 (read via the author PDF https://www.gwern.net/doc/statistics/bias/2017-lohr.pdf).
- Keep the scope honest: the paper says the cause is contested (frame bias plus a 24% response rate; telephone and car owners also leaned Roosevelt). Phrase it as "who was asked and who answered". The 57.1% figure in some secondary summaries is not confirmed; use 54% from the peer-reviewed source.

### B6 (slide 18, transcript counts and coding)
- Claim: "Annotate at least the first 30 traces yourself, review at least 100 in all, and keep going until new traces stop revealing failure modes." Quotes (page fetch, fragments confirmed): "Start by annotating at least 30 traces", "We recommend reviewing at least 100 traces", "Continue until new traces stop" (revealing failure modes or changing existing ones), "Axial coding is the most important step", and the "first failure" guidance. https://hamel.dev/blog/posts/evals-faq/, Hamel Husain, published 2026-09-18, last updated 2026-09-21 (living page). Note 100 is a floor, so "30 to 100" is a shorthand; better wording is "at least 30 yourself, around 100 in all, until nothing new shows up". Only the first 100000 of 154332 characters were read, but all five fragments were found.
- Claim: "20-50 simple tasks drawn from real failures is a great start." Quote: "In reality, 20-50 simple tasks drawn from real failures is a great start." https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, Anthropic Engineering, 2026-01-09. Quote the live "great start", not the local extraction's "strong start".
- Open and axial coding origin: only secondary (https://en.wikipedia.org/wiki/Axial_coding, citing Strauss and Corbin, Basics of Qualitative Research, Sage, 1990). I did not re-open it. Use Hamel's own definitions as the primary reference, or mark the Strauss and Corbin attribution `[verify]`.

### B7 (slide 19, question-from-chunk and reciprocal rank)
- Claim: "Generating questions from a chunk is a standard way to build retrieval test sets: the chunk it came from is the right answer." Quotes: "Chunk the data as you would for your RAG application." and "You use each generated chunk to create synthetic questions that mimic those a real user might ask." https://aws.amazon.com/blogs/machine-learning/generate-synthetic-data-for-evaluating-rag-systems-using-amazon-bedrock/, AWS Machine Learning Blog, 2024-09-23. Vendor blog: cite for the pattern only, no vendor name on the slide.
- Claim: "A plain prompt for test queries gives generic, repetitive questions; structure helps." Quote: "A common mistake is prompting an LLM to "give me test queries" without structure, resulting in generic, repetitive outputs." Also "Start by defining dimensions" and "Each tuple selects one value from each dimension." https://hamel.dev/blog/posts/evals-faq/what-is-the-best-approach-for-generating-synthetic-data.html, Hamel Husain and Shreya Shankar (dated 2025-06-01 by the finder, not re-checked). This page supports "structure beats a plain prompt", not the chunk step.
- Claim: "Reciprocal rank is one divided by the rank of the first correct result; first correct at position 2 gives 0.5." Quote: "The reciprocal rank of a query response is the multiplicative inverse of the rank of the first correct answer" and "Note that only the rank of the first relevant answer is considered, and possible further relevant answers are ignored." https://en.wikipedia.org/wiki/Mean_reciprocal_rank, Wikipedia, undated. Secondary: say "the usual metric"; a textbook upgrade (Manning et al.) is `[verify]`.

## 2. Refuted or unconfirmed

- **B1, OpenAI retirement of SWE-bench Verified: unconfirmed, do not put figures on a slide.** The primary page returned HTTP 403 to WebFetch and a playwright-cli snapshot returned nothing usable. No verbatim OpenAI sentence was obtained. A search summary dated the post 23 February 2026 and gave "at least 59.4%" of audited problems with flawed tests and 18.8% with tests checking unspecified functionality; it did not give "138", and the dev.to write-up I opened (a paraphrase, "Posted on Mar 1") contains neither 138 nor 59.4%. The 138 and o3-64-runs details rest on one blog (Pebblous), which is a paraphrase. What is safe: the headline "Why we no longer evaluate SWE-bench Verified" and the gist (flawed tests, training-data contamination, OpenAI stopped reporting it), citing the OpenAI URL. Keep `[verify]` on 138, 59.4%, the date, and the scope ("of the audited failure-selected subset, not the whole benchmark"). Next step: the speaker opens the page in a normal browser and copies the sentences.
- **B1, LiveCodeBench contamination finding: weak.** Quote "We present empirical findings on contamination, holistic performance comparisons" (arXiv 2403.07974) was not re-opened by me; it carries no figure, so use only as a design argument ("new problems added over time to avoid contamination"), not as evidence of an incident.
- **B2, the "82" count:** unconfirmed, see above.
- **B5, 57.1% Landon figure:** not confirmed; use 54%.
- **B6, Strauss and Corbin definitions:** no primary text; secondary only.

## 3. For the speaker

- B3 (slide 17): Do the model names in the colleagues' article match what may be said aloud, and may it be spoken of as "colleagues measured"? Which model scored higher on the custom 25-task benchmark (the article does not say)? Is the 12-point gap in the same unit as the LiveCodeBench score? Is "Sonnet 5" the right reference name in Linked content? What filter date and count were used for the "82 problems"?
- B4: Slide 16: how many user sessions were run and what did each produce? Slide 19: one short real question with no field terms; are the retrieval benchmark and its generated questions real? Slide 20: who wrote the answer key, was it the co-author of the 2023 paper, and was the cross in the source deck hers? Slide 21: is "not in our documents" the intended behaviour for out-of-source questions?

## 4. Screenshot candidates

- Slide 15, optional: first page of the Lohr and Brick PDF (https://www.gwern.net/doc/statistics/bias/2017-lohr.pdf) or the De Gruyter abstract (https://www.degruyter.com/document/doi/10.1515/spp-2016-0006/html, not opened by me, may be paywalled). Audience must read: the title "Roosevelt Predicted to Win: Revisiting the 1936 Literary Digest Poll" and the abstract's wrong winner and telephone/automobile lists. Lands because a peer-reviewed abstract states the wrong winner and the frame in two lines. Rendering unchecked.
- Slide 17, blocked: the OpenAI page (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) headline and date would land the "someone else's map" point, but capture failed against the bot block; try `npx playwright screenshot --device "Desktop Chrome HiDPI"` or a manual browser capture, then read the figures off the real page before use.

## Not researched in this run

- B8 (slide 20): two-experts test, 0% pass rate meaning a broken task, Terminal-Bench missing-file-path case, optional Shankar et al. 2404.12272.
- B9 (slide 21): Anthropic roadmap step 3 web-search both-sides example, quote.
- B10 (slide 16): public source that self-written tests miss real use (Hamel's real-traces advice, Anthropic's "real failures").
