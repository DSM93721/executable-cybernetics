# research-paper — 论文工作包

目标：把可执行控制论/LLM 智能体运行时的机制实验整理为严谨、可复核的中文论文（正文目标 15,000–20,000 汉字）。

## 交付物

- [CONTROL-CYBERNETICS-AI-zh.md](CONTROL-CYBERNETICS-AI-zh.md)：论文主稿；标题、摘要、14 个关键词、§1–§10、14 条外部参考文献与附录 A–D。主文（摘要至结论）**19,090 个汉字**，已在目标区间内；H106/H107 补入“沉默”接口通道段并按独立复核修正。
- [REFERENCES.md](REFERENCES.md)：外部参考文献底表（14 条）；每条有作者、年份、题名、DOI/URL 与 VERIFIED-METADATA 核验记录。
- [VERIFY-PACK.md](VERIFY-PACK.md)：≤15 行验证包，列核心数字、来源行号/JSON 与反例停止规则；独立只读复核状态以该文件末行为准。
- [STYLE-AUDIT.md](STYLE-AUDIT.md)：按 STYLE-GUIDE §6 的逐项清单、防御链改写记录、52 个宽口径否定/边界行号及技术理由。

## 底稿与证据

- [PAPER-BRIEF.md](PAPER-BRIEF.md)：中心命题、RQ、贡献与结构。
- [EVIDENCE-INDEX.md](EVIDENCE-INDEX.md)：E01–E25 证据地图、失败/反例、复算命令；M1 已回源订正 E06 路径、E16 计数口径、E24 元数据出处；H106 补入 E25“沉默”通道与概率性输出，H107 按原始 agg 与独立复核修正口径。
- [OUTLINE.md](OUTLINE.md)：逐节字数预算与证据分配。
- [STYLE-GUIDE-AFFIRMATIVE.md](STYLE-GUIDE-AFFIRMATIVE.md)：肯定性句式、模板与清单。

## 当前状态

M1–M6 已完成：正文主文 **19,090 个汉字**；14 个关键词；23 份源/结果文档、56 条 claim 的分题 `cite:check`，加上 E25 原始 agg 独立复核；`m5-verifier` 对 V1–V9、`m6-silence-verifier` 对 V10 全部给出 CONFIRMED（V10 首轮 CORRECTED 后修订复审）；肯定性文风审校完成。H77、CALG-02 INVALID-GRID、Phase 1 REFUTED 与 H2/C06b/C12d/C01c 天花板等反例均保留。匿名终稿已发布：[GitHub executable-cybernetics](https://github.com/DSM93721/executable-cybernetics)。Science Data Bank 的公开提交流程要求作者姓名、单位与通讯邮箱，匿名提交不可行，本轮未提交。

匿名排版终稿：[DOCX](executable-cybernetics-anonymous-zh.docx)。DOCX 作者字段为空，正文与仓库文件不包含作者姓名或邮箱；本地副本位于 `final/`。
