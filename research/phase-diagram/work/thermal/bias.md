# 零场不变块的首项偏差与变温连续模

继续[不变块与实源估计](shell.md)的三维最近邻单位球面模型，$2\le N<\infty$，$\beta$ 限于有序集中的紧区间 $J$。本页是研究推导，待复核。

取边长 $n$ 为二次幂的立方块 $B_n$，$\overline s_{B_n}$ 为块平均，$S_\beta(n)=\nu_\beta|\overline s_{B_n}|^2$，其中 $\nu_\beta$ 可为任一平移不变零场 Gibbs 态。令

$$
 W(u)=\prod_{a=1}^3\left(\frac{\sin(u_a/2)}{u_a/2}\right)^2,
 \qquad c_\Box=\int_{\mathbb R^3}\frac{W(u)}{|u|^2}\,\frac{d^3 u}{(2\pi)^3}.
$$

## 结论

对每个 $0<b<1/3$，在 $J$ 上一致有

$$
   \boxed{\qquad
       S_\beta(n)= m_\beta^2+\frac{(N-1)c_\Box A_\beta}n
                                             +O_b(n^{-1-b}),
        \qquad A_\beta=m_\beta^2/\rho_\beta .
           \qquad}                                                   \tag{1}
$$

因此对任意 $0<\gamma<8/11$、$0<\eta<2/11$，

$$
        \boxed{\qquad m\in C^\gamma(J),\qquad
                       \rho,A,d\in C^\eta(J),\qquad
                d=\frac{N-1}{16\pi}(m/\rho)^{3/2}.\qquad}           \tag{2}
$$

这里用 Hölder 记号。另有 $M'(h)=dR+O_b(R^{1-b})$ 对 $0<b<1/5$ 成立，$R=h^{-1/2}$。这三项改进了[两档撤场](temperature.md)的结论。为得到 (2)，对每个不变块只需把一个频带的均值从 $h\asymp n^{-2}$ 传回零场。把全部频带的误差先相加求 $M'(h)$ 会损失指数。

## 两个频带的协方差

