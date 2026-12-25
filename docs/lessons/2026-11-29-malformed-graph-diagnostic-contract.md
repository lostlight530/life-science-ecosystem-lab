# Public research lesson · A rejected input can still expose an error-contract defect (2026-11-29)

[Causal machine witness](../provenance/2026-11-29-graph-diagnostic-causal-replay.json) · [PR #95](https://github.com/lostlight530/life-science-ecosystem-lab/pull/95)

**Temporal scope:** evidence/lesson date 2026-11-29 (Asia/Shanghai review chronology unless the linked witness specifies UTC); retrospectively compiled 2026-12-10 against repository main `3a5493859c3e59b6845f8116189765a231554be1`. Preserve each source's actual cutoff. This is a source-based synthesis of previously observed evidence, not a claim that the original experiment or historical execution was rerun on December 10.

## DEFINE / PIN / QUALIFY

At source 3f7dc1ac11d4e4e4a8b73809023f3c9e10f4c241, append an empty object to a temporary relations.jsonl copy. The original CLI exited 1 with KeyError: 'id'; malformed input was rejected, but the intended diagnostic was not controlled. The repaired CLI exits 2 with an invalid graph relation fields diagnostic; six malformed controls were exercised and three valid graph outputs stayed byte-identical.

## EXECUTE / EVALUATE — transferable lesson

Rejection, expected exit status, stable diagnostic and preservation of valid output are independent properties. Fix the smallest input validation boundary, not accepted graph bytes or scientific algorithms.

## AUDIT / REVIEW / REPLAY

Use the recorded original input, exact patched source and positive/negative replay. A counterexample must fail under the old diagnostic contract and pass the corrected one without relaxing rejection. No accepted data changed or scientific impact was established.

**Disposition:** evidence-backed engineering lesson; no new scientific claim, native acceptance, external certification, release or production permission. Public source IDs and bounded diagnostics only.

## Separately dated transfer check — 2026-12-24

The same distinction was independently tested at a different interface, the Evidence Tool's `audit-knowledge` command, against main [84c159d3](https://github.com/lostlight530/life-science-ecosystem-lab/commit/84c159d3ebebb350c9152198228f69f59dbf8dfa). Use the accepted map as a read-only positive control; mutate only a temporary copy and recompute its map digest so the comparison isolates structural validation rather than digest mismatch. Nine controls: array node ID, object edge source, array edge evidence digest, string record count, null source count, missing record count, boolean source count, floating-point topic fragment count and floating-point topic source count. The original structural-only API raised TypeError for five cases and returned PASS for four; the repaired CLI returned exit 1 with a digested FAIL report for all nine. A current-map structural failure abstains from source binding, and malformed historical baselines prevent comparison.

The bound positive control (three topics, 26 fragments, no human labels) returned the identical report SHA-256 before and after correction: `e5dc7742aceff6b2c108a08a9b21145bb9dd9adc032d44a2bde87c64b1e5b323`. The checks transfer the diagnostic principle, not the original Graph CLI evidence or a scientific conclusion; no governed bytes, accepted state or human labels were modified.

## Separately dated transfer check — 2026-12-25

**DEFINE / PIN / QUALIFY.** In the Evidence Tool candidate validator at [main `ca454e71`](https://github.com/lostlight530/life-science-ecosystem-lab/commit/ca454e71a22e65a9078dfb82a6d72ae6658d2404), distinguish a correctly recomputed envelope digest from a correctly typed provenance identity. The accepted 15-record candidate at that revision (output digest `75575aaabd720f5a20c390c0c22ed7c2a4a78a3a5870ee0e6ff582d55a8de969`) is an unchanged positive control. The regression uses existing synthetic example records and topic profile, with legitimate all-digit SHA strings.

**EXECUTE / EVALUATE.** Recompute dependent input, snapshot, source-list and output fields after changing a raw byte count to a boolean or a Git commit, tree or Blob SHA to a JSON number. Independently reseal a numeric profile digest with a noncanonical snapshot ID, and aggregate a metadata-only record with a numeric content SHA-256. The pinned implementation accepted all six malformed controls. Arrays, null and strings at the top level raised AttributeError instead of a controlled failed verdict (three cases). The corrected validator rejects all nine controls without integer-to-string digest coercion; numeric-looking strings remain valid.

**AUDIT / REVIEW / REPLAY.** The previous accepted candidate still validates, strict state verification and graph verification preserve 17 entities, 26 relations and 11 events, and the source-bound positive quality report digest remains `e5dc7742aceff6b2c108a08a9b21145bb9dd9adc032d44a2bde87c64b1e5b323`. Compare source revision, negative cases and result rather than interpreting the six type variants as six scientific findings. The regression changes no approved source, scientific method, digest algorithm, accepted data or production authority; synthetic input-shape failures do not establish a historical production incident. The source-bound positive checks establish candidate-relative structure, not independent source authenticity or biological truth.
