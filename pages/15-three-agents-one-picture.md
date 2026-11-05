---
layout: default
outline: 15
tag: Meet the agents
clicks: 4
---

# Three agents, three places to look

<!--
Atlas only reads, so it can't show us everything. We borrowed two more agents, and together with Atlas they carry the examples for the rest of the day. All three are drawn the same way; look at what changes between them.

[click] Atlas reads. Its tools search the documents, query the data in SQL and fetch a whole document, and I'm simplifying, the real list is longer. Think of a librarian: she fetches what you ask for, but she can't rewrite the books. All there is to check is the answer, and it can fail quietly: it can leave something out, like the 2023 paper. You check: did it find everything, and is it backed by the sources?

[click] The refund agent works for a customer support team. It looks up the order, like Atlas, and then it pays the refund through a payments API. It's a cashier who can open the till. And it can say "I've refunded your order" and be wrong, or polite, or both. Did the right refund get paid, and nothing else? That's the outcome from the five words: you check the database, not the words.

[click] The analyst agent writes and runs Python on company data. Its first tool just loads the data, like Atlas; the new part is the code it writes and runs. It's the contractor who brings their own tools: its code is a tool it wrote itself. You don't read the code and guess. You run it in a clean environment, with fresh data, and check the result. If it's code, let the computer decide.

[click] Same question for all three: how do you know it did the job? Same problems, too: they move, they vary, they compound. Only where you look at the end changes. The refund agent comes back in Judging, the analyst agent near the end.
-->

