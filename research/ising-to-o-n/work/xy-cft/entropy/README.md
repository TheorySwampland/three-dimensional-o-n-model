# 圆盘与直线接缝

[上级索引](../README.md) · [此前的平面估计](../../ising-ii/README.md) · [Huang，第二版](https://hexagonmath.org/2612.02399v2)

三维零场自由 XY 的 $\beta_\chi$。以下为条件推导，尚待复核。共同前提已降至[周期压强余项的二进平均有界](mean.md)，仍未从临界模型证明。全程用时间零面的真实格点熵。

* [直角](corner.md)和[阶梯平移](stair.md)给出 $\sum_{j<n}\sup_{v,\,2^j\le w\le 2^{j+1}}w(\sigma_v-\sigma_v(w))\le C n$，并把圆盘直线接触的累计界降至 $C(1+\log R)$。可用于[磁场复返和平衡选择](../recurrent/balance.md)。与 [Ising II 的时间估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/Time.lean)相比，尚未排除尺度高峰。
* [三个方向已填的拐角](turn.md)控制一格对整个外部的条件互信息。[任意宽度圆环](annulus.md)由此对所有 $r,w$ 给 $E(D_r,D_{r+w})/(1+r/w)$ 在宽度二进尺度上的平均上界，允许先取整段宽度、任意半径和圆心的上确界，$w\ge16$。
* [削角](sector.md)、[射线](ray.md)和[两条活动边](wing.md)在原平面给出 Huang 第 24 章的直线内部和固定钝角端点估计。[相反扇区](opposite.md)与[向下张开的截形](band.md)接上第 25 章的两支点比较。宽度 $s$ 的直线带给定一侧半方形后，同整个方形外部的条件互信息在转动、平移和对数尺度平均下至多 $C s$，允许额外的远端条件。
* [开缝公式](slit.md)把第 26、27 章在原时间零面上的混合熵差比较降至只对端部两个圆片作一次测量后的平均窄管估计。[两道平面测量](collar.md)再将其降至经典条件互信息和 $d\log(e^2 Q/d^2)$，其中 $d$ 为条件总变差的两倍，$Q$ 为未钉扎对角积分。[单侧预测](report.md)可用多级报告的似然尾替代 $Q$。[二元读数](binary.md)进一步只需对每位条件预测的变化量求和，格点上可截到每点对数位。[经典核开方](trace.md)给任何非负迹类密度核的纯态熵上界 $C\sqrt{T d}$，适于真正有壳比较的两端。[连续模](continuity.md)把两端经典核的强收敛传给平方根纯态熵。条件版小量仍缺。也未证明任意倾斜实时间图上的估计、格点熵到连续磁场代数的识别或光锥上分离弧的取等式，故不能仅凭这里的平面结论使用[模可加判据](../equality/angle.md)。
