# 在非端点衰减下保留远端磁化

采用[首达前远端磁化](farfield.md)的临界三维最近邻 XY、全格自由态及正场量 $M,\chi,m,J,A,\xi,w,Q$。先固定正场，所有这些量取全格自由极限。设某个 $1/2<\alpha\le4/5$ 满足
$$
 G(x)\le C_\alpha(1+|x|_\infty)^{-2+\alpha}.                            \tag{1}
$$
这是附加假设。下文的 $A=1+\chi m$，$w=1/(m\xi)$，$J=\lceil1/m\rceil$。记
$$
 p=2-1/\alpha,\qquad
 \rho_*=\frac{1+(1-\alpha)\min(1,2p)}{3},\qquad
 \nu=\frac{2\alpha-1}{1+(1+\alpha)p+\rho_*}.
$$

## 结论

在 (1) 下，取固定充分小的 $c_0>0$ 和 $s=\lfloor c_0 J\rfloor$，$W_s$ 为立方盒外全固定正向时的中心磁化，$\delta=\min(1,W_s/M)$。有
$$
 \boxed{\qquad
 w\le C_\alpha\big[1+\delta A^p + A J^{\alpha-1}\log(2J)\big].
 \qquad}                                                              \tag{2}
$$
若另有 $\limsup_{h\downarrow0} Q(h)<\infty$，则
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C R^{\nu},\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^{3-\nu},\\
 E_q(R)&\ge c |q|\big(|q|/|B_R|\big)^{1/(2-\nu)}
       \qquad(1\le|q|\le |B_R|).
 \end{aligned}}                                                       \tag{3}
$$
刚度与扇区能量均用[题设](proof.md)的真实格点转移和自由侧壁，压强估计取充分小的非零 $|\mu|$。常数可依赖假设中的上界。相较于[长度截断 (4)](horizon.md)，$\nu$ 分母多出 $\rho_*$。例如 $\alpha=3/4$ 时 $\nu=6/31$，也小于[固定阶插值](order.md)在二阶给出的 $1/5$。这里没有假设与 (1) 匹配的二点下界。

## 有条件访问的幂次矩

用[带外场的选层与条件访问 (4)–(6)](farfield.md)。在首达层 $t$ 之前，只计 $1\le k_n=t-(z_n)_1\le2s$ 且 $\ell_n\le C_0\delta p^n_{z_n}$ 的实际时刻，指示为 $I_n$。其中 $p^n$ 是当前削弱参数，$\ell_n=m_{p^n}(z_n)/M$。在首达事件 $E$ 中只损失一个固定小比例，就能保证深度不超过 $2s$ 的各次访问都计入。以下先不排除这些坏记录，全部矩用当时可判定的指示。

对一个确定的边长至多 $2d$ 的格点盒 $D$，$1\le d\le s$，记 $L_D=\sum_{n<\tau} I_n\ell_n\mathbf1_{\{z_n\in D\}}$，$N_D$ 是首达前在 $D$ 内的访问数，$\tau$ 为首达时刻。对每个固定正整数 $l$，
$$
 \mathbb E L_D^l\le C_l\delta^l X_{2d}^{l-1}\mathbb E N_D,\qquad
 X_b=\sum_{|x|_\infty\le b}G(x).
$$
事实上对 $l$ 个时刻排序，合并相等时刻产生的多余权以 $C_0\delta$ 控制。对严格递增的各组，从末组起舍去该次 $\ell$，按[条件访问 (6)](farfield.md)求和时付 $C\delta X_{2d}$，同时消去前一次的 $\ell$。在第一组保留一个 $C_0\delta$，即得所需幂次。

将 $1\le k_n\le d$ 分成横向边长 $d$ 的不交格点盒。首达点 $i$ 周围半径 $d$ 的相关部分至多遇到固定多个盒。用最大值的 $l$ 次方不超过各盒 $l$ 次方之和、[层访问量 (4)](farfield.md)，得到
$$
 \mathbb E\left[\sum_{n<\tau,\ |z_n-i|\le d}I_n\ell_n\mid E\right]
 \le C_l\delta X_{2d}^{1-1/l}(A d)^{1/l}.
$$
取 $l$ 使 $2\alpha-1-\alpha/l>0$，并取 $b=\min(s,\lceil A^{1/\alpha}\rceil)$。由 (1) 有 $X_{2d}\le C_\alpha d^{1+\alpha}$。在距离 $b$ 以内按二倍壳对 $I_n\ell_n G(z_n-i)$ 求和，条件均值至多
$$
 C_\alpha\delta A^{1/l} b^{2\alpha-1-\alpha/l}\le C_\alpha\delta A^p .
$$
若 $b<s$，半径 $b$ 至 $s$ 的部分用 $\ell_n I_n\le C_0\delta$ 与层访问量，至多
$C_\alpha\delta A\sum_{k\ge1}\max(k,b)^{-2+\alpha}\le C_\alpha\delta A^p$。

