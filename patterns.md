---
theme: ./theme
title: Slide patterns
layout: default
tag: Patterns
---

# One question is never <span class="dm-accent">one call</span>

<!--
Pattern 1: a diagram that builds up. Click state 01 shows only what the first sentence mentions (the message and the agent). Each row appears on its own click, when the speaker mentions it, and stays, because the rows add up to one picture. Use this the first time any diagram is shown. Inline SVG with the .dg classes from theme/styles/dm-components.css. Arrow marker ids must be unique per slide: arr-NN with the outline number.

[click] Reasoning: N LLM calls in the tool loop.

[click] Retrieval: three calls.

[click] Vision: one sub-agent per slide page.

[click] So 100 users are not 100 requests.
-->

<svg class="dg" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-p1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <circle cx="50" cy="140" r="7" fill="#080635"/>
  <text x="50" y="166" text-anchor="middle" class="dg-note">1 user message</text>
  <path d="M60 140 H178" class="dg-line" marker-end="url(#arr-p1)"/>
  <g class="dg-solid">
    <rect x="182" y="114" width="130" height="52" rx="3"/>
    <text x="196" y="133" class="dg-cap">ORCHESTRATOR</text>
    <text x="196" y="153" style="font-size:15px;font-weight:700">Knowledge agent</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 60, 378 60" class="dg-line-soft"/>
    <text x="388" y="48" class="dg-cap">REASONING</text>
    <text x="470" y="48" class="dg-note">Azure OpenAI · tool-call loop</text>
    <rect x="388" y="56" width="18" height="18" class="dg-block"/>
    <rect x="412" y="56" width="18" height="18" class="dg-block"/>
    <rect x="436" y="56" width="18" height="18" class="dg-block"/>
    <rect x="460" y="56" width="18" height="18" class="dg-block"/>
    <rect x="484" y="56" width="18" height="18" class="dg-block-soft"/>
    <text x="514" y="72" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
  <g v-click>
    <path d="M312 140 H378" class="dg-line-soft"/>
    <text x="388" y="128" class="dg-cap">RETRIEVAL</text>
    <text x="470" y="128" class="dg-note">pgvector · slides + metadata + people</text>
    <rect x="388" y="136" width="18" height="18" class="dg-block"/>
    <rect x="412" y="136" width="18" height="18" class="dg-block"/>
    <rect x="436" y="136" width="18" height="18" class="dg-block"/>
    <text x="466" y="152" style="font-size:20px;font-weight:700;font-style:italic">× 3</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 220, 378 220" class="dg-line-soft"/>
    <text x="388" y="208" class="dg-cap">VISION</text>
    <text x="470" y="208" class="dg-note">analyze_slides · one throwaway agent per page</text>
    <rect x="388" y="216" width="18" height="18" class="dg-block"/>
    <rect x="412" y="216" width="18" height="18" class="dg-block"/>
    <rect x="436" y="216" width="18" height="18" class="dg-block"/>
    <rect x="460" y="216" width="18" height="18" class="dg-block"/>
    <rect x="484" y="216" width="18" height="18" class="dg-block"/>
    <rect x="508" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="532" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="556" y="216" width="18" height="18" class="dg-block-soft"/>
    <text x="586" y="232" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
</svg>

<div v-click class="mt-2">
<DmBanner tone="authentic">100 users ≠ 100 requests</DmBanner>
</div>

---
layout: default
tag: Patterns
atlas: true
---

# Every hop checks <span class="dm-accent">who's calling</span>


<!--
Pattern 2: a diagram the audience has already seen built returns as grey context, and only the new elements appear on top. Only use this when the same diagram was built earlier with pattern 1 (slide 9 reuses slide 8). The keys appear one by one and stay (they add up). The caption under the diagram follows the clicks through $clicks (v-switch would add its own clicks), so only the current hop is explained. On outline slide 9, the first time this diagram is shown, build it group by group with pattern 1 and no keys.

[click] The user signs in to Teams with their company identity.

[click] The gateway checks the token the bot service got.

[click] The agent calls retrieval with its own key plus the user's token.

