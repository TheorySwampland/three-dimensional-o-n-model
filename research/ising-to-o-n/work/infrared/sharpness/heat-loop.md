# 热核环上全部有符号测试的导数

取 $S^d$，$d=N-1\ge2$，热半群为 $e^{t\Delta/2}$。对总时长 $L>0$ 的球面热核环，令 $G(s,L)$ 是相距时间 $s$ 的两自旋的点积期望，$F(s,L)=\partial_L G(s,L)$，求导时固定 $s$。下文将 $L$ 略去。$s\in[0,L]$，在两端的一阶 $s$ 导数取区间内的极限。定义
$$
   F[w,w]=\int_{[0,L]^2} F(|s-t|)\,dw(s)\,dw(t)
$$
用于任意有限实符号测度 $w$，两端的原子分开记录。

**结论。** 当 $\int G\,dw=0$ 时，
$$
         \boxed{\quad
             F[w,w]\ge \frac1d\left(\int G_s\,dw\right)^2 .
               \quad}                                               \tag{1}
$$
并且 $w\ne0$ 时
$$
           \frac{N}{2}F[w,w]-\frac14\left(\int G_s\,dw\right)^2>0 .
                                                                         \tag{2}
$$
这把[端部差分](../../dimer-hit/cycle-limit.md)的三分量临界情况推广到任意有符号列。证明在周期和反周期两个逆算子之间比较，约束 $\int G\,dw=0$ 将唯一的负项变为带权协方差。$d=2$ 时一个 Fourier 行和恰好等于对角界，$d>2$ 时另有非负余项。

## 两个核

