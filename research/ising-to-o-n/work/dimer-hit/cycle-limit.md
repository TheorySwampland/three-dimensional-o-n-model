# 球面热核环的端部差分

取 $d=N-1\ge1$，$S^d$ 上使用概率面积测度，热半群为 $P_t=e^{t\Delta/2}$。考虑总时 $L>0$ 的自由起点热核环。它在时刻 $0$ 和 $s$ 的点积均值记作 $G(s,L)$，$0\le s\le L$。记
$$
          F(s,L)=\partial_L G(s,L)
$$
其中求导时**固定 $s$**。在 $s=L$ 取右侧导数。下面证明[有限 XY 环反例](cubic/xy-cycle.md)的一种连续机制，并精确指出它在其他维数的符号。

## 时间谱

记 $\mathcal H_l$ 为 $l$ 次球谐空间，$C_l=l(l+d-1)$，$m_l=\dim\mathcal H_l$。取概率
$$
                   \mathbb P_L(l)=
                  \frac{m_l e^{-L C_l/2}}{\operatorname{tr}P_L}.
$$
给定 $l$ 后，取 $\lambda$ 为 $l+d/2$ 或 $1-l-d/2$，概率如下。对 $\mathcal H_l$ 中的单位向量 $f$，将 $X_a f$ 分别投影到 $\mathcal H_{l+1},\mathcal H_{l-1}$，对 $a=1,\ldots,d+1$ 求各自投影模方之和。这里 $X_a$ 表示坐标乘法算子。只有这两个次数出现，因为对齐次调和多项式 $f$，$X_a f$ 的一次 Laplace 导数是调和多项式。$l=0$ 时只取上升项。两概率之和为一，且
$$
               \mathbb E[\lambda\mid l]=d/2.
$$
确实两个取值正是 $(C_{l\pm1}-C_l)/2$，而
$\sum_a X_a(-\Delta/2)X_a=-\Delta/2+d/2$，由球面乘法求导即得。故概率不依赖于 $f$。记 $\overline C=\mathbb E_L C_l>0$。由插入两次坐标乘法的迹，
$$
 \begin{aligned}
  G(s,L)
    &=\frac{\sum_a\operatorname{tr}(P_{L-s}X_aP_s X_a)}
                  {\operatorname{tr}P_L}
      =\mathbb E_L e^{-s\lambda},\\
  F(s,L)&=-\tfrac12\mathbb E_L[(C_l-\overline C)e^{-s\lambda}].
 \end{aligned}                                                       \tag{1}
$$
各次导数在 $0\le s\le L$ 绝对收敛，因 $m_l$ 至多多项式增长，$C_l$ 二次增长而 $\lambda$ 至多线性增长。特别是 $G(0,L)=1,\ G_s(0,L)=-d/2$。用 $\lambda$ 的二次方程
$$
           \lambda^2-\lambda=C_l+d(d-2)/4
$$
得到
$$
   G_{ss}(0,L)=d^2/4+\overline C,\qquad
   G_{sss}(0,L)=-d^3/8-(1+d/2)\overline C .                            \tag{2}
$$

## 一根有符号的端部列

取 $0<h<L/2$，写
$$
     \nu_h=\frac{\delta_h+\delta_{L-h}-\delta_0-\delta_L}{h}
             +\frac{1-G(h,L)}h(\delta_0+\delta_L).
$$
由于 $G(L-s,L)=G(s,L)$，它与 $G$ 的时间零点那一行正交。置
$F[\nu,\eta]=\iint F(|u-v|,L)\nu(du)\eta(dv)$。则
$$
            \boxed{\qquad
            \lim_{h\downarrow0}F[\nu_h,\nu_h]=(d-2)\overline C .
            \qquad}                                                 \tag{3}
$$

事实上 $F(0,L)=F_s(0,L)=0$。对 $G(L-s,L)=G(s,L)$ 关于 $L$ 求导，
$$
                F(L-s,L)=F(s,L)+G_s(s,L).
$$
因而 $F(L,L)=-d/2,\ F_s(L,L)=-G_{ss}(0,L)$，且
$F_{ss}(L,L)-F_{ss}(0,L)=G_{sss}(0,L)$。在两端分别作 Taylor 展开，(3) 左边为
$$
  2(F_{ss}(L,L)-F_{ss}(0,L))-2d F_s(L,L)+\frac{d^2}{2}F(L,L)
       =2G_{sss}(0,L)+2dG_{ss}(0,L)-d^3/4 .
$$
第一项中来自同一端的两份差分给 $-2 F_{ss}(0,L)$，异端差分给 $2 F_{ss}(L,L)$。代入 (2) 即得结论。

当 $d=2$，这一极限恰好为零，且对每个固定 $0<s<L$，
$$
                   \lim_{h\downarrow0}F[\nu_h,\delta_s]
                                    =\overline C\,G(s,L).
