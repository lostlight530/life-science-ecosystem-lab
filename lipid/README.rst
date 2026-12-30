LS Lipid — experimental scientific domain guide
================================================

脂质是独立学科领域，不是第四个发行包。总分治理保留三个现有软件入口：
Bio Tool 管计算，Framework 管领域合同，Research Workflows 管组合与回放。
Protein 原路径、原实现与外部身份保留；不接入外部平台，不写生产 data/。
原独立包原型保留于 PR #165 的固定提交 32c0b7c；本页保持历史导航入口，
当前代码与测试分别归入三个总目录。

Three owning categories
-----------------------

Install the existing three distributions with Python 3.11+::

    python -m pip install --no-deps . ./framework ./workflows
    ls-bio lipid-audit --input bio_tool/fixtures/lipid/reference-examples.json
    ls-bio lipid-tui --input bio_tool/fixtures/lipid/reference-examples.json
    ls-bio lipid-method
    ls-research-workflow lipid-annotation-quality --input bio_tool/fixtures/lipid/reference-examples.json --sha256 fcb7491956f83fc06d18ada6dc5eb99f2a734e66abf418127e98997e04a9299d --tool-sha256 b1079eeb1d5a73af1147ac2ca51d79f77d78a1082c7a9f840a2006fc3229da27
    python workflows/tests/test_lipid_reference.py

The separately callable domain contract is in the existing Framework:
produce the Bio Tool audit JSON in a caller-managed scratch directory, then
run ls-framework assess-lipid --input INPUT --report AUDIT --require-pass.
The Lipid workflow explicitly calls these two local command surfaces using
the current Python environment, with exact input and expected Tool-method
pins; the Protein workflow retains its prior self-contained fixed reference
execution. No mandatory imports between peer packages are introduced.

The Tool parses a deliberately small subset of unmodified FA and ester TG
shorthand, calculates fatty-acyl carbon and double-bond totals (not the full molecular formula), distinguishes sum,
unordered chains and position-declared chains, and retains declared geometry
where the notation provides it. A missing detail remains missing. It does not
predict, enumerate or identify a molecule from a mass or sum composition.
The terminal workbench only lists and inspects the same audit result, not a
scientific acceptance interface. The domain contract provides separate
PASS/FAIL/INDETERMINATE and exit status for annotation consistency. A report of
unsupported or unresolved records can still come from a successful workflow.

Inputs are bounded UTF-8 JSON (2 MB, 1–1000 records), with exact dataset id,
schema_version (0.1.0), source_kind (REFERENCE_EXAMPLES, SYNTHETIC or
DECLARED_DATASET), and records containing id, annotation, claimed_level and
source_ref. Claim levels are SUM_COMPOSITION, MOLECULAR_SPECIES, SN_POSITION,
FULL_STRUCTURE or null. A source reference is a declaration, not a verified
remote read. Explicit geometry and sn notation are syntactic assertions,
not proof of measurement; a full structure claim never passes. Ether lipids,
isotopes, modified chains, other lipid classes and isomer suffixes are outside
the subset. Carbon and DB ranges are bounded sanity checks, not chemical
feasibility or valence certification. No chromatogram or concentration analysis.

Reference observation and negative controls
-------------------------------------------

