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
