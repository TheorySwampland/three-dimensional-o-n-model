# 纯二次场下的磁二点

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。记 $z_i=X_i+\mathrm iY_i$。在全格施加齐次二次场 $\lambda\cos2\theta_i$，$\lambda\ge0$，无一次场，取自由盒穷竭。记
$$
 \begin{gathered}
 U_\lambda=\langle z_0^2\rangle_\lambda,\quad
 G_\lambda(x)=\langle z_0\bar z_x\rangle_\lambda,\quad
 M_\lambda(x)=\langle z_0 z_x\rangle_\lambda,\\
 g_l=G_0(l e_1)=a_l^2,\qquad
 b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle_0,\qquad
                   \Gamma_l=l^3 b_l.
 \end{gathered}
$$
各个整数荷的实部期望由 Ginibre 随添边、增非负场不减，虚部期望为零，所以极限存在，平移不变。这里用一般整数角差形式的 Ginibre，对 $\cos 2\theta_i$ 同样适用。给定两个这样的余弦读数，对其协方差作独立双份角变换，所得两个差都是两个正弦的乘积乘 $-2$，双份背景展开后两层独立积分的平方带非负权。

## 结论

若 $r\to\infty$，$\lambda r^3 U_\lambda\to0$，则
$$
 \boxed{\begin{aligned}
 G_\lambda(x)&\le C g_l,\qquad &&1\le l=|x|_\infty\le r,\\
 0\le M_\lambda(x)+G_\lambda(x)-G_0(x)&=o(g_r),
               &&c r\le |x|_\infty\le C' r .
 \end{aligned}}                                                     \tag{1}
$$
$c,C'>0$ 任意固定，第二行两项各自非负。第一行允许 $\lambda r^3 U_\lambda$ 仅有界，常数依赖其上界。

特别，若存在 $s\to\infty$，$\lambda_s\Gamma_s\le C_0$ 而 $U_{\lambda_s}/b_s\to\infty$，则可取
$$
                r=\max\{l:b_l\ge U_{\lambda_s}\}.
$$
此时 $r\to\infty$，$r=o(s)$，$U_{\lambda_s}\sim b_r$，$\lambda_s r^3 U_{\lambda_s}\to0$。确实 $\lambda_s\to0$，把固定 $Q_R$ 外加全正一次场送至硬边界只增二荷。硬边界的内部为有限图，先送 $\lambda_s\to0$，再用[全正边界的二荷定标](../arm/calibrate.md)送 $R\to\infty$，得 $U_{\lambda_s}\to0$。余下断言来自 $b_l$ 的[正规变化](../pole/harmonic.md)及 $0<D_2<3$。这里不要求二次场参数区间内的热力学极限连续。

## 分盒一次磁化的平方

以下有限自由立方体 $\Lambda$ 划成边长 $l$ 的整盒 $Q$，盒数为 $n$。写
$$
 h_l=(l^3a_l)^{-1},\qquad
 X_Q=h_l\sum_{i\in Q}X_i,\qquad
 V=\sum_Q X_Q^2.
$$
本节暂时只用零场测度，有限图期望记作 $E_0$。有 $\eta>0$ 使
$$
        \log E_0 e^{t V/2}\le \tfrac t2 E_0 V+C n t^{1+\eta},
                               \qquad 0<t\le1.                     \tag{2}
$$
常数独立于 $\Lambda,l$。特别要保留首项系数。

以 $p(u)$ 表全格仅施一次纵场 $u\ge0$ 的单位点增压。存在 $1<q_1<q_2<2$ 使
$$
                 l^3 p(v h_l)\le C(v^{q_1}+v^{q_2})
                                \qquad(v\ge0).
