# 从点名到指责整个群体，公开争执会怎样改变？

**How Does a Public Dispute Change When a Reply Blames an Entire Group?**

Cody · Working paper v1.1 · 2026-12-30 · 合成仿真研究 · 未经真人同行评审

| 全文 · Full paper | PDF | 在线阅读 · Read on GitHub | 离线网页 · Offline HTML |
| --- | --- | --- | --- |
| 中文 | [中文 PDF，25 页](paper/paper-zh.pdf) | [中文全文](paper/paper-zh.md) | [中文网页版](paper/paper-zh.html) |
| English | [English PDF, 30 pages](paper/paper-en.pdf) | [Full text](paper/paper-en.md) | [English HTML](paper/paper-en.html) |

[下载 v1.1 全部材料 · Download the archive](https://github.com/SjackQ3plus7/public-blame-and-bystanders/archive/refs/tags/v1.1.zip) · [v1.0 存档 · Previous version](https://github.com/SjackQ3plus7/public-blame-and-bystanders/tree/v1.0) · [引用 · Citation](CITATION.cff) · [许可 · Licenses](LICENSE.md)

## 研究问题与主要结果

公开回击时，把“你”改成“你们这群人”，会有更多旁人攻击外组吗？等最初两人停止发言、开场帖过期后，两组旁人交替发出的攻击是否更常接续到后半场？

我们在同一场八人争执中对照两种开场，假定旁人实际读到针对本人或本组的攻击后，当次更容易攻击。v1.1 另取 8,192 个场景，逐项及合并检验三项改动。我们拦下组内攻击，在有帖可读时固定进入争执的概率，并保留普通回复，但让读到的人当次不再发言。

**三项合用后，群体指责相对点名的平均差异**

| 环境 | 每场攻击外组的旁人数差 | 晚期接力发生率差 |
| --- | ---: | ---: |
| 固定关系网 | +0.179 人 | +0.781 个百分点 |
| 公共信息池 | +0.224 人 | +1.501 个百分点 |

在公共信息池中，三项改动使两种开场下的晚期接力都大幅减少。点名时降得更多，两种开场的差距反而从 42 场扩大到 123 场。固定网的差距从 73 场变为 64 场，变化的区间跨零。比较规则改变对两种开场的影响，须同时查看论文表 12 和表 13。

晚期接力按作者组别交替及实际阅读判定，不能据此认定每位作者都受过指责或意在报复。单独隐藏所有普通回复时，第 446 场有一条接力的三次攻击仍然相同，阅读路径却变了。第 902 场没有留下晚期接力。两个案例不能估计删除某一条回复的独立作用，也无法预测现实平台上的效果。

## Research question and findings

When a public reply blames an entire group instead of one opponent, do more bystanders attack the other group? Once the original speakers stop posting and their posts expire, do attacks by authors from alternating groups more often reach the second half of the dispute?

The eight-person simulation assumes that reading an attack on oneself or one’s group raises the immediate probability of attacking. In 8,192 new scenarios we tested three changes individually and together. We blocked within-group attacks, fixed the probability of entering a dispute when posts were available and kept ordinary replies visible while preventing responses to them.

With all three changes, group blame increased the mean number of bystanders attacking the other group by 0.179 per dispute in the fixed network and 0.224 in the public pool. The corresponding increases in late sequence incidence were 0.781 and 1.501 percentage points. In the pool both openings yielded far fewer late sequences than under the original rules. The greater decline under individual blame widened the gap from 42 to 123 scenarios. The change in the fixed-network gap remained uncertain.

Alternating authorship and actual reading alone cannot establish retaliation. Hiding all ordinary replies in a separate test preserved the same three attacks along a different reading path in scenario 446. No late sequence remained in scenario 902. Neither case identifies the independent effect of removing a particular reply or predicts outcomes on real platforms.

## 离线复算 · Verify the archived results

下载并解压整个仓库，保留相对路径。在解压后的根目录运行以下命令。使用 Python 标准库，已在 CPython 3.10.11 上核查。请保留断言和文件原始字节。

Extract the complete archive and run this command from its root. It uses the Python standard library, checks file hashes and reads stored records without running new simulations. Keep assertions enabled and preserve the original file bytes.

```sh
python -B -X utf8 reproduce.py
```

根目录的命令依次核对原批次、四批追加核查和 v1.1 三项实验。成功时末行应为 `All checks passed.`。压缩记录直接读取。若哈希不符，请核对下载是否完整以及换行符是否被改写。单独阅读论文无需运行程序。

The v1.1 checks cover 458,752 trajectories, 36 simultaneous intervals and the 56 case histories for scenarios 446 and 902. The original verification covers 12,512 scenario pairs across settings with shared scenario numbers, 4,728 summary values and 25,024 trajectories. The follow-up checks trace reading paths in both directions, using separate code, and verify all four additional batches. The final line should end with `All checks passed.` The archived generators are included for inspection. Run the command above to verify the stored data.

| 材料 · Material | 内容 · Contents |
| --- | --- |
| [v1.1 实验说明](v1.1/README.md) · [运行前约定](v1.1/运行前约定.md) · [逐场数据](v1.1/data) · [结果](v1.1/results) | Three rule changes across 8,192 shared scenario keys in two environments. Seeds 7294316–7294323. |
| [配对区间](v1.1/results/intervals.tsv) · [446 和 902](v1.1/data/case_pairs.tsv) · [复算代码](v1.1/reproduce.py) | The 36 comparisons use their own adjustment. The older examples do not enter the new sample. |
| [原验证约定](论文一/第一轮-证伪与定位/运行前约定.md) · [设计](论文一/第一轮-证伪与定位/design.json) · [模型](阶段一-反复互动/sim/model.py) | Original design, parameter settings and behavioral rules. |
| [原批次](论文一/第一轮-证伪与定位/screen) · [局部比较](论文一/第一轮-证伪与定位/local) | Seed 7294311. The primary comparisons cover nine settings of 1,024 pairs each. Supplementary and local comparisons are separate. |
| [历史逐场表](阶段七-旁人加入与冲突延续/独立验证/逐场.tsv.gz) · [原引擎](阶段七-旁人加入与冲突延续/engine.py) | Earlier seeds 720281 and 720282 informed the question. The archive contains reconstructed paths for the 14 discordant historical pairs relevant to the follow-up. |
| [主复算](论文一/第二轮-v0.2/verify.py) · [逐场核查](check_brief.py) · [校验清单](论文一/第二轮-v0.2/evidence.sha256) | Paired counts, denominators, reading paths and per-file integrity checks. The v0.2 folder retains its historical name. The manifest covers this entire v1.1 distribution except itself. |
| [追加核查](additional/README.md) · [逐种子](additional/逐种子.tsv) · [逐场路径](additional/逐场路径.tsv) | Four further seeds 7294312–7294315. These descriptive checks remain separate from the original 18 comparisons. |

`P` 表示点名，`G` 表示指责整个群体。场号从 0 起算，应同时指明种子和设定。两种开场共用底层抽签，逐人分类依赖这种配对。追加核查依据已观察的原例制定，并非原研究预注册。

`P` denotes individual blame, `G` group blame. Scenario numbers start at zero within a seed and setting. Individual classifications depend on the shared random draws used for pairing. The follow-up criteria were written after seeing the original example. The additional checks do not constitute a preregistration of the original study.

## 研究责任与许可 · Contributions and licensing

Cody 提出研究问题，设计并改进研究工作流，参与模型设计，确定研究范围、调整实验方向，复核既有代码、计算和文献，审校并核准公开本版，对论文负责。AI 参与文献整理、模型与程序实现、仿真、统计复算、图表、写作及交叉审校。追加四批由 AI 辅助执行。Cody 提出 v1.1 的三项检验任务，AI 执行方案细化、实现、运行、复算和双语修订。研究仅用合成材料，无外部资助，无须披露的利益冲突，未经真人同行评审。

中英文全文均由 Cody 署名，经过 AI 辅助修订。两版共用同一份数据和代码。

Cody formulated the research question, designed and refined the research workflow, contributed to model design, determined the scope, redirected the experiments, reviewed existing code, calculations and literature, and approved this version for release. Cody takes responsibility for the paper. AI assisted with literature organization, model and software implementation, simulation, statistical checks, figures and tables, writing, cross-checking, the four additional batches and the English translation. Cody requested the v1.1 tests. AI carried out the detailed design, implementation, runs, calculations and bilingual revision. The study used synthetic materials only. No external funding or conflicts of interest are reported. This working paper has not undergone human peer review.

论文、图表、说明及合成数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，Python 代码采用 [MIT](LICENSES/MIT.txt)，仅覆盖作者有权许可的部分。See [license scope](LICENSE.md) for reuse and attribution.
