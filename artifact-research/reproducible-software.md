# Reproducible Research Software | 科研软件与计算复现

115 个不同字节对象属于软件、合同与复现材料，而不是新的科研观测结果

| 子类 | 对象数 | 用途 |
|---|---:|---|
| Python 源码 | 48 | 数据采集、知识、图投影、生物计算及状态控制 |
| 技术文档 | 25 | 架构、用户接口、验证边界与专业说明 |
| 软件身份、引用与许可 | 15 | 版本、科研元数据、许可证及引用身份 |
| 配置和研究合同 | 14 | 来源、主题、文档清单、工作流输入和软件包声明 |
| 执行工作流与调度定义 | 10 | CWL 执行合同及 GitHub 工作流定义 |
| 固定测试输入 | 3 | 证据记录、Protein FASTA 和 PDB 最小输入 |

48 个 Python 版本对象分布于 41 个不同原始路径，Evidence 25 个、原生 Knowledge 生命周期12个、Bio Tool 11个。全部 AST 解析成功。168 个顶层定义出现数包含不同版本重复，不能将它解释为 168 个不同公共函数或新软件能力

实际资料中的七份 CWL 类型对象与三份原生 workflow YAML 形成十个工作流定义身份，其他 YAML 为测试任务输入，另有固定 JSON 样本及 FASTA/PDB 文件。配置、工作流、输入、执行回执与归档产品并不是同一分析单位

## 一、软件演进如何进行二次研究

不同源码字节对象应追溯对应的 Artifact、Run 和 Head SHA，再与正式 Git 历史对账；源码在可移植包中多次出现不等于代码多次产生创新。对于实际未核对 Git 路径的旧版本，只使用其已恢复内容身份，不自行声称为某个确定提交的正式发布

由于原有正式仓库已经承载源码，此处不再次复制 Python、CWL 或元数据。可移植包的成员身份及软件来源记录留在第一部分，第二部分只维护复现研究方法与证据解释

## 二、可复现性需要多层验收

输入层验证固定来源及样本的字节摘要；执行层验证实际命令运行和边界行为；结果层核对派生输出及容许的负面结果；发布层区分源码包、可移植科研软件包与外部注册身份

Bio FASTA 的不确定残基、Graph 摘要规范化以及 Framework 的跨域声明限制都是有效的负面控制或边界样本，不需要制造新的原始材料来重复展示相同含义

源代码 AST 可解析只是静态结构检查。真实执行必须依据对应运行回执或重新执行明确案例；软件包生成成功也不能推导外部发布或科研有效性

**Reusable research:** Use the recovered historical member identities to compare software versions and validate pinned inputs without duplicating the source tree. Treat source, package, execution evidence and scientific interpretation as separate research objects.
