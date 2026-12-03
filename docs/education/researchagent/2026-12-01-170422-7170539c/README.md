# ResearchAgent：多行为动态画像与练习推荐

运行编号：`2026-12-01-170422-7170539c`。流程已完成，三轮审核均建议重大修改。以下是**待验证的研究方案**；本次未训练模型，也未验证学习收益。

## 研究问题

学生答题、看解析、看讲座时，会留下不同类型的行为。把这些行为中反复出现的有序模式写入**按知识点维护的动态画像**，是否比直接读取原始序列、或只在预测头加模式特征，更能预测学生在同知识点、不同题组新题上的首次作答？画像更新后，又是否会改变实际选题，且能说明为什么选这道题？

最终目标是让学生**更好地掌握知识点**，不比较学习速度。

## 第一版怎么做

1. **先核对数据。** 从 EdNet-KT3 小样本开始，确认正误何时可见、题目和题组怎样区分、解析和讲座如何关联知识点。把提交后马上打开解析和之后再次打开分开统计。MOOCCubeX 若只能可靠识别资源访问，就单独做访问预测，不把它当成跨题组首答任务的复现。
2. **把模式放进画像更新。** 只在训练集挖掘短行为子序列。例：`答错 → 查看对应题组解析 → 同知识点新题答对`。只有最后一次正误已经可见，整段模式才能触发，不能拿它预测这道题自己的答案。用 GRU 将当前事件和已完成模式一起更新到相关知识点状态；同时保存可核验的行为统计和证据，不把隐向量直接叫作掌握率。
3. **让画像参与选题，再从真实评分生成解释。** 在模拟候选池里排除已做题和同题组，按目标知识点的练习缺口、预测难度和可核验的重复曝光打分。保存决策时的画像、支撑事件、筛选原因和候选分差，回答「为什么选这道，而不是另一道」。

## 哪些实验能回答什么

- **预测是否更准：**在相同样本、历史和预测时点上比较简单统计、原始多行为 GRU、只在预测头加模式、模式参与画像更新，并增加参数量相近的无模式对照。以对数损失为主，辅看 AUC、Brier 和校准。
- **画像是否真的改变推荐：**用同一候选池重放选择，检查哪些学生被改推荐、哪些评分项导致改选。没有可核验的真实曝光与候选集时，只报告模拟，不把换题率当成效果提升。
- **学生是否学得更好：**用独立、未练过的同知识点跨题组新题做即时和延迟测验，在随机分配的选题策略之间比较。首答预测更准不能替代这一步。

首版先做无图版本。只有模式参与更新在强对照下有实际增益，再扩展异构图。

## 本次检索命中的 12 条记录

出处和年份沿用本次 Crossref 题录。运行未获得通过校验的摘要证据；下表可作为阅读入口，不据此判断方法重合或创新性。其中包括一条分会场记录、一章书和一条 SSRN 预印本记录，并非 12 篇独立的同行评审论文。

| 编号 | 标题 | 年份 | 出处 | 链接 |
| --- | --- | --- | --- | --- |
| P001 | Sequential Pattern Mining | 2014 | *Frequent Pattern Mining*（书章） | [DOI](https://doi.org/10.1007/978-3-319-07821-2_11) |
| P002 | Neural Attentive Knowledge Tracing Model for Student Performance Prediction | 2020 | 2020 IEEE International Conference on Knowledge Graph (ICKG) | [DOI](https://doi.org/10.1109/icbk50248.2020.00096) |
| P003 | SGKT: Session graph-based knowledge tracing for student performance prediction | 2022 | Expert Systems with Applications | [DOI](https://doi.org/10.1016/j.eswa.2022.117681) |
| P004 | Analysis of Learning Behavior in a Programming Course using Process Mining and Sequential Pattern Mining | 2021 | 2021 IEEE Frontiers in Education Conference (FIE) | [DOI](https://doi.org/10.1109/fie49875.2021.9637146) |
| P005 | Session details: Session 3E: Graph-Based Analysis | 2015 | ACM CIKM（分会场记录，非独立研究论文） | [DOI](https://doi.org/10.1145/3252294) |
| P006 | Reverse-Graph Enhanced Graph Neural Networks for Session-Based Recommendation | 2023 | SSRN（预印本平台，未核验正式刊会） | [DOI](https://doi.org/10.2139/ssrn.4429478) |
| P007 | Attention-Enhanced Knowledge Tracing: Integrating Dynamic Item Response Theory with Bayesian Knowledge Tracing | 2026 | 2026 8th International Conference on Natural Language Processing (ICNLP) | [DOI](https://doi.org/10.1109/icnlp69856.2026.11527863) |
| P008 | Dual Dynamic Knowledge Tracing: Integrating Learning and Forgetting With Knowledge Concepts Importance | 2026 | IEEE Access | [DOI](https://doi.org/10.1109/access.2026.3749557) |
| P009 | Knowledge-Enhanced Graph Transformer Network for Multi-Behavior and Item-Knowledge Session-based Recommendation | 2022 | 2022 IEEE International Conference on Systems, Man, and Cybernetics (SMC) | [DOI](https://doi.org/10.1109/smc53654.2022.9945128) |
| P010 | Personalized exercise recommendation via fusing knowledge graph embeddings with deep knowledge tracing | 2026 | BDCIA 2025 会议论文集（题录出版年：2026） | [DOI](https://doi.org/10.1117/12.3105802) |
| P011 | Personalized Exercise Recommendation Method Integrating Knowledge Tracing and Material Diffusion | 2025 | 2025 5th International Conference on Neural Networks, Information and Communication Engineering (NNICE) | [DOI](https://doi.org/10.1109/nnice64954.2025.11064374) |
| P012 | Auditing Learner-State Personalization in Knowledge-Tracing-Based Exercise Recommendation | 2026 | 2026 International Conference on Artificial Intelligence Research and Application (ICAIRA) | [DOI](https://doi.org/10.1109/icaira72375.2026.11768796) |

**建议先读：**P004（学习行为序列挖掘）、P003（会话图知识追踪）、P010–P012（知识追踪与练习推荐）。这是按题录整理的阅读顺序；读到原文后再比较输入行为、模式是否参与状态更新，以及推荐是否经过独立评价。

## 本次运行的原始报告

- [最终报告](final_report.md)
- [实验设计（未执行）](experiment_design.md)
- [创新性与审稿风险](innovation_analysis.md)
- [文献题录与证据状态](literature.md)