距离超过 $s$ 时可舍去 $\ell_n$。对深度至多 $J$ 的部分，贡献至多 $C_\alpha A J^{\alpha-1}$。对深度 $U\le k_n<2U$、$U=J,2J,\ldots$，用[整段历史 (6)](../lee/history.md)，贡献和至多
$$
 C_\alpha\sum_U U^{-2+\alpha}\chi[mU+\log(2+A)]\le
 C_\alpha A J^{\alpha-1}\log(2J).
$$
在 $E$ 中选一条同时满足这些上界常数倍、带事件鞅界及终点在 $t$ 层的鞅界的记录，按[整层删减](farfield.md)望远镜。与该文相同，先定贴片及内盒，后送外部自由盒穷竭。此处深度和已绝对收敛，可最后扩张贴片到整层。由 $c\chi/\xi\le\sum_{x_1=0}K_h(x)$、$A\asymp\chi m$，即得 (2)。

## 自然尺度与一臂估计

以下使用 $Q=h M\xi^3$ 有界。写
$$
 H=(hM)^{-1/3},\qquad v=J/H,\qquad \zeta=\chi/H^{1+\alpha}.
$$
对实数半径的 $X$ 向下取整。由[二阶矩体积与状态方程](../lee/volume.md)有
$$
 \chi\asymp X_H,\qquad M\asymp\sqrt{X_H/H^3},\qquad
 \zeta\le C_\alpha,\qquad v\le C w.                                    \tag{4}
$$
具体地，在 $h_j=(j^3X_j)^{-1/2}$ 有 $h_j M(h_j)\asymp j^{-3}$ 和 $\chi(h_j)\asymp X_j$。相邻 $h_j$ 的比有界，$hM$ 递增而 $\chi$ 递减，故对夹在其间的场作相同估计，再用[粗倍增](../infrared/scale.md)即得。末式只用 $\xi\le C H$。并未假设 $\xi\gtrsim H$。

设 $v$ 足够大，并有 $\mathcal T_{l}\le C_* v$，其中 $l=\lfloor s/5\rfloor$。取 $h_*>0$ 使 $l^3 h_* M(h_*)=v$，于是
$$
 U=(h_* M(h_*))^{-1/3}=l/v^{1/3}\asymp H v^{2/3}\ge H.
$$
按[混合扭角 (2)](arm.md)并舍去分母的对数增益，$W_s\le W_{5l}\le C M(h_*)$。故由 (4) 以及[滑动红外比较](../infrared/scale.md)的 $X_U/X_H\le C(U/H)^2$，
$$
 \delta\le C\sqrt{X_U/X_H}\,(H/U)^{3/2}\le C v^{-1/3}.
$$
另一方面，直接代入 (1) 的 $X_U\le C U^{1+\alpha}$ 得 $\delta\le C \zeta^{-1/2} v^{-(2-\alpha)/3}$。按权 $\min(1,2p)$ 取第二式与第一式的几何平均，乘 $\zeta^p$ 后所剩 $\zeta$ 的幂非负，所以
$$
 \boxed{\qquad \delta\,\zeta^p\le C v^{-\rho_*}.\qquad}                \tag{5}
$$
这一步保留了实际的横向磁化率。在 $\zeta$ 很小时，不能单凭二点幂次上界在 (4) 以 $H^{1+\alpha}$ 从下估计 $X_H$。

由 $A\le C\zeta J^\alpha/v^{1+\alpha}$，将 (5) 代入 (2)，得
$$
 v\le C w\le C'\left[1+
 \frac{J^{2\alpha-1}}{v^{(1+\alpha)p+\rho_*}}+
 \frac{J^{2\alpha-1}\log(2J)}{v^{1+\alpha}}\right].
$$
对于 $1/2<\alpha\le4/5$，
$1+(1+\alpha)p+\rho_*<2+\alpha$，因两边之差
$1/\alpha-\alpha-\rho_*\ge1/\alpha-\alpha-(2-\alpha)/3>0$。
因此若末项占主导，解得的幂有严格余量，可吸收对数。无论哪项占主导，都有 $v\le C J^\nu$。

## 纪录与压强

在充分大纪录 $T=\mathcal T_R$ 选 $m(h)=c_*/R$，$J\asymp R$。由[长度比较 (2)](length.md)，
$$
 T\le C Qw= C (\xi/H)^2 /(m H)\le C' v .
$$
取 $c_0$ 充分小使 $l\le R$，则 $\mathcal T_l\le T\le C'v$，故 $T\le C R^\nu$。有界 $v$ 的情形直接成立，非纪录用以前的最大值。再令 $m(h)=2|\mu|$。若 $v>J^\nu$，已得的刚度界给 $\mathcal T_l\le C v$，可再次运用 (5)，所以总有 $v\le C J^\nu$。正场屏蔽给 $g_{\beta_\chi}(\mu)\le C|\mu|^3 Q w\le C |\mu|^3 v$。最后取 $\mu$ 与 $q$ 同号且绝对值为足够小常数乘 $(|q|/|B_R|)^{1/(2-\nu)}$，用真实柱的 $E_q\ge\mu q-|B_R|g_{\beta_\chi}(\mu)$ 得 (3)。

临界性在开路部分用于全格无源红外界和磁化下界，在一臂部分用于两尺度间的滑动红外比较。尚未由这些估计推出临界点满足 (1) 或 $Q$ 一致有界。
