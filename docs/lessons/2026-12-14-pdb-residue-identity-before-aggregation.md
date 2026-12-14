# Public research lesson · Normalize identity before aggregation (2026-12-14)

## DEFINE / PIN / QUALIFY

Question: does the live Bio Tool interpret the fixed-width PDB residue sequence number as an integer before counting distinct observed CA positions? [wwPDB coordinate format 3.3](https://www.wwpdb.org/documentation/file-format-content/format33/sect9.html) identifies resSeq (columns 23–26) as Integer, iCode (27) separately. This is a bounded parser correctness experiment, not full PDB conformance or biological validation.

Pinned main [3b3e96de](https://github.com/lostlight530/life-science-ecosystem-lab/commit/3b3e96dee47714bdc0b3fa2323f5d09ae2f99f1e), tree `5afa5fad8c12a4507e8056c2e1d7a908c211f9b0`; original Bio source blob `0279c1d243efc570a5d3e7f8722cf14c32bfaa08`, SHA-256 `add2bf7d682353872a2150446233ecba28b03f930f6f7e779cc0926362157bcd`. The experimental Workflows reference copy has that same blob, intentionally pinned to its original source commit. Local Git network resolution failed; recovered Python source text was independently hashed to the exact Git blob before execution. No production write.

## EXECUTE / EVALUATE

Actual local Python 3.13.5 execution on December 14: compile the recovered original and candidate, invoke analyze_pdb on nine temporary synthetic fixed-column files in each implementation. Candidate blob `3602577c5fc2bab242029f4595063fb0585a22ae`.

| Control | Original | Candidate |
| --- | --- | --- |
| Same chain, resSeq 1 and 0001, same residue | PASS, 2 | WARN, 1, DUPLICATE_CA |
| Same numeric position, ALA vs GLY | PASS, 2 | REJECT contradictory CA |
| Double minus --1 | PASS, 1 | REJECT malformed number |
| Unicode superscript digit | PASS, 1 | REJECT malformed number |
| Negative -1 | PASS, 1 | PASS, 1 |
| Distinct insertion codes | PASS, 2 | PASS, 2 |
| Distinct chains | PASS, 2 | PASS, 2 |
| Exact duplicate | WARN, 1 | WARN, 1 |
| Distinct numeric sites | PASS, 2 | PASS, 2 |

9/9 candidate expectations met, four changed outcomes and five unchanged controls. Synthetic input SHA-256 for the first four respectively: `121909afdd52d36a2f3d8b8eb038f15f9fa0a83c1abd57b1c9f7ea78e12d7148`, `8880b004a6922fd965ab10d080a8623ba9d46c790355aac7922211e86cc096a5`, `f024bd479314064468c6a8f9c585ac145678725e7f10657c605321866e9b6117`, `1ea3303375307d8dda409c898ca33a74a2a7c50f4356428ce63dc7bb41036048`. Reproduce semantic controls using [native regression](../../tests/test_bio_tool.py); the test helper has its own fixture bytes.

## AUDIT / REVIEW / REPLAY

Causal mechanism: the old key retained text and lstrip("-").isdigit() admitted repeated signs and non-ASCII digits. Restrict to ASCII optional single minus and digits, then key by integer plus insertion code inside each chain. Preserve source-byte digest and insertion/chain identity. A duplicate after numeric normalization is not a new independent observation. Distinct biological conformations, nonstandard residue chemistry, alternate-location policy, chemical geometry and full PDB validation remain outside this correction.

Do not overwrite the frozen experimental source copy just to make current and historical results equal; its [source pin](../../workflows/src/ls_research_workflows/origin.py) defines a different reference version. A future upgrade requires a new explicit source pin and replay. Hosted checks and independent local tests remain separate. No accepted biological result, production authority, new release or institution certification.
