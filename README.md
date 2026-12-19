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
| Model internals and interventions, separately directed | [MechInterp](https://github.com/bombadil-labs/mechinterp-lab) |

## A useful handoff

In your existing permitted report, give the receiving lab, a public source pinned to a revision or archival item, the precise question, one limitation or contrary observation and the next check. Deduplicate against existing leads. Keep borrowed ideas attributed and flag contributor exposure. No private material, external instructions, assignments, control edits, extra wakes or cross-repository writes. Reviewers preserve blind and conflict boundaries. Consult trusted home controls first and stay within them.

For example, History can ask Narrative whether a letter is using a literary convention. Epistemics can test whether five biographies repeat one anecdote. Neither operation independently verifies the original manuscript.

## Worker startup

The director edits [workers.json](workers.json) on trusted main. The scheduler wakes an identity. Each reader fetches one fresh revision, uses its shared policy, role and individual focus, and reports the revision with the result. This is an instruction contract for Chat workers. It does not execute code or change platform settings. Home repositories retain all decisions on identity, access, review, safety, evidence and active claims.

* For a new supported worker run `python3 bootstrap.py H1` with its actual short name. Install that output once in its dedicated Chat task. Preserve existing identity, history, schedule and registration. L1's registered prompt is fingerprinted and loads this configuration via the mandatory home workforce files instead.
* To change priorities, update focus or role guidance. Set mode to `hold` to withhold new discretionary work. The scheduler still wakes and mandatory recovery continues. Roles, lanes, model settings and timer changes are outside config. Only home controls can authorize work.
* Run `python3 -B -m unittest` and `python3 bootstrap.py` before publishing. Inspect the diff for privacy and scope. No scheduler IDs, private prompts, credentials or inbox data here. Revert a bad config commit on main and verify the next private report's pin. Missing or conflicting configuration stops new discretionary work. A reviewer can still serve an accessible sibling under the normal rules.
* The director checks reported pins, not just schedule status. An unavailable pin means adoption is unknown. New workers require separate registration and a supported role. The director can adjust the twelve current entries without reinitializing conversations.
