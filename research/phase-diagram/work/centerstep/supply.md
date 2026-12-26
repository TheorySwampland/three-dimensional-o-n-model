# 反向角响应的场可以只开在低磁化点上

**研究推导，待复核。** 仍取普通自由立方体 $\Lambda_L$，固定 $N\ge4$ 和 $m_*(\beta)=0$。令 $C=Q_{\lfloor L/8\rfloor}$，$h_*=A(\log L/L)^{3/2}$，其中 $A$ 为任意固定充分大常数。$0\le H_i\le h_*$ 是沿 $X$ 轴的场，支在 $C$，写 $m_i(H)=\langle X_i\rangle_H$。

## 对偶场估计

取 $0<\alpha<7/135$ 及 $p=1+1/\alpha$。则
$$
     \boxed{\quad
       \sum_{i\in C} m_i(H)^p
          \le C_0\left[L\log^2(2L)+\sum_{i\in C}H_i^{1+\alpha}\right].
          \quad}                                                    \tag{1}
$$
与[实场的内块估计](../oneaxis/shell.md#真实内块)中的平均一次磁化不同，这里把高次方直接求和。取零场自由盒的对数矩母函数 $P$。对任意非负场表 $a_i\le1$ 支在 $C$，按该文 (1) 给零场自由盒与零场大偶环面使用共同的 $a$，再按[逐点棋盘比较](repeat.md#三维中两个独立副本)和[齐次场幂](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)取极限，有
$$
                 P(a)\le C_1 L\log^2(2L)+C_1\sum_i a_i^{1+\alpha}.
$$
其中 $C$ 放大四倍后仍在真格点区。取 $b_i=c m_i^{1/\alpha}$ 于 $C$，其它点为零。由凸性和 $P(H)\ge0$，
$$
      c\sum_{i\in C} m_i^p
            \le P(H+b)-P(H)
            \le C_2\left[L\log^2(2L)+\sum_i H_i^{1+\alpha}
                                +c^{1+\alpha}\sum_{i\in C}m_i^p\right].
$$
取 $c$ 充分小即得 (1)。

## 沿同一场射线同时去掉少量位置

给定 $0\le v_i\le1$ 支在 $C$，置 $H=h v$。若
$$
               0<\epsilon<\frac{3\alpha^2}{2(1+\alpha)},
$$
有 $c>0$ 和 $B\subset C$，使
$$
   h_* |B|\le L^{-c},\qquad
   \sup_{0\le h\le h_*}\sup_{i\in C\setminus B}m_i(hv)
                             \le L^{-\epsilon}.                     \tag{2}
$$
集合可以依赖初始表 $v$。若再将任意一部分 $B$ 上的场降至零，(2) 的右端至多乘 $e^{2 L^{-c}}$。这里的删除可以对每个 $h$ 分别决定。

事实上对 $0<h\le L^{-4}$，Ward 等式 $m_i=h\sum_j K_{ij}v_j$ 直接给 $O(L^{-1})$。若 $v$ 不恒零，其余区间有 $|h\partial_h\log m_i|\le1$，只要把[局部斜率 (3)](../oneaxis/reverse.md#齐次场的有限图恒等式)中的行和改成带 $v$ 的行和即可。用 $O(\log L)$ 个二进点检验是否 $m_i>\tfrac12 L^{-\epsilon}$，把任一处超过阈值的点都收入 $B$。由 (1) 得
$$
             h_*|B|\le L^{-3\alpha/2+p\epsilon+o(1)}.
$$
降场后，未归一化的 $m_i$ 分子不增，因为各处场和边的幂级数与单点偶矩都非负。配分比只付 $e^{h_*|B|}$。降场对整个概率律的密度比也在 $e^{\pm2h_*|B|}$ 之间。

## 反向角零点

假定有[原点异常](../oneaxis/reverse.md#必要条件)。先取 $v=\mathbf1_C$，按 (2) 删去整个 $B$，记 $v'=\mathbf1_{C\setminus B}$。在 $h_*v$ 的终点用[子盒内的屏蔽](../oneaxis/distant.md#固定一段内部)，常数 $A$ 可按子盒大小选。对每个固定 $x$ 有 $m_x(h_*v)\le C_\alpha h_*^\alpha$。对固定局部实场重权 $b$ 所需的横向对角收敛，同[正场隔离 (6)](../oneaxis/reverse.md#一段正场已足以隔离外壁)在 $C$ 的外层加壁，所余自由盒部分只是外接。两条终点结论按 (2) 都传给 $h_*v'$。

因而可在 $h v'$ 这条射线上用[低场段的必要积分](../oneaxis/reverse.md#低场段的必要积分)，Julia 界右端带权 $v'$，仍由 $C_b m_x(h v')/h$ 控制。此时
$$
      \sum_{i\in C} m_i(h v')\le C_\gamma L^{3-\gamma}
                         \quad\text{若 }h\le L^{-5/2},
                     \quad 0<\gamma<7/71 ,
$$
由 (1) 和 Hölder 成立，必要时将 (1) 中的 $\alpha$ 再取大一些，使 $\gamma<2\alpha/(1+\alpha)$。同号两腿比较对任意非负场仍有 $h\partial_h m_i\ge m_i(1-h\sum_j v_j'm_j)$。故在 $h_b=c_\gamma L^{-3+\gamma}$ 至 $h_*$ 之间，存在 $h_p$ 使 $m_x(h_p v')\ge c_x/\log L$。

在根 $x$ 用[一列角零点 (6)](pole.md#随盒长增加的一列角零点)。其证明只需各处实际场不超过 $h$，场射线上以 $h$ 为公因子，去掉根自己的场时改用 $h v'_x$。特别地，仍有 $k\asymp\log L/\log\log L$ 及
$$
     b_j(h_p)\ge L^{-d},\qquad b_j(h_*)\le C_\alpha h_*^\alpha,
                   \qquad 1\le j\le k
$$
对任意固定 $d>0$ 充分小成立，$k$ 的常数可依赖 $d$。取 $0<d<d'<\epsilon/4$。对每个 $j\le k$ 只在 $L^{-d'}\le b_j\le L^{-d}$ 的区间积分对数速度，即对 $\log b_j$ 截到这两条水平线上。因为净下降至少 $(d'-d)\log L$ 且 $|h\partial_h\log b_j|\le1$，得到如下结论。

**在对数长度至少 $c_1\log L$ 的一组场上，至少 $c_1 k$ 枚不同顺位同时满足**
$$
   \boxed{\qquad L^{-d'}\le b_j(h)\le L^{-d},\qquad
       \sum_{y\in C\setminus(B\cup\{x\})}\pi_j^-(y)
                         \ge \tfrac12+c_1 .\qquad}                  \tag{3}
$$
这里 $\pi_j^-$ 是[角极点的场响应](residue.md#质量和速度)，未开场点直接取零。归一及速度公式对有些分量为零的场表也适用，可在实稳定逼近中对相应变量取边界值，或对未开场处添趋零的正数。常数 $c_1>0$ 可依赖 $d,d'$。在 (3) 中，每个供给点 $y$ 的真实磁化都至多 $2L^{-\epsilon}$，远小于 $b_j$。按[近区删除 (3)](residue.md#真格点上的远端损失)，还可去掉 $|y-x|_\infty\le h^{-a}$，其中任意固定 $a<71/206$，实际场不等时用 (1) 的子盒版本再作 Hölder，必要时缩小 $c_1$。

上式仍不能排除许多低磁化远端点的累计效应。这里选的一组场表贯穿整段 $0<h\le h_*$，不需要在每个场上再按高值区域作选择。
