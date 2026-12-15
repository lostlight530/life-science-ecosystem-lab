# Public research lesson · Upstream content evolution and downstream knowledge propagation (2026-12-15)

[December 15 provenance observation](../PROVENANCE.md) · [Daily and Continuity evidence](../DAILY_SELF_CHECK.md) · [PR #138](https://github.com/lostlight530/life-science-ecosystem-lab/pull/138)

## DEFINE / PIN / QUALIFY

Question: can stable selected-document identities, fragment counts and graph cardinalities conceal a material change in retained knowledge and provenance? The falsifiable alternative is that the new state differs only in source revision metadata, or that equal counts imply equal content. Compare the immediate pre-acceptance main [35d65971](https://github.com/lostlight530/life-science-ecosystem-lab/commit/35d65971871fb1b172d33e6adea9f0584f25d6f5) and accepted [575c3959](https://github.com/lostlight530/life-science-ecosystem-lab/commit/575c3959d386eb5e7bf127b22dfe82c1921d1296), native [Run 49374686652](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/49374686652), attempt 1, and [APPLIED Receipt](../../data/receipts/gh-49374686652-1.json). Review date December 15 Asia/Shanghai; receipt logical date December 14. The underlying observation is retained in Provenance; this lesson adds a comparative method, not another native execution.

## EXECUTE / EVALUATE — compare identity, payload and projection separately

Fresh read-only comparison of both fixed trees' candidate, knowledge and graph manifests during the lesson review yields:

| Observable | Previous | Accepted | Interpretation |
| --- | --- | --- | --- |
| Selected document identities (source, repository, path) | 15 | 15 | Exact same set |
| Records with changed source Commit | — | 3 | Revision delta, not three text changes |
| Records with changed normalized text SHA-256 | — | 1 | LifeMonitor README only |
| Topic fragment counts (metadata / monitoring / registration) | 10 / 3 / 13 | 10 / 3 / 13 | Stable counts, not identical content |
| Knowledge digest | daef2e7a... | 0c325cbd... | Changed |
| Graph entities / relations | 17 / 26 | 17 / 26 | Stable cardinalities |
| Graph entity / relation array digests | 2f80c1b9... / 47896b88... | 8fde06f2... / 06cfd883... | Both changed |

The LifeMonitor README versions [7649406c](https://github.com/crs4/life_monitor/blob/7649406c11c5c04eebc5ca61926f5dbe30469c82/README.md) and [6a0e43a4](https://github.com/crs4/life_monitor/blob/6a0e43a48ad2c0f3395cf7e1c8962d9318584916/README.md) match the retained normalized texts and original Blob identities in the preceding source review. Two naturally occurring revision-only contrasts, LifeMonitor `docs/wfhub-setup-notes.md` and SEEK `README.md`, change source Commit but not normalized text SHA-256. These are observed comparisons, not randomized or synthetic interventions.

The accepted memory reports UPDATED for monitoring and registration, UNCHANGED for metadata, with all three remaining MULTI_SOURCE. The Daily institutional probe for LifeMonitor is separately recorded as INCONCLUSIVE_NETWORK, while the source document change is established. Do not infer deployment success or service outage from either observation.

## AUDIT / REVIEW / REPLAY — transferable method

Use a stable document identity key, compare revision and normalized payload digests independently, then compare each projection's cardinality, digest and semantic delta. Bind the result to the native execution and accepted receipt/event rather than relying on successful CI. A count-only equality oracle misses this observed change; a revision-only oracle incorrectly labels the two unchanged texts as modified content. Equal counts and changed digests do not by themselves establish a semantic improvement, nor isolate the sole causal effect of the changed README: multiple source revisions changed together, and an intervention holding other revisions fixed was not performed.

For replay, retrieve the two pinned commits' candidate, knowledge, graph manifest and receipt; join records by source/repository/path, compare commit and content digests, compare topic counts and graph digests, and check the prior review's independent hash and artifact evidence. If a future claim requires causal isolation, vary the single source payload while holding other source revisions, profile and method constant in an isolated proposal-only experiment. That counterfactual experiment is not claimed here.

This extends [acceptance is not discovery](2026-11-24-acceptance-is-not-discovery.md) and [candidate-relative binding](2026-11-26-candidate-relative-binding-and-method-transfer.md) with a concrete opposite-text-change contrast and stable-cardinality failure oracle. No duplicate raw archive, new production write, new biological result, external certification, or claim of scientific validity.

**Disposition:** `CONTENT_CHANGE_BOUND / REVISION_ONLY_CONTROLS_OBSERVED / CARDINALITY_NOT_CONTENT_IDENTITY / CAUSAL_ISOLATION_NOT_EXECUTED`
