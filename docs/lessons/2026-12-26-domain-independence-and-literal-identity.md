# Public research lesson · Domain independence is not distribution independence (2026-12-26)

**中文：学科独立不等于软件包独立，数值一致不等于对象身份一致**

**Temporal scope:** 2026-12-26 Asia/Shanghai; compiled after the source and integration review at main `306b0e93184a3080cdcae0489585f3bf3f9de7ba`, tree `9f923646ba5dba4c54c9f452cef55ca78a75753e`. This is a retrospective synthesis of the actual December 26 prototype, migration and negative-control evidence, not a new execution of those historical experiments.

## DEFINE / PIN / QUALIFY — separate the units

A second scientific domain needs independent semantics, input qualification, calculation, report contracts and replay, but need not have a new distributable package, registry identity or schedule. Conversely, sharing a general software contract must not make a domain-specific claim automatically valid.

The [prototype PR #165](https://github.com/lostlight530/life-science-ecosystem-lab/pull/165) (merged commit [32c0b7c](https://github.com/lostlight530/life-science-ecosystem-lab/commit/32c0b7c3901f38a03ad5c7caa2b240ae9d487df1)) initially used an isolated Lipid distribution with a Tool, domain contract and workflow. The maintainer-directed [PR #166](https://github.com/lostlight530/life-science-ecosystem-lab/pull/166) (merged commit [f5c15407](https://github.com/lostlight530/life-science-ecosystem-lab/commit/f5c15407f824e7840473da988674769212533632)) superseded that unpublished distribution by nesting the scientific domains within three existing software categories. It preserved the original Protein CLI, fixed-reference workflow, general RSE engine and existing published identities; no external service or new native authority was introduced.

A public reference projection used seven selected fields from four LIPID MAPS records. Its [license notice](../../bio_tool/fixtures/lipid/reference-examples.license.json) distinguishes CC BY 4.0 data from MIT software and excludes person-level data, samples and original pages. The earlier source review retained a timed-out direct request and separately available rendered fields. The fixture is not an experimental lipidomics dataset, and the original external pages were not acquired as complete immutable bytes.

## EXECUTE / EVALUATE — two complementary identity checks

### 1. Migration with an invariant boundary

The two source trees before and after the category migration expose the same Git Blob IDs for the moved fixture (`608c0725e01723bab12f1cd70eb4219322ce18f6`) and its license notice (`59a3cdeb4439437be5351704214e828906a4980e`). The December 26 migration review independently installed the three existing Wheels, replayed the original Protein and the new pinned Lipid workflows, checked deterministic output and rejected a wrong Tool method pin and a tampered report. See the actual [PR #166 evidence](https://github.com/lostlight530/life-science-ecosystem-lab/pull/166). This proves the recorded migration preserved the tested bytes and interfaces; it does not prove arbitrary future domains or new published packages are supported.

### 2. Integrity is necessary but insufficient for semantic identity

The [PR #167 correction](https://github.com/lostlight530/life-science-ecosystem-lab/pull/167) retained three false-PASS counterexamples in the domain validator rather than changing the Tool or common engine. In the [fixed regression source](https://github.com/lostlight530/life-science-ecosystem-lab/blob/306b0e93184a3080cdcae0489585f3bf3f9de7ba/framework/tests/test_lipid_domain.py), supplied annotations and reports are synthetic, and the negative cases are constructed to test the relation between the declared literal and the derived fields.

| Supplied annotation | Inconsistent report field | Original / corrected verdict |
| --- | --- | --- |
| TG 52:2 | Carbon total changed to 53 | PASS / FAIL |
| TG 16:1_16:1_20:0 | Chains replaced by 16:0_16:0_20:2; total remains 52:2 | PASS / FAIL |
| FA 18:1(9Z) | Declared bond geometry replaced by E | PASS / FAIL |

Matching chain and geometry controls pass after correction. The independent bounded literal projection checks the supported declaration against the report, without claiming that the declaration identifies an actual molecule. A checksum can establish byte identity and totals can establish arithmetic consistency; neither alone establishes the claimed relationship. This contrasts with the [Protein raw-identity correction](2026-12-14-pdb-residue-identity-before-aggregation.md) and [typed candidate diagnostic transfer](2026-11-29-malformed-graph-diagnostic-contract.md): preserve the identity required by the claim before performing reductions or accepting a sealed report.

## AUDIT / REVIEW / REPLAY — transferable decision

- Preserve package/import and public registration boundaries when a scientific domain is added; distinguish an internal domain, an independently callable asset, a distribution and a registry record.
- Check input identity, source rights, exact declared method, tool execution, domain-contract result, general RSE assessment and scientific acceptance separately. Use separately defined positive controls and deliberate same-total identity substitutions, not only malformed syntax or checksum flips.
- Re-evaluate the admissibility intersection of composed components rather than assuming the widest per-component contract applies to the whole workflow; the earlier [December 11 component-boundary replay](../PROVENANCE.md#december-11--independent-experimental-suite-recovery-and-component-boundary-replay) provides a resource-limit contrast.
- Preserve the earlier prototype commit and source license, verify the changed and protected paths, test the original domain as well as the added domain, then compare exact-head CI with actual main-push results. A review under a shared owner authorization is not independent institutional certification.

The [owning source audit](../PROVENANCE.md#december-26--domain-alignment-current-contract-audit) retains actual negative evidence, 428 local tests and separate replay scopes; the [post-merge Validate Run](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51912619376) and [Bio Run](https://github.com/lostlight530/life-science-ecosystem-lab/actions/runs/51912619413) are distinct hosted executions. The operating authority remains the existing [domain expansion SOP](../MAINTENANCE.md#scientific-domain-expansion-sop--generalcategory-and-domain-separation), not this lesson.

中文：新增学科时先拆分软件职责与学科语义，再分别验证输入、计算、报告和实际调用；独立学科不要求重复建设软件包或外部登记。保持原始数据来源许可与固定证据不变，保留同总量而不同组成、同位置而不同几何等反例；工具执行和工程验证不代替分子真实身份、科学有效性或生产接受

**Disposition:** evidence-backed research software engineering lesson; no new scientific result, production receipt, external integration, release or institutional endorsement is inferred. This review does not independently reacquire LIPID MAPS source pages or rerun the earlier experiments.
