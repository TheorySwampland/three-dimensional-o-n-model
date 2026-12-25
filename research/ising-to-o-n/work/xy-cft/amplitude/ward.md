# 两端横向插入对振幅和开簇的影响

**研究推导，待复核。** 有限铁磁 XY 图，非负纵场 $h=u+v$，两端标签 $u,v\ge0$。用 $X_i=\cos\theta_i,Y_i=\sin\theta_i$，$Y_f=\sum_i f_iY_i$ 等，$f,g$ 均为非负权。记 $m_f=\langle X_f\rangle_h$，$K(f,g)=\langle Y_fY_g\rangle_h$，$T=K(u,v)>0$。以下只用当前图的真实横向核，允许端标签重叠或中段有纵场，后者可并入 $u$ 或 $v$。

## 一个逐窗估计

有
$$
     0\le \operatorname{Cov}(Y_uY_v,Y_fY_g)\le m_fm_g .              \tag{1}
$$
取 $d_i=Y_i^2$。给定 $d$，两色符号独立。两色绝对值的[格条件](patch.md#两个振幅向量)在非负纵场下保留，因场可接到共同固定的正号。横向符号是无场铁磁 Ising，故任意两横向单项式条件协方差非负，条件均值随 $d$ 递增。纵向单点均值非负，随 $d$ 递减。于是 (1) 的下界成立，且纵向一次项与横向单项式的协方差非正。

在全体自旋上作共同转角，令 $\partial$ 表示其生成元，$\partial X_i=-Y_i,\ \partial Y_i=X_i$。于是 $\langle\partial F\rangle_h=\langle Y_hF\rangle_h$，特别 $K(h,f)=m_f$。取 $F=Y_hY_fY_g$ 得
$$
 \begin{aligned}
  \operatorname{Cov}(Y_h^2,Y_fY_g)
    &=\operatorname{Cov}(X_h,Y_fY_g)
             +\langle X_fY_hY_g\rangle_h+\langle X_gY_hY_f\rangle_h\\
    &\le 2m_fm_g.
 \end{aligned}                                                       \tag{2}
$$
左端至少为 (1) 左端协方差的两倍，得证。这里不要求每一个横向四点均满足同一带场核的 Wick 上界。正场中两个指定点的障碍见[横向四点背景](../../large-charge/defect.md#为什么需要减去背景)。

## 三层非负分解

记 $w_i=\sqrt{d_i}$。在横向条件 Ising 中加通常的 Edwards–Sokal 开边，给定振幅和开边，各簇符号独立公平均匀。对簇 $C$ 记
$$
 U_C=\sum_{i\in C} u_i w_i,\quad
 V_C=\sum_{i\in C} v_i w_i,\quad H_C=U_C+V_C,\qquad
 F_C=\sum_{i\in C}f_iw_i,\quad G_C=\sum_{i\in C}g_iw_i .
$$
令 $S_{uv}=\sum_C U_C V_C$，$K_d(u,v)=\mathbb E[S_{uv}\mid d]$，其余下标类似。则
$$
 \begin{aligned}
 \operatorname{Cov}(Y_uY_v,Y_fY_g)
  ={}&\operatorname{Cov}(K_d(u,v),K_d(f,g))\\
    &+\mathbb E\,\operatorname{Cov}(S_{uv},S_{fg}\mid d)\\
    &+\mathbb E\sum_{C\ne C'} U_C V_{C'}(F_C G_{C'}+G_C F_{C'}).
 \end{aligned}                                                       \tag{3}
$$
逐层用全协方差，最后一行由独立簇号配对。三项各自非负。第一项已在上节说明，第二项用固定振幅的随机簇正关联，因为合并簇时 $S_{uv},S_{fg}$ 均不减。故 (1) 同时界住三项之和。

按 $S_{uv}/T$ 改权，给定该图再以 $U_C V_C/S_{uv}$ 抽一簇。记期望为 $\mathbb E_{uv}$。由 (3) 得
$$
 \boxed{\quad
 0\le \mathbb E_{uv} S_{fg}-K(f,g)\le m_fm_g/T,\qquad
 0\le \mathbb E_{uv} K_d(f,g)-K(f,g)\le m_fm_g/T .
 \quad}                                                              \tag{4}
$$
若 $u,v$ 分处两面，抽到的簇必贯穿。给定簇图后还可在所抽簇内按 $u_iw_i,v_iw_i$ 独立抽两端点 $x,y$，保留该条件律时 $x,y$ 已处在同一簇。这与[小角端号](angle.md)中给定符号以后抽到的簇分布不同。

对 (2) 作同样分解另得
$$
     \boxed{\qquad
        \mathbb E \sum_{C\ne C'} H_C F_C H_{C'} G_{C'}
                       \le m_fm_g .
        \qquad}                                                      \tag{5}
$$
例如记 $D_f=\sum_C H_C F_C$，则 $\mathbb E D_f=m_f$，且
$$
       \operatorname{Var}(D_f)\le
                      \mathbb E\sum_C H_C^2 F_C^2 .
$$
在按 $H_CF_C/m_f$ 取样的单端簇中，其余所有簇的 $D_g$ 平均至多为 $m_g$。这样的单端取样会偏向大窗质量的簇，参看[横向开路的局部损失](../arm/path.md)。

## 与两端真开路的比较

采用[按实颜色抽路](../arm/vacuum.md#记号与抽路)，令 $\mu_{uv,h}$ 为两端之间的单路权，质量 $T$，抽路后振幅为 $p$，在原纵场表下的余图核记为 $K_{p,h}$，输入、读数和耦合均含相应振幅。记 $\mathbb E_{\rm path}$ 为归一的开路期望。则
$$
 \left|K(f,g)-\mathbb E_{\rm path}K_{p,h}(f,g)\right|
                           \le 2m_f m_g/T .                         \tag{6}
$$
具体地，按 $v$ 的实际配偶展开四腿，得到
$$
 \begin{aligned}
  \langle Y_uY_vY_fY_g\rangle_h
     &=T\,\mathbb E_{\rm path} K_{p,h}(f,g)\\
     &\quad+\int K_{p,h}(u,g)\,d\mu_{vf,h}
                   +\int K_{p,h}(u,f)\,d\mu_{vg,h}.
 \end{aligned}
$$
由于 $u\le h$，在每张余图上有 $K_{p,h}(u,g)\le K_{p,h}(h,g)=m_{p,h}(g)\le m_g$，末步用正场 Ginibre 比较。故两跨接项之和介于零和 $2m_fm_g$ 之间。再用 (1) 得 (6)。这里只对**有号平均差**作估计，未断言 $K_{p,h}$ 沿各条路径均下降。

## 临界尺度与同簇项

沿[标准柱曲率纪录](../charge/soft.md)，$f,g$ 为远离端面的概率窗，$m_f,m_g\le C a_R T^\theta$，故 (4)、(6) 的右侧均为 $O(a_R^2T^{-\delta})$。这可以处理 $T\to\infty$ 时整张振幅环境的平均偏移。单个贯穿簇究竟能否有固定比例的磁窗质量，还须估计同簇项。对任意 $M>0$，有
$$
 \mathbb E_{uv}\big[F_C\,\mathbf1_{S_{uv}\le MT}\big]
      \le \frac{\sqrt M}{2\sqrt T}\,m_f.                              \tag{7}
$$
因为 $U_CV_C\le\sqrt{S_{uv}} H_C/2$。因而如果在某列纪录上对某个这样的 $f$ 有 $\Pr_{uv}(F_C\ge c a_R)\ge c$，则对一切充分小的固定 $b>0$，
$$
        \mathbb E[S_{uv}\mathbf1_{S_{uv}> bT^{1+\delta}}]\ge c'T .
$$
确实在 (7) 取 $M=bT^\delta$ 并用 Markov。这个障碍只涉及一条贯穿在原簇图中的权重尾部；式 (5) 对不同簇的配对没有直接界住该尾部。