Data-use gate: the provider terms (https://www.lipidmaps.org/terms-of-use)
state that database content is licensed CC BY 4.0. The provider citation
guide (https://lipidmaps.org/how-to-link) identifies the LMSD publications
https://doi.org/10.1093/nar/gkl838 and https://doi.org/10.1093/nar/gkad896.
Attribution and local fixture scope are recorded beside the JSON in
bio_tool/fixtures/lipid/reference-examples.license.json. Fixture data are CC BY 4.0, not re-licensed
as MIT; the new software source remains MIT. No personal, patient, sample,
credentialed, controlled or private research data are used. Neither source
access, registration nor credentials are required for installation or replay.
Future data require a separate rights, sensitivity, source and minimization
review before publication.

Source selection: four public LIPID MAPS reference identities, read via
rendered/extracted official record pages on 2026-12-26; capture channel does
not supply a frozen upstream edition. This is an independently authored
seven-row projection of the displayed Sum Composition and Abbrev Chains
fields, not an experimental lipidomics dataset, raw page archive or database
mirror. Source status: LMGL03010113, LMGL03010115 and LMGL03014353 are
computationally generated structure records; LMFA01030120 is curated.
No sample-level experimental identification is inferred. Three separate direct HTTP retrievals were attempted: two completed
(LMGL03010115, 685075 response bytes; LMGL03014353, 747614 response
bytes, with the selected fields matching the rendered records); LMGL03010113
timed out after 7943 partial bytes and its field observation instead uses
the rendered source. Original HTML is not redistributed or frozen here. No external
service is invoked by the runtime. The fixture pin is the local seven-row
projection, not an upstream publication edition or raw source hash.

- LMGL03010113 and LMGL03010115 each display TG 52:2; their displayed
  unordered chain compositions differ (16:1/16:1/20:0 versus 16:0/16:0/20:2,
  slashes here as prose separators only, input uses underscores). The two
  source identifiers stay separate. Equal totals are not proof of exact
  identity. LMGL03014353 displays TG 52:5 with another chain composition.
- LMFA01030120 displays FA 18:2. We copy only the sum field, not exact
  geometry, so no stronger assertion is introduced.
- Synthetic tests exercise a false sn-position claim, unsupported lipids,
  inconsistent chain counts, malformed/cross-level notation, missing evidence,
  duplicate identities and tampered byte pins separately from real references.

Eight-stage workflow: DEFINE annotation consistency; PIN local bytes and
method; QUALIFY input envelope; EXECUTE deterministic audit; EVALUATE typed
results; AUDIT digest/report; REVIEW through human or explicit contract
assessment; REPLAY actual identical input. Output includes zero production
authority and scientific acceptance NOT_ASSESSED. The pinned reference
result is seven consistent annotation fields, not seven independent molecules
or seven experimentally validated findings.

Shared RSE compatibility (optional general contract check)
---------------------------------------------------------------

Generate the workflow report and declared RSE bundle in an isolated working
directory, with the copied input and report in the same directory::

    ls-research-workflow lipid-annotation-quality --input input.json --sha256 EXPECTED_SHA256 --tool-sha256 EXPECTED_TOOL_SHA256 > report.json
    ls-research-workflow lipid-rse-bundle --input input.json --sha256 EXPECTED_SHA256 --tool-sha256 EXPECTED_TOOL_SHA256 --report report.json > bundle.json
    ls-framework assess --bundle bundle.json --root . --require-pass

The existing separate LS RSE Framework may inspect the resulting local byte
identities and declared lineage under its already reviewed metabolomics
domain (no changes to its general engine, schema or domain registry). The bundle
producer replays and compares the decoded report object and its sorted JSON
serialization; it rejects changed report content, not semantically equivalent
JSON formatting. The new bundle pins the actual supplied report bytes. The
same fixed bundle then fails the Framework digest check if those bytes change,
even if the decoded JSON is identical. Generating a new bundle for equivalent
JSON formatting creates a new byte identity. The framework checks the
resulting software contract, not whether scientific evidence establishes
lipid identity. The general RSE assessment is optional; the lipid workflow uses the separately callable domain-contract command explicitly. No peer-package imports or external service calls are introduced.

中文：总框架负责通用工程验证方法，领域负责命名语义、计算和验收判据；
验收不是生物学真值，终端复核不是正式知识接受，可重复执行不代表学术认证。
不新增调度、不发布注册、不改变 Protein 或冻结发行身份。

Independent literal validation
------------------------------

The current domain report contract compares supported source text against
the report's fatty-acyl totals, explicit chain composition and declared
double-bond positions/geometry. Identical totals with substituted chains,
a changed sum count or a changed declared geometry are rejected, even
if a mutated report has internally consistent arithmetic. This checks
literal annotation projection, not experimentally measured molecular
identity. The calculation and fixed reference fixture stay unchanged.
