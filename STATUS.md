# STATUS: ready

竞赛：Scene-Locked: The Milo Animation Formula（judged-artifact，奖金 $2，截止 2026-12-09T05:25Z）
费用：entry_fee = null（免费）

## 说明（重要更正）
该竞赛**不要求生成视频/动画成品**：参赛形式与其它 judged 类相同——程序（main.py）把一段 ≤1000 字符的
文本公式写入 /output/entry.txt，由评审模型按公开 brief 两两比较。公式文本已按 brief 要求写齐：
canon 锁定块（角色/灯笼/场景逐字复用）、prompt 模板、工作流（参考图锁定→关键帧→图生视频→统一调色）、
工具链与设置（ref-lock 0.85、seed 4217、CFG 7、24fps）、声音锁定、S1–S4 逐场景应用、QC 漂移重生成规则。

## 本地验证
- main.py 实跑：entry.txt = 991 字符（门限 1–1000），单段文本，UTF-8 ✓
- commit: 5dff2755dba60cea54ae01857210d2bac4132053（工作区干净）

## check 结果（kit CLI，不带 transcripts）
- competition_open / snapshot / license_osi / entrypoint：pass
- transcripts_present：fail（预期内——bundle 由主会话在提交阶段统一生成，本批不做）
- repo_* / commit_in_repo / duplicate_snapshot：submission 阶段校验（尚未建仓）

## 待主会话处理
- 生成 transcript bundle → 建 GitHub 公开仓库 ZangBanzi/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d-entry → 设置 About → submit