[click] Document authorization decides what this user may see.
-->

<svg class="dg" viewBox="0 0 860 300">
  <defs>
    <marker id="arr-p2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <!-- user -->
  <circle cx="20" cy="100" r="7" class="dg-line"/>
  <path d="M20 107 V124 M9 113 H31 M20 124 L11 138 M20 124 L29 138" class="dg-line"/>
  <text x="20" y="156" text-anchor="middle" class="dg-note">User</text>
  <!-- groups -->
  <g class="dg-group"><rect x="44" y="70" width="122" height="96" rx="6"/></g>
  <text x="54" y="88" class="dg-cap">CLIENT</text>
  <g class="dg-group"><rect x="184" y="70" width="334" height="96" rx="6"/></g>
  <text x="194" y="88" class="dg-cap">INGRESS</text>
  <g class="dg-group"><rect x="536" y="12" width="324" height="154" rx="6"/></g>
  <text x="546" y="30" class="dg-cap">AGENT LAYER</text>
  <g class="dg-group"><rect x="330" y="196" width="150" height="90" rx="6"/></g>
  <text x="340" y="214" class="dg-cap">OBSERVABILITY</text>
  <g class="dg-group"><rect x="496" y="196" width="150" height="90" rx="6"/></g>
  <text x="506" y="214" class="dg-cap">AUTHORIZATION</text>
  <g class="dg-group"><rect x="662" y="196" width="198" height="90" rx="6"/></g>
  <text x="672" y="214" class="dg-cap">DATA LAYER</text>
  <!-- nodes -->
  <g class="dg-node">
    <rect x="54" y="100" width="102" height="40" rx="3"/>
    <text x="105" y="117" text-anchor="middle" style="font-size:12px">Teams</text>
    <text x="105" y="132" text-anchor="middle" style="font-size:12px">Copilot 365</text>
    <rect x="194" y="100" width="96" height="40" rx="3"/>
    <text x="242" y="124" text-anchor="middle" style="font-size:12px">Bot Service</text>
    <rect x="304" y="100" width="96" height="40" rx="3"/>
    <text x="352" y="117" text-anchor="middle" style="font-size:12px">API</text>
    <text x="352" y="132" text-anchor="middle" style="font-size:12px">Management</text>
    <rect x="414" y="100" width="96" height="40" rx="3"/>
    <text x="462" y="117" text-anchor="middle" style="font-size:12px">App Gateway</text>
    <text x="462" y="132" text-anchor="middle" style="font-size:12px">WAF v2</text>
    <rect x="652" y="40" width="110" height="34" rx="3"/>
    <text x="707" y="61" text-anchor="middle" style="font-size:12px">LLM endpoints</text>
    <rect x="714" y="100" width="136" height="40" rx="3"/>
    <text x="782" y="124" text-anchor="middle" style="font-size:12px">Retrieval API</text>
    <rect x="340" y="226" width="130" height="40" rx="3"/>
    <text x="405" y="250" text-anchor="middle" style="font-size:12px">Agent tracing</text>
    <rect x="506" y="226" width="130" height="40" rx="3"/>
    <text x="571" y="250" text-anchor="middle" style="font-size:12px">Document AuthZ</text>
    <rect x="672" y="226" width="54" height="40" rx="3"/>
    <text x="699" y="250" text-anchor="middle" style="font-size:11px">State</text>
    <rect x="732" y="226" width="58" height="40" rx="3"/>
    <text x="761" y="250" text-anchor="middle" style="font-size:11px">Vectors</text>
    <rect x="796" y="226" width="54" height="40" rx="3"/>
    <text x="823" y="250" text-anchor="middle" style="font-size:11px">Raw data</text>
  </g>
  <g class="dg-solid">
    <rect x="546" y="100" width="146" height="40" rx="3"/>
    <text x="619" y="124" text-anchor="middle" style="font-size:12px">Agent orchestration</text>
  </g>
  <!-- arrows -->
  <path d="M34 120 H52" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M156 120 H192" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M290 120 H302" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M400 120 H412" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M510 120 H544" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M640 100 L668 76" class="dg-line" marker-start="url(#arr-p2)" marker-end="url(#arr-p2)"/>
  <path d="M692 120 H712" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M590 140 L430 224" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M760 140 L600 224" class="dg-line" marker-end="url(#arr-p2)"/>
  <path d="M790 140 V224" class="dg-line" marker-end="url(#arr-p2)"/>
  <!-- keys: one per click, they stay -->
  <g v-click class="dg-key" transform="translate(44 96)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(352 92)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(702 104)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(686 176)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
</svg>

<div class="text-sm text-center mt-1" style="color: var(--dm-muted); min-height: 1.4rem">
{{ ["", "User signs in with a company identity", "The gateway checks the bot service&#39;s token", "The agent sends its own key plus the user&#39;s token", "Document authorization decides what this user may see"][$clicks] }}
</div>

---
layout: default
tag: Patterns
---

# Three levers <span class="dm-accent">cut the bill</span>

<!--
Pattern 3: separate points. Each point appears when the speaker mentions it, and the earlier ones dim once the next one appears. The v-click sits on the outer element and the $clicks dimming on the inner one: never both on the same element. dg-dim is the only dimming class in the deck.

[click] Caching: repeated input costs a fraction.

[click] Smaller models: a mini model reads slide images.

[click] Fewer turns: one tool instead of a skill chain.
-->

<div class="grid grid-cols-3 gap-6 mt-10">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-database-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Caching</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Repeated input at ~0.1× price</div>
  </div></div>
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-arrows-down-up-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Smaller models</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Mini model for slide images</div>
  </div></div>
  <div v-click><div class="text-center">
    <div class="i-ph-arrows-clockwise-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Fewer turns</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">One tool instead of a skill chain</div>
  </div></div>
</div>

---
layout: default
tag: Patterns
atlas: true
---

# When the path never changes, <span class="dm-accent">make it code</span>


<!--
Pattern 4: numbers. At most two Stat per slide, each on its own click. A v-mark draws attention to the one phrase that matters at the moment it is said.

[click] Tokens per question: from about 40 thousand to about one thousand.

[click] Time to answer: from a minute and a half to 20 seconds.

[click] Skills to discover the path, tools once it's stable.
-->

<div class="grid grid-cols-2 gap-16 mt-10 px-16">
  <div v-click><Stat value="40k → 1k" label="tokens per question" /></div>
  <div v-click><Stat value="1m30s → 20s" label="time to answer" /></div>
</div>

<div v-click class="mt-10 text-center">
Skills to discover the path, <span v-mark.underline.purple="3">tools once it's stable</span>
</div>

---
layout: default
tag: Patterns
clicks: 5
---

# The anchor: <span class="dm-accent">DmAnchor</span>

<!--
Pattern 6, the anchor of the sister course (Agents in production). Do not use DmAnchor in this deck: use EvalLoop (pattern 14). DmAnchor is the circuit of slide 4: a closed track that runs clockwise with no finish line, the three questions as stations on it, and the agent in the middle as a hub. "Is it safe?" (padlock) and "Will it scale?" (gauge) sit on the top straight under the small cap MAKE IT GOOD, "What does it cost?" (€ coin) at the bottom under MAKE IT EFFICIENT. The hub reads "Make it work · Earlier modules" with a grey tick, or "In production · with real users" once the agent is live. It is a loop, not a road: you can go live with only safety answered, and when something changes you join the track again, before safety. The questions are never pinned to a part of the agent. All props are plain values; always give it a unique uid (the slide number is fine), it is the stem of the marker ids.

Props: uid (string, required). step (number, slide 5 builds 0 to 4, and 5 is the state slide 10 opens in: 0 the hub alone, 1 the top straight with safe and scale, 2 the rest of the track with cost, 3 safety ticked and the hub live while scale and cost stay open (dashed), 4 the "Something changes" on-ramp in violet, 5 safety lit again and the rest muted). current ('safe' | 'scale' | 'cost', the lit station; the ones before it are ticked, the ones after it muted). compact (boolean, the track alone, cropped, with the lit question named in the middle under its phase: the corner of the goal slides, and slides 14 and 25). harm (number 0 to 2, with compact current="safe": the misuse cards beside the track, joined to the lit station; 1 shows INSIDERS ("See or do more than they should" → access controls), 2 adds OUTSIDERS × POWER ("Trick an agent that can do too much" → attackers and agent power); the newest card is lit). insidersDone (boolean, with harm: insiders ticked, outsiders marked NEXT). done (number, stations ticked in order: slide 54). again (boolean, the on-ramp joins and safety is asked again, earlier ticks fade). live (boolean, the hub shows In production). grey (boolean, labels and hub in grey: the callback on slide 54).

Usage lines: slide 4: <DmAnchor uid="04" :step="$clicks" style="width: 75%; margin: 2rem auto 0" /> with clicks: 4. The goal slides 11, 40 and 48: <DmAnchor uid="45" compact current="scale" /> inside a 36% wide corner box (see the goal pattern). Slide 16: <DmAnchor uid="20" compact current="safe" :harm="$clicks" style="width: 100%; margin-top: 4rem" /> with clicks: 2. Slide 27, the last click of the access remember: <DmAnchor v-else uid="31" compact current="safe" :harm="2" insidersDone style="width: 100%; margin-top: 4rem" /> (see the remember pattern). Slide 56: <DmAnchor uid="64" grey live :done="Math.min($clicks, 3)" :again="$clicks >= 4" style="width: 75%; margin: 2rem auto 0" /> with clicks: 4.

[click] make it good: safe and scale on the top straight.

[click] make it efficient: the track closes, with cost.

[click] safety ticked, the agent is live, scale and cost still open.

[click] something changes: the on-ramp joins before safety.

[click] safety asked again.
-->

<DmAnchor uid="p6" :step="$clicks" style="width: 75%; margin: 2rem auto 0" />

---
layout: default
tag: Patterns
clicks: 4
---

# One agent, three stages: <span class="dm-accent">DmAgents</span>

<!--
Pattern 7. DmAgents shows the one knowledge agent in three stages on one scale: READS (today), ACTS (what if: shares a document for you) and RUNS CODE (what if: writes a Python report and runs it). All texts live in the component, so the slides cannot drift: never retype them. The rows add up over two slides: rows 1 is the tiles and the scale (slide 4), rows 2 adds LOOK AT THE END, where each stage's result can be checked, as lilac cells with a violet edge (no slide uses it since round 9: that theory lives on 21 and 22), rows 3 returns rows 1 and 2 muted and compact and adds GRADED BY in navy (slide 35). The newest row is the emphasised one. The component registers its own clicks, do not add v-click around it.

Click counts: rows 1 = 4 clicks (tile, tile, tile, the scale). rows 2 = 5 clicks (the three tiles, the scale, then LOOK AT THE END). rows 3 = 4 clicks (rows 1 and 2 return on the first, then one grader per stage). Set clicks in the frontmatter to match, and use the same count for any speaker notes.

One tile alone: tile="reads" | "acts" | "code" draws that stage as a small inline chip (icon, verb, tag), no clicks, for a slide that points at a stage; add full for the card with its sentence. The stage icons (magnifying glass, share network, terminal window) belong to the stages: other slides that point at a stage reuse them (the stage tiles on slides 20 and 21).

Props: rows (1 | 2 | 3). tile ('reads' | 'acts' | 'code', one stage alone, no clicks). full (boolean, with tile: the card instead of the chip).

Usage lines (round 9): slide 4: <DmAgents :rows="1" /> with clicks: 4. Slide 20: <DmAgents tile="acts" />. Slide 21: <DmAgents tile="code" />. The demo on this slide is rows 3, the fullest state.

[click] rows 1 and 2 come back muted.

[click] reads: the answer is graded by a code check and a judge.

[click] acts: a code check on the sharing list.

[click] runs code: run it, compare the numbers.
-->

<DmAgents :rows="3" />. The demo on this slide is rows 3, the fullest state.

[click] rows 1 and 2 come back muted.

[click] reads: what contains it.

[click] acts.

[click] runs code.
-->

<DmAgents :rows="3" />

---
layout: default
tag: Patterns
clicks: 4
---

# Remember: <span class="dm-accent">access</span>

<!--
Pattern 9, the remember slide. It closes a part of the course. The small cap "REMEMBER", one sentence at statement size, and three chips that appear one per click. The title is "Remember: <topic>". On the last click the body swaps for the loop: the v-if on $clicks hides the sentence and chips and shows <EvalLoop compact> with next set to the part that comes next (slides 17 next="broken", 23 next="grader", 33 next="why", 44 next="better" fix, 55 :done="4"), so the transition to the next part is one picture. The chips use v-click on clicks 1 to 3; the swap is click 4, so set clicks: 4 in the frontmatter. Do not put v-click inside the EvalLoop branch.

[click] first chip.

[click] second chip.

[click] third chip.

[click] the body swaps for the loop: this part ticked, the next one marked NEXT.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Identity travels with every call, the systems around the agent check it, and the agent never decides.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Who is calling</div><div style="color: var(--dm-muted)">→ a token on every call</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What they may see</div><div style="color: var(--dm-muted)">→ the policy engine decides</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What the agent may do</div><div style="color: var(--dm-muted)">→ limits in the API, a human for the big ones</div></div>
  </div>
</div>
<EvalLoop v-else uid="p9" compact next="grader" style="width: 100%; margin-top: 4rem" />

---
layout: default
tag: Patterns
practice: true
---

# One person, <span class="dm-accent">one glyph</span>

<!--
Pattern 10, the user glyph. Every person in a diagram is this one shape: a head and shoulders in navy (#080635), with the word "User" under it in dg-note. Never draw a stick figure and never use another icon for a person. It is defined once, here, and copied as is: only the translate moves it. The glyph is 24 wide and about 26 high, centred on the point you translate to. Put the label 26 below the glyph centre, at the same x, with text-anchor="middle". Slide 9 uses it at translate(22 108) with the label at y=134.

<g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
<text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>

An arrow into the first box starts 14 right of the glyph centre: <path d="M36 108 H52" class="dg-line" marker-end="url(#arr-NN)"/>.
-->

<svg class="dg" viewBox="0 0 860 200" style="max-height: 14rem">
  <defs>
    <marker id="arr-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g transform="translate(60 90) scale(3)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="60" y="160" text-anchor="middle" class="dg-note" style="font-size:16px">User (shown at 3×)</text>
  <path d="M120 90 H190" class="dg-line" marker-end="url(#arr-p10)"/>
  <g class="dg-node"><rect x="196" y="62" width="150" height="56" rx="3"/><text x="271" y="96" text-anchor="middle" style="font-size:15px">Chat client</text></g>
</svg>

---
layout: default
tag: Patterns
clicks: 2
---

# The goal: <span class="dm-accent">what and at what cost</span>

<!--
Pattern 11, the goal slide. It opens every section and each part of "Does it work?" (slides 6 and 23). Before the first click only the title and, when the outline says so, a small opener (an example, an evidence card, the anchor in the corner). Click 1: the small cap "GOAL" and one sentence at statement size. Click 2: the small cap "TRADE-OFF" and one line at body size. Nothing else: no bullets, no icons. The loop sits small in the top-right corner from arrival: <EvalLoop uid="NN" compact current="broken|why|better" /> (see pattern 14 for each slide's props), absolutely positioned, 36% wide. Keep the goal and trade-off at max-width 55% so they clear it. When the outline gives an opener that dims, wrap it in a div with :class="{ 'dg-dim': $clicks >= 1 }". 

[click] the goal.

[click] the trade-off.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><EvalLoop uid="p11" compact current="why" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Know how many users it holds, at a speed they accept, before they show up.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">More capacity, a bigger bill: size it for the load you expect.</p>
</div>

---
layout: default
tag: Patterns
---

# A real incident: <span class="dm-accent">DmEvidence</span>

<!--
Pattern 13, the evidence card. A real incident as a screenshot from public/incidents/, cropped to its headline, slightly tilted, with no label line under it: the screenshot speaks for itself. The screenshot shows vendor names as published; that is the one allowed exception to the names rule. Props: src (the path under public, e.g. /incidents/40-amazon-q.png), tilt (degrees, default -1.2), height (the crop, default 19rem). Slides 25, 32, 34 and 37 show it alone in state 01 and replace it on click 1 (v-if="$clicks < 1"); slide 30 opens with it and dims it on click 1; slide 11 stacks three, one per click, each absolutely positioned with its own small offset and tilt (for example -2, 1, -0.5 degrees) so the earlier ones peek out. The source URL goes in the speaker notes and the outline, never on the card.
-->

<DmEvidence src="/incidents/40-amazon-q.png" />

---
layout: default
tag: Patterns
clicks: 5
---

# The loop: <span class="dm-accent">EvalLoop</span>

<!--
Pattern 14, the improvement loop, the anchor of this deck. EvalLoop has the grammar of DmAnchor: a closed clockwise track with four stations, "Does it work?" (list checks), "Why?" (tree structure), "Fix it" (wrench) and "Better or worse?" (scales), the knowledge agent in production as the hub ("In production · about 6,000 users"), and the on-ramp "An unhappy answer, / or a new feature" just before "Does it work?". Fix it is another module's job, so it is always grey (grey outline, grey tick when done), never violet. On the compact remember states (next, done) each station has its name in small grey. All texts live in the component. Always give it a unique uid (the slide number is fine), it is the stem of the marker ids.

Props: uid (string, required). step (number, 0 to 5: 0 the hub alone in violet, from 1 the hub navy, 1 to 4 one station per click, the track closes on 4, 5 the on-ramp in violet). rampFirst (boolean, slide 5: the on-ramp comes first, at step 1, and the stations at 2 to 5; the track closes on 5). The named slot ramp is drawn at the start of the on-ramp, outside the svg, for small grey callback chips (slide 5: the bug card "Something is broken" from slide 2 and the ACTS tile icon); it shows with the on-ramp, and when it is used the on-ramp label moves out of the svg to sit above the slot. current ('broken' | 'why' | 'fix' | 'better', the lit station; the ones before it ticked, the ones after it muted). part ('test' | 'grader', with current="broken": the part named under the question as a chip, compact only). next ('broken' | 'why' | 'fix' | 'better' | 'grader', the remember slides: that station marked NEXT with a violet outline and the ones before it ticked; 'grader' means Does it work? lit, the test set ticked, the grader next). done (number, stations ticked in order; 4 also greys the hub). fix (boolean, the short line under Fix it: "a ‘compare papers’ skill"). filled (number 0 to 4, slide 55: stations ticked and filled in order with what the team did, the newest method name violet and the earlier ones grey, and the tool chip Phoenix; the navy track stops at the last ticked station). again (boolean, the on-ramp lit, Does it work? asked again, earlier ticks and texts fade to grey). compact (boolean, the track alone, cropped, with the lit or next question in the middle, or the hub when nothing is lit: the corner of the goal and remember slides). grey (boolean, labels, hub and chevrons in grey: the callback on slide 55; with compact, the whole loop grey, slide 16). ground (boolean, compact only: the loop grey, standing on a violet bar "Can we measure it?", slide 6).

Usage lines (round 9): slide 5: <EvalLoop uid="05" :step="$clicks" ramp-first style="width: 66%; margin: 2.6rem 2rem 0 auto"><template #ramp>…two grey chips…</template></EvalLoop> with clicks: 5. Slide 11: <EvalLoop uid="12" compact grey />. The goal slides, in a 36% wide corner box: slide 6 <EvalLoop uid="06" compact ground />, slide 23 <EvalLoop uid="24" compact current="broken" />. The remember slide 22, last click swap (v-else): <EvalLoop uid="23" compact next="broken" />. Slide 27: <EvalLoop uid="28" compact next="why" />. Slide 33: <EvalLoop uid="55" grey :filled="Math.min($clicks, 4)" :again="$clicks >= 5" /> with clicks: 5; only the newest lesson is violet and the filled track stops at the last ticked station. Slide 34, the lab: <EvalLoop uid="57" compact :current="$clicks === 3 ? 'why' : $clicks === 4 ? 'better' : 'broken'" /> in the corner box, with clicks: 5 (four lab steps and the extension: judge by hand and run the tasks light "Does it work?", reading traces lights "Why?", fix and compare lights "Better or worse?", the extension lights "Does it work?" again).

[click] Does it work?

[click] Why?

[click] Fix it, another module's job, grey.

[click] Better or worse? The track closes.

[click] An unhappy answer or a new stage: the on-ramp joins before Does it work?
-->

<EvalLoop uid="p14" :step="$clicks" style="width: 75%; margin: 1rem auto 0" />

---
layout: default
tag: Patterns
clicks: 3
---

# The system picture: <span class="dm-accent">DmSystem</span>

<!--
Pattern 15. DmSystem is the picture of slide 8: INPUT into AGENT (a model and tools loop), AGENT to and from ENVIRONMENT, AGENT into OUTCOME. One component so the geometry never drifts between the slides that come back to it. Always give it a unique uid, it is the stem of the marker ids. The default slot is drawn inside the same svg in the picture's coordinates (frames: INPUT 0,60,200 · AGENT 280,60,260 · OUTCOME 620,60,240 · ENVIRONMENT 280,230,260, all 76 high): pages put their own labels there, each wrapped in <g v-click>, and widen the canvas with view.

Props: uid (string, required). step (number 1 to 4, slide 8's build: how many boxes show, in the order input, agent with its loop, environment, outcome; boxes only, no example lines, so the picture stays general). hi (array of 'input' | 'agent' | 'environment' | 'outcome' | 'loop', drawn in violet). grey (boolean, everything not in hi in grey: the callbacks). compact (boolean, labels only, larger: a small picture beside something else). view (string, the viewBox, to make room for a page's own labels).

Usage lines (round 9): slide 8: <DmSystem uid="08" :step="Math.min($clicks + 1, 4)"> with INPUT from arrival and the page's own labels in the slot (the WHAT IF outcome example on click 3, TASK, TRIAL and TRANSCRIPT on click 4, OUTCOME and GRADER on click 5 while TASK and TRANSCRIPT dim). Slide 9: <DmSystem uid="09" grey :hi="..."> with CHOOSE, PIN, SNAPSHOT and RECORD in the slot, one <g v-click> each, and REPEAT as a stack of trial cards behind the whole picture (the loop arrow stays grey).

INPUT from arrival.

[click] AGENT, the model and tools loop.

[click] ENVIRONMENT.

[click] OUTCOME.
-->

<DmSystem uid="p15" :step="$clicks + 1" class="mt-6" style="max-height: 25rem" />

---
layout: default
tag: Patterns
clicks: 5
---

# The task map: <span class="dm-accent">DmTaskMap</span>

<!--
Pattern 16. DmTaskMap is every question users could ask the knowledge agent, one dot each: 100 fixed dots, illustrative, with a small grey "illustrative" caption. One axis only: left to right is how much the answer needs (one lookup to many sources combined); up and down means nothing, similar questions sit close together (round 9: the old vertical axis confused the room). The dots crowd in four labelled clusters: find a paper, who works on …?, summarise a project, compare across papers. A fifth cluster, bottom right, is the questions nobody wrote down: a dashed grey outline, hollow grey dots and a big grey "?". The dots are fixed so the map is the same on every slide that returns to it. No uid needed.

Props: step (number, slide 12 builds 0 to 5: 0 the x axis, 1 the dots and cluster labels, 2 the "?" cluster with the grey DmHard tasks tag under it, 3 the test set lit violet, two per visible cluster, legend "aim: a few per cluster", 4 a halo around each, legend what your score covers in grey, 5 the 1936 poll card; the lit dots are picked so no halo touches another or a cluster label). users (number, slide 13 on the grey map, "?" cluster included, tag not: 0 the grey map, 1 the tests you would write lit with halos, one lookup and a known answer; 2 they stay large but go a darker grey, without halos, and what users need is outlined around compare across papers and the "?" cluster; 3 the outlines dim and the three places to look land together: the violet-bordered "Beta tester sessions · the second slice" chip, then production transcripts and bug reports). thumb ('plain' | 'first20' | 'gate', the dots alone, small: none lit, the first twenty tasks in violet, or the 41 questions of the gate in navy).

Usage lines: slide 12: <DmTaskMap :step="$clicks" class="mt-2" style="max-height: 24rem" /> with clicks: 5. Slide 13: <DmTaskMap :users="$clicks" class="mt-2" style="max-height: 24rem" /> with clicks: 3. Slide 14: <DmTaskMap thumb="first20" style="width: 12rem" /> inside the click 4 block.. Backup 36: <DmTaskMap thumb="plain" style="width: 9rem" />.

[click] the dots, crowded in four clusters.

[click] the questions nobody wrote down.

[click] your test set, a few per cluster.

[click] what your score covers.

[click] the 1936 poll.
-->

<DmTaskMap :step="$clicks" class="mt-2" style="max-height: 24rem" />

---
layout: default
tag: Patterns
clicks: 1
---

# Hard to judge: <span class="dm-accent">DmHard</span>

<!--
Pattern 17. DmHard is one of the five reasons an agent is hard to measure, as a small tag: icon plus label, in a rounded violet outline. All five are born on slide 7, one per click, and come back as callbacks. No uid needed.

Props: kind ('expert' i-ph-graduation-cap-bold "Only an expert can tell" | 'tasks' i-ph-question-bold "You don't know the tasks" | 'answers' i-ph-arrows-split-bold "Same input, different output" | 'moves' i-ph-shuffle-bold "Everything moves" | 'steps' i-ph-steps-bold "Errors compound"). grey (boolean, the callback: grey outline, grey icon and label). coral (boolean, a hole: coral outline and label; wins over grey, so `grey :coral="$clicks >= 2"` turns a grey tag coral on a click). wrap (boolean, the label may break onto two lines, with rounder corners: for a narrow column, slide 7). The texts live in the component.

Usage lines (round 9): born violet on slide 7, one column per click, in the order expert, tasks, answers, moves, steps; there the columns are narrow, so each tag takes `wrap` and may break onto two lines. Slide 10 no longer shows the tags: its slice-to-reason mapping is spoken only (round 9; the matrix slide is cut). Elsewhere a single grey tag points back to one reason (15 and 26 expert, 17 and 19 answers, 24 and 29 steps, 31 moves).

[click] The five, grey: the callback.
-->

<div class="flex flex-wrap gap-3 mt-10"><DmHard kind="expert" /><DmHard kind="tasks" /><DmHard kind="answers" /><DmHard kind="moves" /><DmHard kind="steps" /></div>
<div v-click class="flex flex-wrap gap-3 mt-6"><DmHard kind="expert" grey /><DmHard kind="tasks" grey /><DmHard kind="answers" grey /><DmHard kind="moves" grey /><DmHard kind="steps" grey /></div>

---
layout: default
tag: Patterns
---

# Recap: <span class="dm-accent">DmRecap</span>

<!--
Pattern 18. DmRecap is the recap slide: three numbered recall lines on the left, each with a miniature of the diagram the section showed (a 200 x 80 inline SVG in slot t1, t2 or t3, same palette, simplified), the loop on the right with the section's station lit (EvalLoop compact), and a navy TRADE-OFF strip at the last click (slot trade). The earlier lines stay at full contrast; only the newest line's number and thumbnail turn violet.

Props: uid, loop ('broken' | 'why' | 'fix' | 'better', the lit station), part ('test' | 'grader', optional, the chip under "Does it work?"), rows ([title, tail][] of three), n (pass $clicks). The page sets clicks: 4 and drops `loop:` from its frontmatter, because the loop is on the slide. Used on the four recaps (pages 15, 24, 29, 37).
-->

<div class="mt-10" style="color: var(--dm-muted)">See the four recap pages.</div>
