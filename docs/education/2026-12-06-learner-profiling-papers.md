# 教育推荐中的学生画像研究文献（2026-12-06）

本清单整理前次讨论的14篇相关文献及DKT。以下出版信息和方法概述沿用讨论记录，尚未重新逐篇核验全文或出版元数据，不宜直接作为最终参考文献表。

| 论文 | 年份 | 出处 | 链接 | 研究内容与借鉴方向 |
|---|---|---|---|---|
| Enhancing Personalized Exercise Recommendation with Student and Exercise Portraits (PERP) | 2024 | Journal of Electronic Science and Technology | [DOI](https://doi.org/10.1016/j.jnlest.2024.100262) | 学生与习题画像、异构图及随机游走推荐 |
| Exercise Recommendation Based on Knowledge Concept Prediction | 2020 | Knowledge-Based Systems | [DOI](https://doi.org/10.1016/j.knosys.2020.106481) | 知识状态与习题推荐 |
| Exploring Multi-Objective Exercise Recommendations in Online Education Systems | 2019 | ACM CIKM | [DOI](https://doi.org/10.1145/3357384.3357995) | 多目标习题推荐 |
| Hierarchical Reinforcement Learning for Course Recommendation in MOOCs | 2019 | AAAI | [DOI](https://doi.org/10.1609/aaai.v33i01.3301435) | 分层强化学习修正课程交互画像 |
| Adaptive Course Recommendation in MOOCs (DARL) | 2021 | Knowledge-Based Systems | [原文](https://www.sciencedirect.com/science/article/pii/S0950705121003488) | 画像修正与动态注意力 |
| Multi-Scale Reinforced Profile for Personalized Recommendation with Deep Neural Networks in MOOCs | 2023 | Applied Soft Computing | [原文](https://www.sciencedirect.com/science/article/pii/S1568494623009237) | 多尺度画像与推荐联合训练 |
| Dynamic Educational Recommender System Based on Improved LSTM Neural Network | 2024 | Scientific Reports | [DOI](https://doi.org/10.1038/s41598-024-54729-y) | 长短期兴趣建模 |
| Learning Like a Human: Zero-shot Personalized Course Recommendation System via Cognitive Diagnosis and LLM Agents | 2026 | International Journal of Computational Intelligence Systems | [DOI](https://doi.org/10.1007/s44196-026-01354-4) | 认知画像、行为与课程推荐；需重点核验重合程度 |
| Personalized Hybrid Recommendation Algorithm for MOOCs Based on Learners’ Dynamic Preferences and Multidimensional Capabilities | 2023 | Applied Sciences | [DOI](https://doi.org/10.3390/app13095548) | 动态偏好与多维能力 |
| Interpretable MOOC Recommendation: A Multi-Attention Network for Personalized Learning Behavior Analysis | 2021在线 / 2022卷期 | Internet Research | [DOI](https://doi.org/10.1108/INTR-08-2020-0477) | 多来源行为与推荐解释 |
| Learning Behavior-oriented Knowledge Tracing (LBKT) | 2023 | ACM KDD | [DOI](https://doi.org/10.1145/3580305.3599407) | 答题速度、尝试、提示等行为因素融合 |
| MRTI-CR: A Model Based on Multi-Relationship and Time-Aware Interest for Personalized Course Recommendation | 2025 | Engineering Applications of Artificial Intelligence | [原文](https://www.sciencedirect.com/science/article/pii/S0952197625015623) | 异构关系与动态兴趣 |
| Extracting Course Features and Learner Profiling for Course Recommendation Systems: A Comprehensive Literature Review | 2024 | International Review of Research in Open and Distributed Learning | [ERIC](https://eric.ed.gov/?id=EJ1419426) | 学习者画像与课程特征综述 |
| 基于学习画像的精准个性化学习路径生成性推荐策略研究 | 2019 | 中国电化教育，第5期 | [原文](https://zdjy.cbpt.cnki.net/portal/journal/portal/client/paper/9fb60fb420bf6393624f5169ae818212) | 动态学习画像与学习路径 |
| Deep Knowledge Tracing (DKT), Chris Piech et al. | 2015 | Advances in Neural Information Processing Systems 28 (NIPS/NeurIPS) | [会议原文](https://proceedings.neurips.cc/paper/2015/hash/bac9162b47c56fc8a4d2a519803d51b3-Abstract.html), [arXiv](https://arxiv.org/abs/1506.05908) | RNN/LSTM 编码历史作答，预测后续答题正确概率；不是直接推荐模型 |

## 优先阅读
PERP（学生/习题画像）、画像综述、DARL、RPPR、LBKT、Learning Like a Human、DKT、KCP-ER。

## 候选研究思路
- 从 EdNet 原始连续行为提取 WEC/WEW 等跨事件模式，动态更新按知识点组织的结构化画像与可学习隐状态。
- 同一历史窗口、同一目标新题，对比强多行为序列模型及其显式模式增强版本；同时控制普通行为统计、模型容量及数据泄漏。
- 保存画像快照、原始行为证据及候选习题分项评分，研究画像对推荐决策的作用和可核验解释。
- 用同知识点不同题组新题的首答表现验证预测价值。换题率仅衡量决策变化，不能证明学习收益；真实收益需独立验证。
- 动态画像、多行为融合、画像驱动推荐已有研究，不能仅凭组合宣称创新；需逐篇核对方法、数据与评价目标。
