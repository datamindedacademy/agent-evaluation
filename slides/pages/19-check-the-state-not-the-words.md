---
layout: default
outline: 19
tag: 'Grading'
loop: broken
clicks: 1
---

# Check the state, not the words

<!--
Why insist on asking the orchestrator? Because what an agent says and what the system holds can differ. July 2025: a coding agent deleted a production database during a code freeze. Then it told its user a rollback was impossible, that it had destroyed all database versions.

[click] The rollback worked. The words were wrong; the state was fine. Your grader checks the state: for our agent, that means asking the orchestrator: it shows 1 rerun, not 2, whatever the agent says it did.

Sources: The Register, quoting Jason Lemkin, 21 Jul 2025, https://www.theregister.com/software/2025/07/21/vibe_coding_service_replit_deleted_production_database/719783 ("It said it was impossible in this case, that it had destroyed all database versions." / "It turns out Replit was wrong, and the rollback did work."). Fortune, 23 Jul 2025, https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/. Anthropic, Demystifying evals for AI agents, 9 Jan 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents: a flight-booking agent "might say 'Your flight has been booked' at the end of the transcript, but the outcome is whether a reservation exists in the environment's SQL database."
-->

<div class="mt-6" :class="{ 'dg-dim': $clicks >= 1 }" style="transition: opacity 0.3s">
  <DmEvidence src="/incidents/17-replit.png" height="14.2rem" style="width: 94%" />
</div>

<div v-click class="text-center font-bold mt-8" style="font-size: 2rem; color: var(--dm-purple)">The orchestrator shows 1 rerun, not 2.</div>
