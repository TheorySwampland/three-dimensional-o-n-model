# 有序纯态中一根横向绝对值的区域分离

研究推导，待复核。固定三维有序点 $\beta$、$N\ge2$，$T$ 为磁化轴，$\nu$ 为相应零场纯态。$Y$ 是任一单位横轴，$a_i=|Y\cdot s_i|$，$\mathbf1$ 为全一表。

## 结论

固定 $0<\epsilon<1/2$。有 $c,\eta>0$，使得对任意固定 $D>0$，若 $A,B\subset Q_R$ 且
$$
            \operatorname{dist}_\infty(A,B)\ge R^{1-\eta},
                    \qquad v=R^{-1/2+\epsilon},
$$
那么对任意只读 $A$、$B$ 的两个逐点不减的 $[0,1]$ 值 Borel 测试 $F,G$，
$$
 \boxed{\qquad
    \nu[F(a)G(a)]
        \le (1+C_D R^{-c})\,\nu F(a+v\mathbf1)\,\nu G(a+v\mathbf1)
                                                    +C_D R^{-D}.
       \qquad}                                                        \tag{1}
$$
测试取在非负表上，允许按需在振幅一处截断。这里不要求两事件有界复杂度，或给每个事件预先指定 Ising 观测。两个测试都逐点不增时，右边改用 $a-v\mathbf1$，允许在零处截断。常数依赖于有序点，不要求任意外界都满足此式。

## 对整张表平移

采用[小纵场比较](sprinkle.md)的场区间。对任意整个周期图上的递增测试 $P$，用
$P_s(a)=P(a+s\mathbf1)$。先作光滑逼近，令
$$
      H=\frac1u\int_s^{s+u}P_w\,dw,\qquad
         \sum_i\partial_i H=\frac{P_{s+u}-P_s}{u}
                                       \le u^{-1}P_{s+u}.            \tag{2}
$$
因此在[横向配对 (4)](cone.md#单轴递增测试的二阶配对)的最后一步可以直接用 (2)，无需对单点导数作比较。其余各步只要求 $H$ 不减、$0\le H\le P_{s+u}$。所以[纵场比较的证明](sprinkle.md#纵场导数)原样给
$$
         \mu_{L,h} P(a)\le (1+C_D L^{-c})\,\mu_{L,h'}P(a+u\mathbf1)
                                                     +C_D L^{-D}    \tag{3}
$$
于 $L^{-1/2+\epsilon'}\le u\le1$，其中 $0<\epsilon'<\epsilon$ 固定。递减时取 $P_s(a)=P(a-s\mathbf1)$，配对中的两个条件协方差符号均翻转，取绝对值后仍用同一个方向的界，(2) 改为负导数和。光滑化可在表空间把每点负坐标替换成零后与正的光滑近似恒等核卷积。逐个固定有限图取极限，单轴绝对值有联合密度，逐点单调函数的 Lebesgue 不连续集为零，固定平移的记录也有密度。这里先延拓测试再作平移，包括递减下的零截断。

取 $L_0$ 为最小的二次幂 $\ge16R$，$L_j=2^j L_0$，$h_L=L^{-2+\delta}$，其中 $0<\delta$ 充分小，满足 (3) 在 $h_L,h_{2L}$ 上的加倍使用条件。沿[小场真空比较 (3) 及其后递推](distance.md#从无限纯态回到小正场周期)，每次花费 $L_j^{-1/2+\epsilon'}$，总共花费
$d_R=O(R^{-1/2+\epsilon'})$。两场方向均可比较，故对支在 $Q_R$ 的递增 $P$ 有
$$
  \begin{aligned}
       \nu P(a)&\le(1+C_D R^{-c})\,
           \mu_{L_0,h_{L_0}}P(a+d_R\mathbf1)+C_D R^{-D},\\
       \mu_{L_0,h_{L_0}}P(a)&\le(1+C_D R^{-c})\,
           \nu P(a+d_R\mathbf1)+C_D R^{-D}.
  \end{aligned}                                                       \tag{4}
$$
每步只把固定支撑上的记录代入其余点不读的测试。固定 $R$ 后把最大盒送到无穷，局部极限仍由小场选向给出。若累计平移也随最大盒变化，可在各步预先放大至 $d_R$ 后再取极限。

## 在正场下分离两个区域

选 $0<\eta<\delta/2$。在 $L_0,h_{L_0}$ 的周期盒内有
$$
                        I(s_A:s_B)\le C_D R^{-D}.                   \tag{5}
$$
事实上按[正场热迹所用的逐点互信息](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#二从远端到有场压强)，以任意次序对两域内的点用链式法则。每一步只给出两侧已经读到的真实自旋，[条件密度交比 (3)](../../../ising-to-o-n/work/continuity/noisy-path.md#两个点的条件密度)及[标记路避开记录](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)使右边至多为
$$
           C\sum_{i\in A,j\in B}\ \sum_{x\sim i,y\sim j}
                                  \mu_{L_0,h_{L_0}}(Y_xY_y).
$$
所有这些周期位移至少为 $R^{1-\eta}-2$。故乘以 $\sqrt{h_{L_0}}$ 仍以正幂增长，利用[位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)即有 (5)。由 Pinsker，两个有限记录的任意有界测试与独立两份记录的差至多为任意负幂，幂次可重选。

对 $FG$ 用 (4) 第一行，中间用 (5) 分离，再对两个因子分别用 (4) 第二行。充分大 $R$ 时 $2d_R\le v$，故可补足平移得到 (1)。递减时同理。
