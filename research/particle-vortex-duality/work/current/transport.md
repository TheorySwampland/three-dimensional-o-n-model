# 给定宏观散度的磁通费用

**研究定理，推导待复核。** 取[点阵上界](array.md#条件与结论)的原齐次 GG、单位磁通与乘子、$\Xi_q,Y,f_L$。每层先送偶正方周期，随后 $N,L\to\infty$ 相对速度任意，$t_N\to t$。允许在每个固定 $L$ 先取分离的连续联合聚点。要求 $x_j$ 在同一份 $d$ 盒铺分的中心，$\sum b_j=0$，$x_j/L$ 留在固定紧集，且
$$
 \sup_{y\in\mathbb R^3,\ R>0}\frac{\sum_{|x_j-y|\le R}|b_j|}{1+R^2}\le C,\qquad
                  L^{-2}\sum b_j\delta_{x_j/L}\rightharpoonup f .
$$
第一项中 $y$ 取任意空间点。总荷量为 $O(L^2)$，有效散度可以有曲面部分。记 $A=A(t,\cdot),G=G(t,\cdot)$ 为[物理恒磁源的凸共轭对](../convex/constant.md#结论)。

## 结论

在全空间定义
$$
  I_{t,f}(v)=
   \begin{cases}
     \displaystyle\int A(v),& v\in L^2,\quad\operatorname{div}v=f,\\
     +\infty,&\text{其余},
   \end{cases}
       \qquad D_t(f)=\min_v I_{t,f}(v).
$$
有 $0\le D_t(f)<\infty$，且
$$
  \boxed{\qquad
      \lim -L^{-3}\log \Xi_q[1]=D_t(f)
          =\sup_{\psi\in C_c^\infty}
                   \{\langle f,\psi\rangle-\int G(\nabla\psi)\}.
     \qquad}                                                       \tag{1}
$$
在真实归一带荷律 $\Xi_q/\Xi_q[1]$ 下，$Y$ 在强缓增分布空间满足速度 $L^3$ 的好大偏差原理，率为 $I_{t,f}-D_t(f)$。更一般地，对任意实光滑紧支向量测试 $F$，
$$
 \boxed{\begin{aligned}
   \lim L^{-3}\log\Xi_q[\exp(L^3Y(F))]
     &=\max_{v}\left\{\langle F,v\rangle-I_{t,f}(v)\right\}\\
     &=\inf_{\psi\in C_c^\infty}
               \left\{\int G(F+\nabla\psi)+\langle f,\psi\rangle\right\}.
     \end{aligned}}                                                \tag{2}
$$
因此在该实窗倾斜后，磁通以指数精度集中到极值场的任意开邻域，允许有多份极值场。每点乘子可改乘任意共同有界且有正下界的常数，费用和率完全相同。若只做每层的荷对距离比，可选两张点表，使每种整数荷及重数相同。两份 $\Xi$ 的点乘子和真空分母完全相消，负对数比除以 $L^3$ 的极限为两份 $D_t$ 之差。

## 两边合并

$f$ 中性、紧支且 $|f|(B(x,r))\le C r^2$。由[面积增长的散度](../insertion/frost.md#两种散度解)，有 $w$ 有界紧支且 $\operatorname{div}w=f$，故 $\int A(w)<\infty$。由 $A(v)\ge |v|^2/(2c_e^2)$，$c_e=e/(2\pi)$，以及积分在 $L^2$ 中的弱下半连续性，各次水平集弱紧。它们在强缓增分布空间仍紧，见[无荷情形](large.md#上界与要逼近的事件)。由此得两个极值都达到。

[闭集上界](array.md#闭集上界)与[有限窗下界](../insertion/implant.md#结论)分别给未归一律的两边。后者传给任意强开集时，对内部任一有限率场，取由上界中指数紧性得到的紧集，使集外损失率严格大于该场的代价，再将该场加入紧集。有限窗拓扑在此紧集上等于原拓扑，故可将开集内的下界归到有限个读数。取全空间得到 (1) 的第一式，相减给归一律的结论。由有限窗下界在任一有限费用点的小邻域估计指数矩，(2) 左端的下极限不小于第一行右端。上极限不超过第二行右端。倾斜后的闭集上界可先限制 $|Y(F)|\le M$ 再用有限分割，余项由[点阵高斯上界 (3)](array.md#每枚荷只付固定常数)任意次增幅后舍去，故亦得所述集中性。

最后说明两行之间无差。记 $\mathcal E$ 为所有紧支光滑梯度在 $L^2$ 的闭包。令
$$
     Q(F)=\int G(F)-\langle w,F\rangle,\qquad
     q_0(F)=\inf_{Z\in\mathcal E} Q(F+Z).
$$
$Q$ 是处处有限连续的凸泛函，且
$$
               -\int A(w)\le q_0(F)\le Q(F).
$$
故 $q_0$ 亦有限连续。其共轭在 $\mathcal E^\perp$ 上为 $\int A(v+w)$，其余为无穷。确实交换两次上确界即可，$Q^*$ 的逐点公式同[无荷共轭](large.md#上界与要逼近的事件)。
因此 $q_0(F)+\langle w,F\rangle$ 由双共轭等于 (2) 第一行右端，由 $\langle w,\nabla\psi\rangle=-\langle f,\psi\rangle$ 又等于第二行右端。取 $F=0$ 并反转 $\psi$ 即得 (1)。这里的符号对应 $dm=q$，正源是磁通发出的端点。

## 散度代价的连续性

若 $f_i$ 紧支中性，满足共同的紧集及面积增长界，且 $f_i\rightharpoonup f$，$t_i\to t$，则
$$
                           D_{t_i}(f_i)\longrightarrow D_t(f).
$$
下界由 (1) 的每个固定测试及 $G$ 的局部一致连续性。上界先取有界紧支的费用逼近场 $v$，按[有限费率逼近](../insertion/frost.md#有限费率目标)可以取到。再加[有界散度修正](../insertion/frost.md#只在例外区改变闭场) $r_i$，使 $\operatorname{div}(v+r_i)=f_i$。$r_i$ 共同有界紧支，趋零于 $L^2$，故由 $A$ 的紧集一致连续性得上界。同一论证给 (2) 的连续性，$F$ 还允许在 $L^2$ 中变化，最优场在固定 $L^2$ 球内。此处只谈变分值，不将任意 $L^2$ 测试限制到细格曲线上。

## 只用单位荷实现任意面积增长极限

给定紧支中性 $f$，$|f|(B(x,r))\le M r^2$。可只用 $b_j=\pm1$ 的点表实现上述极限。甚至可预先指定点间的固定最小物理距离。下面在物理坐标作构造。

在 $d$ 盒中心中取一张间距 $p$ 的子格，$p$ 取不小于所给距离的 $d$ 的整数倍。用边长 $\ell$ 的半开立方铺分，$\ell$ 是 $p$ 的固定充分大倍数。取一只边长 $2^n\ell\asymp L$ 的大立方包住 $L\operatorname{supp}f$，沿着二进子树排序最小立方，使每个祖先的全部后代连续出现。对 $f^+,f^-$ 分别按此顺序累加质量 $L^2 f^\pm(Q/L)$。每个累加值取下整，用相邻整数之差分配各最小立方内的正、负点数。总数相等且各是 $\lfloor L^2 f^+(\mathbb R^3)\rfloor$，任一祖先立方对每种符号的点数误差小于一。每个最小立方需安放的点至多 $C M\ell^2+2$，而可用位置为 $(\ell/p)^3$，按 $\ell$ 的选择可逐一放在不同中心。

物理半径 $R\ge\ell$ 的球可用固定个数的边长至多 $2R$ 的祖先立方覆盖球内所有点，球大于顶层时直接用总数。由此得共同面积增长界。更小的球用单盒上界即可。固定从顶层往下的深度 $j$，对连续测试在各胞取一个代表值，读数误差由 $O(2^{-j})$ 尺度的振荡及 $O(8^j/L^2)$ 控制。先送 $L\to\infty$ 再送 $j\to\infty$ 即得两种符号分别弱收敛。
