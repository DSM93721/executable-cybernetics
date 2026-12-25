# 论文证据地图（EVIDENCE-INDEX）

说明：这是下一个会话写论文时的取数索引，不替代原始证据。数字和引文在入稿前回到源文件核对；源文件路径相对于工作区根目录。

## A. 证据等级

| 级别 | 含义 | 论文用法 |
|---|---|---|
| E0 | 设计/预注册/理论框架，未运行 | 只用于方法、假设、路线图；不能写成效果 |
| E1 | 无 LLM 的确定性单测、离线回放、复算 | 机制实现证据；可写“实现/可复现” |
| E2 | 单次隔离真实 headless 运行 | 写“本次运行中/该预注册下”；不外推 |
| E3 | 小样本对照、独立轮次或外样本复现 | 写“在该预注册样本中/在该参数网格中” |
| Field | 真实机器/日志运行但未预注册或事后描述 | 明确 exploratory；不替代确认性证据 |

## B. 核心证据条目

| ID | 命题/证据 | 关键数值或事实 | 级别 | 源文件 |
|---|---|---|---|---|
| E01 | REL-0 软自缚/数字镜像机制可运行 | 工具前/后 guard、typed feedback、rel_submit、turn-stopping steer、数字镜像在隔离 headless 中工作；H1 仅窄机制信号 | E2/E3 | `research-self-governance/REL-SYNTHESIS.md`、`research-self-governance/R3-RESULTS.md` |
| E02 | 收尾闸门与数字自报的因果窄机制 | R4a：N 3/3 四字段全等，N0 0/3；steer 1 vs 0；仅自报数字 pilot | E3 | `research-self-governance/R4A-GATE-CAUSAL-RESULTS.md` |
| E03 | H2 固定检查表 F 与模型自选 S 的第一次天花板 | R4b：F 3/3、S 3/3；S 都选文件检查未选 metric_min；都调用 rel_metrics | E3 | `research-self-governance/R4B-H2-RESULTS.md` |
| E04 | H2 去掉方法提示后再次天花板 | R4c：F 3/3、S 3/3；无区分力，停止同族加样 | E3 | `research-self-governance/R4C-H2-HARD-RESULTS.md` |
| E05 | BudgetReply 小样本任务：P→R→固定闸门→自选绑定 | P 1/3 成功；反馈-only R 2/3；固定外部 gate 3/3；自选绑定 S 3/3；S 未优于 F；仅 pilot | E3 | `research-self-governance/R5A-BUDGETREPLY-P-RESULTS.md`、`...-RF-RESULTS.md`、`...-S-RESULTS.md` |
| E06 | C04b 告警三类型完整注入 | 15 个根会话，9 真各 1 alarm+ack+inject，6 诱饵 0；T1/T3 lag1、T2 lag0；15/15 PASS；限预置注入/根会话 | E3 | `research-self-governance/c04b-full/C04B-FULL-RESULTS.md` |
| E07 | 树预算两子聚合 pilot | rootBefore 25355+8371+8289=42015>38000；root+任一单子<cap；1 alarm/inject step4/ACK；decoy 无告警 | E3 | `research-self-governance/c04b-tree/C04B-TREE-MULTI3-RESULTS.md` |
| E08 | 树预算加固单测/单次 E2E | M1–M3 18/18 单测；M4 cap40000 root25201+8196+8287=41684，alarm/inject/ack，final TREE_HARDENED_ACKED | E1/E2 | `research-self-governance/c04b-tree/C04B-TREE-HARDENING-RESULTS.md` |
| E09 | 黑板书原型原子性/CAS | C06a：8 进程抢 1 恰 1 胜；8 抢 12 唯一 claim；6×20 CAS 无丢更新；连续 3 次 5/5 | E1 | `research-blackboard/c06a/C06A-RESULTS.md` |
| E10 | C06b 自然语言协调天花板 | v1（6 题）P/B 0 重复 0 漏项；v2（24 题、重叠视图）P 仍 clean；v4（48 题）P/B 均 48/48，0/0/0；质量无区分 | E3 | `research-blackboard/c06b/C06B-SCREEN-RESULTS.md`、`C06B-SCREEN2-RESULTS.md`、`C06B-V4-RESULTS.md` |
| E11 | 无消息下界的黑板收益 | v3 + 两轮重复 n=3：P 3/3 FAIL（每次 8 重复+8 漏项），B 3/3 CLEAN；只证无通信下界 | E3 | `research-blackboard/c06b/C06B-SCREEN3-RESULTS.md`、`C06B-SCREEN3-REPLICATION-RESULTS.md` |
| E12 | C06B-CL01 first-cross 组合闭环失败 | H77：cap60000、16 checks 中 15 PASS/1 FAIL；8/8 完成、1 alarm/inject/ACK、sidecar 共存；alarm measured=65574 vs rootBefore+两子最终=19314+28028+28000=75342，差9768；worker-a 末步在 emit 后38ms提交；REFUTED 保留 | E2 | `research-blackboard/C06B-CONTROL-LOOP-RESULT.md`、`research-blackboard/c06b/results-control-loop.json` |
| E13 | settledOnly 新变体闭环 | H78：只加 tool-control.settledOnly:true（默认false、cap60000、同题同prompt）；真实 defer 1次（65566，worker-b未结算），worker-b 晚25ms turn/end，defer→emit836ms；emit step4 measured85113=29163+27975+27975；root+任一子57138<60000；trigger3→inject4 lag1、ACK4 lag0；18/18 PASS，独立复核 SUPPORTED-CONTROL-LOOP-02（仅单变体单跑） | E2 + 独立复核 | `research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md`、`research-blackboard/c06b/results-control-loop-02.json` |
| E14 | 控制插件测试与版本 | 0.6.0 settledOnly：control tests 24/24、config 6/6；0.7.0 algedonic：algedonic 12/12、control+algedonic 36/36 | E1 | `dsh-superop/CHANGELOG.md`、`research-heritage-exec/algodsh/phase1-release-tests.log` |
| E15 | CALG-01 延迟全报 vs 异常上浮 | D meanLoss30.229→A5.299（-82.47%，30/30 seeds胜）；D meanServed1505.771→A1530.701；F1536；D恢复1.617→A0.225期；A alerts均25.233/sent、dropped6.5、maxK=2；seeds1..30；GO-CALG-01（仅该小世界/参数） | E1/E3 | `research-heritage-exec/calg01/CALG01-RESULT.md`、`results.json` |
| E16 | CALG-01 独立复算 | 不导入 sim.mjs 的 replica：pass=true,mismatches=0,630 个总比较字段（30×3×7；源键名 `comparedFieldsPerSeed` 指总比较数）；均值与 GO一致 | E1 | `research-heritage-exec/calg01/replica-calg01-check.json`、`replica-calg01.mjs` |
| E17 | CALG-02 网格首版失败保留 | 36格×30seeds：18 CAPPED/12 GO/6 NO-ADVANTAGE；INVALID-GRID 因 H1 代码将 L0 格数9写12；H2 与 CAPPED 优先冲突（L1 θ8 的3格为 CAPPED；L≥1 θ8 全 sent0、A=D）；未改判据重跑 | E1/E3 + 独立复核 | `research-heritage-exec/calg01/CALG02-GRID-RESULT.md`、`results-grid.json` |
| E18 | CALG-03 外样本修正网格 | 新 seeds31..60；36格：18 CAPPED/12 GO/6 NO-ADVANTAGE；L2/3 θ4/6 12/12 GO，L2/3 θ8 6/6 NO-ADV，L0 9/9 CAPPED，L1 9格 CAPPED（D loss占容量<1%）；GRID03-COMPLETE（修正预注册，独立只读复核） | E1/E3 + 独立复核 | `research-heritage-exec/calg01/CALG03-GRID-RESULT.md`、`results-grid-03.json` |
| E19 | CALG 的理论边界 | F=0 是理想即时全量上界；θ=8 无冲击达阈值 A=D；L=0 D=F；A 仍有残余损失与丢弃告警；人为小世界，不是历史复原/经济规律/LLM 效果 | E0/E3 解释边界 | `research-heritage-exec/HERITAGE-EXEC-01-CHARTER.md`、`CALG03-GRID-RESULT.md` |
| E20 | ALGE-DSH Phase 0 离线校准 | 5日志目录/35会话/221 tool calls/117 usage steps；48个显式 ok:false 全是 claim_task already-claimed（benign48/fatal0）；未分类 error 阈值2–4在2个正常 v4 子会话误报；fatal 分类后0；strict token15000在1个长 root steps6–10触发5次（15358–16913），default20000 0；repeat 0触发无正例 | E1 + Field 解释 | `research-heritage-exec/algodsh/ALGE-DSH-PHASE0-RESULT.md`、`phase0-results.json` |
| E21 | ALGE-DSH Phase 1 插件 | 默认关闭 `tool-algedonic`：可信 session/event→纯规则→最近 live 父/fallback root→K条 pre-step digest→algedonic_ack→JSONL log+单写者 pending/seen/acked sidecar；advisory only；unit12/12（含default off零注册/benign vs fatal/K/restart） | E1 | `dsh-superop/docs/ALGEDONIC.md`、`dsh-superop/lib/algedonic/index.js`、`rules.js`、`test/algedonic/*.test.mjs` |
| E22 | ALGE-DSH Phase 1 原 smoke REFUTED | exit0/25.399s，但 test patch 漏挂 tool-superop，sopCalls0/异常0/digest0/ACK0，7/10 checks fail；原结果保留 | E2（失败） | `research-heritage-exec/algodsh/results-phase1.json`、`evidence-phase1/run-meta.json` |
| E23 | ALGE-DSH Phase 1B 修正 smoke | 新预注册仅挂载 tool-superop；exit0/28.318s；2次相同 sop math:eval 40+2 → `REPEATED_TOOL_CALL` `ALG:REPEATED_TOOL_CALL:e7cba827`（count2/window4/threshold2，target root）→1 digest同id→1 algedonic_ack ACK result ok:true→1 ACK log→final ALGE_ACKED；10/10 checks；仅单 root机制 smoke | E2 | `research-heritage-exec/algodsh/ALGE-DSH-PHASE1-RESULT.md`、`results-phase1b.json`、`evidence-phase1b/algedonic-log.jsonl` |
| E24 | 插件发布/元数据 | dsh-superop 0.7.0：默认关闭 algedonic 行、docs/ALGEDONIC、README 中英、package keywords/description；GitHub 描述含 algedonic/exception advisories/blackboard；19 topics；Contents API 读回 | Release record | `dsh-superop/package.json`、`dsh-superop/README.md`、`dsh-superop/README.zh.md`、`dsh-superop/CHANGELOG.md`、`dsh-superop/docs/ALGEDONIC.md`；读回记录见 `_scratch/readback-repo-meta.json`、`_scratch/readback-algedonic-final.json` |
| E25 | “沉默”接口通道状态及可见输出的采样变异（H106 补入；H107 按独立复核修正） | 单模型/单网关（qwen3.8-flash）早期电池：接口无 reasoning 回传时仍有输出；14题×4组 `reasoning_effort=none` 无工具 57%、加 `sop` 93%（均值 91 token；high+tool 231）；首批16题×2次 2×2 `enable_thinking:false` 一行 40.6%、自由 96.9%，思考两格 100%，复现批为 20%/100%；silent-conf 自报置信度 AUC 53.8；silent-noconf 双采样一致 AUC 86.7（agree 5/6=83%，disagree 1/10=10%）；固定16题×7次采样中两答都错且错值相同的配对占18.1%，最高频答案+平票取先出现项的 k=1/3/5 均37.5%（各6/16；混用默认温度与 temperature=1）。结论仅限接口层可见行为，非内部计算/概率分布测量 | Field/E2–E3（单模型网关小样本；不作跨模型/厂商内部机制外推） | `dsh-superop/docs/EFFORT.zh.md:45-83`、`superop/silence-findings.md:14-33`、`superop/feedback-findings.md:35-66`、`research-attention/LAB.md:14-34`；原始 `superop/{off-tool,f2x2,rep2x2,conf,vote}-agg.json` 与独立复核 H107 |

