# Research Synthesis | 科研产物二次整理

本区域是对 [历史运行产物归档](../artifacts/README.md) 的独立科研综合，不是对归档原始正文的复制，也不改变任何原始证据、原生数据、工作流或发布身份

**固定研究边界**｜2026-10-16 建仓至 2026-12-28 部分日观测截点；1,629 个可见 Run，1,047 个初始可见 Artifact，1,040 份实际恢复，7 份到期后仍有原始上传回执

## 内容归属

| 独立研究区域 | 去重内容对象 | 原始字节合计 | 阅读入口 |
|---|---:|---:|---|
| 核心科研内容 | 30 | 289,947 | [Knowledge, Bio and Framework](core-research.md) |
| 长期运行观测 | 260 | 1,731,087 | [Longitudinal observation](longitudinal-observation.md) |
| 工程诊断与纠错 | 82 | 3,427,438 | [Engineering quality](engineering-diagnostics.md) |
| 科研软件与计算复现 | 115 | 593,628 | [Software and reproducibility](reproducible-software.md) |
| 合计 | 487 | 6,042,100 | [结构化研究索引](research-index.json) |

全部 487 个不同字节对象在本次独立审阅中重新核对 SHA-256 与大小，386 个 JSON/JSONL/JSON-LD/SARIF 对象完成结构解析，48 个 Python 对象完成 AST 解析，53 个其他 UTF-8 文本对象实际读取，未发现解析失败

角色按内容职责划分，不根据扩展名机械归类；`inspection.py` 属于原生软件源码而非诊断报告。重复字节内容只计一次，历史运行关系仍由第一部分的成员索引保存

## 两层权威

- 原始证据层：保持现有 `artifacts/` 路径、字节和证据身份，负责原始观测与可核验历史
- 研究综合层：本目录负责分类、比较、计算、技术解释、经验提炼及可复用研究问题，不重复存放原始 JSON、日志或软件副本

[research-index.json](research-index.json) 逐类列出内容摘要身份与派生指标，允许回查原始档案，四类内容身份集合互斥且覆盖全部 487 个对象

**English summary:** This separately authored synthesis reorganizes verified artifact identities into scientific content, longitudinal observations, engineering diagnostics and reproducibility materials. It preserves original evidence custody, removes redundant prose and source duplication from the synthesis, and distinguishes observations from scientific validation.
