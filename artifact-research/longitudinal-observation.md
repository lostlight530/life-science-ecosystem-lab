# Longitudinal Observation | 长期运行观测

这一层含 260 个不同内容对象，价值在连续时间证据，而不在重复显示绿色结果，实际报告覆盖 2026-11-29 至 2026-12-28 的可恢复报告区间，不能将其当作从 10 月建仓以来每一天的完整原始观测

## 一、将机构公共探测与项目运行分离

86 份机构报告对应六个端点，包含 516 个检查位置

| 探测状态 | 数量 |
|---|---:|
| HTTP 响应 | 134 |
| HTTP 重定向 | 26 |
| 网络结果不确定 | 14 |
| 离线模式未执行 | 342 |
| 合计 | 516 |

实际尝试为 174 次，160 次得到 HTTP 响应或重定向、14 次结果不确定。342 个 NOT_RUN_OFFLINE 不属于真实网络探测分母。86 份报告中 74 份没有不确定项，11 份有一项，一份有三项

该数据适合研究探测覆盖、网络不确定性与模式切换，不适合计算平台正常运行时间、机构服务可用率或账户授权。HTTP 状态也不直接验证科研软件身份

## 六个端点的归档探测位置 / Per-endpoint probe opportunity

基于原始归档中 [15 份 report-bodies JSONL](../artifacts/reports/) 的 276 个可读结构化成员重新解析，仅纳入 86 个 `INSTITUTIONAL_PUBLIC_DEFAULTS_SELF_CHECK` 报告；按每项 `id` 与 `observation.result` 分组，29 份为 `PUBLIC_HTTP_READ_ONLY`，57 份为 `OFFLINE_CONTRACT_ONLY`，每个端点分别有 29 个报告记录的在线探测位置与 57 个离线未执行位置；本次重算读取归档报告，不单独复验历史网络请求执行回执

| 端点 ID | 归档在线探测 | HTTP 响应 | HTTP 重定向 | 网络结果不确定 | 离线未执行 |
|---|---:|---:|---:|---:|---:|
| ls-login | 29 | 0 | 26 | 3 | 57 |
| workflowhub | 29 | 29 | 0 | 0 | 57 |
| lifemonitor | 29 | 19 | 0 | 10 | 57 |
| openebench | 29 | 28 | 0 | 1 | 57 |
| fairdomhub | 29 | 29 | 0 | 0 | 57 |
| bio-tools | 29 | 29 | 0 | 0 | 57 |
| 合计 | 174 | 134 | 26 | 14 | 342 |

计算：归档在线探测位置占已归档检查位置 `174/516 = 33.72%`；得到 HTTP 响应或重定向占归档在线探测位置 `160/174 = 91.95%`，但占全部位置为 `160/516 = 31.01%`；网络结果不确定占归档在线探测位置 `14/174 = 8.05%`；四个数值分别回答报告记录的执行覆盖、在线位置响应覆盖、全位置响应覆盖以及在线位置的不确定性

14 个不确定结果中 lifemonitor 占 10 个，ls-login 占 3 个，openebench 占 1 个；这仅定位已恢复报告中的不确定证据分布，不是三个端点的故障率排序，也不能从 29/29 的响应记录推导工作流注册、授权、服务 uptime 或科研使用；57 次离线位置不计入失败分母；原始 Run 可能包含其他检查及未保留的证据，约定的端点、取样时间及执行模式也会限制外推

**English synthesis:** The retained archive permits a per-endpoint comparison under equal observed opportunities: each endpoint had 29 report-recorded online probe positions and 57 offline-only positions; this retrospective calculation does not independently rerun or verify past network requests. The 14 inconclusive observations concentrate in three endpoint IDs, with 10 for lifemonitor, three for ls-login, and one for openebench. This is an archive-bound evidence-availability pattern, not a continuous uptime measurement, causal network diagnosis, institutional accreditation, or proof that the remaining endpoints had healthy application services. Response coverage uses the archived online-probe denominator; recorded execution coverage uses all retained report positions. The counts are derived from existing report bodies and reconcile to [the fixed research index](research-index.json), not a new remote probe or extension of the historical cutoff.

## 二、项目执行与文件合同

86 份独立执行报告绑定 86 个 Run，其中 schedule 29、push 27、pull_request 30。每份执行报告声明 11 个检查，共 946 个检查结果为 PASS，无报告中的 blocking 或 advisory failure

86 份文件合同报告共包含 5,496 个 PRESENT 检查项，报告状态均 PASS，无报告记录错误。文件存在和摘要身份并不等于科学方法经过验证，内部嵌套报告仍可能保留更严格的未决状态

另有两个不同 validated-head 文本对象，作为精确候选验证身份的引用，而不是两项独立科研成果

## 三、时间序列的解释边界

不应建立任意合并的时间统计：86 个机构报告、86 个项目执行报告和86 个文件合同报告是不同观测维度，不能相加当作 258 个独立实验

以后可围绕已实际发生的 Run 建立每个观测窗口的关联键：实际 UTC 创建、执行、上传、对账与后续状态复核分开。对比不同事件来源时应保留 schedule、push 与 pull_request，避免将工程 CI 跨分母汇总为自动生产频率

## 四、Artifact 可见性不是历史执行的唯一依据

初始 1,047 份可见对象中，1,040 份原始 ZIP 经大小、摘要和 CRC 验证后展开；七份在再读时已经超过提供方原设到期时间，但七个原始上传 Job 日志仍能核对 Artifact ID、大小与摘要。另一个首次取得失败的对象在独立复核后成功恢复，初次失败原因保持未知

这形成可复用的证据分层：GitHub Run → Job 上传回执 → Artifact 元数据 → 实际原始字节 → 成员摘要 → 后续研究综合。中间某一级缺失时应记录真实缺口，不可反向虚构已经消失的 ZIP

**Reusable research:** Construct longitudinal measurements per Run and execution mode; compare actual coverage, uncertainty and later visibility while keeping lifecycle clocks and scientific claims distinct.
