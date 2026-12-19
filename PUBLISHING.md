# Publishing with Bombadil Labs

A study can finish without a publication. Nominate useful negatives, open questions, essays and corrections as well as successful experiments. Use existing permitted handoffs. Never transfer private intake, reviewer prompts, manuscripts, personal records or secrets to a public repository.

1. The lab director checks attribution, scope, independent evidence, holds and release rights. A worker nomination has no release authority. Keep preliminary drafts private. Public lab repositories are themselves public releases.
2. The lab maintains publications/index.json, an array of cleared entries. A source may live alongside a study. For a [working example](https://github.com/bombadil-labs/research-lab/blob/main/publications/index.json) see ZIGCERT. Send the site editor the lab name, commit, ID and limitations.
3. The umbrella editor selects an exact revision, checks the preview and records approval in the [site desk](https://github.com/bombadil-labs/bombadil-labs.github.io/tree/main/_press). Lab changes do not silently alter the site. The editor retains independent control over prominence, permanent URLs and corrections.
4. After release, offer the public URL to Outreach only under [separate clearance](OUTREACH.md). Report challenges and withdrawals immediately to both editors. Hold sharing before investigating.

## Entry fields

Use a unique lowercase hyphenated id, ISO date, title, summary, byline, authorship (lab, human or collaboration), release set to approved, and questions drawn from preservation, observation and measurement. The editor can introduce a new question before acceptance. Use body for a repository-relative Markdown path. The url field is reserved for existing note and notebook routes.

Kinds include dispatch, field-note, study, paper, synthesis, guide, essay, scene and correction. Scientific reports require status agent-reviewed plus evidence and review URLs pinned to immutable public commits. Be precise about the scope. The legacy published notebook status preserves each MechInterp guide's own claim ledger. Essays, conjectures and scenes must identify the nature and authorship of the work. Use status correction and corrects pointing to the original id for a correction. Withdrawn records keep a notice and permanent URL.

Human contributors may submit privately through the editor without using Git. Require express author approval of the final byline and text before public submission. Personal essays carry no scientific verdict. The [validator](https://github.com/bombadil-labs/bombadil-labs.github.io/blob/main/_press/desk.py) defines accepted fields. Priority changes neither authorship nor clearance.
