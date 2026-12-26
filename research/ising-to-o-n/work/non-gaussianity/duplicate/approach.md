# 在有界压强水平以前的补偿磁场

**研究推导，待复核。** 三维零场最近邻单位球面，在偶周期磁化率端点先取该温度的偶周期热力学极限，固定有限 $N\ge3$。沿 W 和可积二荷纪录，使用[全分量次临界压强](../largefield/pressure.md)的记号及有限图逼近。这里的结论允许非主模参数 $q$ 随图趋于一，主要用于 $\tau\ll 1-q\ll1$。不需要同轴四点的逐项 Wick 上界。

## 参数

写 $M=Y_v$、$M'=Y'_v$、$U=M\cdot M'$、$W=\sum_i Y_i\cdot Y'_i$、$B=W-U$，$\mathbb E$ 表起始两张独立的图。设 $q_*\in[0,1]$ 可随图而变，$q_*\to1$，并有
$$
         \eta^N \mathbb E e^{U+q_* B}\le C_*,\qquad \tau=\eta^2 .
                                                                    \tag{1}
$$
可用[首次超额的水平](../largefield/level.md)。固定 $q\in[1/2,q_*]$，记 $s=1-q\ge\tau$，$\epsilon=(\tau/s)^{1/2}$。加补偿磁场 $h\in\mathbb R^N$，$|h|\eta\le L$，
$$
   J_q(h)=\mathbb E\exp\{qW+s h\cdot(M+M')-s |h|^2\}.
$$
按这个权归一为 $Q$。读数和下标统一取为
$$
\begin{aligned}
 X_i&=\sqrt s (Y_i-v_i h),& X'_i&=\sqrt s (Y'_i-v_i h),\\
 V&=(X_v+X'_v)/2,& D&=(X_v-X'_v)/2,\\
 Z_a&=\sum_i X_i^a (X'_i)^a,& Z&=\sum_a Z_a,\qquad
           Z-|V|^2+|D|^2=s B .
\end{aligned}
$$
坐标总取 $h$ 平行第一轴。除 (2) 外一律要求 $q_*-q\ge\delta s$，其中 $\delta>0$ 任意固定。常数可依赖 $C_*,L,\delta,N$ 及所取序列。

## 结论

有一致的上下界
$$
                0<c_L\le s^{N/2}J_q(h)\le C_L.                   \tag{2}
$$
有小指数矩控制，$\mathbb E_Q e^{c(|Z|+|V|^2+|D|^2)}\le C$，且 $\|D\|_k\lesssim_k\sqrt s$ 对每个固定 $k$ 成立。主模和竖边矩有以下定量式，
$$
\begin{aligned}
 \mathbb E_Q V&=O(\epsilon),\qquad
 \operatorname{Cov}_Q V=\tfrac12 I_N+O(\epsilon^2),\\
 \operatorname{Var}_Q(V_a^2)&=\tfrac12+O(\epsilon^2),\qquad
 \operatorname{Var}_Q(|V|^2)=N/2+O(\epsilon^2),\\
 \operatorname{Cov}_Q(V_a^2,Z_a)&=\tfrac12+O(\epsilon),\qquad
 \operatorname{Cov}_Q(|V|^2,Z)=N/2+O(\epsilon).                     \tag{3}
\end{aligned}
$$

设 $\Gamma_a$ 是两层合成的 $X^a$ 的中心协方差，同层块为 $A_a$、跨层块为 $C_a$。令 $P=I-vv^{\mathsf T}$、$f=(v,v)/\sqrt2$，$p=s\mathbb E_Q B$。则 $0\le p\le C$，而且
$$
\begin{aligned}
  \|A_a-C_a\|_{\rm F}&\lesssim\sqrt{s},\qquad
  \|P(A_a+C_a)v\|\lesssim\sqrt\epsilon ,\\
  \|\Gamma_a-ff^{\mathsf T}\|_{\rm F}
     &\lesssim p+\sqrt{\epsilon}+\sqrt{s}.                         \tag{4}
\end{aligned}
$$
$\|\cdot\|_{\rm F}$ 是计数测度下的 Frobenius 范数。以上估计没有推出 $p$ 随 $s,\epsilon\to0$ 一致消失。它满足沿参数的积分界。固定 $h$，在满足本页参数条件的任意区间 $[q_0,q_1]$ 上，
$$
          \int_{q_0}^{q_1}p(q,h)\,\frac{dq}{1-q}\le C.             \tag{5}
$$

## 同一场的竖边展开

令 $D_i(h)=Y_i-v_i h$。在各层起始律先按 $e^{h\cdot M}$ 倾斜。除去常数因子后 $J_q(h)$ 用的是这两层之间的 $q\sum D_i(h)\cdot D'_i(h)$，$Z_a$ 正是这一轴的无系数重叠乘 $s$。把空间分解成 $v$ 和 $v^\perp$，各取正交基。每个轴、每个基向量独自展开，各项是同一磁矩的平方乘非负系数。再加相同的任意实磁源仍然如此。所有这些参数在非负半轴上都可逐个增大作上界。特别是 $p\ge0$，而 $\mathbb E e^{U+q B}$ 随 $q$ 不减。

要得 (2) 的下界，先只保留 $qU$ 及原来的 $s h$ 场和补偿常数。将 $e^{q|M+M'|^2/4}$ 作实高斯积分，得这个下界等于
$$
   (\pi q)^{-N/2}\int_{\mathbb R^N}
      e^{-(s/q)|a-h|^2}
      \left(e^{-|a|^2/2}\mathbb E e^{a\cdot M}\right)^2
       \mathbb E_{a}\, e^{-q|M-M'|^2/4}\,da .                      \tag{6}
$$
$\mathbb E_{a}$ 用加场 $a$ 后的两独立层。取 $|a-h|\le 1/\sqrt s$，则 $\eta|a|\le L+1$，括号由[单层剖面](../largefield/pressure.md#记号和结论)有一致正底，差模式的指数期望也有一致正底，因[强场中心读数](../largefield/pressure.md#初始强场的重叠)给 $M-a,M'-a$ 紧。得到下界。

同样，下界可以要求 $|B|\le C$ 并要求
$$
           \big|\sqrt s\,w^{\mathsf T}(Y-vh)\big|\le C
                                                                    \tag{7}
$$
对事先给定的任一实单位空间列 $w$ 成立。事实上在 (6) 所用的积分域，$Y-va$ 的任一单位列投影紧，$B$ 也紧。后一项是两份中心场的重叠减去其主模重叠。用[同一指数矩界](../largefield/center.md#同一图或两份独立图上的重叠)和均值及横向二点估计即可。仅在 $qU$ 图的这个限制上，加回 $e^{qB}$ 仍有常数正底，故 (7) 在 $Q$ 下有一致正概率，待 (2) 上界证完即得。

为证上界，记录同一图的差模式估计。在任意两张同律独立图上加 $q Y\cdot Y'$，原律可先含相同的实场。对有界自旋和任意实列 $b$，有
$$
        \mathbb E_Q e^{b\cdot(Y-Y')}\le e^{|b|^2/(2q)}.            \tag{8}
$$
确实用标准高斯 $H$ 引入公共场 $\sqrt q H$，每层先乘 $e^{-q|Y|^2/2}$。设这时单层关于 $H$ 的配分为 $F(H)$。分子中高斯积分是 $F(H+b/\sqrt q) F(H-b/\sqrt q)$ 的积分，将高斯测度密度分别平移同样的正负量，取几何平均，只差右端常数，再用 Cauchy 即得。特别 $\mathbb E_Q e^{-s|M-M'|^2/4}$ 一致有正底。对 $sU$ 做主模线性化，得到
$$
 \mathbb E e^{U+q B}
       =(s/\pi)^{N/2}\int J_q(h)\,
                       \mathbb E_{Q}e^{-s|M-M'|^2/4}\,dh .
$$
由 (1) 和单调性，$s^{N/2} J_q(u/\eta)$ 在 $du$ 下的积分有界。其对数关于 $|u|^2$ 凹，用[同轴实场的 Lee–Yang 乘积](../../continuity/cone-source.md#实铁磁图)，补偿只减一条直线。由已证下界，任意半径平方在 $[0,L^2]$ 处的上冲会有至少一半保留到该处右边长度 $1/2$ 的区间，故积分界给 (2)。

## 条件均值与差的协方差

给定 (8) 中的 $H$，两层条件独立同律，也可将它生成为 $H=\sqrt q(Y+Y')+G$，$G$ 是独立标准高斯。不妨单看第 $a$ 轴。$C_a$ 是给定全 $H$ 后的条件均值的中心协方差，故 $0\preceq C_a\preceq A_a$。记 $K_a=A_a+C_a$，只将 $X^a$ 线性回归到 $H$ 的第 $a$ 轴，可得
$$
 C_a\succeq q K_a^2(s I+2qK_a)^{-1},
 \qquad
 \|A_a-C_a\|_{\rm F}^2\le\operatorname{tr}\big[K_a(A_a-C_a)\big]
                               \le (s/q)\operatorname{tr} C_a .      \tag{9}
$$
后一步是将第一个下界代入 $(K_a-C_a)^2-C_a^2$ 的迹。这里无 $\operatorname{tr}A_a$ 的损失。

以下取 $q_*-q\ge\delta s$，固定 $0<r_0<\min(\delta,1/2)$。由 (2)，
$$
 \mathbb E_Q e^{r_0 Z}=J_{q+r_0s}(h)/J_q(h)\le C.
$$
记 $m_a=\mathbb E_Q X^a$，于是
$$
  \mathbb E_Q Z=\sum_a(\operatorname{tr} C_a+|m_a|^2)\le C,\qquad
  p=\sum_a(\operatorname{tr}P C_a P+|P m_a|^2)\le C.              \tag{10}
$$
(9) 给出 $\|\Gamma_a\|_{\rm F}\lesssim1$。因此[中心化重叠与单腿](../largefield/center.md#同一图或两份独立图上的重叠)适用于本图，包括已扣去确定均值偏移的各 $X^a$。该处用横向二点作主控，这里其同层、跨层块和跨层对角和已有界。得到结论中的指数矩，亦可将 $|Z|$ 换成各 $|Z_a|$ 的和。$D$ 的另一个界直接由 (8)。

## 增加一根轴的作用

对一根轴 $a$，以 $e^{r Z_a}$ 重新归一得到 $Q_r$，$0\le r\le r_0$。也可将 $Z_a$ 同时换成 $Z$。令 $\zeta=1-r$。对 $|y|\le1/\epsilon$ 有
$$
     \left|\log\mathbb E_{Q_r} e^{2yV_a}- y^2/\zeta\right|\le C .   \tag{11}
$$
确实回到 $Q$ 的分子中，$e^{r Z_a+2yV_a}$ 的积分按空间基的正展开不超过换成 $e^{r Z+2yV_a}$ 后的积分。后者为
$$
      e^{y^2/\zeta}
      J_{q+rs}\big(h+y e_a/(\sqrt s\,\zeta)\big)/J_q(h),
$$
余下比值有界。反向只留全部方向的主模，用 (6) 的逐轴版本，第 $a$ 轴取 $q+rs$、场中心改成 $h_a+y/(\sqrt s\,\zeta)$，其它方向仍取各自的系数及中心。平方配方同样在外面留下 $e^{y^2/\zeta}$。所有中心乘 $\eta$ 后仍在紧集，故积分给下界。取 $y=0$ 即得分母的控制。

$Q_r$ 中实际竖边的第 $a$ 轴强度为 $q+rs$，不小于每根其它轴。把该轴的原场先撤去，别的实场不动，则关于该轴沿两层 $v$ 所加共同场的配分是偶函数，有[实铁磁图的乘积表示](../../continuity/cone-source.md#实铁磁图)。用 $z$ 表共同场除以 $\sqrt s$，对数除常数外写为 $F(z^2)$，
$$
             F(x)=c x+\sum_j\log(1+\beta_j x),\qquad c,\beta_j\ge0 .
$$
由 (11)，$F(x)-x/\zeta$ 在 $x=(z_0+y)^2$、$|y|\le1/\epsilon$ 的区间振幅有界，$z_0=\zeta\sqrt s\,h_a$。这里由 $V_a$ 中扣去的中心，线性项恰为 $2y z_0/\zeta$。若 $\epsilon$ 小且 $|z_0|\ge1/(2\epsilon)$，区间在 $z_0^2$ 两侧各包含长度 $c_1/\epsilon^2$，凹性给 $F'(z_0^2)=1/\zeta+O(\epsilon^2)$，再用 $-F''$ 不增于左边一段得到 $-F''(z_0^2)=O(\epsilon^4)$。若 $|z_0|\le1/(2\epsilon)$，取 $x_0=1/(4\epsilon^2)$，则
$$
      2F(x_0)-F(2x_0)-F(0)
                =\sum_j\log\frac{(1+\beta_j x_0)^2}
                                   {1+2\beta_j x_0}\le C .
$$
于是各 $\beta_j x_0$ 有界，$\sum_j\beta_j^2\lesssim\epsilon^4$。用弦斜率同样得到上面两个估计。两种情形在 $z_0^2$ 均有 $F^{(k)}=O_k(\epsilon^{2k})$ 对 $k\ge2$，由乘积逐项求导即得。

因 $|z_0|\lesssim_L1/\epsilon$，在 $Q_r$ 下有
$$
     \mathbb E V_a=O(\epsilon),\qquad
     \operatorname{Var}V_a=1/(2\zeta)+O(\epsilon^2),\qquad
     \operatorname{cum}_k(V_a)=O_k(\epsilon^k)\quad(k\ge3).
$$
对增量 $Z$ 的版本，$F$ 直接用于 $|z|^2$，所有混合累积量亦有这些误差。由 $r=0$ 得 (3) 前两行。将 $\mathbb E_{Q_r}V_a^2$ 或 $\mathbb E_{Q_r}|V|^2$ 在零处微分，用步长 $\epsilon$ 的右差商，误差 $O(\epsilon)$，因为由已证指数矩在零的固定邻域内二次导数有界。得到最后一行。$\epsilon$ 有正底时只需指数矩。

## 非主投影的交叉项

先取 $h=0$ 的 $Q$ 为参考图，记不带轴下标的 $K_0$ 为该图的 $A+C$，所有量已乘入 $s$。上节给共同方向 $f$ 的单色方差 $1+O(\epsilon^2)$，未归一四阶亏损 $O(\epsilon^4)$。对非负单位列 $w$，在参考图加场 $h=t e_1$，写 $H=\sqrt s\,t$，令 $m_w(H)=\sqrt s\,\mathbb E_Q(w^{\mathsf T}Y^1)$。由[单弱腿的交错公式](../arrival/linear.md#一根弱腿的两场亲和度)，先将 $f$ 的方差归一，得到
$$
          \left|m_w(H)/H-w^{\mathsf T}K_0 v\right|
                    \lesssim H^2\epsilon^2 .                        \tag{12}
$$
$H=0$ 取连续值。这里参考图上实际源沿 $f$ 的强度为 $\sqrt2 H$，$\|K_0\|\le C$。交错表示的均值参数至多为归一亏损的平方根。又[横向平方比较 (1)](../larger/transverse.md#结论)和纵向中心协方差比较给 $\operatorname{Var}_Q(\sqrt s\, w^{\mathsf T}Y^1)\le C$，因为 $H\epsilon\le L$。也可直接用当前的 (9)–(10)。

取 $H=\epsilon^{-1/2}$，如有需要将 $L$ 扩为 $L+1$。(7) 和方差界给 $|m_w(H)-H w^{\mathsf T}v|\le C$，因此
$$
                    \|K_0 v-v\|\lesssim\sqrt\epsilon
$$
对正负部分分别测试即可。一般 $H\le\epsilon^{-1/2}$ 时再次用 (12)，且 $m_w(H)/H=w^{\mathsf T}K_\perp v$，最后一个等式为旋转 Ward 恒等式，$K_\perp=A_2+C_2$。一般 $H\ge\epsilon^{-1/2}$ 时由 (10) 直接得 $\|K_\perp v-v\|\le C/H$。这证明横向的交叉项。对纵向，$R=\Gamma_2-\Gamma_1$ 满足 $0\preceq R\preceq\Gamma_2$，见[三阶符号](../larger/transverse.md#第三阶符号的微分式)。而 $f^{\mathsf T}R f=O(\epsilon^2)$ 由 (3)，故 $\|R f\|\lesssim\epsilon$。至此得到 (4) 第一行。

最后，
$$
          \|P C_a P\|_{\rm F}\le\operatorname{tr}P C_a P\le p.
$$
用层对称和反对称子空间分解，结合 (3)、(9) 和交叉项界，即得 (4) 第二行。为证 (5) 微分 (2) 中的量，
$$
    \partial_q\log\big(s^{N/2}J_q(h)\big)
       =\frac{p+\mathbb E_Q(|V|^2-|D|^2)-N/2}{s}
       =\frac{p+O(\epsilon^2+s)}{s}.
$$
误差的一次积分有界，得到 (5)。

上述结果控制了非主协方差的平方和和它与主模的一列。若只知 (5)，仍不能排除 $p$ 的积分在 $q\to1$ 的区间集中，也没有推出 (1) 可在 $q_*=1$ 无条件使用。