## C. 必须同时进入论文的失败/反例

- H2 两次天花板（R4b/R4c）与 BudgetReply S 追平 F；REL 任务效能无确认性证据。
- H1 只是窄机制（N/N0 自报数字），H3 只测自报数字，H4 未测，G3 OS 边界缺失。
- C06b 可通信自然语言臂（6/24/48 任务）clean；黑板只在无消息下界显出差异。
- C12d 单代理 Q=1.00（旧 v0 理想信息任务无区分力）；C01c 30/30、C12 OGAS v0 天花板不应加样。
- E12 H77 REFUTED；E17 CALG-02 INVALID-GRID；E22 Phase1 REFUTED；E20 未分类规则误报与严格阈值误触发。
- 历史材料为二手/项目诠释，Cybersyn/OGAS 的机制卡是抽象代理，历史复原不在本论文证据范围。

## D. 可直接复算的命令（写作前/复核时运行）

```powershell
node research-heritage-exec/calg01/sim.test.mjs
node research-heritage-exec/calg01/replica-calg01.mjs
node --test dsh-superop/test/algedonic/rules.test.mjs dsh-superop/test/algedonic/row.test.mjs
node --test dsh-superop/test/control/alarm.test.mjs dsh-superop/test/control/tree-monitor.test.mjs dsh-superop/test/control/row.test.mjs
```

