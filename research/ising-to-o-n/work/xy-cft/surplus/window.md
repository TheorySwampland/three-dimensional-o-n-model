# 只在所选场端计费的内区响应

**原格推导，待复核。** 三维临界自由 XY 假设[非零全格距磁极限 W](../normalization.md)，$q=2\Delta>1$，$a_s,b_s$ 为一、二荷点单位，$h_s=(s^3 a_s)^{-1}$。取充分大的 $s$，$R\ge 1000 s$。在有限原格子图中 $Q_{10R}$ 完整，外部允许删弱。置纵场 $h\ge0$，条件为
$$
     W_R\le C_0 a_s,\qquad h_i\le C_0 h_s\quad(i\in Q_{10R}),
$$
其中 $W_R$ 是全正边界磁化。记 $m_i(h),U_i(h)$ 为一、二荷磁化。对任意 $0\le d\le h$，有
$$
 \boxed{\quad
    \left(\operatorname{Av}_{i\in Q_R}
        \frac{[U_i(h)-U_i(h-d)]^2}{b_s^2}\right)^{1/2}
      \le C_\eta\left(\sum_x d_xm_x(h)\right)^{1/4}
                                   (s/R)^{\Delta-\eta}
     \quad}                                                        \tag{1}
$$
对每个固定 $\eta>0$ 成立，$C_\eta$ 可依赖 $C_0$。左侧亦可换成同一均方规范下的 $\partial_t U_i(h+td)|_{t=0}$。这里不需要其余场端的剂量上界，也没有对 $m_i$ 作下界假设。未动的场可以送到硬极限。若所改动的场端预算是 $O((R/s)^2)$，右边为严格负幂，余量来自 $\Delta>1/2$。

## 近对与远对

在[任意场端 (1)](local.md#观测端的方差)中用 $w_i=\mathbf1_{Q_R}$，写 $V=|Q_R|$。令 $\mathcal N$ 为距离不超过 $200s$ 的点对。下证
$$
       Q+D\lesssim_\eta V^2 b_s^4(s/R)^{2q-4\eta}.                 \tag{2}
$$
所需[局部磁矩](../pulse/local.md#局部磁矩的上盖)对给定图及不超过原场的各场均成立。对每个位置 $i\in Q_R$ 可取距 $i$ 为 $c s$ 量级的普通点 $z$，使 $K(i,z)\gtrsim g_s$，见[体窗比较](distance.md#条件与结论)。由[中间腿 (1)](../arm/transfer.md#有限图的换腿)及局部磁矩有
$$
         U_i K(i,z)\le2m_i B_i(h,z)
                    \lesssim m_i a_s b_s,\qquad
                 U_i/m_i\lesssim b_s/a_s .                        \tag{3}
$$
磁化为零的分量可先加任意小的全正场再取极限。

近对的 $Q$ 部分至多 $C V s^3 b_s^4$。确实每座边长 $s$ 的盒 $A$ 均有
$$
            E\left(\sum_{i\in A} S_i\right)^2\lesssim (s^3 b_s^2)^2
$$
其中 $S_i$ 指[两条不同开迹的相遇量](response.md#取样与二次量)。用[同时标出许多相遇 (5)](../conductance/square.md#小盒内的相遇质量)的有限图计算，在边长 $l\le s$ 的小盒里，任意固定 $k$ 枚可交替、互距 $\gtrsim l$ 的位置，其贡献至多为 $C_k b_l^{2k}$，由局部磁矩逐项平方。于是所引分盒递推适用，取 $D_2<\rho<3/2$、$k(3-2\rho)>3$，得到全部所需二阶矩。相邻盒用 Cauchy。近对的 $D$ 部分同样至多 $C V s^3 b_s^4$，因为
$$
                 U_i\lesssim b_s,\qquad
          \sum_{|j-i|\le200s} L_{ij}\lesssim s^3 b_s^2 .
$$
后者用二荷的最近距离上界及 $2D_2<3$。对角单项 $V b_s^2$ 也在此范围。

远处按 $s$ 盒组对，中心距 $l\ge100s$。每组的 $Q$ 均值由[远处横向二荷 (1)](distance.md#条件与结论)上盖为 $C_\eta b_s^4(s/l)^{2q-4\eta}$，使用 $g_l/g_s$ 的正规变化。对 $D$，用 (3) 及同一远距估计的普通端式，
$$
            U_iU_j L_{ij}\frac{2P_{ij}}{U_i m_j}
                  \lesssim b_s^2(g_l/g_s)L_{ij}.
$$
在同一对盒内用 Cauchy 得相同上盖。按每档距离 $l$ 至多有 $C V l^3$ 个位置对计，因 $2q<3$，所有远档连同近档合计即证 (2)。

## 积分

先用[任意场端 (1)](local.md)，方向 $d$。将双侧除以 $V b_s^2$ 并开根即得导数版。沿 $h(t)=h-d+td$，$0<t\le1$，以 $t d$ 取代 $d$，其预算至多为 $t\sum_x d_xm_x(h)$，用 Ginibre 单调性。因此 $\partial_t$ 的均方上界为 (1) 右侧乘 $t^{-3/4}$，积分即得结论。

这个估计测的是二荷本身的变动。它不给远处一枚普通端的横向核与同图零场核的相对下界，亦未将全部硬边界换成给定预算的软场。