<div class="three mt-4">
  <div class="col" :class="$clicks > 0 ? '' : 'invisible'">
    <div class="tile"><div class="i-ph-books-bold text-2xl" style="color:var(--dm-purple)" /><b>Atlas</b><span class="cap">READS</span></div>
    <svg class="dg" viewBox="-2 -2 334 222" style="width:100%">
      <path d="M82 40 H102" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="104,40 96,36 96,44" fill="#080635"/>
      <path d="M190 40 H216" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="218,40 210,36 210,44" fill="#080635"/>
      <path d="M147 128 V82" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="147,78 143,86 151,86" fill="#080635"/>
      <text x="157" y="107" style="font-size:14px;font-weight:700;fill:var(--dm-navy)">reads</text>
      <rect x="0" y="8" width="80" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="9" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">QUESTION</text>
      <text x="9" y="47" style="font-size:12.5px;fill:var(--dm-navy)">a message</text>
      <rect x="104" y="8" width="86" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="113" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">AGENT</text>
      <text x="113" y="47" style="font-size:12.5px;fill:var(--dm-navy)">the loop</text>
      <rect x="218" y="8" width="112" height="64" rx="3" style="fill:var(--dm-card);stroke:var(--dm-purple);stroke-width:2.6"/>
      <text x="227" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-purple)">ANSWER</text>
      <text x="227" y="47" style="font-size:12.5px;fill:var(--dm-purple)">+ sources</text>
      <rect x="77" y="128" width="140" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="86" y="148" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">DOCUMENTS</text>
      <text x="86" y="167" style="font-size:12.5px;fill:var(--dm-navy)">read only</text>
    </svg>
    <div class="row"><span class="cap">TOOLS</span>Search · Query · Fetch <span class="note">· simplified</span></div>
    <div class="row look"><span class="cap hot">LOOK AT</span>the answer: all found, backed by sources</div>
  </div>
  <div class="col" :class="$clicks > 1 ? '' : 'invisible'">
    <div class="tile"><div class="i-ph-receipt-bold text-2xl" style="color:var(--dm-purple)" /><b>Refund agent</b><span class="cap">ACTS</span></div>
    <svg class="dg" viewBox="-2 -2 334 222" style="width:100%">
      <path d="M82 40 H102" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="104,40 96,36 96,44" fill="#080635"/>
      <polygon points="80,40 88,36 88,44" fill="#080635"/>
      <path d="M190 40 H216" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="218,40 210,36 210,44" fill="#080635"/>
      <path d="M147 78 V120" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="147,124 143,116 151,116" fill="#080635"/>
      <text x="157" y="107" style="font-size:14px;font-weight:700;fill:var(--dm-navy)">writes</text>
      <rect x="0" y="8" width="80" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="9" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">CUSTOMER</text>
      <text x="9" y="47" style="font-size:12.5px;fill:var(--dm-navy)">chat</text>
      <rect x="104" y="8" width="86" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="113" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">AGENT</text>
      <text x="113" y="47" style="font-size:12.5px;fill:var(--dm-navy)">the loop</text>
      <rect x="218" y="8" width="112" height="64" rx="3" style="fill:#fff;stroke:#b9b8c9;stroke-width:1.3"/>
      <text x="227" y="28" class="dg-cap" style="font-size:11px;fill:#8f8da6">REPLY</text>
      <text x="227" y="47" style="font-size:12.5px;fill:#8f8da6">"refunded!"</text>
      <rect x="77" y="128" width="140" height="64" rx="3" style="fill:var(--dm-card);stroke:var(--dm-purple);stroke-width:2.6"/>
      <text x="86" y="148" class="dg-cap" style="font-size:11px;fill:var(--dm-purple)">PAYMENTS DB</text>
      <text x="86" y="167" style="font-size:12.5px;fill:var(--dm-purple)">the refund row</text>
    </svg>
    <div class="row"><span class="cap">TOOLS</span>Look up order · Pay refund</div>
    <div class="row look"><span class="cap hot">LOOK AT</span>the database, not the words</div>
  </div>
  <div class="col" :class="$clicks > 2 ? '' : 'invisible'">
    <div class="tile"><div class="i-ph-terminal-window-bold text-2xl" style="color:var(--dm-purple)" /><b>Analyst agent</b><span class="cap">RUNS CODE</span></div>
    <svg class="dg" viewBox="-2 -2 334 222" style="width:100%">
      <path d="M82 40 H102" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="104,40 96,36 96,44" fill="#080635"/>
      <path d="M190 40 H216" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="218,40 210,36 210,44" fill="#080635"/>
      <path d="M147 82 V120" class="dg-line" style="stroke-width:1.5"/>
      <polygon points="147,78 143,86 151,86" fill="#080635"/>
      <polygon points="147,124 143,116 151,116" fill="#080635"/>
      <text x="157" y="107" style="font-size:14px;font-weight:700;fill:var(--dm-navy)">runs</text>
      <rect x="0" y="8" width="80" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="9" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">REQUEST</text>
      <text x="9" y="47" style="font-size:12.5px;fill:var(--dm-navy)">a question</text>
      <rect x="104" y="8" width="86" height="64" rx="3" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.3"/>
      <text x="113" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">AGENT</text>
      <text x="113" y="47" style="font-size:12.5px;fill:var(--dm-navy)">the loop</text>
      <rect x="218" y="8" width="112" height="64" rx="3" style="fill:var(--dm-card);stroke:var(--dm-purple);stroke-width:2.6"/>
      <text x="227" y="28" class="dg-cap" style="font-size:11px;fill:var(--dm-purple)">RESULT</text>
      <text x="227" y="47" style="font-size:12.5px;fill:var(--dm-purple)">checked by</text>
      <text x="227" y="62" style="font-size:12.5px;fill:var(--dm-purple)">re-running</text>
      <rect x="62" y="124" width="170" height="92" rx="5" style="fill:#fff;stroke:var(--dm-navy);stroke-width:1.4;stroke-dasharray:6 4"/>
      <text x="72" y="144" class="dg-cap" style="font-size:11px;fill:var(--dm-navy)">SANDBOX</text>
      <rect x="74" y="154" width="146" height="52" rx="3" style="fill:var(--dm-navy);stroke:none"/>
      <text x="84" y="175" style="font-size:12px;font-weight:700;fill:#b3a7f2;font-family:ui-monospace,Menlo,monospace">&lt;/&gt; ITS OWN CODE</text>
      <text x="84" y="195" style="font-size:12.5px;fill:#fff">runs on the data</text>
    </svg>
    <div class="row"><span class="cap">TOOLS</span>Load data · Run Python <span class="note">· writes its own tool</span></div>
    <div class="row look"><span class="cap hot">LOOK AT</span>run its code, check the result</div>
  </div>
</div>
<div class="bottom" :class="$clicks >= 4 ? '' : 'invisible'">How do you know it did the job? Same question, different place to look.</div>

<style>
.three { display:grid; grid-template-columns: repeat(3, 1fr); gap:1.6rem }
.col { display:flex; flex-direction:column; gap:0.55rem }
.tile { display:flex; align-items:center; gap:0.6rem; background:var(--dm-surface); border-radius:8px; padding:0.35rem 0.8rem; width:fit-content }
.cap { font-family: ui-monospace, Menlo, monospace; font-size:0.58rem; letter-spacing:0.14em; color:var(--dm-navy); display:block; margin-bottom:0.1rem }
.tile .cap { display:inline; margin:0 }
.row { font-size:0.85rem; line-height:1.3 }
.note { color:var(--dm-muted) }
.hot { color:var(--dm-purple); font-weight:700 }
.look { font-weight:700 }
.bottom { margin-top:1.6rem; text-align:center; font-weight:700; font-size:1.15rem; color:var(--dm-purple) }
</style>
