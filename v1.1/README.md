# v1.1 三项规则检验 · Three rule changes

[项目与全套复算](../README.md) · [中文全文](../paper/paper-zh.md) · [English paper](../paper/paper-en.md) · [许可](../LICENSE.md)

## 阅读指引

[第 3.6 节](../paper/paper-zh.html#sub10) 说明新批次怎样改变行为和展示规则。[表 12、13](../paper/paper-zh.html#f13) 列出扩大指责范围带来的平均差，以及每项规则如何改变这个差值。[表 14](../paper/paper-zh.html#f15) 区分隐藏普通回复和保留回复但读后不发言。[表 15](../paper/paper-zh.html#f16) 分开统计作者组别、指责对象和实际受指情况。[表 16](../paper/paper-zh.html#filters) 对照固定关系网两批样本在三种纳入条件下的差值。[第 10 节](../paper/paper-zh.html#s11) 给出结论和适用范围。

### 两类主要结果

- 三项主改动同时实施后，群体指责相对点名多出的攻击外组旁人数，在固定关系网和公共信息池中分别为每场 0.179 人和 0.224 人。与原规则相比，这两处人数差都扩大了。
- 晚期接力按作者组别交替计算。公共信息池里，三项合用使两种开场下的接力场数都下降，二者的差距却从 42 场扩大到 123 场。固定关系网的对应差距从 73 场变成 64 场，变化的区间跨零。
- 第 446 场和第 902 场取自早期批次。隐藏普通回复是单独的对照，三项合用时普通回复仍然可读。两例说明阅读路径可以对规则变化有不同反应，不能估计删去某一条回复的影响。
- 三位不同作者各自受指属于更严格的判据。该项只作描述。所有新条件都保留了实读针对本人或本组的攻击后提高当次攻击概率的假设。

## 复算与定位

只核对新批次和两个旧案例时，在仓库的 `v1.1` 子目录中运行。CPython 3.10.11，标准库，保留断言，保留目录层级及原始字节。

```sh
python -B -X utf8 reproduce.py
```

此命令只读现成数据。先验证 [校验清单](evidence.sha256)，再运行三项检查。

1. [audit.py](audit.py) 对全部 458,752 条轨迹逐次核对动作、目标、可见范围、时间与父链，另对 8,820 条轨迹的 705,600 次到场核对候选集及全部排序。核对范围含每个种子从第 0 场起每隔 128 场的样本，以及宽或严接力结果不一致的各对。
2. [analyse.py](analyse.py) 由逐场数据重算五张统计表并逐字比对。只查统计表可单独执行此脚本。
3. [crosscheck.py](crosscheck.py) 独立从逐场记录计算 36 个配对区间，核查另存的两个旧案例在 14 种条件下的 56 条轨迹。完成时总入口显示 `All v1.1 checks passed.`。

| 文件 | 读法 |
| --- | --- |
| [运行前约定](运行前约定.md) · [校准和参数](settings.json) | 方案在本地写定，未公开预注册。原 7294311 只用于基线核验、校准和举例。 |
| [主要区间](results/intervals.tsv) | 每种环境、结果、条件一行。N-B 等表示先算 G 减 P，再用 N 的差减 B 的差。`inter` 单位为人/场，`late` 为百分点。 |
| [全条件结果](results/effects.tsv) | `P` 点名、`G` 群体指责，原始合计及增减场数。`scale=100` 的水平为百分数，差为百分点。 |
| [逐种子](results/by_seed.tsv) | 每个种子 1,024 对，每项为 G 合计减 P 合计。 |
| [分解](results/counts.tsv) · [普通回复对照](results/channels.tsv) | 含提前攻击、只在群体指责时攻击、两边都有帖的筛选、接力来源、阅读内容和两边分别变化。人数按人场、出现接力按场、实读按到场次数。 |
| [旧例配对](data/case_pairs.tsv) · [旧例全部事件](data/examples.jsonl.gz) | 446 与 902，未进新批次分母。 |
| [逐场数据目录](data) | 每种子一份 pairs.tsv.gz 和一份 visits.tsv.gz。以 seed、scene、route、condition 配对，轨迹再分 arm。 |

### 怎样核对正文中的配对数字

以下各项均从已有记录读取。先用种子、场号及环境对齐两项条件，再在同一行内比较点名和群体指责。各场景等权，保留双方均未发帖的场景。

- 第 8.3 节使用固定网的 F 和 B，对每个条件计算 G_late − P_late，再用 F 的差减去 B 的差。结果 −2、−1、0、1、2 依次为 1、59、8,072、59、1 场。公共池采用同样算法，变化不为零的有 62 场。只看公共池 F 的两种开场时，结果不同的则有 35 场。
- 第 8.6 节固定在公共池，配对 B 和 NFM。只看点名的 P_strict，两边都为 1 的有 29 场，只有 NFM 为 1 的有 184 场。再看群体指责的 G_strict，对应为 31 和 212 场。两个开场下分别有 172 场只有 B 为 1。这里以场景为单位，不能据此追认一条具体链的去向。
- 第 8.7、9.2 节新批原规则固定网筛选。分别保留两边有人发帖的场景时，以 1,391/6,897 减去 1,318/6,700。两边都有帖才保留时，以 1,353/6,700 减去 1,318/6,700。差值乘 100 后为百分点。
- 附录末的跨环境比较是事后推导。用表 13 三项合用时的公共池估计减去固定网估计，以公共池下限减去固定网上限、公共池上限减去固定网下限得到保守范围。两种环境的进入概率分别校准，无法单独分离网络结构的贡献。

## 编码

每种网络各 8,192 对，每对在 14 个条件中复用。新批种子为 7294316 至 7294323。固定网为 fixed，公共池为 pool。

| 代码 | 条件 |
| --- | --- |
| B | 原规则 |
| N / NC | 拦下组内攻击，分别改沉默、改普通回复 |
| F / F50 / F75 | 有合格帖时，按校准值、50%、75% 进入争执。F 在固定网取 0.5991829863，公共池取 0.8025438747。 |
| M / H | 普通帖可见但读后沉默、普通帖记录但不展示 |
| Q / T | 读普通帖后本拟攻击改发普通回复、普通帖仅展示一次到场 |
| NF / NM / FM / NFM | 按字母组合三项主改动 |

`inter` 至少一次攻击外组的旁人数，`attackers` 至少一次攻击任何目标的旁人数，`cross` 外组攻击帖数。`late` 晚期作者组别交替，`three` 三位作者不同，`allout` 三击均向外，`out3` 三击均向外且作者不同，`strict` 三人不同且各自实际读到针对本人或本组的攻击。`source` 为 0 无、1 仅旧链、2 仅新起、3 混合。时间配对仍按攻击任何目标计算。只有同一名旁人在两种开场下都攻击过时，才比较首次攻击时间。

visits 每行按 80 次到场排列。visitors 的 0–7 依次代表 A0–A3、B0–B3。profile 的 a、q 为两种行动倾向。k 与 read_id 各为逗号分隔的 80 项。s1 和 s2 为开场帖，m 加到场序号为新帖，横线为无实读或无行动资格。hit 是可发言旁人的受指标记。raw 记录读帖后尚未施加受指反应和实验规则的行动。action 中 I 为沉默，C 为普通回复，R 是点名攻击，G 为群体攻击，目标分别为所读作者及其全组。新帖的父帖即该次 read_id。原两人可以阅读，不能再发帖。

## 数据生成与版本

本包自带新批次全部记录，日常复算不需要生成。若做独立再生成，在全新目录只放 experiment.py、model.py、settings.json、运行前约定.md、analyse.py、audit.py、crosscheck.py，保留各文件字节。先执行 `python -B -X utf8 experiment.py run`，再执行 `python -B -X utf8 analyse.py --write`。脚本拒绝覆盖已有数据目录。比较解压后的记录，gzip 容器时间标记可能不同。上述两步会生成仿真数据，和只读复算入口分开。

初始数据和原版论文见 [v1.0 存档](https://github.com/SjackQ3plus7/public-blame-and-bystanders/tree/v1.0)。本版保留生成程序原始字节，以便与运行记录中的指纹核对。只有可选的 `experiment.py baseline` 使用原目录布局。若要再做这项校准核查，在独立工作目录中并列放置本目录的副本和 `发布准备-v1.0/public-blame-and-bystanders/`，后者放解压后的 v1.0 根目录内容。常规复算读取已归档的数据和参数，无需额外下载。

## English guide

Run `python -B -X utf8 reproduce.py` inside this directory to verify the new sample and the two older examples. To verify the complete paper, run the same command at the repository root. The archived generator is unchanged. Its optional baseline calibration step expects a separate copy of the original v1.0 tree at `../发布准备-v1.0/public-blame-and-bystanders/` relative to this directory. The standard checks have no such dependency.

The original study counted all bystanders who attacked. The new primary count includes only those who attacked the other group at least once. The 36 comparisons use their own adjustment. The four additional batches tracking reading paths and the two selected cases are separate from this sample. The analysis uses 8,192 distinct scenario keys, shared across conditions. Counts of pairs across settings are not independent sample sizes. P and G index individual and group blame. B is the original model. N suppresses within-group attacks, F fixes entry conditional on availability, and M keeps ordinary replies visible but prevents a response to them. Their combinations use concatenated labels. NC substitutes an ordinary reply, F50 and F75 vary entry, H hides ordinary replies, Q redirects attacks following ordinary replies to ordinary replies, and T shortens their lifetime to one visit.
