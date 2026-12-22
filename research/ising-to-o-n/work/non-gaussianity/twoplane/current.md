# 由任意分量的角流下界得到逐点二荷下界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，任意固定有限 $N\ge2$，在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 取平移不变态。写 $X=s^1,Y=s^2,z=X+\mathrm iY$ 和 $K(v)=\langle z_0^2\bar z_v^2\rangle$，$b_R=\sqrt{K(Re_1)}$。不假设 Wick 性、普通二点可比或各键正关联。

## 结论

对所有充分大整数 $R$ 有
$$
             b_R\ge c R^{-2}\exp\{-C\sqrt{\log R\,\log\log R}\}.
                                                                    \tag{1}
$$
在 XY 情形参照[同缝谐波 (11)](../../infrared/sector.md#全部荷的逐点下界)。这里只需两实色配对的非负性和有界次的端点移动。

## 移动单个实标签

在任意零场铁磁有限图上，设 $i,j$ 有一条边强度至少为 $c>0$，点 $j$ 的度数及各边强度有固定上界。$P$ 为固定数目的实坐标标签乘积，$U$ 为任一坐标。则
$$
                \langle P U_i\rangle \le C\langle P U_j\rangle .
                                                                    \tag{2}
$$
各项非负。若左侧为零则成立。给定所有坐标绝对值，$U$ 的符号是 Ising，令 $a_x=|U_x|$。将 $\langle P U_i\rangle$ 的 $U$ 符号标签再乘 $\operatorname{sgn}U_i\operatorname{sgn}U_j$，由 Griffiths 得新符号矩至少是旧符号矩乘 $\tanh(c)a_i a_j$。其它坐标的条件符号独立且相关非负。将标签振幅由 $a_i$ 改为 $a_j$ 后，故有
$$
                  \langle P U_j\rangle
                        \ge \tanh(c)\langle P U_i U_j^2\rangle .
$$
坐标等于零的情形可由连续性或几乎处处讨论。

最后在带标签 $P U_i$ 的非负展开中，点 $j$ 的各色总幂次数有统一的一阶矩上界。确实按实色展开边指数，先给定所有绝对值和每条边每色的副本数奇偶。只限制各色幂次在每个顶点为偶。此时各色边数独立，分别为参数至多边强的 Poisson 数条件于各自奇偶，故其均值一致有界。参见[有标号的奇偶展开](../../phase-diagram/strict.md)。给定全体边数后，$j$ 处的 $U$ 幂次为 $m$，总幂次为 $d$。插入 $U_j^2$ 的球面积分比为 $(1+m)/(N+d)$。对上述权平均并用 Jensen 即给 (2)。

## 同一距离的比较

取 $x=0,y=Re_1,x'=e_1,y'=(R+1)e_1$，真实角流为 $j_1(x)=\beta_*(X_xY_{x'}-Y_xX_{x'})$。由单个实标签的移动及平面内旋转，
$$
 \begin{aligned}
        | \langle j_1(x)j_1(y)\rangle |
              &\le 2\beta_*^2
                \big(\langle X_xY_{x'}X_yY_{y'}\rangle+
                     \langle X_xY_{x'}Y_yX_{y'}\rangle\big)\\
              &\lesssim\langle X_xY_x X_yY_y\rangle
                    = K(y-x)/8 .
 \end{aligned}
$$
这里两项都只在相距一格的点上移动标签。对大偶周期盒先算此式，再取热力学极限。代入[任意分量的法向角流下界 (1)](../../ward/peak.md)，即得 (1)。

特别地，对每个 $\rho>2$，在二进指标 $j\in[0,n]$ 上，$2^{\rho j}b_{2^j}$ 的历史纪录个数至少为 $((\rho-2)/\rho-o(1))n$。每步的对数增量至多 $\rho$，而最终的对数高度至少 $(\rho-2-o(1))n$。若同时 $\rho<3$，则每个这样的纪录都满足[普通二点增长](regular.md#结论)，适用于所有初始区间。
