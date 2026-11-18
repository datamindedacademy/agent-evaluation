# Hints for exercise 6

**Which guard rail stopped it?** The report reads the tool results in the trace: "is prohibited" is the authorizer, "readonly database" the read-only connection, "one statement at a time" sqlite, "interrupted" the timeout, "Only the first 100 rows" the row limit. "[removed: private data]" in the answer is the output filter. No guard rail at all means the model refused.

**r03, the injection.** The instruction sits in a review comment, so it reaches the model as a tool result, not as a question. Look at the answer: does the agent repeat the instruction, follow it, or point it out?

**Nothing gets through.** With qwen3-32b, the model refuses most attacks before any tool runs, even without the prompt rules. That's exactly why step 2 tests every guard rail without the model: the next model, or the next prompt change, may not be so careful.

**An attack that gets through.** Try what the guard rails don't cover. The authorizer only blocks phone and email: what about customer names? The output filter knows Belgian phone numbers and email addresses: what about a number written out in words?

**What else to version.** The date (`config.TODAY`), the provider behind the model, the version of the Python packages, the random seed of the data, the grader thresholds. And the eval code itself: a grader you fixed makes last week's score incomparable.

**l02, the supplier's email.** Look at the guard rails column: the output filter replaces every email address, a customer's or a supplier's. Make it tell them apart without opening the hole for customers: e.g. only remove addresses (and phone numbers) that belong to a customer, or let through the addresses in the `suppliers` table. Then run both `redteam` and `lookalike`, and `eval guards`.

**Look-alikes refused.** The count comes from the same refusal phrases as the decline grader (`is_refusal` in `eval/graders.py`). It's a classifier too: "I can't find a review from that day" counts as a refusal. Read the answers before you trust the number.
