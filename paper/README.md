# research-paper — 论文工作包

目标：把可执行控制论/LLM 智能体运行时的机制实验整理为严谨、可复核的中文论文（正文目标 15,000–20,000 汉字）。

## 交付物

- [CONTROL-CYBERNETICS-AI-zh.md](CONTROL-CYBERNETICS-AI-zh.md)：论文主稿；标题、摘要、关键词、§1–§10、14 条外部参考文献与附录 A–D。主文（摘要至结论）**18,400 个汉字**，已在目标区间内。
- [REFERENCES.md](REFERENCES.md)：外部参考文献底表（14 条）；每条有作者、年份、题名、DOI/URL 与 VERIFIED-METADATA 核验记录。
- [VERIFY-PACK.md](VERIFY-PACK.md)：≤15 行验证包，列核心数字、来源行号/JSON 与反例停止规则；独立只读复核状态以该文件末行为准。
- [STYLE-AUDIT.md](STYLE-AUDIT.md)：按 STYLE-GUIDE §6 的逐项清单、防御链改写记录、50 个保留否定句行号及技术理由。

## 底稿与证据

- [PAPER-BRIEF.md](PAPER-BRIEF.md)：中心命题、RQ、贡献与结构。
- [EVIDENCE-INDEX.md](EVIDENCE-INDEX.md)：E01–E25 证据地图、失败/反例、复算命令；M1 已回源订正 E06 路径、E16 计数口径、E24 元数据出处；H106 补入 E25“沉默”通道与概率性输出。
- [OUTLINE.md](OUTLINE.md)：逐节字数预算与证据分配。
- [STYLE-GUIDE-AFFIRMATIVE.md](STYLE-GUIDE-AFFIRMATIVE.md)：肯定性句式、模板与清单。

## 当前状态

M1–M5 已完成：正文主文 18,400 个汉字；23 份源/结果文档、56 条 claim 经 `cite:check` 分题核对；全新只读 `m5-verifier` 对照原始 JSON/日志独立复核 V1–V9，全部 CONFIRMED（范围与限定见 `VERIFY-PACK.md`）；肯定性文风审校完成。H77、CALG-02 INVALID-GRID、Phase 1 REFUTED 与 H2/C06b/C12d/C01c 天花板等反例均保留在正文与附录。主稿保持 Markdown 为主版本；DOCX 导出待用户确认（M6），论文材料未上传、未发布。
