---
layout: default
tag: 'Intro'
outline: 4
clicks: 5
---

# Reads today, acts tomorrow

<!--
The second reason to change an agent: we want it to do more.

[click] Today it reads. It searches documents and queries data, with read-only SQL. [speaker: confirm it still only reads today, read-only SQL included] Think of a librarian: she fetches whatever you ask for, but she can't rewrite the books. But the team doesn't want it to stay a librarian.

[click] Next, what if it acts? An employee says "share this report with my team", and the agent calls the document system to do it. Now it changes something outside itself. A librarian who can also hand out copies of the books. That grey WHAT IF tag means a stage this agent doesn't have yet; you'll see it as a pill in the corner from now on. We borrow it to show what reading alone can't.

[click] Later, what if it runs code? Employees want reports on the data, so the agent writes a Python script and runs it. A librarian who can also build you a new shelf.

[click] Underneath, one plain question: what can it change? Reading changes nothing. Acting changes what its tools allow. Code changes whatever the code can reach.

[click] And that decides where you look at the end. When it reads, you check the answer and its sources. When it acts, you check the document system, not its words. When it runs code, you run the code and check the numbers. Each new stage is a new feature, shipped to an agent 6,000 people already rely on. Tests that check an answer say nothing about a sharing list: a new stage needs new checks, and every old one must still pass. So two reasons to change it: something's wrong, or something new. What does every change go through?
-->

<DmAgents :rows="2" />
