# 四点的整数证书给所有聚点共同的热层余量

**研究推导，待复核。** 三维零场最近邻自由 XY，在 $\beta_\chi$ 以[同一方差单位](../normalization.md)取任意一份磁聚点 $Q$。由[全部聚点不动 X1081](../equator/global.md#结论)及[不动场的磁维数](../comparison/fixed.md#从直臂到共形不动场)，聚点集 $\mathfrak Q$ 紧，所有 $Q$ 都是非高斯共形场，$\Delta(Q)$ 连续且在 $(1/2,3/4)$ 的一个紧子区间内。本文及下页均不假定全格距唯一性 W。使用 $Z$ 表调到 $\langle Z(x)\bar Z(0)\rangle=|x|^{-2\Delta}$ 的复磁腿，连续热标量用单位两点归一。

## 整个物理空间中的第一单态

记 $e=e(Q)$ 为磁径向空间在内部 $O(2)$ 不变部去掉真空后的能量下端，$\varepsilon_Q$ 为[单重首层](../oddgain/simple.md)的单位标量，符号取使[两磁腿三点系数](../oddgain/simple.md#两磁点必有严格正耦合) $c_\varepsilon(Q)>0$。有共同的 $\eta>0$ 使
$$
 \boxed{\begin{gathered}
      2\Delta(Q)+\eta\le e(Q)\le
                    \min(4\Delta(Q),11/4)-\eta,\qquad
                        c_\varepsilon(Q)\ge\eta,\\
     \mathbf1_{[0,e(Q)+\eta]}(D_{\rm p})
                  \mathcal K_Q^{O(2)}
           =\mathbb C\Omega\oplus\mathbb C\varepsilon_Q .
 \end{gathered}}                                                   \tag{1}
$$
$D_{\rm p}$ 是**完整物理空间** $\mathcal K_Q$ 的径向能量。这里不限制空间旋转型，也未限制三次物理荷的数目。

## 逐点应用交叉证书

用[粒子–涡旋对偶项目 T41](../../../../particle-vortex-duality/work/crossover/crossing.md#三个角荷排列)的零面四点。所需的非真空中性及二荷能量下界取 $2\Delta>1$，由[磁词的跨组配对](../stress/fusion.md#只假定共形子列时)及同号 Wick 即得。无需热键输入。说明证书与这里的径向空间约定一致。

* 以 $\pm\rho n,\pm u$ 排列，符号顺序按 $-\rho n,\rho n,u,-u$。反演并共轭后，$+-+-$ 给实偶极及虚偶极的平方之和，$+--+$ 给两者之差，$++--$ 给同号对的平方。上述三项记作 $S+A,S-A,T$。首先交换一、三点，第一项不动，另两项交换，允许整体反号。乘共同因子 $e^{-\Delta\operatorname{Re}v}$，其中 $v=\log(z/(1-z))$，便是 $v\mapsto-v$ 下的两偶一奇约束。两种距离对之比为 $4\rho/|1-\rho e^{\mathrm i\theta}|^2$，故无额外外腿系数。
* $S,T$ 只含偶自旋，$A$ 只含奇自旋。每个非零自旋 $l$ 的能量至少 $l+1$，非标量初级按[酉界](../stress/radial.md#截能生成元)起算，标量的非平凡后裔至少在一的初级之上，真空后裔为零。$S$ 含权一真空。各矩均为对同一轴向量作旋转和径向热步，故每个 Legendre 分量的权非负。所用十一阶导数可在稍大半径下绝对求和。
* 证书的 $h(v)=(1+e^v)^{-1/2}$ 符合 $h'=(h^3-h)/2$。设 $s_k=4^k\sqrt2\,h^{(k)}(0)$，则 $Q_n=2^n q_n$ 的整数递推正是
$$
          Q_{n+1}=-2\Delta Q_n+
             \sqrt2 X\sum_{k=0}^n {n\choose k}s_k Q_{n-k}.
$$
  每个微分行的共同缩放 $2^{11-a-b}$ 恢复同一正因子。$l-2i$ 的偶次矩用 $l=0,\ldots,11$ 插值，因 Legendre 在一处的各阶导数是所列的多项式。能量的根号二部分按奇偶次分开比较；对 $l=8,9$ 起的无穷尾同时平移能量及自旋，故没有高自旋截断。

本次直接运行[原整数程序](../../../../particle-vortex-duality/work/crossover/crossing.md#整数证书)，五组各输出 21816，真空项的严格号断言亦均通过。只验证这批有限算术，不把运行视为场论输入的形式验证。其后用五行分段上端得
$$
                     e<\min(4\Delta,11/4).
$$
例如第二至第五行的 $4\Delta$ 最小端依次为 $11/5,12/5,13/5,14/5$，而最后一行给 $11/4$。第一行用 $\Delta>1/2$。与[交叉界以内的最低层 T43](../../../../particle-vortex-duality/work/crossover/floor.md)一致，但不调用该文关于热键的全列假设。

## 额外荷不能进入这段能带

用[四荷和六臂 X1411](../flux/fourth.md)及[磁荷凸性](../surface/curvature.md)。对每个非平凡物理荷，
$$
            d_\chi\ge\min(L_4,6\gamma)\ge4\Delta ,
            \qquad \gamma>1/2.
$$
确实 $L_1=\Delta$、$L_0=0$，凸性给 $L_4\ge4\Delta$，而 $4\Delta<3$。所需两份流的非零性由[逐不动场的真通量](../oddgain/fixed.md)保证。特别整个物理空间在能量 $4\Delta$ 以下都在磁层。内部反射即使交换额外荷也不影响这个结论。

最后用[首单态连续性及共同谱隙](../oddgain/band.md#第一中性标量和自旋一)及紧性取得 (1)。这里也可只从[变化场在物理空间的包含](../copy/sector.md#结论)取得所需的连续性。确实在固定基点 $Q$，于 $e(Q)$ 和 $\min(4\Delta(Q),11/4)$ 之间选一个足够近且不切谱的截止。沿任何 $Q_i\to Q$，磁谱在这段以下的极限只能是 $Q$ 的磁谱，因为新增整荷在本点都已被排除。内部不变投影由群平均传递。基点截止下去真空的内部单态只有一维，故近旁同样，能量趋于 $e(Q)$。取对应单位基后由[物理低带三点的连续性](../copy/continuous.md)及正定号得 $c_\varepsilon(Q_i)\to c_\varepsilon(Q)>0$。再在紧集取统一余量即可。
