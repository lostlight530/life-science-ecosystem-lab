# Optional external Agent research task

Copy into your own task system or issue/PR; **do not** create a new GitHub Actions schedule for this template

**Task identifier:** <stable-id>
**Research question:** <falsifiable investigation>
**Task class:** <source research / software development / independent replay / historical audit / supporting-infrastructure review / existing template maintenance>
**Allowed paths / untouched assets:** <explicit boundary>
**Scope:** <domain or hypothesis; not an automatic native topic-registry change>
**Time window / cutoff:** <UTC ISO date range>
**Read-only sources:** <public repositories, official standards or external citations>
**Allowed actions:** network research, local evidence inspection, draft and reviewed PR
**Disallowed actions:** bypass source registry, directly mutate accepted `data/`, invoke `persist=true`, claim enrollment or biological verification without proof
**Desired deliverables:** source URLs, immutable Git revision, actual observations, input/Artifact digests, controls, findings vs uncertainty, owning files and necessary proposed improvements; apply DEFINE → PIN → QUALIFY → EXECUTE → EVALUATE → AUDIT → REVIEW → REPLAY within the actual scope
**World-line anchor:** new handoff JSON declares `base: {commit, observed_at}` (immutable base SHA + UTC observation instant) — see SOP fresh-state protocol; local shape validation does not prove GitHub freshness, and the reviewer must supply an independently fetched `--expected-base-sha` for equality check
**Output:** structured handoff JSON, optional review Markdown, exact issue/PR/CI references or `NO_FINDINGS`
**When incomplete:** report `PARTIAL`, `BLOCKED` or `UNKNOWN` with actual evidence and unexecuted checks; report `NO_CHANGE_REQUIRED` for a maintenance review with no necessary change. Do not fabricate success or create redundant files.
**Archive / release (if warranted):** <prior tag, candidate SHA, material change, evidence and unresolved blockers; otherwise not applicable>. Preparation does not authorize publication.
**Schedule:** set separately in Jules / GPT / other Agent scheduler, if desired
**Review owner:** repository maintainer; no implicit automatic approval. Separate source/contract review, evidence/replay and integration/readback; hosted CI is not independent local execution.

Run `ls-evidence validate-handoff --input <handoff.json> --topics evidence/profiles/topics.json` for machine-readable proposal shape checks

## Scientific-domain extension (only when applicable)

Record the owning software category and domain independently: Bio Tool
calculation and CLI/TUI; Framework domain-specific report contract versus
general engineering engine; Research Workflows pinned execution and replay.
Follow the [domain expansion SOP](../../docs/MAINTENANCE.md#scientific-domain-expansion-sop--generalcategory-and-domain-separation).
Record dataset identity, explicit reuse rights, privacy review, domain
acceptance criteria, actual independent tests and unchanged established
identities. A new domain is not a new native profile, production writer,
package registration or scientific acceptance.