令 $C_l=l(l+d-1)$，$\lambda_l=l+d/2$。由[时间谱式 (1)](../../dimer-hit/cycle-limit.md#时间谱)及升降指标的相邻项配对，有
$$
 \begin{aligned}
       G(s)&=\sum_{l\ge0} b_l
          (e^{-\lambda_l s}+e^{-\lambda_l(L-s)}),\\
       b_l&=\frac{\binom{l+d-1}{l} e^{-LC_l/2}}{\operatorname{tr}e^{L\Delta/2}} .
 \end{aligned}                                                       \tag{3}
$$
确实升阶与降阶的迹权相等，$\mathcal H_l$ 上的升阶概率是
$(l+d-1)/(2l+d-1)$，乘球谐重数即得上述二项式。写
$\overline C=\operatorname{tr}((-\Delta)e^{L\Delta/2})/
\operatorname{tr}e^{L\Delta/2}$，$c=\overline C+d(d-2)/4$。由
$2\partial_L b_l=(\overline C-C_l)b_l$ 和
$C_l+\lambda_l=\lambda_l^2-d(d-2)/4$ 可得
$$
                   2F=cG-G_{ss}-G_s.                                \tag{4}
$$
这里是区间内的普通导数，没有把周期延拓的跳跃计入 $G_{ss}$。

对 $\lambda=\lambda_l$ 置
$$
 \begin{aligned}
 p_l(s)&=\frac{e^{-\lambda s}+e^{-\lambda(L-s)}}
                      {2\lambda(1-e^{-\lambda L})},&
 a_l(s)&=\frac{e^{-\lambda s}-e^{-\lambda(L-s)}}
                      {2\lambda(1+e^{-\lambda L})},\\
 \mu_l&=\frac{2\lambda(1-e^{-\lambda L}) b_l}{d},&
 \kappa_l&=\lambda\coth(\lambda L/2).
 \end{aligned}
$$
$p_l,a_l$ 给出 $-\partial_s^2+\lambda^2$ 的周期、反周期逆核，在双时刻处均代入 $|s-t|$。由 $G_s(0)=-d/2$ 可知 $\mu$ 是概率。以下用 $E$ 表示对 $l$ 的 $\mu$ 平均。于是
$$
        G=d E p_l,\qquad -G_s=d E(\kappa_l a_l),\qquad
      2F/d=E[(c-\lambda_l^2)p_l+\kappa_l a_l] .                       \tag{5}
$$
还需如下两个均值：
$$
           E p_l(0)=\frac1d,\qquad E(c-\lambda_l^2+\kappa_l)=0 .      \tag{6}
$$
第一式来自 $G(0)=1$。第二式由 $2F_s(0)/d=0$，因为 $p_l'(0)=a_l'(0)=-1/2$。

最重要的恒等式是
$$
   a_l(|s-t|)-p_l(|s-t|)
      = 2\kappa_l\, a_l(s)a_l(t)
             -\frac{2\lambda_l^2}{\kappa_l}\,p_l(s)p_l(t).            \tag{7}
$$
两边将指数相乘即得。正项在反射 $s\mapsto L-s$ 的奇子空间，负项在偶子空间。记 $p_l[w]=\int p_l\,dw$，$a_l[w]$ 同理。由 (5)–(7)，
$$
    2F[w,w]/d
       = E[(c-\lambda_l^2+\kappa_l)p_l[w,w]]
          -2E(\lambda_l^2 p_l[w]^2)
          +2E(\kappa_l^2 a_l[w]^2).                                 \tag{8}
$$
这里 $p_l[w,w]$ 表示用 $p_l(|s-t|)$ 作双重积分。

## 零行约束与非负系数

记 $\omega_k=2\pi k/L$，
$$
       r_k(l)=(\lambda_l^2+\omega_k^2)^{-1},\quad
       x_k=\int e^{\mathrm i\omega_k s}\,dw(s),\qquad k\in\mathbb Z .
$$
用 $p_l(s)$ 的绝对收敛 Fourier 级数和 $\int G\,dw=0$ 得
$$
       p_l[w,w]=\frac1L\sum_k r_k(l)|x_k|^2,\qquad
       p_l[w]=\frac1L\sum_k(r_k(l)-E r_k)x_k .
$$
因此 (8) 的前两项之和为
$$
       \frac1L\sum_k f_k |x_k|^2
               -\frac1{L^2}\sum_{k,j} K_{kj}x_k\bar x_j ,
$$
其中
$$
 \begin{aligned}
       f_k&=E[(c-\lambda_l^2+\kappa_l)r_k(l)],\\
       K_{kj}&=2E[\lambda_l^2(r_k(l)-E r_k)(r_j(l)-E r_j)] .
 \end{aligned}
$$
所有级数绝对收敛，因为 $r_k=O_L((1+k^2)^{-1})$ 一致于 $l$，且 $\mu$ 具有各阶矩。

$K_{kj}$ 逐项非负。事实上将 $\mu$ 乘以 $\lambda_l^2$ 并归一化后，所有 $r_k(l)$ 关于 $l$ 都不增，因而两两协方差非负，且均值都不增。展开相对于原均值的乘积即得结论。再用
$L^{-1}\sum_j r_j(l)=p_l(0)=\kappa_l/(2\lambda_l^2)$ 和 (6)，得
$$
 \begin{aligned}
 \frac1L\sum_j K_{kj}
      &=\operatorname{Cov}_\mu(r_k,\kappa_l-2\lambda_l^2/d),\\
 f_k-\frac1L\sum_j K_{kj}
      &=\left(\frac2d-1\right)\operatorname{Cov}_\mu(r_k,\lambda_l^2)
         \ge0 .                                                      \tag{9}
 \end{aligned}
$$
因此前两项的和非负，且至少为
$\sum K_{kj}|x_k-x_j|^2/(2L^2)$。最后一项由 Cauchy 不等式及 (5) 即给 (1)。

如果 (2) 左端为零，则由 $N=d+1$ 和 (1) 必有 $\int G_s\,dw=0$ 及 $F[w,w]=0$。各 $K_{kj}$ 严格正，因为每个 $r_k$ 严格递减且 $\mu$ 有全支撑。故所有 $x_k$ 相同。将两端相识别后，$w$ 在周期圆上的推前只能是零点的一个原子，由三角多项式的一致稠密性可知。于是 $\int G\,dw=0$ 给出 $w=t(\delta_0-\delta_L)$，再由 $G_s(0)=-G_s(L)=-d/2$ 知 $t=0$。这证明 (2)。

## 回到有限强度闭合键

用 $[0,L]$ 上均匀起点的球面热运动，乘权 $\exp(J C_{0L})$。固定任意有限个互异时刻，包括两端。在这些点上任取实列 $w$。对充分大的 $J$，有
$$
       g_J(0,w)g_J(L,w)
          -\frac N2\operatorname{Cov}_J(C_{0L},|S_w|^2)>0
                            \qquad(w\ne0),                           \tag{10}
$$
其中 $g_J$ 是该律的点积二点核。阈值可依赖于所选时刻，且本节只测量闭合键。

事实上由[单边卷积展开](../../dimer-hit/cycle-limit.md#从时间导数回到一条真键)，
$$
 \begin{aligned}
    g_J(0,s)&=G(s)+J^{-1}F(s)+o(J^{-1}),\\
    g_J(L,s)&=G(s)+J^{-1}F(L-s)+o(J^{-1}),\\
    J^2\operatorname{Cov}_J(C_{0L},C_{st})&\longrightarrow-F(|s-t|).
 \end{aligned}
$$
前两式是把归一化闭合卷积换为 $I+\Delta/(2J)$ 后的展开，第二式也可用时间反射。又 $F(L-s)=F(s)+G_s(s)$，由 (3) 的反射恒等式对 $L$ 求导得到。将 (10) 的乘积写成和平方的四分之一减差平方的四分之一。扣去和平方项后乘 $J^2$，余下二次型收敛到 (2) 左端。若 (10) 对任意大 $J$ 失败，取沿失败序列的单位实列收敛子列，极限满足 $\int G\,dw=0$，因未放大的和平方项收敛到 $(\int G\,dw)^2$。放大后的非负和平方项可丢弃，余项极限由 (2) 严格正，矛盾。

选定时刻和充分大的有限 $J$ 后，可以把相邻时刻间隔 $\tau$ 各用 $m$ 条强度 $m/\tau$ 的普通边串联。由同一单边卷积展开及球面多项式稠密性，有限个指定时刻的联合律弱收敛至上面的模型。有限矩阵的严格正性在充分细的离散化下保留。这里未声称对随网格加密而增长的全部时刻有统一余量。