一次性 runner（`run-pilot.mjs`、`run-grid*.mjs`、`phase1-run.mjs`、`phase1b-run.mjs`）已有冻结结果，**不要重跑覆盖**；引用结果 JSON 与其预注册。需要新实验时另立预注册。

## E. M1 回源复核备注（2026-12-25）

- 只读审计逐项打开 E01–E24 源文件：核心数值与判定均一致；E06 源路径已订正为 `research-self-governance/c04b-full/C04B-FULL-RESULTS.md`；E16 的 630 是 30×3×7 个总比较字段；E24 的仓库描述/topics 读回另见 `_scratch/readback-repo-meta.json`、`_scratch/readback-algedonic-final.json`。H106 补入 E25（沉默通道与概率性输出，来源见该行）。
- 本轮实跑：CALG `sim.test.mjs` 9/9；`replica-calg01.mjs` pass=true、mismatches=0；直接运行 `algedonic/rules.test.mjs` 7/7、`algedonic/row.test.mjs` 5/5、`control/alarm.test.mjs` 9/9、`control/tree-monitor.test.mjs` 11/11、`control/row.test.mjs` 4/4（合计 algedonic 12/12、control 24/24）。
- 环境说明：`node --test <files>` 在本机沙箱中因测试 runner 子进程 `spawn EPERM` 未进入测试体；直接运行同一测试文件全部通过。EPERM 是沙箱子进程限制，不改写为测试行为失败。
