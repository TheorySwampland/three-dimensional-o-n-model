# 任意分量数的四腿比较与切面估计

取有限图上零外场最近邻型的铁磁球面模型，图和非负耦合 $J_{ij}$ 任意，先验为单位球面概率。设 $N\ge2$。用正交的两个坐标 $X,Y$，记
$$
 G_{ij}=\langle X_i X_j\rangle,\qquad g_{ij}=N G_{ij},
 \qquad W_{ab|cd}=\langle X_a X_b Y_c Y_d\rangle.
$$
这些读数都非负，因为实坐标展开的每个非零项都是偶幂积分。以下都允许点位重复。

## 两个交叉配对

对任意两点 $a,b$，矩阵
$$
 \boxed{\quad
 \big(G_{ai}G_{bj}+G_{aj}G_{bi}
      -W_{ai|bj}-W_{aj|bi}\big)_{i,j}\succeq0 .
 \quad}                                                                 \tag{1}
$$
因此
$$
 \boxed{\quad
 W_{ai|bj}+W_{aj|bi}\le
 \big(\sqrt{G_{ai}G_{bj}}+\sqrt{G_{aj}G_{bi}}\big)^2 .
 \quad}                                                                 \tag{2}
$$
这里不要求 $W_{ai|bj}\le G_{ai}G_{bj}$ 逐项成立。对 $N=2,3,4$ 有[更强的逐项结论](../os/vector/cluster.md)。新用处是 (2) 在任意分量数下都可用。

**证明。** 对任意实向量 $f$ 加外场 $t\sum_i f_i X_i$。由[余维二的协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)及[平面模型的有符号版本](../ising-ii/signed.md)，
$$
 D(t)=\langle Y_aY_b\rangle_t-\operatorname{Cov}_t(X_a,X_b)\ge0,\qquad D(0)=0 .
$$
由球面四标签的[正配对展开](../os/vector/cluster.md#振幅单调差与正链权)，有
$$
 \langle X_a X_b X_i X_j\rangle
 =W_{ab|ij}+W_{ai|bj}+W_{aj|bi}.
$$
对 $D$ 在零点取二次导数，消去同一分母的导数及 $W_{ab|ij}$，恰得 (1) 对 $f$ 的二次型非负。由 (1) 的二阶子式及对角元至多 $2G_{ai}G_{bi}$，有
$$
 \left|G_{ai}G_{bj}+G_{aj}G_{bi}-W_{ai|bj}-W_{aj|bi}\right|
 \le 2\sqrt{G_{ai}G_{bj}G_{aj}G_{bi}} .
$$
这也给出 (2) 的下界版本，把根号间的加号改成减号。特别当 $b=i$ 且 $a,j$ 任意时该式仍有效。

## 邻点移动

现在设点 $u,v$ 之间有 $J_{uv}\ge c>0$，且 $\sum_w J_{uw}\le D$。对任意 $x$，
$$
 g_{xu}\ge c_* g_{xv},\qquad c_*=\frac{e^{-2D}}N\tanh c .                    \tag{3}
$$
给定各自旋除 $X$ 轴外的投影，令 $a_i=|X_i|$。符号为零场铁磁 Ising，耦合 $J_{ij}a_i a_j$，记其二点为 $T_{ij}$。条件 Griffiths 不等式和 $\tanh$ 凹性给
$$
 T_{xu}\ge T_{xv}T_{vu}\ge T_{xv} a_u a_v\tanh c .
$$
乘 $a_x a_u$ 后平均。给定 $u$ 外所有投影，$a_x a_v T_{xv}$ 随 $a_u$ 不减，因为所有符号耦合不减。这点在 $x=u$ 也成立。用一维同向函数的非负协方差，再用原自旋条件密度相对先验至少为 $e^{-2D}$，得
$$
 \mathbb E[a_u^2 a_x a_v T_{xv}]
 \ge e^{-2D}G_{xv}/N.
$$
乘 $N\tanh c$ 即得 (3)。没有对全部幅度的联合律假设格条件。

## 切面

固定 $a\in D_0,b\notin D_0$。若跨割的每条正边强度至少 $c$，且两端耦合度均至多 $D$，则
$$
 \boxed{\qquad
 g_{ab}\le \frac{(1+c_*^{-1})^2}{N}
 \sum_{i\in D_0,\ j\notin D_0} J_{ij}\,g_{ai}g_{jb}.
 \qquad}                                                              \tag{4}
$$
确实，对 $G_{ab}$ 的球面配对中连接两标号的开放链，在首次出割处删掉边副本并将其两端改成标号，不改变顶点度数和配对。开链分成 $a i\mid j b$，新加两个标号后以两种颜色强制配对类型，放宽首次要求给出
$$
 G_{ab}\le\sum_{i\in D_0,\ j\notin D_0}J_{ij} W_{ai|bj}.
$$
边的阶乘计数见[切面证明](../os/vector/endpoint.md#第一步切面与逆磁化率)，不涉及 $N$ 上界。然后用 (2) 中另一配对非负及 (3) 在两端各用一次即得 (4)。此处两只因子都在原图测量。

所以在三维同温格上，任意正紧逆温区间有一致的有限盒收缩条件。若某个半径 $r$ 上
$$
 c_1\sum_{i\in Q_r,\ j\notin Q_r,\ i\sim j}g_{0i}\le\theta<1,\qquad
 c_1\ge\beta (1+c_*^{-1})^2/N ,                                        \tag{5}
$$
则在全平移不变的无限格极限中 $g(x)\le \theta^{\lfloor |x|_\infty/(r+1)\rfloor}$，在边长 $L>2r+2$ 的周期立方体中对最短周期最大范数同样成立。只须在到达目标以前反复移动中心，保留 $g\le1$。无限格的结论只要求 (4) 对所有固定内部割在极限中成立。非负可和的 $g$ 必满足某个这样的判据；反之若不满足，逐半径求和有 $X_R=\sum_{Q_R}g\ge c_2 R$。

这个估计给[任意分量的周期端点构造](endpoint.md)所需的两侧稳定性。它没有给所有 $N$ 的边耦合单调性，也没有给出自由小盒内点积代替第一因子的强化。