$$
事实上由[齐次一次场的定标](../surplus/selection.md)，$p(h_l)\lesssim h_l M(h_l)\lesssim l^{-3}$。取 $q_1<3/(3-\Delta)<q_2$，由 $h_l$ 的正规变化，比较 $v h_l$ 与相邻 $h_k$ 就得该式。$v h_l$ 大于固定常数时用 $p(u)\le u$ 和 $l^3 h_l^{q_2}\lesssim1$。因而由[逐点压强棋盘估计](../../lee/density.md#两类压强的棋盘估计)，对所有实数 $f_Q$ 有
$$
  0\le P(f):=\log E_0 e^{\sum_Q f_Q X_Q}
       \le P(|f|)\le C\sum_Q (|f_Q|^{q_1}+|f_Q|^{q_2}).            \tag{3}
$$
第一步用 Jensen，第二步用分量幂展开去掉场的符号。

在 $f$ 场下读 $X_iX_j$，其期望至多是 $|f|$ 场下的期望。具体地，对两份物理场 $|d|,d$，$d_i=h_l f_Q$，比较 $\cos(\theta_i\pm\theta_j)$。写两份角为 $\alpha+\delta,\alpha-\delta$，则读数差为
$-2\sin(\alpha_i\pm\alpha_j)\sin(\delta_i\pm\delta_j)$。双份作用的场项为
$$
          \sum_i\left[(|d_i|+d_i)\cos\alpha_i\cos\delta_i
                       -(|d_i|-d_i)\sin\alpha_i\sin\delta_i\right].
$$
双份普通边仍为两层余弦差角的乘积乘正数。展开后出现两个相同的实积分相乘，非零项必用了奇数次带负号的正弦场项，故差的期望非负。两种读数取平均即得比较。再对非负场用[纵向不超过横向](../../lee/partner.md)及[横向随正场下降](../../lee/response.md)，得
$$
       E_f X_Q^2\le E_0 X_Q^2+d_Q^2,\qquad d_Q=E_{|f|}X_Q\ge0 .    \tag{4}
$$

令各 $\xi_Q$ 为独立标准高斯，$f=\sqrt t\,\xi$。由凸性及 (3)，
$$
 \sqrt t\sum_Q d_Q^2
   \le P(|f|+\sqrt t\,d)-P(|f|)
   \le C t^{q_1/2}\sum_Q(1+\xi_Q^2+d_Q^{q_1}+d_Q^{q_2}).
$$
除以 $\sqrt t$，利用 $q_2<2$ 吸收含 $d_Q$ 的项，得
$$
       \sum_Q d_Q^2\le C t^\eta\sum_Q(1+\xi_Q^2),
                    \qquad \eta=(q_1-1)/2 .
$$
由高斯积分，$E_0 e^{tV/2}=\mathbb E e^{P(f)}$。以 $e^{P(f)}$ 对高斯改权并归一后，$\sum_Q\xi_Q^2$ 的均值仍至多 $C n$。确实分母至少一，而 (3) 和 $q_2<2$ 给
$$
            \mathbb E\exp(P(f)+\tfrac14\sum_Q \xi_Q^2)\le C_1^n .
$$
故在 $e^{tV/2}$ 倾斜后的物理图中，$V$ 的均值至多 $E_0 V+C n t^\eta$，只需在高斯改权后使用 (4)。沿 $t$ 积分证明 (2)。

## 相对熵

恢复 $\Lambda$ 上的纯二次场，记所得概率为 $\nu_\lambda$，相应期望为 $E_\lambda$。由 Jensen 和增边单调，
$$
     D(\nu_\lambda\Vert\nu_0)
        \le \lambda\sum_{i\in\Lambda} E_\lambda\cos(2\theta_i)
        \le n l^3\lambda U_\lambda .
$$
用 $t V/2$ 作熵变分的测试，结合 (2)，
$$
           \frac1n(E_\lambda V-E_0 V)
                \le C t^\eta+\frac{2\lambda l^3 U_\lambda}{t}.
$$
固定 $\lambda,l$，送 $\Lambda$ 到全格。内部盒的读数趋于全格值，因所含的每个余弦在固定大小的内盒和全格之间夹逼，靠近边界的盒占比趋零。又 $2X_i X_j$ 是两个余弦之和。于是边长 $l$ 的任意立方体 $Q$ 满足
$$
 \boxed{\quad
  0\le\operatorname{Av}_{i,j\in Q}
   [M_\lambda(i-j)+G_\lambda(i-j)-G_0(i-j)]
     \le C g_l\left(t^\eta+\lambda l^3 U_\lambda/t\right).
 \quad}                                                            \tag{5}
$$
每个被加项中的同号量和中性增量各自非负。由 $2\Delta<3$ 和[零场核上界](../normalization.md#全列给出的严格改进)，若 $\lambda r^3 U_\lambda$ 有界，则 $l\le C' r$ 时 $Q$ 内 $G_\lambda$ 的二点均值至多 $C g_l$。若 $\lambda r^3 U_\lambda\to0$，$l\asymp r$，先取上极限再令 $t\downarrow0$，(5) 的均值为 $o(g_r)$。

## 从均值到点态

此处只用反射正性，不需要在 $\cos 2\theta$ 场中证明反射到同侧后相关增加。以下详列所用的格点差分。

令 $v$ 是坐标单位向量，或两个互相正交的坐标单位向量的和，允许变号。全格关于平面 $v\cdot x=0$ 和 $v\cdot x=|v|^2/2$ 都有反射正性。过格点的面将图分成条件独立的两半，半格距坐标面则用跨边作用的正 Fourier 系数。对称有限自由盒或对称有限域送穷竭即得全格结论。写 $\theta$ 为过原点的反射，在 $v\cdot x\ge0$ 的半空间以
$$
            (F,G)=\langle\overline{\theta F}\,G\rangle_\lambda
$$
作反射内积。沿 $v$ 的平移 $T$ 是对称正收缩。对称性由平移和反射，正性由其间的半步反射面（或把该面平移至 $-|v|^2/2$）。收缩性可先对有界局部函数用
$\|T^k F\|^2\le\|T^{k-1} F\|\,\|T^{k+1} F\|$ 和 $\|T^k F\|\le\|F\|_\infty$，故可商去零范数再完备化。谱定理给
$$
                  \|(1-T)T^m\|\le 1/(m+1).
$$

置
$$
           B(r)=1+\sup_{1\le |u|_\infty\le r}
                          G_\lambda(u)/g_{|u|_\infty}.
$$
对 $Z=X,Y$ 写 $C_Z(u)=\langle Z_0 Z_u\rangle_\lambda$，两者均非负且和为 $G_\lambda$。非负性由把二次场写成 $2\lambda X^2$ 加常数后，逐分量展开普通边得到。给 $l=|u|_\infty\le r$ 充分大。若 $l/2\le v\cdot u\le 2l$，则
$$
            |C_Z(u+v)-C_Z(u)|\le C l^{-1} B(r) g_l .              \tag{6}
$$
为证，取整数 $m=\lfloor(v\cdot u)/(4|v|^2)\rfloor$，在反射内积中用
$$
      F=Z_{mv},\qquad F'=Z_{u-2mv}.
$$
左边为 $|(F,(T-1)T^m F')|$。前一范数平方至多 $G_\lambda(2mv)$，后一至多
$G_\lambda(2(v\cdot u-2m|v|^2)v/|v|^2)$。两处的距离均与 $l$ 可比。若后一距离超过 $r$，可先把 $F'$ 向反射面平移若干整步 $v$ 使反射距离落在 $[l/8,l/2]$，再用收缩性。故两范数相乘至多 $C B(r) g_l$，得到 (6)。

对 $|u|_\infty=l$ 的位置，取最大绝对值坐标为第一坐标，变号后令 $u_1=l$。在距 $u$ 小于 $l/10$ 处，要走任一步 $\pm e_j$，$j=2,3$，可先走 $e_1\pm e_j$ 再走 $-e_1$。因而在此邻域逐坐标的一步差都受 (6) 右侧上盖。为免在 $l=r$ 附近使用超过 $r$ 的上确界，说明这一步的小幅放宽。对邻域中每个起点 $u'$ 及所用方向，取正向差时 $v\cdot u'\asymp l$，改用 $m=\lfloor (v\cdot u')/(8|v|^2)\rfloor$。两处反射距离若有超过 $r$ 的，照前文先向反射面平移。于是相同估计以原来的 $B(r)$ 成立。

在 $u$ 的半径 $\epsilon l$ 邻域平均，$\epsilon$ 为充分小固定正数。位移模不超过 $2l$ 的每个格点，在边长 $5l$ 的盒的二点差中各占至少 $c l^{-3}$。由 (5) 后的均值上界及 (6) 的逐步求和，
$$
             G_\lambda(u)\le C\epsilon^{-3}g_l
                              +C'\epsilon B(r)g_l .
$$
有界 $l$ 用 $G_\lambda\le1$。取 $\epsilon$ 使 $C'\epsilon<1/2$，再取上确界即得 $B(r)\lesssim1$。最后对 $l\asymp r$ 把上确界半径改用一个固定大倍数的 $r$，仍有一致上界。对 $C_X,C_Y$ 及零场两量均可使用 (6)，故以相同邻域平均 (5) 的非负被加项，先送 $r$ 再送 $\epsilon\downarrow0$ 得 (1) 第二行。
