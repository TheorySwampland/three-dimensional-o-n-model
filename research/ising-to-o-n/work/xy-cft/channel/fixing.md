# 用真实角流的指定值实现内部相位源

**条件定理，研究推导待复核。** 在三维最近邻自由 XY，$\beta_\chi$，取格距 $1/R$，采用[内部流的两源](../screen/source.md#两种源)和标准柱曲率上界。取固定枚数 $d$ 的实边表 $a_l$，支在 $Q_R$ 内，满足
$$
      |a_l(e)|\le C/R,\qquad |\nabla_{\rm disc} a_l(e)|\le C/R^2 .
$$
例如使用线性无关的实光滑紧支一形式的逐键线积分。取 $a(t)=\sum_l t_l a_l$，记
$$
      J_l=\sum_e a_l(e)j_e,\qquad
           V_{lk}=\sum_e b_e a_l(e)a_k(e),\qquad
             c R I_d\preceq V\preceq C R I_d .
$$
$j_e$ 是原角表的真实角流，$b_e=\beta_\chi E\cos D_e\theta$。对所述固定光滑一形式，末项非退化性由其 Gram 矩阵给出。以 $\mathcal E$ 表 $Q_{2R}$ 外全部真角。取任意支在 $Q_R$ 的复磁表 $f$，设 $M(f)=\sum f_x\cdot s_x$，$|f_x|\le C (R^3 X_R)^{-1/2}$。可用任意固定的比例加大盒子与留白。

## 指定真实角流

令
$$
         D_R(q;f)=\frac{ E[e^{M(f)}
                      \mathbf1_{\{J\in dq\}}\mid\mathcal E]}{dq}
$$
为有权条件密度。对大 $R$ 取连续版本。则某个 $\delta>0$ 对所有固定 $p<\infty$ 及有界实表 $t$ 有
$$
 \boxed{\quad
  (2\pi)^{d/2}\sqrt{\det V}\,e^{t^\mathsf t Vt/2}
                        D_R(Vt;f)
            = E[P_{a(t)}e^{M(f)}\mid\mathcal E]+O_{L^p}(R^{-\delta}).
         \quad}                                                      \tag{1}
$$
这里 $P$ 正是[相位偏移的原角权](compensation.md)。允许任意固定阶磁窗矩，按复磁系数 Cauchy 积分即得。

取 $f=0$ 再按 $\mathcal E$ 平均，右边的主项有一致正下界。事实上[相位二次界 (3)](../../continuity/cumulant.md#四阶张量)与[体积流二阶矩](../screen/touch.md#结论)给出这个下界。故 (1) 还给
$$
     \boxed{\quad
         E[e^{M(f)}\mid J=Vt]
             =\frac{E[P_{a(t)}e^{M(f)}]}{E P_{a(t)}}
                                  +O(R^{-\delta}).
          \quad}                                                     \tag{2}
$$
两边可同时乘任一模至多一的 $\mathcal E$ 测试放在条件期望或分子内，误差一致。条件在指定值按密度之比，亦即先固定格距，用该点任意收缩的小球取极限。特别给定这一罕见角流值后，**完整外部角表**的边缘同相位图的相应边缘在总变差下只有幂次误差。

沿[共同子列](../screen/source.md#两种源)，当 $a_l,f$ 来自固定测试时，(2) 的极限为 $\mathcal Z(A(t),f)/\mathcal Z(A(t),0)$。由 (1) 的无磁无条件版本连分母本身也可从真实角流的密度得到。由此不作配分微分也可在未改动的原格概率中读出联合泛函的实相位值。这里没有说在给定精确电流后，整张**内部**自旋表仍与相位图总变差接近。

## 倾斜后的一张密度

置 $X=V^{-1/2}J,\ h=V^{1/2}t,\ Y=X-h$，$W_t=\exp(h\cdot X-|h|^2/2)$，取
$$
           \mu_t(dy)=E[W_t e^{M(f)}
                                \mathbf1_{\{Y\in dy\}}\mid\mathcal E],
           \qquad H_t=E[P_{a(t)}e^{M(f)}\mid\mathcal E].
$$
要证明更强的命题。对充分大 $R$，$\mu_t$ 有密度 $\rho_t$，对每组固定非负整数 $b,m$，
$$
      \left\|\sup_y(1+|y|)^b
                      \sum_{|\nu|\le m}
                 |\partial^\nu_y(\rho_t(y)-H_t\phi_d(y))|
                     \right\|_p\le C_{p,b,m} R^{-\delta} ,           \tag{3}
$$
$\phi_d$ 是标准正态密度。取 $y=0$ 后，撤去 $W_t$ 并按 $V^{1/2}$ 变换密度即得 (1)。

## 实参数下的条件压强

对复表 $s$ 置
$$
      B(s)=E[\exp(s^\mathsf t J-s^\mathsf t V s/2+M(f))
                                                     \mid\mathcal E].
$$
$s$ 实且有界时有
$$
       \|B(s)-H_s\|_p\le C_p R^{-\epsilon},
                    \qquad \|B(s)\|_p\le C_p ,                     \tag{4}
$$
$\epsilon$ 如[磁二点严格幂](../../large-charge/magneticpower.md)。首先，[相位源的条件矩 (3)](../screen/slab.md#给定外部的任意固定阶矩)给 $H_s$ 在所有复紧参数上的 $L^p$ 上界和相应导数界。要比较 $B(s)$，令 $U=\log(W_s/P_{a(s)})$，按[实倾斜的估计 (6)](compensation.md#在相位权下比较对数)，对每个固定 $l$，
$$
              E[P_{a(s)} e^{\Re M(f)}|e^U-1|^l]
                                      \le C_l R^{-l\epsilon}.
$$
由条件 Hölder 先把误差的 $l$ 阶矩按该正权取，再用不带误差的条件正权均值的各阶矩。具体地，$l>p$，$T=P_{a(s)}e^{\Re M(f)}$ 时
$$
  \|E[T |e^U-1|\mid\mathcal E]\|_p
        \le C_{p,l}\big(E[T |e^U-1|^l]\big)^{1/l}.
$$
这给 (4)，也适用于只取磁系数实部。

## 到对数平方根的频率

考虑整函数
$$
        D(z)=B(t+V^{-1/2}z)-H_t .
$$
若 $|z|\le C'\sqrt{\log R}$ 且 $z$ 实，由 (4) 及 $H_s$ 一阶导数，
$$
                     \|D(z)\|_p\le C_{p,C'}R^{-\epsilon}.
$$
同一复球内，直接在条件期望内取模，用 (4) 在实参数 $\Re(t+V^{-1/2}z)$ 及磁源实部，有
$$
                     \|D(z)\|_p\le C_{p,C'} e^{|\Im z|^2/2}.
$$
取 $r=c_0\sqrt{\log R}$。对任一 $|z|\le r$，写 $z=x+\mathrm i y$，沿 $x+w y/|y|$ 考察 $|w|<3r,\Im w>0$，$y=0$ 时无需延拓。与任意 $L^p$ 对偶单位测试配对后，在实直径用小量，圆弧用 $C_p e^{9r^2/2}$。在 $w=\mathrm i |y|$ 处实直径调和测度有绝对正下界。取 $c_0$ 足够小，两常数定理给 $\|D(z)\|_p\le C_p R^{-\epsilon'}$，某个 $\epsilon'>0$ 与 $p$ 无关。

用 Fourier 号 $e^{\mathrm i k\cdot y}$，有
$$
        \widehat\mu_t(k)-H_t e^{-|k|^2/2}
                            =e^{-|k|^2/2} D(\mathrm i k).
$$
因此在实 $|k|\le r/2$ 上，差及每个固定阶导数的 $L^p$ 范数至多 $C_{p,\nu}R^{-\epsilon'}e^{-c |k|^2}$，由单位复邻域的 Cauchy 界即可。

## 其余频率

对实 $k$，按 $W_t e^{\Re M(f)}$ 的正权改变条件角律。每键及每点作用皆为一致有界的一次三角多项式。$X$ 的归一系数满足[高频引理](pair.md)的非退化性及最大系数要求，由 $V$ 的上下界即得。因此
$$
       |\widehat\mu_t(k)|
             \le G_R(k) E[W_t e^{\Re M(f)}\mid\mathcal E].
$$
同样对 $k+\mathrm i l$，$l$ 为有界实表，只须将实参数换成 $t-V^{-1/2}l$ 并付 $e^{|l|^2/2}$，其余因子模一。故对各固定阶导数，$L^p$ 范数仍至多 $C_{p,\nu}$ 乘 $G_R$ 在实单位邻域的最大值。由[该引理 (1)](pair.md#选一批不相邻的键)，在 $|k|>r/2$ 这一上界乘任意固定多项式权的一阶积分至多 $C R^{-\delta_1}$，其中 $\delta_1>0$ 可与权的次数无关。连同低频估计，由 Fourier 反演和 Minkowski 得 (3)，取 $\delta=\min(\epsilon',\delta_1)$。每个固定格距上 (3) 所需的有限阶要求只须 $R$ 充分大。

## 梯度表无需柱曲率

若每个 $a_l=d\xi_l$，$\xi_l$ 支在 $Q_R$ 且一致有界，则可以去掉柱曲率假设。此时 $H_s$ 对实 $s$ 恰为磁源按各点的 $\sum s_l\xi_l$ 转角反向旋转后的普通条件指数矩，因外角保持不变。延拓到复参数紧集后仍是这一公式，所有 $L^p$ 界由普通 Wick 及条件 Jensen 给出。实角无磁时 $H_s=1$，故分母已有下界。上述论证其余步骤不变。这一情形比较的是支撑之外的完整真表，若需保留所有轨道不变资料，可用[梯度角流的条件局部极限](orbit.md)，其中允许异常角表给出指数小量的测度。
