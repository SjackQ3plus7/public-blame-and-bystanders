# 从点名到指责整个群体，公开争执会怎样改变？

**How Does a Public Dispute Change When a Reply Blames an Entire Group?**

Cody · Working paper v1.0 · 2026-12-29 · 合成仿真研究 · 未经真人同行评审

| 全文 · Full paper | PDF | 在线阅读 · Read on GitHub | 离线网页 · Offline HTML |
| --- | --- | --- | --- |
| 中文原稿 | [中文 PDF，20 页](paper/paper-zh.pdf) | [中文全文](paper/paper-zh.md) | [中文网页版](paper/paper-zh.html) |
| English translation | [English PDF, 21 pages](paper/paper-en.pdf) | [Full text](paper/paper-en.md) | [English HTML](paper/paper-en.html) |

[下载 v1.0 全部材料 · Download the archive](https://github.com/SjackQ3plus7/public-blame-and-bystanders/archive/refs/tags/v1.0.zip) · [引用 · Citation](CITATION.cff) · [许可 · Licenses](LICENSE.md)

## 研究问题

一场公开争执中，把第一次回击从指责对手个人改成指责对方整个群体，是否会有更多旁人加入攻击？两位当事人不再发言、开场帖过期后，两组旁人的攻击往来能否延续到后半场？

在假定实际读到针对自己或本组的攻击会提高当次攻击概率的八人模型里，九种主要设定的平均攻击人数均增加。只有固定关系网的晚期跨组接力增幅通过多重比较校正，从 166/1,024 升至 181/1,024。若要求三位不同作者均读到针对本人或本组的攻击，符合条件的是相同的 20 场。

第 446 场是事后选例。另定核查条件后，四批追加模拟中 11/4,096 对符合第 6.1 节三项条件，只有第 902 场（种子 7294314）恰好隔着三条普通回复。它说明这种排列能够再现。仅凭阅读路径无法推断普通回复的独立作用，也无法推断真实平台上的效果。

## Research question

Does a public reply blaming an entire group draw more bystanders into attacking? Once the original speakers stop posting and the opening posts expire, do attacks by alternating groups of bystanders more often reach the second half of the exchange?

The eight-person simulation assumes that reading an attack on oneself or one’s group raises the immediate probability of attacking. Mean participation rose in all nine main settings. Only the fixed network showed an increase in late cross-group sequences after adjustment for multiple comparisons, from 166/1,024 to 181/1,024. Requiring three distinct authors who each read an attack on themselves or their group identified the same 20 scenarios under both openings.

Scenario 446 was selected after inspection. In four follow-up batches, 11/4,096 pairs met all three criteria in Section 6.1. Only scenario 902 under seed 7294314 had exactly three consecutive ordinary replies in the specified position. Recurrence within this model cannot establish the independent effect of a reply or predict outcomes on real platforms.

## 离线复算 · Verify the archived results

下载并解压整个仓库，保留相对路径。在解压后的根目录运行以下命令。使用 Python 标准库，已在 CPython 3.10.11 上核查。请保留断言和文件原始字节。

Extract the complete archive and run this command from its root. It uses the Python standard library, checks file hashes and reads stored records without running new simulations. Keep assertions enabled and preserve the original file bytes.

```sh
python -B -X utf8 reproduce.py
```

成功时末行应为 `All checks passed.`。压缩记录直接读取。若哈希不符，请核对下载是否完整以及换行符是否被改写。单独阅读论文无需运行程序。

The original verification covers 12,512 scenario pairs across settings with shared scenario numbers, 4,728 summary values and 25,024 trajectories. The follow-up checks trace reading paths in both directions, using separate code, and verify all four additional batches. The final line should end with `All checks passed.` The archived generators are included for inspection. Run the command above to verify the stored data.

| 材料 · Material | 内容 · Contents |
| --- | --- |
| [原验证约定](论文一/第一轮-证伪与定位/运行前约定.md) · [设计](论文一/第一轮-证伪与定位/design.json) · [模型](阶段一-反复互动/sim/model.py) | Original design, parameter settings and behavioral rules. |
| [原批次](论文一/第一轮-证伪与定位/screen) · [局部比较](论文一/第一轮-证伪与定位/local) | Seed 7294311. The primary comparisons cover nine settings of 1,024 pairs each. Supplementary and local comparisons are separate. |
| [历史逐场表](阶段七-旁人加入与冲突延续/独立验证/逐场.tsv.gz) · [原引擎](阶段七-旁人加入与冲突延续/engine.py) | Earlier seeds 720281 and 720282 informed the question. The archive contains reconstructed paths for the 14 discordant historical pairs relevant to the follow-up. |
| [主复算](论文一/第二轮-v0.2/verify.py) · [逐场核查](check_brief.py) · [校验清单](论文一/第二轮-v0.2/evidence.sha256) | Paired counts, denominators, reading paths and per-file integrity checks. The v0.2 folder retains its historical name. The manifest covers this entire v1.0 distribution except itself. |
| [追加核查](additional/README.md) · [逐种子](additional/逐种子.tsv) · [逐场路径](additional/逐场路径.tsv) | Four further seeds 7294312–7294315. These descriptive checks remain separate from the original 18 comparisons. |

`P` 表示点名，`G` 表示指责整个群体。场号从 0 起算，应同时指明种子和设定。两种开场共用底层抽签，逐人分类依赖这种配对。追加核查依据已观察的原例制定，并非原研究预注册。

`P` denotes individual blame, `G` group blame. Scenario numbers start at zero within a seed and setting. Individual classifications depend on the shared random draws used for pairing. The follow-up criteria were written after seeing the original example. The additional checks do not constitute a preregistration of the original study.

## 研究责任与许可 · Contributions and licensing

Cody 提出研究问题，设计并改进研究工作流，参与模型设计，确定研究范围、调整实验方向，复核既有代码、计算和文献，审校并核准终稿，对论文负责。AI 参与文献整理、模型与程序实现、仿真、统计复算、图表、写作及交叉审校。追加四批由 AI 辅助执行。研究仅用合成材料，无外部资助，无须披露的利益冲突，未经真人同行评审。

中文为作者核准的原稿，英文为依据该稿制作的 AI 辅助译本。两版共用同一份数据和代码。

Cody formulated the research question, designed and refined the research workflow, contributed to model design, determined the scope, redirected the experiments, reviewed existing code, calculations and literature, and reviewed and approved the final Chinese manuscript. Cody takes responsibility for the paper. AI assisted with literature organization, model and software implementation, simulation, statistical checks, figures and tables, writing, cross-checking, the four additional batches and the English translation. The study used synthetic materials only. No external funding or conflicts of interest are reported. This working paper has not undergone human peer review.

论文、图表、说明及合成数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，Python 代码采用 [MIT](LICENSES/MIT.txt)，仅覆盖作者有权许可的部分。See [license scope](LICENSE.md) for reuse and attribution.
