# 只固定第一轴平方律时，两侧严格移动的一阶熵费为零

研究推导，待复核。三维最近邻三分量，$b\in\mathcal D_3,\ m_*(b)=0$，$t>b$ 固定。令 $\lambda$ 为 $\pi_b$ 下 $q_i=X_i^2$ 的全表律。对平移不变平方表律 $\nu$ 写
$$
       I_t^X(\nu)=\lim_R |Q_R|^{-1}
           D\!\left(\nu_{Q_R}\,\middle\|\,
              \text{真实 }t\text{ 自由盒的 }X^2\text{ 边缘}\right).
$$
极限存在和下半连续性由[断边分块](flow.md#一次重抽与旋转)给出。这里只付一根轴平方表的代价，允许同时重新平衡其余两根轴的方向。后者未必在重新平衡后有自发磁化。

## 结论

存在平移不变的两族平方表律 $\lambda_h^\pm$，$0<h\le1$，在 $h\downarrow0$ 时均弱趋于 $\lambda$。有同一尺度 $\sigma_h>0$ 趋于零，使
$$
       \boxed{\quad I_t^X(\lambda_h^\pm)
                          \le I_t^X(\lambda)+o(\sigma_h).\quad}       \tag{1}
$$
对任一非常数、逐点不减的光滑局部实函数 $F$，存在 $c_F>0$，使对充分小的 $h$，
$$
        \boxed{\quad
              \pm(\lambda_h^\pm F-\lambda F)
                                    \ge c_F \sigma_h .
              \quad}                                                \tag{2}
$$
可以在同一子列上使两份归一化一阶变化对全部光滑局部测试同时收敛，互为相反数。因而在任一非恒的光滑局部递增势 $F$ 和非零实数 $u$ 下，$\lambda$ 都不是
$$
                           \nu\longmapsto I_t^X(\nu)-u\nu F
$$
在平移不变律中的局部极小点。这里只给每个固定测试一个严格余量，不要求对测试同时有统一的正数，也没有说有限移动后平方表已按全体事件随机排序。

## 另一块的小场

给定 $q$，在半径 $\sqrt q$ 的第一色符号图中取零场 $t$ 正极限，记磁化 $M_i$，含实际振幅。另取独立的半径 $\sqrt{1-q}$ 的 $YZ$ 圆周图，逆温也取 $t$，用全格自由极限，在 $Y$ 上加均匀场 $h$，记实际坐标均值 $y_i(h)$。有
$$
 \boxed{\qquad
       \bar y_h=\lambda y_0(h)\ge c\sqrt h,\qquad
       a_h=\lambda[M_0 y_0(h)]
            \ge c_t\bar y_h\exp[-C_t\sqrt{\log(2/h)}].
                    \qquad}                                         \tag{3}
$$
第二式由[带权的强符号磁化 (1)](weight.md)即得。第一式只需原温度下的真实磁化率发散。

事实上取半径 $L$ 的立方盒 $B$，$S=\sum_{j\in B}Y_j$。用角矩 Ginibre 将 $t$ 降至 $b$，并把场仅留在 $B$。由场凸性，
$$
   h |B|\bar y_h\ \ge\
     \lambda\log\langle e^{h S}\rangle_{b,q}
              \ge\lambda\log(1+\tfrac12 h^2 U),\qquad
                    U=\langle S^2\rangle_{b,q}.
$$
此处 $\langle\cdot\rangle_{b,q}$ 是给定这张表的全格无场自由圆周极限。按[平稳环境识别](mass.md#无磁化发散点)，它还原 $\pi_b$ 中相应的圆周律。故
$$
       \lambda U=\pi_b(S^2)\ge cL^4,\qquad
       \lambda U^2\le\pi_b(S^4)\le3\pi_b(S^2)^2 .
$$
下界对 $B$ 的内半盒每个起点分别求和。由[实际切面下界](../sign/shell.md#结论)，以该点为中心每一层外邻上的二点之和至少是固定正数，前 $cL$ 层均在 $B$ 中。第四矩上界是单轴 Lee–Yang 的四阶式，例如用[同向场的逼近](../../../ising-to-o-n/work/continuity/cone-source.md)在有限周期先取二、四阶系数再传极限。于是 $U\ge c L^4$ 的概率至少为固定正数，取 $L=\lceil h^{-1/2}\rceil$ 即得 (3)。

## 旋转后再投影

按上一节从 $\lambda$ 提升成整根自旋律。这个提升相对于真实 $t$ 的整根自旋熵密度至多为
$$
                           I_t^X(\lambda)+h\bar y_h .
$$
事实上真实 $t$ 自由盒在给定 $q$ 后分成第一色符号图和另外两轴的圆周图，都是盒内自由零场。提升的条件核在固定外部后，断开穿界边只付表面阶的对数密度。在圆周中还要加上 $h\sum Y_i$，而自由盒的相应对数配分增量非负。故条件相对熵至多为表面阶加上场乘总均值。只给定盒内 $q$ 时按条件凸性仍成立，再用熵的链式公式。这里 $I_t^X(\lambda)$ 有限，由真实 $b$ 态与 $t$ 自由盒的密度比即可。

取 $\theta=h^{3/4}$，在 $XY$ 平面作同一个转角 $\pm\theta$，再取第一轴平方表，得 $\lambda_h^\pm$。取 $\sigma_h=2\theta a_h$。由 (3)，
$$
          h\bar y_h/\sigma_h\to0,\qquad
                           \theta^2/\sigma_h\to0 .
$$
旋转保持整根自旋的参考律，投影不增相对熵，故有 (1)。局部 Taylor 展开及给定 $q$ 后两块独立又给
$$
       \pm(\lambda_h^\pm F-\lambda F)
          =2\theta\sum_i\lambda[M_i y_i(h)\partial_i F]
                                                +O_F(\theta^2).     \tag{4}
$$
各个位置的正权 $M_i y_i(h)$ 都有均值 $a_h$。归一后在任一给定内点局部开盒上有与 $h$ 无关的概率下界。确实按[局部比较](weight.md#另一平面的测试)，将该局部开盒的坐标逐处改到指定内区间，正权至多损失固定倍数。这里将该处的 $[1/3,2/3]$ 换成任一固定紧内区间，证明完全一样。再用 $\pi_b$ 的单点重抽下界即可。若 $F$ 非恒递增，某一偏导在一个这样的开盒上有正下界，其余偏导均非负，得到 (2)。从 $\lambda M_0 y_0(h)/a_h$ 所表示的概率律取弱收敛子列，再用平移，便有 (4) 右侧除以 $\sigma_h$ 后对全部光滑局部函数同时收敛的结论。

要从 (1) 和 (2) 继续逼近真实 $t$ 轨迹，仍需在逐步改变第一轴边缘后保留足够大的正交磁化率。本页的 $\sqrt h$ 下界使用了起始边缘 $\lambda$ 的圆周识别，不能自动用于任意中间边缘。