按[不变块](shell.md#不变块)先取 $L\asymp R^{1+\delta}$ 的二次幂周期盒，$V=L^3$。仍写 $Q$ 为横向谱，$P_\parallel$ 为纵向中心化谱，均取当前周期图。取 $j,n$ 为不超过末级 $n_1\asymp R$ 的二次幂。下式中 $j$ 表示块长。由交叉配对记

$$
 \frac1V\operatorname{Cov}(D_j,D_n)
     =\frac1{2V}\sum_k w_j(k)w_n(k)
                      [(N-1)Q(k)^2+P_\parallel(k)^2]+B_{jn}.
$$

则对任意 $\epsilon>0$，

$$
  \boxed{\qquad
       |B_{jn}|\le C_\epsilon R^\epsilon
             \left(R^{4/3}n^{-2/3}+R^{8/5}/n\right).
         \qquad}                                                     \tag{3}
$$

证明中将 $j$ 级看成被倾斜下的读数，$n$ 级用于选倾斜频率。具体地

$$
  B_{jn}=\frac{R^4}{2V}\sum_k w_n(k)
                           [(N-1)E_j(k)+E_j^\parallel(k)] .
$$

用[四阶界 (4) 第一行](shell.md#带有频率的四阶界)和 $V^{-1}\sum w_n P\le C/n$，再分别用[实源估计 (5)](shell.md#在真实倾斜下读一个频带)，得到

$$
 |B_{jn}|\le C_\epsilon R^\epsilon
        \left(\frac{R^4}{jn^3}
              +\frac1n\min\left(\frac{R^4}{j^3},j^2\right)\right).
$$

$j=n_1$ 时只需第一份界，因为此时极小值就是 $R^4/j^3$，取 $R$ 足够大。另一方面 $|B_{jn}|\le C\sqrt{jn}$。这是用 $D$ 的方差界，再对配对项用 $Q+P_\parallel\le CP$ 及[小一级权的积分](temperature.md#纵向响应的平方积分)。第一项与 $\sqrt{jn}$ 取小，按 $1/3,2/3$ 几何平均，得到 $R^{4/3} n^{-2/3}$。第二项对 $j$ 取最大即得 (3)。

取 $n$ 为两个尺度中较大者。若 $n\le R^{4/5}$，则 $\sqrt{jn}\le R^{4/5}$，否则 (3) 的两项都至多 $R^{4/5}$。从而另有

$$
                 |B_{jn}|\le C_\epsilon R^{4/5+\epsilon}.             \tag{4}
$$

## 纵向谱的费用

有限周期图上一致有

$$
    P_\parallel(k)\le C\min(L,|k|^{-2}),\qquad
         V^{-1}\sum_k P_\parallel(k)^2\le C L^{1/2}.                 \tag{5}
$$

第二个单频上界用周期红外估计。第一个上界用[纵向磁窗](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#二求和到全图)的有限图证明，取磁窗为全图，取 Fourier 字符的实部或虚部作权。该证明的分级和至多 $CL^2$，顶层项至多 $C L^{5/2}/\sqrt{hV}\le CL^2$，条件余项至多 $C L^{3/2}$，故中心化和的二阶范数至多 $C L^2$。除以体积得到第一界。按 $|k|=L^{-1/2}$ 分频并单列零频，即得平方和界。

由 $\mathcal A_1=V/2$，有 $M_L[T_\Sigma]=-\sum_{j\le n_1}[D_j]$，求和按二次幂。对本式取方差，按 (4) 求和，再用 (5)，得

$$
 M'_{h,L}=\frac{N-1}{2M_L^2 V}\sum_k Q(k)^2
             +O_\epsilon(R^{4/5+\epsilon}\log^2(2R)+L^{1/2}).
$$

按[平方积分的极限](temperature.md#纵向响应的平方积分)换为体量，使用[改进谱估计 (6)](shell.md#场微分与低频)，得到 $M'(h)=dR+O_b(R^{1-b})$ 对 $b<1/5$ 的结论，$\delta,\epsilon$ 取足够小。积分即有相应的 $M(h)$ 展开。

## 只把一个频带传到零场

令 $S_h(n)=\mu_h|\overline s_{B_n}|^2$ 为正场体量，$F_h(n)=S_h(n)-S_h(2n)$。取 $R\ge2n$，故 $n<n_1$。在周期盒中 $F_{h,L}(n)=2\mu D_n/V$，其中 $D_n=\mathcal A_n-\mathcal A_{2n}$ 不显含 $h$。用 $M_L[T_\Sigma]=-\sum_j[D_j]$ 及 (3)、(5) 得

$$
  \partial_h F_{h,L}(n)
     =-\frac{N-1}{M_LV}\sum_k w_n(k) Q(k)^2
          +O_\epsilon\left(L^{1/2}
             +R^{2\epsilon}(R^{4/3}n^{-2/3}+R^{8/5}/n)\right).
                                                                    \tag{6}
$$

这里 $2\epsilon$ 吸收了按 $j$ 求和的对数。说明两处有限盒替换。对左边，按[加倍比较 (6) 的证明](spectrum.md#从有限周期传到体谱)，相邻两盒内同一段的局部律总变差小于当前短边 $l$ 的任意负幂，估计对 $[h,2h]$ 一致。每个 $F$ 所读块边长至多 $2n\le R$，整个块可放入该段。有限图 $F$ 的二阶场导数由 $C l^6$ 控制，因读数有界而长宽比有界。故对相邻两盒作步长 $l^{-a}$ 的差商，取 $a$ 充分大再提高比较精度，导数之差也小于任意预定负幂。沿加倍列在一个场邻域一致求和，对下端也可取右导数，得到 $\partial_h F_h(n)$ 和有限图导数的差任意幂小。

对右边，$M_L$ 可先换成 $M(h)$，再换成 $m$，后一项误差至多常数，因 $M(h)-m=O(R^{-1})$ 且 $V^{-1}\sum Q^2\le CR$。带权平方和换成体积分仍只有任意幂小误差。事实上 $w_n$ 是两个块自相关的 Fourier 变换之差，空间核支于距离 $2n$ 内，绝对和至多二。对每个位移只须将两份相距该位移的横向核相乘求和。按[同一近区比较和远区尾](spectrum.md#从有限周期传到体谱)，在距离原点小于 $L/8$ 处两核都可替换，其余部分用尾即可。

令 $d\lambda(k)=d^3 k/(2\pi)^3$，基本盒取 $[-\pi,\pi]^3$。由[谱平方误差 (6)](shell.md#场微分与低频)及 $\partial_h Q_h^*=-(Q_h^*)^2/m$，对任意 $0<b'<1/3$，

$$
 \left|\partial_h\left(F_h(n)-(N-1)\int w_n Q_h^*\,d\lambda\right)\right|
 \le C\left(R^{1-b'}+ R^{(1+\delta)/2}
       +R^{2\epsilon}(R^{4/3}n^{-2/3}+R^{8/5}/n)\right).
$$

在 $R=2n$ 处，括号内的差为 $O(n^{-1-b'})$。横向部分用[谱误差 (1)](shell.md)及 $\int w_n\,d\lambda\le n^{-3}$。纵向块的中心化二阶矩是 $O(n^{-2})$，由[磁窗 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#结论)得。现在取 $b<b'<1/3$，对 $R\in[2n,\infty)$ 用 $2R^{-3}dR$ 积分。右侧同次序产生的误差为

$$
       O\left(n^{-1-b'}+n^{-(3-\delta)/2}
                +n^{-4/3+2\epsilon}+n^{-7/5+2\epsilon}\right).
$$

故 $\delta,\epsilon$ 充分小时，按零场定向态及旋转不变量的分类，

$$
    S_\beta(n)-S_\beta(2n)
           =(N-1)A\int \frac{w_n(k)}{|k|^2}\,d\lambda(k)
                 +O_b(n^{-1-b}) .
$$

基本盒上 $W_n(k)=W(nk)(1+O(|k|^2))$，因每轴只多 $(k_a/(2\sin(k_a/2)))^2$。所以 $\int W_n(k)|k|^{-2}d\lambda(k)=c_\Box/n+O(n^{-3})$。这里放大到全空间的尾也在余项内，因为 $W$ 可积。按二次幂向上求和并用定向纯态的遍历定理 $S_\beta(n)\to m^2$，得 (1)。

## 变温

由[不变块方差 (2)](shell.md#不变块)及[能量方差 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/temperature.md#一均匀二阶估计)，每个固定 $n$ 和 $\beta,\beta'\in J$ 有

$$
          |S_{\beta'}(n)-S_\beta(n)|\le C\sqrt n\,|\beta'-\beta|.
$$

先在有限图用真实能量的协方差对 $2\mu\mathcal A_n/V$ 求导，积分后取正场体极限再撤场。两个尺度的 $S$ 由 (1) 给出

$$
 \begin{aligned}
   m^2&=2S_\beta(2n)-S_\beta(n)+O_b(n^{-1-b}),\\
   (N-1)c_\Box A&=2n[S_\beta(n)-S_\beta(2n)]+O_b(n^{-b}).
 \end{aligned}
$$

取二次幂 $n\asymp|\beta'-\beta|^{-1/(3/2+b)}$。两行得到的指数分别为 $(1+b)/(3/2+b)$、$b/(3/2+b)$。令 $b$ 逼近 $1/3$，再用 $m,\rho$ 在 $J$ 上离零，得 (2)。

对[开链热响应](temperature.md#开链热响应)，同一结论把其中的 $16/23$ 提至 $8/11$。这里只控制了紧区间内的实际热变化。若有序分支在有限逆温度处结束，尚不能排除相应常数发散，特别是本页 (3) 所需的代表电阻和 $M_L^{-1}$ 的一致性不能照搬到该右端。
