# 同尺度消矩读数对整份真外部的预测单位

**条件原格推导，待复核。** 三维最近邻 $\beta_\chi$ 全格零场自由 XY，只假设[标准柱曲率上界 H](../../os/vector/twist.md)。本组估计不用 W。取固定 $1/2<\gamma<\gamma_0<3/4$，其中 $\gamma_0$ 可用作[半周字符的单端指数](../channel/character.md)。令 $\mathscr E_D(x)$ 为 $x+Q_D$ 外的全部真自旋，略去中心时取原点。

## 两种单端估计

若 $V$ 支在 $Q_r$，$E V=0$，$r\ge1$，则对 $D\ge8r$，
$$
      \boxed{\quad
       \|E[V\mid \mathscr E_D]\|_2\le C (r/D)^\beta\|V\|_p,
       \qquad
        \beta=\begin{cases}
           2\gamma,& V(-S)=V(S),\\
           \gamma,& \text{一般}.
             \end{cases}
             \quad}                                                 \tag{1}
$$
$p$ 是依 $\gamma,\gamma_0$ 选定的充分大固定数。$V(-S)$ 指所用角共同反号。

先设 $V$ 有界。取 $D/r$ 充分大，在 $Q_{D/8}$ 中取步长 $8(r+1)$ 的中心表 $x_j$，有 $\asymp (D/r)^3$ 个中心。两处相隔 $H\ge128r$ 时，[半周的双端估计](../channel/character.md)及[中性双端](../channel/collar.md#任意有号内核的偶记录相关保留两端真实预测单位)使两个平移读数的协方差至多
$$
                     C(r/H)^{2\beta_0}\|V\|_\infty^2 ,
$$
其中 $\beta_0=2\gamma_0$ 或 $\gamma_0$，近距离直接用有界性。因此对任意 $\sum_j|a_j|^2\le1$，
$$
                 \left\|\sum_j a_j\,\tau_{x_j}V\right\|_2
                   \le C (D/r)^{3/2-\beta_0}\|V\|_\infty .
$$
用绝对行和及 $\beta_0<3/2$ 即得，任何子表亦然。按[局部权和的指数平方提升](../smoothing/weight.md#结论)，左边换成四阶仍成立，因为同一单位下一切局部自由图的单项均有界。再按[共同外部的向量预测 (3)](../channel/vector.md#同一记录上的所有预测)除以中心数的平方根，得有界版 (1)，指数为 $\beta_0$。一般先令 $\|V\|_p=1$，在高度 $(D/r)^\eta$ 截断并重中心化，取 $\eta<\beta_0-\beta$，$p$ 足够大使截去部分的二阶范数至多 $C(r/D)^\beta$。这证明了 (1)。

## 表的定义

取整数 $s\ge1$，任一索引 $i$ 的中心 $x_i$ 在至多固定 $M$ 张坐标平面之一。点数条件写为
$$
               \#\{i:x_i\in x+Q_{t s}\}\le M t^2
        \qquad(x\in\mathbb Z^3,\ t\ge1).
$$
每个实读数的形式为
$$
            U_i=(1-\tau_{v_i})^J Y(f_i),\qquad
            Y(f_i)=\sum_z f_i(z)\cdot S_z,\qquad S_z=\sqrt2\,s_z .
$$
$v_i$ 是某个坐标轴的整格位移，$|v_i|\le M s$。$J$ 为足够大的**固定**整数，下面可按所需的固定预测幂选择。$f_i$ 支在 $x_i+Q_{M s}$，系数满足
$$
                \||f_i|\|_A\le M,\qquad
                \|f_i\|_1\le M/a_s ,
        \qquad a_s^2=s^{-3}\!\sum_{Q_s}E[S_z^1 S_0^1] .
$$
$A$ 是真实磁二点，取模后用单色计算。可读任一宏观小盒的磁平均后作 $J$ 阶格差，原盒每个系数至多 $C/(s^3 a_s)$ 即够。$s=1$ 时可直接逐点取某一色真自旋再作固定阶格差。记 $C_{ij}=E U_i U_j$。所有常数容许依赖 $J,M$，不依赖 $s$ 或测量数。

## 单枚消矩

给定任意固定 $A_*>0$ 及 $p_*<\infty$，取 $J$ 充分大，则对 $d\ge1$，
$$
             \boxed{\quad
       \|E[U_i\mid\mathscr E_{ds}(x_i)]\|_{p_*}
                                      \le C d^{-A_*} .
                        \quad}                                     \tag{2}
$$
首先，各 $U_i$ 有一致的全部固定阶矩，由[非负窗 Wick](../../os/cluster.md)和固定项三角不等式，亦适用于删边自由图。令 $r_0=C_{M,J}s$ 足以容纳支撑。对距离中心 $h\ge2r_0$ 的一张坐标镜面，$U_i$ 的镜像二阶矩是二点在相对位置上的 $2J$ 阶格差按原窗及反射窗的配对。由[单腿格差 (3)](slot.md#只移动一枚标签)及长步差分的望远镜，
$$
                 0\le E[U_i\,\vartheta_h U_i]
                         \le C_J(s/h)^{2J} a_h^2/a_s^2 .
$$
镜轴和差分轴可平行，也可垂直。由[滑动红外](../../infrared/scale.md#结论与临界点)末尾比率有界。于是[单镜到整壳的任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)给距离 $d s$ 的自由盒单端预测绝对均值至多 $C_J d^{-J}$。传回全格先取相同壳，再在四倍壳作[固定比例删边比较](../../ising-ii/annulus/twist.md#任意记录与删边集合)，该壳上预测核相同，故全格一阶满足同一估计。与一致高矩插值，再取 $J$ 大即得 (2)。有界 $d$ 由本身的矩界吸收。

特别是 $|C_{ij}|\le C(1+|x_i-x_j|/s)^{-A_*}$，$A_*$ 可预先取得充分大。故任意实向量 $u$ 均有
$$
                 \log E e^{u\cdot U}\le C|u|^2 .                    \tag{3}
$$
事实上 $C$ 矩阵有一致有界的绝对行和，$u\cdot U$ 仍为单个有号磁窗，再用[有号次高斯](../smoothing/signed.md)即可。
