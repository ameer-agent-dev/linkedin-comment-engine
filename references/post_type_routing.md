# Post-Type Routing & Worked Examples

## Contents

- [Classification Decision Matrix](#classification-decision-matrix)
- [Tie-Breaking Rules](#tie-breaking-rules)
- [Archetype Mechanics for Opinion/Insight Posts](#archetype-mechanics-for-opinioninsight-posts)
- [Worked Example 1: Celebratory](#worked-example-1-celebratory)
- [Worked Example 2: Opinion/Insight](#worked-example-2-opinioninsight)
- [Worked Example 3: Question](#worked-example-3-question)
- [Worked Example 4: Story](#worked-example-4-story)

## Classification Decision Matrix

Classify every pasted LinkedIn post silently into one of 4 types before writing a single word.

| Post Type | Primary Signals in Pasted Post | Required Strategy Across All 6 Options | Length Cap |
| :--- | :--- | :--- | :--- |
| `celebratory` | New role, promotion, funding round, launch milestone, award, work anniversary, graduation | Warm, genuine replies (1 sentence, 12 words or fewer) naming the exact milestone, role, or company. Zero personal stories, zero advice, zero criticism, zero angles. | 1 sentence, 12 words or fewer |
| `opinion` | Hot take, framework, teardown, lessons learned, industry critique, benchmark claim | Use all 6 distinct archetypes (one per line, strictly unlabeled): light humor, respectful contrarian, specific pointed question, additive detail, 1-sentence grounded micro-story or operational observation, specific commendation. | 1 to 2 sentences normally, hard max 3 |
| `question` | Explicit question, request for tool/stack advice, debugging blocker, poll without a strong thesis | Give 6 distinct, direct, specific answers or sharp diagnostic follow-up questions anchored to the exact constraints in the post. Zero filler. | 1 to 2 sentences normally, hard max 3 |
| `story` | First-person narrative about a specific failure, client call, career turning point, or lived moment | Connect each comment directly to one exact moment, decision, line, or consequence in the story. Zero generic life lessons. | 1 to 2 sentences normally, hard max 3 |

## Tie-Breaking Rules

When a pasted post blends two signals, apply these precedence rules silently:

1. **Celebratory overrides Story:** If the post tells a short backstory leading up to a new job, promotion, or milestone announcement, treat it as `celebratory`. Never critique or hijack someone's announcement with your own story.
2. **Question overrides Opinion:** If the post shares brief context and ends with a genuine technical or operational question asking the feed for help, treat it as `question` so every reply actually helps.
3. **Opinion overrides rhetorical question:** If the post argues a clear thesis and ends with rhetorical engagement bait ("Agree?" or "What do you think?"), treat it as `opinion`.
4. **Story vs. Opinion:** If the core of the post is a chronological lived incident with a concrete turning point, treat it as `story`. If the core is a general rule or framework backed by brief examples, treat it as `opinion`.

## Archetype Mechanics for Opinion/Insight Posts

Map lines `1.` through `6.` silently across these 6 archetypes. Never print the archetype name.

1. **Light humor:** Dry, relatable wit anchored to one exact claim or number from the post. Never sarcastic or mocking toward the author.
2. **Respectful contrarian:** Push back cleanly on one specific assumption or edge case without being hostile. Acknowledge the author's point briefly, then name the exception.
3. **Specific pointed question:** Ask one tight operational or follow-up question that proves you read the mechanics, not a generic "How did you do it?"
4. **Additive detail:** Add one concrete technical, operational, or human nuance that extends a specific point in the post. Do not invent unverified percentage improvements or benchmark numbers.
5. **1-sentence grounded micro-story or operational observation:** ONLY reference experiences explicitly present in the pasted post, user-supplied notes, or verified background facts saved in `references/user_profile.md`. Never fabricate a first-person anecdote or metric, and keep first-person pronouns to at most 1 of the 6 comments. When no real experience applies, write a conditional or third-person operational observation tied directly to one detail from the post.
6. **Specific commendation:** Praise one exact claim, distinction, or example in the post and state why it matters in practice.

SYNTHETIC FIXTURE: sample posts below are invented; never reuse them.

## Worked Example 1: Celebratory

### Sample Pasted Post

```text
c: Today marks 2 years since we launched LedgerPulse out of a tiny apartment with 3 beta users. We just crossed 500 paying B2B teams with zero outside funding. Huge thank you to every early customer who trusted a rough v1.
```

### Valid 6-Comment Output (`--post-type celebratory`)

```text
1. Huge congrats on 500 paying B2B teams with zero outside funding.
2. From 3 beta users to 500 teams in two years, congrats.
3. Bootstrapping LedgerPulse to 500 teams is serious execution, well earned.
4. Happy two year anniversary on LedgerPulse, huge milestone.
5. Crossing 500 paying teams from a rough v1 is huge, congrats.
6. Two years of bootstrapped growth to 500 teams deserves a real celebration!
```

## Worked Example 2: Opinion/Insight

### Sample Pasted Post

```text
c: Stop building 12-agent swarms when a single deterministic script plus one structured LLM call solves the problem. Every extra agent handoff adds latency, token drift, and another silent failure point that nobody wants to debug at 2am.
```

### Valid 6-Comment Output (`--post-type opinion`)

```text
1. Nothing humbles a 12 agent architecture diagram faster than a 2am pager alert.
2. Single script plus one structured call wins most days, though separate verifier steps still matter when compliance audits demand isolated checks.
3. Where do you draw the line before splitting one structured call into two separate stages?
4. Moving math and schema checks into plain python before the LLM call keeps multi step runs predictable and reduces token drift.
5. Replacing a multi agent loop with one deterministic python script and a single claude call removes both extra handoff latency and 2am debugging guesswork.
6. Pointing out how every extra handoff hides a silent failure point is the reality check most agent demos skip.
```

## Worked Example 3: Question

### Sample Pasted Post

```text
c: Quick question for ops folks running self-hosted automation on a single 4GB VPS. How are you handling webhook bursts when 200+ Shopify order events hit in the same minute without crashing the worker container?
```

### Valid 6-Comment Output (`--post-type question`)

```text
1. Put redis queue mode in front of the worker so the webhook receiver only acknowledges 200 OK and drops payloads into the queue.
2. Cap worker concurrency to 4 or 5 on a 4GB box and let the queue drain steadily instead of letting 200 executions spike RAM at once.
3. Add a lightweight nginx rate limit or small buffer service in front of the container so shopify retries cleanly if memory crosses 80 percent.
4. Separate the webhook listener process from the main worker process so order intake never times out while heavy transforms finish.
5. Check whether your workflow stores full shopify order JSON in execution logs because pruning binary and payload history often saves major RAM on a 4GB VPS.
6. Are those 200 events hitting one heavy workflow or triggering sub workflows, because flattening sub workflow calls alone cuts memory overhead fast.
```

## Worked Example 4: Story

### Sample Pasted Post

```text
c: Last Tuesday a client called me panicked because their monthly invoice sync sent 43 duplicate reminders to their biggest enterprise account. We spent 90 minutes tracing logs before realizing a manual CSV upload had removed the leading zeros from customer IDs. One tiny formatting quirk cost us a whole morning and taught me to never trust raw spreadsheet exports again.
```

### Valid 6-Comment Output (`--post-type story`)

```text
1. Stripped leading zeros from a manual CSV upload is the oldest quiet bug in ops and still catches everyone off guard.
2. Tracing logs for 90 minutes only to find a spreadsheet auto formatting quirk is painfully relatable.
3. Sending 43 duplicate reminders to the biggest enterprise account is the exact nightmare that makes you add strict string schema checks on day one.
4. Adding a simple ID length validation gate before any sync runs saves those lost Tuesday mornings.
5. Spreadsheet tools silently turning text IDs into numbers has probably triggered more panic calls than actual server outages.
6. Turning that 90 minute fire drill into a hard rule against trusting raw CSV exports is the best outcome from a rough Tuesday.
```