$$
事实上左边等于 $G_{ss}+G_s+d F$，在 $d=2$ 时由 (1) 及 $\lambda^2-\lambda=C_l$ 即得。因而对任何固定、支在内点且与 $G$ 的零点行正交的列，交叉项在极限也为零。这没有判定所有三分量环的符号。

## 从时间导数回到一条真键

先保留时间区间 $[0,L]$ 上以均匀起点出发的球面热运动。在两端之间加真键 $\exp(J C_{0L})$，其中 $C_{uv}=s_u\cdot s_v$。记其读数 $g_J(u,v)=\mathbb E_J C_{uv}$。有
$$
 \begin{aligned}
  g_J(u,v)&\longrightarrow G(|u-v|,L),\\
     J^2\operatorname{Cov}_J(C_{0L},C_{uv})
                &\longrightarrow-F(|u-v|,L)
                       \qquad(J\to\infty).
 \end{aligned}                                                       \tag{4}
$$
为证此式，令 $B_J$ 为把 $\exp(J x\cdot y)$ 按一行积分归一后的算子。对任意光滑函数 $\varphi$，
$$
   B_J\varphi=\varphi+\frac1{2J}\Delta\varphi+O_\varphi(J^{-2}),
   \qquad J^2\partial_J B_J\varphi\longrightarrow-\tfrac12\Delta\varphi
$$
一致成立。确实在给定 $t=x\cdot y$ 下作方向平均，得
$\varphi(x)+(1-t)\Delta\varphi(x)/d+O_\varphi((1-t)^2)$，在切空间 Taylor 展开至三阶，奇次项消失。$J(1-t)$ 的各阶矩趋于形状 $d/2$、率一的 Gamma 矩，见[单边强耦合积分](glue.md#两条悬边恢复增广条件)。第一阶矩的误差为 $O(1/J)$，由同一换元在 $t\ge0$ 处展开到一阶得到。对 $J$ 微分就是与 $t$ 作协方差，因此第二式只须用该 Gamma 方差及三阶矩界。

按迹的循环性，(4) 第一行的有限 $J$ 左侧由 (1) 第一行在两处 $P_{L-s}$ 和 $P_L$ 分别改为 $B_J P_{L-s}$ 和 $B_J P_L$ 得到，$s=|u-v|$。置 $B_J=I$ 得到极限，置 $J^2\partial_J B_J\to-\Delta/2$ 后按商法则得第二行。即使 $s=L$，另一个半群 $P_s$ 仍给光滑核，故可在该核上应用一致估计。

对每个 $J$，把 $\nu_h$ 中第二项的系数改成
$$
       \frac{1+g_J(0,L)-g_J(0,h)-g_J(0,L-h)}
                                  {h(1+g_J(0,L))}
$$
得到 $\nu_{h,J}$。此时两端与 $s_{\nu_{h,J}}=\int s_u\nu_{h,J}(du)$ 的点积均值恰好为零，用到区间反射对称。对每个固定 $h$，系数由 (4) 趋于原系数，所以
$$
     \lim_{h\downarrow0}\lim_{J\to\infty}
        J^2\operatorname{Cov}_J(C_{0L},|s_{\nu_{h,J}}|^2)
                       =(2-d)\overline C .                             \tag{5}
$$
这里先在每个 $J$ 定好列，再用协方差的双线性，不对这列的系数求导。

当 $N=2$，对任意 $L>0$，先取足够小的固定 $h>0$，再取足够大的有限 $J$，(5) 中的协方差严格正。这违反了[有符号列比较](direct.md#结论)，其右端恰为零。当 $N\ge4$ 时同一列、同一次序的极限严格为负。因而这一个反例机制不直接给出高分量反例。

最后把三个正时间区间 $[0,h],[h,L-h],[L-h,L]$ 各自离散化。长度为 $\tau$ 的一段用 $m$ 条强度 $m/\tau$ 的真键串联，即转移 $B_{m/\tau}^m$。对每个固定次数的球谐，由上面的展开和旋转对称性，单步特征值为
$1-C_l\tau/(2m)+O_l(m^{-2})$，$m$ 次幂趋于 $e^{-C_l\tau/2}$。等价地可在任一固定次数的坐标多项式空间上用矩阵极限。球面多项式一致稠密，转移是概率核，故四个固定时刻的联合分布弱收敛。闭合键已固定为有界连续的正重权，归一化期望也连续。于是 $N=2$ 的严格违例在充分大的有限环上保留。若要求两端点积均值始终为零，在离散图上也用该图的二点函数取同一修正系数即可。

这否定任意图上的有符号混合矩阵正性及由它倒推的普遍充分条件，并未否定仅对两条键的逐项夹逼或两键正关联。
