# 有孔四配对的局部检验

三维临界自由 XY，固定一枚伸缩不动磁聚点。以下均是条件推导，待复核。使用[真实前史](../rayleigh/switch.md)的多项式矩、完整报告带及四角估计来检验[仿射切向](../modulus/driftindex.md)中线性漂移的三层系数。这里不从原格磁矩收敛推出这些切向条件。

| 编号 | 结果 | 上游及限制 |
|---|---|---|
| Z1 | [三个内点与一个外点](../interior/capguard.md#把四余链移到指定方向)给几何直径相对指定点的下界。中段少孔时，可[投到一份共同前缀](../interior/capguard.md#只换到一份共同的前缀)，丢去任意多内孔不影响外面的分隔 | [四配对](../comparison/star.md)、[单截面](../relative/singlecut.md)、[任意形状切口](../relative/bandcut.md) |
| Z2 | [共同厚壳的单次交接](../interior/capguard.md#中段的换表)只须在一只指定小壳上给满表四循环的一份受保护五链。可取五份或六份同域副本 | Z1、[同格多份的分隔](../interior/switch.md)、[星形提升](../sampling/star.md)。[不同半径六壳](../relative/start.md)只保证每项各有一只固定壳，不能直接断言这些壳位于同一处 |
| Z3 | [十站在指定半径折回](fold.md)使全部换序项的指定段投影严格为零。只剩一份五对内齿的有号质量，允许另选一对外齿上的延拓来控制它 | [Wf77](../weakform/interlace.md)、[分站中心](../interior/pair.md)、[多道空环](../modulus/harmonic.md)、[单段修补](../interior/splice.md)、[有号局部投影](../relative/signed.md)、[指定截面](../relative/singlecut.md)。尚缺式 (1) |
| Z4 | [删去两端的单标读数 (1)](row.md)只剩四带的一行标记，分别抹去另外三整字得零，全部标记的和也为零。其在第六带的[有号延拓 (5)](row.md#只要求一行延拓)足以消去漂移 | [偏心几何](../pruning/eccentric.md)、[内带压缩](../modulus/exclusion.md)、[共同面](../modulus/outerleg.md)、[单标棱柱](../pruning/prism.md)。对第二带已固定的角向比较，先以径向分隔去掉独立的第一带 |
| Z5 | [删一弱位的后验差 (3)](weak.md#只用一枚标记)把 Z4 读数放在第五带外侧十分之一。另给[一行的反对称分解判据 (4)](weak.md#反对称分解)，直接 Ward 分解只缺第二整字的中心条件 | Z4、[弱高斯坐标](../pruning/weaksite.md)、[真实角表](../interior/guard.md)。不同半径的三行未给出[同域陪同](../interior/split.md)的条件 |
| Z6 | [给定真球以后只留有限个待补小帽 (1)](clump.md#各个测度和结论)。对错配律除去任意负幂的部分，按要抹的帽子分拆，每项在剩余资料上由两倍真实律上盖 | [真球反演](../clock/trace.md#球面和开板)、[角向检测](../interior/guard.md)、[热核](../modulus/harmonic.md)、Z1 稿中的有限带截断。尚未把帽子补回 |
| Z7 | [直接交换两端 (4)–(6)](swap.md#只在本块及其邻域作决定)，用互为反演的两道实报告取代 Z6 中的真球条件。可按附近字母同时决定抹哪些角块，换位并抹位后的得分在两个远处有低阶矩比较 | Z6、[双图](../interior/sphere.md)、[两带混差](../interior/sleeve.md)。两端保留，至少一枚活动位在中间层；未证明删去这些帽不改四次配对 |
| Z8 | [共同重抽的例子 (1)](reset.md)中，正自伴 Markov、热迹、谱隙与固定谱带有界仍允许相邻时刻的错配有面积代价 | 对 Z6 的抽象限制；没有 XY 空间局部性 |
| Z9 | [球心和无穷远的差 (2)–(5)](fixed.md#满表和余下方向)在中间层反演不动时，纯中间层四次差只需控制对内端的依赖。也可用[一枚未公开的共同符号](fixed.md#允许一枚不公开的共同符号) | [有限空隙点](../modulus/finitepole.md)、[完整壳](../operator/collar.md)、[有孔切口](../relative/bandcut.md)。不公开方向后尚缺相应混差上盖 |
| Z10 | [单边换律检验 (1)–(5)](replica.md#要求的量级)只问中带和一端。真中带完整，外端改用给定中带后的第二份内端。反演和两面各变号一次，两个检测同号相加 | Z6–7、Z9、[相邻两带](../interior/sleeve.md)、[空环](../modulus/harmonic.md)。现有真球比较未达到 (1) 或[矩版](replica.md#矩版) |
