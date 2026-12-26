# 正源的分隔面补偿

有限零场自由铁磁 XY。研究推导待复核。[Ising 的二次响应](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Harnack/Point.lean#L15)要求在分隔面上找确定非负源支付两侧的交叉二点。[给定振幅的符号补偿](../../walsh/finite/separator.md)把最优化留在期望内，直接换序仍缺估计。[任意混号背景比较](../../ising-ii/background.md)及[逐条跨割增边的方向](../../large-charge/positivefailure.md)有反例。

* [二元铅笔](../../large-charge/obstacleloss.md#条件均值随半径的变化) → [去掉一枚径向因子](branch.md#去掉一枚径向因子) → [分量各自秩一](branch.md)。只约束一侧的每个有源分量，另一侧任意。给出一份非负表同时夹住全部外端二点，常数为一和二，从而得到正二次响应的原常数。允许割秩无界和所有分量共用出口。
* [两变量铅笔](../../embedding/association/port-tangent.md#两种有理函数) → [任意两出口的直角补偿](pair.md)。允许不同有源分量各接不同点对，点对任意相交，每一份系数仅由相应分量在两个垂直方向的条件磁化给出。可以同上一项混用。再用[六十度和一百二十度](acute.md)将跨割比较的损失从二降到 $4/3$，仍与外接图无关。
* [首达测度](../../large-charge/firstsurface.md)与外侧矩比较 → [单点任意多出口](site.md)。用入射边能量给出 $9/7$ 的比较常数。只取部分邻点时保留内边费用，在强割上可处理有内边的任意秩分量，并可接续两出口转移。
* [单点横向核](../../embedding/association/port-sine.md)与单点首达 → [对称的两步补偿](second.md)。三维最近邻自由态在 $\beta_\chi$ 无条件满足所需的局部能量界，任意子图及削弱均可用。还可在低响应邻域外另接两个点。再用[指定边的停留与回返](return.md)去掉第一层的能量限制。只要起点的入射边能量至多 $4/5$ 就保住正二次响应常数。完全放开能量时跨割比较仍有 $23/10$ 界。

实心立方格上的一般分隔面仍未解决。这一估计还没有给出临界磁场的全格距收敛或共形性。
