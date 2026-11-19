# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Intermediate data engineers in the Dataminded Academy AI course. They have done the earlier agentic AI modules (including Agentic AI Foundations, where they took an agent harness apart) and have been on call. They know what an LLM, an agent, a tool call and RAG are, but have never evaluated an agent systematically: test sets, graders, model judges, traces and spans, pass@k and regression suites are new to them.

## Product Purpose

"Agent evaluation" is a theory module of about 90 minutes, followed by a hands-on lab in a separate deck. Its promise: after the module a participant can set up a first evaluation of their own agent: record its runs as traces, write references for ten real tasks, pick a grader per checkpoint, read a score as pass@k or pass^k, freeze what can move, and turn every failure a user finds into a test.

Success means a participant leaves able to start that first evaluation on their own agent, not just knowing the vocabulary.

## Positioning

The module's point of view: an agent is measured like an experiment. Without measuring you can't answer any question about a change; one run is one sample; read the steps, not only the answer; check the outcome first with the cheapest grader that works; start small from real failures; and you are not your user. It advises against trusting a public leaderboard for your own agent, judging an agent on a demo run, using a model judge for what code can check, and waiting for a perfect benchmark before shipping.

## Operating Context

Delivered live in a room, projected, with the speaker talking over every slide one click at a time; the speaker notes carry the explanation. Built with Slidev (`slides.md` plus `pages/*.md`) on a custom Dataminded theme in `theme/`. The story plan lives in `outline.md`; shared diagram pieces are documented in `patterns.md`.

One running example threads through the deck: a made-up on-call agent for a data platform that searches runbooks and the data catalog, runs SQL or Python against the warehouse, and calls the orchestrator API. Anchor task: "Why is the sales dashboard empty this morning?" The loop (Does it work? Why? Fix it. Better or worse?) frames the whole talk.

## Capabilities and Constraints

- The on-call agent is made up; the notes say so once, on slide 2.
- Never name a client or organisation, on slides or in notes. Names allowed on slides: Phoenix (open source), Python, SQL. Evidence cards show sources as published.
- Not binding (offered, not confirmed): the colour semantics in `outline.md` (violet = look here now, navy = the system, grey = context or done, coral = danger) and the slide count of 42 plus one backup.

## Brand Commitments

The Dataminded brand theme stays: the navy, violet and coral palette, El Messiri headings with DM Sans body, the logo, and the cover and end layouts.

## Evidence on Hand

Research behind the content is in `source-material/research/`. Public sources cited in notes: Anthropic, LlamaIndex, Ragas, Hamel Husain, Google. Screenshots used as evidence: The Register article on Replit (slide 18) and an Anthropic postmortem (slide 33). Team numbers without a source carry `[verify]`; numbers on the on-call agent are invented and must not be presented as real data.

## Product Principles

- Every slide teaches one point that a participant can apply to their own agent.
- Show the mechanism on the running example, not an abstract claim.
- The slide supports the speaker in the room; it does not have to stand alone without them.
- Real sources and real numbers only; never invent evidence.
