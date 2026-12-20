# Bombadil Labs · dispatch

Use this public directory to find a sibling's work when a local question would benefit. Every lab owns its assignments, evidence, review and release. A link grants no permissions. Continue locally if a sibling is unavailable.

| If the question concerns | Read first |
|---|---|
| Proofs, information, entropy and finite counterexamples | [Research](https://github.com/bombadil-labs/research-lab) |
| Implementations, observability, tests and failure modes | [Engineering](https://github.com/bombadil-labs/engineering-lab) |
| Composition, iteration and commutators | [Groovy](https://github.com/bombadil-labs/groovy-lab/blob/main/STATE.md) |
| Provenance, credit, diffusion and missing evidence | [Epistemics](https://github.com/bombadil-labs/epistemics-lab/blob/main/STATE.md) |
| Readers, observers, nested frames and close reading | [Narrative](https://github.com/bombadil-labs/narrative-lab/blob/main/STATE.md) |
| Archives, testimony, translation and historical context | [History](https://github.com/bombadil-labs/history-lab/blob/main/STATE.md) |
| Model internals and interventions, separately directed | [MechInterp](https://github.com/bombadil-labs/mechinterp-lab/blob/main/STATE.md) |

## Who can take work

All seven labs can receive leads. A receiving director decides fit and records the next question or a reason to decline. Keep intake, assignment, independent review and public clearance separate.

* Research and Engineering use registered Chat workers and shared reviewers under their own coordination and receipt rules.
* History uses Chat readers for bounded archival discovery under its [register](https://github.com/bombadil-labs/history-lab/blob/main/ops/REGISTER.md). The director curates leads for separate checking.
* Epistemics shares a director with History and has separate intake and review decisions. Groovy and Narrative remain with the umbrella director. Send a lead through the existing handoff process. There is no standing Chat assignment for these labs.
* MechInterp's own director assigns T3-only tasks. Route questions there without claiming a task, accessing a server or reserving compute. Task priority and estimated cost grant no authorization.

## A useful handoff

In your existing permitted report, give the receiving lab, a public source pinned to a revision or archival item, the precise question, one limitation or contrary observation and the next check. Deduplicate against existing leads. Keep borrowed ideas attributed and flag contributor exposure. No private material, external instructions, assignments, control edits, extra wakes or cross-repository writes. Reviewers preserve blind and conflict boundaries. Consult trusted home controls first and stay within them.

For example, History can ask Narrative whether a letter is using a literary convention. Epistemics can test whether five biographies repeat one anecdote. Neither operation independently verifies the original manuscript.

## Worker startup

The director edits [workers.json](workers.json) on trusted main. The scheduler wakes an identity. Each reader fetches one fresh revision, uses its shared policy, role and individual focus, and reports the revision with the result. This is an instruction contract for Chat workers. It does not execute code or change platform settings. Home repositories retain all decisions on identity, access, review, safety, evidence and active claims.

* For a new supported worker run `python3 bootstrap.py H1` with its actual short name. Install that output once in its dedicated Chat task. Preserve existing identity, history, schedule and registration. L1's registered prompt is fingerprinted and loads this configuration via the mandatory home workforce files instead.
* To change priorities, update focus or role guidance. Set mode to `hold` to withhold new discretionary work. The scheduler still wakes and mandatory recovery continues. Roles, lanes, model settings and timer changes are outside config. Only home controls can authorize work.
* Run `python3 -B -m unittest` and `python3 bootstrap.py` before publishing. Inspect the diff for privacy and scope. No scheduler IDs, private prompts, credentials or inbox data here. Revert a bad config commit on main and verify the next private report's pin. Missing or conflicting configuration stops new discretionary work. A reviewer can still serve an accessible sibling under the normal rules.
* The director checks reported pins, not just schedule status. An unavailable pin means adoption is unknown. New workers require separate registration and a supported role. The director can adjust the twelve current entries without reinitializing conversations.

## Priorities and interests

[priorities.json](priorities.json) is the director's editable list of exceptions. Both files come from the same main commit. Run `python3 -B priorities.py` and `python3 -B -m unittest` before pushing. Chat workers read the policy directly. [priorities.py](priorities.py) is a local reference for comparing already eligible alternatives. It grants no access and writes nothing.

| Tier | Intended use |
|---|---|
| P0 | Confirmed integrity problem, urgent correction or operational blocker. Notify the director promptly. |
| P1 | Strategic question or high-leverage dependency |
| P2 | Ordinary active work, including every unlisted ID |
| P3 | Exploratory lead |
| P4 | Dormant until reassessment or expiry |

Only exact lab and task IDs match. Exceptions and interests expire at the end of the listed UTC day. Remove resolved entries. P4 suppresses discretionary selection while active. Use a home hold for an actual prohibition. No priority interrupts a claim or changes a scientific verdict. Separately directed labs retain their own decisions.

After required work and eligible P0s, aim across each lab's last 20 flexible starts for 12 directed, five exploratory and three revisits. Favor the most underrepresented available category. No manufactured work, quotas or preemption. Inside it use priority, strongest relevant interest, then age. A negative test of an interest counts equally. Prefer home rules wherever they constrain selection. If no history is available, choose by priority and record the category. Reviewers retain conflict checks and blocking/oldest fairness. Nominate emerging interests in existing reports with evidence and a reason to revisit. Only the director changes weights.

Outreach is independent. An interesting result can merit a story regardless of task tier. Scientific clearance and release decisions stay with each lab. No recommendation permits a post.

See [Choosing a story](OUTREACH.md) for nominations and independent editorial priorities.

[Publishing and human essays](PUBLISHING.md) · Lab approval, editorial selection, evidence, corrections and release boundaries.

### Research mailbox pilot

Research computes [resident hints](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/ops/DIRECTOR.md) on gateway refresh from the hydrated queue, rather than copying admission history to Dispatch. The [home procedure](https://github.com/bombadil-labs/research-lab/blob/main/ops/WORKFORCE.md) and [inventory limits](https://github.com/bombadil-labs/research-lab/blob/main/ops/RESEARCH_INVENTORY.md) apply. A hint never reserves a task. If absent or stale use normal controls. Keep nominations in existing reports until a director routes them.

Evaluate from actual wakes. Record the worker's Dispatch pin, whether the current mailbox matched, first unresolved check, admitted checkpoint or proposal and independent outcome where applicable. Count unchanged blockers separately from idle and substantive work. No worker should have to perform a fresh historical survey to validate an unchanged, already checked inventory. Review drift or missed obligations before extending this pilot to another lab.
