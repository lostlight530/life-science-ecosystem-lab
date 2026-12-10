# Public research lesson · Correct the independent oracle before diagnosing the implementation (2026-11-28)

[Run and source witness](../provenance/post-998-to-1015-observation-2026-11-28.json) · [Artifact replay](../provenance/2026-11-28-independent-artifact-byte-replay.json) · [Portable recovery](../provenance/2026-11-28-portable-independent-recovery.json) · [Regression](../../tests/test_nov28_portable_recovery.py)

**Temporal scope:** evidence/lesson date 2026-11-28 (Asia/Shanghai review chronology unless the linked witness specifies UTC); retrospectively compiled 2026-12-10 against repository main `3a5493859c3e59b6845f8116189765a231554be1`. Preserve each source's actual cutoff. This is a source-based synthesis of previously observed evidence, not a claim that the original experiment or historical execution was rerun on December 10.

## DEFINE / PIN / QUALIFY

A naive raw-substring oracle matched only 6/26 fragments; contract-normalized folded/truncated excerpts matched 26/26. An independent inspection digest initially included the excluded object field, and matched after correcting the oracle. With Git DNS unavailable, portable recovery verified all 39 Python source blobs; four rebuilt outputs matched bytes. A successful institutional Run contained FAIRDOMHub TimeoutError/INCONCLUSIVE_NETWORK.

## EXECUTE / EVALUATE — transferable lesson

Independent implementation does not imply independent semantic correctness. Pin normalization, excluded fields, source bytes and output contract; discriminate oracle defect from implementation defect. Recover a bounded executable source set by exact Git Blob rather than call a partial crate a full checkout; separate network-probe uncertainty from parent success.

## AUDIT / REVIEW / REPLAY

Replay the existing recovered-source and digest controls; retain the initial mismatches and corrected comparison instead of silently changing the oracle. No full Git/CWL checkout or network root cause was established, and the 26 matches are not scientific relevance labels.

**Disposition:** evidence-backed engineering lesson; no new scientific claim, native acceptance, external certification, release or production permission. Public source IDs and bounded diagnostics only.
