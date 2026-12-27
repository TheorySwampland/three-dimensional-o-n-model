# 一根强轴的带记录开路矩阵

研究推导，待复核。固定有限图。单位球面自旋写成 $(T_i,V_i)$，只要求 $T_i$ 为一根轴。作用为
$$
      \sum_{i<j}(J_{ij}T_iT_j+V_i^{\mathsf T}L_{ij}V_j)
           +\sum_i (h_i T_i+\ell_i^{\mathsf T}V_i-V_i^{\mathsf T}B_i V_i),
    \qquad J_{ij}\ge\|L_{ij}\|,\quad B_i\succeq0,\quad h_i>0 .
$$
在各点作独立的高斯记录
$$
        r_i=u_i\cdot V_i+\sigma_i \xi_i,\qquad \sigma_i>0 ,
$$
$\xi_i$ 标准正态。允许略去部分点。记 $\rho$ 为记录密度，尖括号为后验，令
$$
      m_i=\langle T_i\rangle,\qquad
      M_{ij}=\langle T_iT_j\rangle-K^\circ_{ij}.
$$
这里 $K^\circ$ 为[实场的标记路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，后验中的二次惩罚也不允许标记路经过。给定全部 $V$，$T$ 只剩符号。按这些符号的实配对，两端若互连即为所减项，故 $M_{ij}$ 是两端各走到一条实际场腿的后验权，逐项非负。此处包括 $i=j$，两腿都有编号。

对任意两个实表 $d,w$，未记录处取 $w_i=0$，置 $D_i=d_i+w_i\partial_{r_i}$，系数视为常数。则在每份记录上
$$
 \boxed{\qquad
       \rho\sum_{ij}D_iD_j(\rho M_{ij})
          \ \le\ \left(\sum_i D_i(\rho m_i)\right)^2 .
       \qquad}                                                       \tag{1}
$$
取 $w=0$ 给后验的 $mm^{\mathsf T}-M\succeq0$。有 $w$ 时，下式所用比较只在**没有真实 $T$ 场**的图上有等号。用[带有号方向的删槽递推](jet.md)把它传到指定的 $h$。

## 软半径及两个起点算子

参照[单根强轴的开路](../anisotropy/open.md#以高斯槽作为顶点)。以大正整数 $m$ 将单位半径改为软半径，每点在 Lebesgue 测度中用 $e^{-m|s_i|^2}$，另乘 $m$ 份 $|s_i|^2$。各份称为槽，$\pi(a)$ 是槽 $a$ 所在点。先允许只留任意子集 $I$ 的槽，二次衰减参数 $m$ 不变。用 $P$ 表把点值复制到所留各槽的矩阵，$Z=\operatorname{diag}(z_a)$，$[z]$ 表取 $\prod_{a\in I}z_a$ 系数。置
$$
     C=(mI_{\rm site}-J/2)^{-1},\quad
     C_z=(C^{-1}-P^{\mathsf T} Z P)^{-1},\quad
     R=Z(I_{\rm slot}-P C P^{\mathsf T} Z)^{-1},\quad
     y=P C h/2 .
$$
$J$ 对角取零。先撤掉 $h T$，以 $e^{\sum_a z_a|s_{\pi(a)}|^2}$ 代替槽的乘积。将此时包含全部高斯记录密度、未归一的积分记作 $W(z,r)$。因 $T$ 的二次型与其余变量分开，给 $T$ 添加实源 $k$ 只乘 $e^{k^{\mathsf T}C_z k/4}$。考虑槽上的多项式
$$
       f_I(x,r)=[z]\, W(z,r) e^{x^{\mathsf T}R y},
       \quad
       H_i=(C h)_i/2+\sum_a C_{i,\pi(a)}\partial_{x_a},
       \quad
       D=\sum_i w_i\partial_{r_i}H_i .
$$
在取系数前，$H_i$ 正好乘 $(C_z h)_i/2$，由 $C_z=C+C P^{\mathsf T}R P C$。因 $W$ 的每个系数非负且所需的平方自由系数严格正，$C$ 非负、$y>0$，$f_I$ 对 $x$ 多仿射，并有全部平方自由单项式。逐条开路取起步有
$$
          \partial_{x_a} f_I
             =\left(y_a+\sum_{b\ne a} C_{\pi(a),\pi(b)}
                           \partial_{x_b}\right) f_{I\setminus\{a\}} . \tag{2}
$$
这里 $W$ 未要求能展成非负的边和场次数，只用 $z$ 的系数即真实非负积分。$D,D^2$ 与 (2) 交换，因删槽后被删变量的导数给零，且 $C,h$ 均与 $r$ 无关。

## 零点的试验

任取有号槽列 $\zeta$，令 $A=\partial_\zeta+D$。证明
$$
       f_I A^2 f_I \le (A f_I)^2\quad (x=0).                          \tag{3}
$$
这里 $w$ 可任意缩放。先在撤去 $hT$ 的软图上作三项改动，同时保留 $[z]$。

* 将槽 $a$ 的平方改成 $|s_{\pi(a)}+\epsilon\zeta_a e_T|^2$。
* 将高斯记录密度中的 $r_i$ 改成 $r_i+\epsilon w_i T_i$。
* 加入场 $s h$ 作用于 $T$，$s$ 为实标量。

记取系数前的积分为 $W_\epsilon(s)$，取系数后为 $Z_\epsilon(s)$。在 $s=0$ 有
$$
 Z_\epsilon\left(Z_\epsilon''-
            [z]\,\tfrac12 h^{\mathsf T} C_z h\, W_\epsilon\right)
                       \le (Z_\epsilon')^2 ,                         \tag{4}
$$
撇号只对 $s$ 求导。确实第二项改动仍为逐点非负二次惩罚加实场及常数。完成平方后，槽的高斯均值各加固定实向量 $\epsilon\zeta_a e_T$。因此[实高斯的路径估计 (2)、(3)](../../../ising-to-o-n/work/continuity/real-wick.md#由实高斯回到球面)原样成立，因它允许每槽任意实平移，沿 $s$ 的源方向仍由非负 $h$ 控制。被标记的路经过某槽时删去该槽，与平移无关，余槽保留平移。按该文的 $C_z$ 展开恰得 (4)。本步只用高斯不等式，未对带平移的积分取定长极限。

在 $\epsilon=0$ 时 (4) 等号成立。精确地，
$$
 \begin{aligned}
       Z_0(0)&=f_I(0,r),\\
       [\epsilon]Z_\epsilon'(0)&=A f_I(0,r),\\
       [\epsilon^2]\left(Z_\epsilon''(0)-
         [z]\,\tfrac12 h^{\mathsf T} C_z h\,W_\epsilon(0)\right)
           &=A^2 f_I(0,r).
 \end{aligned}                                                       \tag{5}
$$
为见此，将记录平移通过 Taylor 展开写成 $e^{\epsilon\sum_i T_i w_i\partial_{r_i}}$，只做到二阶，导数只作用于原记录。记 $b_i=w_i\partial_{r_i}$。于是高斯 $T$ 上的线性源为
$$
                s h+\epsilon(2P^{\mathsf T} Z\zeta+b).
$$
对 $s$ 求导一次在零处乘 $\epsilon h^{\mathsf T} C_z(2P^{\mathsf T}Z\zeta+b)/2$，两次再减去 (4) 的收缩项就乘此乘子的平方。另有 $\epsilon^2\zeta^{\mathsf T}Z\zeta$ 项与 $s$ 无关。由 $ZP C_z h/2=R y$，乘子去掉 $\epsilon$ 后正是 $A$ 作用在取系数前的 $W e^{x^{\mathsf T}R y}$。这证明 (5)，也说明对应低阶项为零。比较二次项得到 (3)。

## 加回全部场腿

对每个 $I$ 固定记录和 $w$，取一枚形式变量 $b$，用
$$
            f_I+b D f_I+\tfrac12 b^2 D^2 f_I
$$
作[有号递推](jet.md)的多项式。(3) 是原点的全矩阵条件，因 $\zeta$ 任意且允许缩放 $w$。按槽数归纳，空集亦有 (3)。任一非空 $x$ 偏导先用一次 (2)，三层系数满足同一递推，余下偏导及一次常数加非负方向导数在子图使用引理。故本图的全部坐标偏导满足原点条件。再用引理，(3) 在所有 $x\ge0$ 成立。

取 $x=y$，外乘常数 $e^{h^{\mathsf T} C h/4}$ 恢复实际场 $h$ 的配分。此时 $H_i f_I$ 乘同一常数就是一次插入 $T_i$ 的未归一积分，$H_iH_j f_I$ 是插入 $T_iT_j$ 再减去标记路的积分，因为减去的正是高斯同次导数里 $(C_z)_{ij}/2$ 那一项。在 (3) 取 $\zeta=P C d$，把 $A$ 加上常数 $d^{\mathsf T} C h/2$，两边之差不变。此时 $A$ 改成 $\sum D_i H_i$。归一化得软半径版 (1)。

最后每点用足 $m$ 个槽。软半径平方先验为形状 $m+N/2$、率 $m$ 的 Gamma 律，集中在一。固定记录时，记录的两次微分只添有界次数的多项式，标记项用[定长极限的绝对上盖](../../../ising-to-o-n/work/continuity/real-wick.md#识别标记路)乘此多项式，一致可积。故连同所需导数得到 (1)。记录为空时同样成立。
