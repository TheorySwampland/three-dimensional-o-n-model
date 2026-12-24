# 变向实场下扣除频带均值

沿用[有序横向谱](spectrum.md)的三维最近邻单位球面模型，$2\le N<\infty$，$J$ 为有序集中的紧区间。$h>0$ 充分小，$R=h^{-1/2}$，$Q_h^*(k)=m^2/(mh+\rho |k|^2)$。以下为研究推导，待复核。这里使用[变向实场下的有序估计](tilt.md)，把实倾斜后的均值整个扣除，再估计其余平方的响应。

## 结论

在 $J$ 上一致地，对 $k\in[-\pi,\pi]^3$ 及任意 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
       |\rho(h)-\rho|&\le C_\epsilon R^{-2/3+\epsilon},\\
       |Q_h(k)-Q_h^*(k)|
          &\le C_\epsilon R^\epsilon\min\left\{
               \frac{R^{4/3}}{(1+R|k|)^{2/3}},
               \frac{R^{5/3}}{(1+R|k|)^{4/3}}\right\},\\
       \int |Q_h(k)^2-Q_h^*(k)^2|\frac{d^3k}{(2\pi)^3}
          &\le C_\epsilon R^{1/2+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
因此对于所有 $0<\eta<2/5$，
$$
                    \rho,\ A=m^2/\rho,\ d=\frac{N-1}{16\pi}(m/\rho)^{3/2}
                                                    \in C^\eta(J).   \tag{2}
$$
前一份[刚度的变温界](source.md)中为 $\eta<1/4$。

## 实场的均值在一块内变化多少

先用 $L\asymp R^{1+\delta}$ 的二次幂周期图，$\delta>0$ 任意小，$V=L^3$。原场沿 $e$，$Z$ 是纵向或任一横向分量。取对偶格频率 $k$，$p=R|k|$，$P(k)=R^2(1+p)^{-2}$，$f_i$ 为 $k$ 的余弦或正弦，$S=\sum_i f_i Z_i$。在 $htS$ 倾斜下记期望为 $\mu_t$，均值向量为 $a_i(t)=\mu_t s_i$。对充分小的固定实区间 $|t|\le t_0$ 有
$$
 \begin{aligned}
    \operatorname{Var}_{\mu_t} S&\le CV P(k),\\
        |a_i(t)-a_j(t)|&\le C R^{-1}|i-j| .
 \end{aligned}                                                        \tag{3}
$$
首行直接用[有频率的圆盘界](shell.md#带有频率的四阶界)对 $t$ 作二阶 Cauchy 估计。次行说明仅在原场律中用周期高斯支配就够了。

展开 $a_i(t)$ 在零点的级数。由平移对称性，$t^j$ 系数只能含 $a k$ 频率，$a$ 为 $|a|\le j$ 的整数。确实在 $j$ 个源上各取两种相位之一，原点位置平移时整项只多乘相位之积。对每个 $a$，以 $q$ 表示 $ak$ 折回基本盒后的代表。对任一坐标，在原圆盘中另加读 $q$ 的额外场 $h w$，分实部和虚部计算 Fourier 和。在两参数固定小圆盘内，扣除原来线性项后，对数配分比的模至多
$$
            C V h^2 [P(k)+P(q)] .
$$
由 $w$ 导数读均值，再对 $t$ 取系数，故均值的第 $j$ 个系数在每个这类频率上的归一化 Fourier 系数至多 $C C_1^j h[P(k)+P(q)]$，这里 $j\ge1$。因 $|q|\le j|k|$，即使有折回，仍有
$$
                |q|h[P(k)+P(q)]\le C(j+1)/R .
$$
该级至多 $2j+1$ 个不同频率。相邻点取差多付 $|q|$，常数频率消失。取 $t_0$ 小后对 $j$ 求和即得 (3)。

## 频带平方的方差

按[不变块](shell.md#不变块)取 $n_1\asymp R$ 为不超过 $R$ 的最大二次幂，$n\le n_1$ 也是二次幂。先固定一种嵌套铺砌，用 $\xi_i=s_i-a_i(t)$，置
$$
        H_n(t)=\tfrac12\sum_{B\in\mathcal B_n}|B|\,|\overline\xi_B|^2,
      \qquad D_n(t)=H_n(t)-H_{2n}(t)
$$
于 $n<n_1$，末级 $D_{n_1}(t)=H_{n_1}(t)$。再对铺砌的平移作平均，记为 $\widetilde D_n(t)$。有
$$
 \begin{aligned}
    0\le V^{-1}\mu_t\widetilde D_n(t)&\le C/n,\\
    V^{-1/2}\|[\widetilde D_n(t)]_t\|_2
           &\le C\left(\sqrt n+\sqrt L\,b_n\right),\qquad
        b_n=\sup_{|i-j|\le4n}|a_i(t)-a_j(t)|                         \tag{4}
 \end{aligned}
$$
于 $n<n_1$，末级只用首行。方括号为中心化。首行由块平均平方的嵌套性及[任意权块估计 (1)](tilt.md#结论)。

次行在取平移平均前证明。对 $D_n(t)$ 使用[不变块的条件分部](shell.md#不变块)。这里读数比原文多了确定系数有界的线性和，故条件符号方差、条件梯度、与单符号的条件协方差的估计不变，均由[变向实场 (6) 及分部](tilt.md#分部与应用)给出。先移动到代表再分部，只需用[完整旋转的分散估计](third.md#先移到代表点再分部)的 $p=2$、$q=4$ 版本处理旋转源 $G_i=\mathcal R_i D_n(t)$，即在 $C\sqrt V$ 以外还支付
$$
  C\sum_{l<L} l^{-1/2}
       \left(\sum_{C\in\mathcal B_l}\Big\|\sum_{i\in C}G_i\Big\|_4^2\right)^{1/2}
           +C(hV)^{-1/2}\Big\|\sum_i G_i\Big\|_4 .
$$
$\mathcal R_i$ 在第 $i$ 点作隐纵轴和可见轴的各个生成转动。给定 $i$ 在 $n$ 块 $B$ 和 $2n$ 父块 $B'$ 内，每个生成元对应固定反对称阵 $D$，源分量为
$$
                D s_i\cdot (\overline\xi_B-\overline\xi_{B'}).
$$
$l\le n$ 时，逐点四阶范数至多 $C/\sqrt n$，故该级至多 $C\sqrt V l/\sqrt n$。$l\ge2n$ 时，各 $B$ 内的 $\sum_{i\in B}D\xi_i\cdot\overline\xi_B$ 等于零，父块同理。故一个 $l$ 块 $C$ 的源和为
$$
           \sum_{i\in C}\xi_i\cdot D(\overline a_{B(i)}-\overline a_{B'(i)}).
$$
由确定权的 (1) 其四阶范数至多 $C b_n l^{5/2}$。于是每级至多 $C b_n\sqrt{Vl}$，顶层同阶由 $hV\ge L$。相加给出 (4)。

## 实轴求导

取 $F_n(t)=V^{-1}\mu_t\widetilde D_n(t)$。对显式的 $t$ 微分时，均值导数乘的是中心化自旋，故
$$
             F_n'(t)=h V^{-1}\operatorname{Cov}_{\mu_t}(S,\widetilde D_n(t)).
$$
由 (3)、(4)，在 $n<n_1$ 时，
$$
          |F_n'(t)|\le C\left[
           \frac{\sqrt n}{R(1+p)}+
           \frac{n\sqrt L}{R^2(1+p)}\right].
$$
在固定更小的复圆盘上 $F_n$ 解析且具有多项式界，直接在[频带实源](shell.md#在真实倾斜下读一个频带)的论证中保留二阶累积量，去掉所有均值积即可。对实轴作高阶差商，分别用 $|F_n(t)|$ 和 $|F_n(t)-F_n(0)|$ 的界估计二阶导数。按照[四阶余项](shell.md#带有频率的四阶界)中定义的 $E_n(k)$，有
$$
       E_n(k)=F_{n,\cos}''(0)+F_{n,\sin}''(0) .
$$
因为 $F_n$ 是二阶累积量的加权和，求两次导数恰剩四阶累积量。纵向也同样成立。于是对任意 $\epsilon'>0$，
$$
  |E_n(k)|+|E_n^\parallel(k)|
       \le C_{\epsilon'}R^{\epsilon'}\min\left(\frac1n,
            \frac{\sqrt n}{R(1+p)}+
            \frac{n\sqrt L}{R^2(1+p)}\right).                     \tag{5}
$$
末级只取 $1/n_1$。由于 $n\le R$，第二项至多是第一项的 $O(R^{\delta/2})$ 倍。故在 $n<n_1$ 时，(5) 可简写为
$$
    |E_n(k)|+|E_n^\parallel(k)|\le
       C_{\epsilon'}R^{\epsilon'+\delta/2}
              \min\left(\frac1n,\frac{\sqrt n}{R(1+p)}\right).         \tag{5a}
$$
这给出 $C_{\epsilon'}R^{\epsilon'+\delta/2}R^{-2/3}(1+p)^{-2/3}$。在 $p\le\sqrt R$ 时末级的 $1/n_1\le C/R$ 也在此范围。另外，横向在所有频率上还可将 $1/n$ 与[频带方差 (4) 第二行](shell.md#带有频率的四阶界)取小，得到 $C R^{\epsilon'+\delta}R^{-1/3}(1+p)^{-4/3}$。两项的交点为 $1+p=\sqrt R$。由 $\mathcal A_1$ 恒定的[场微分恒等式](shell.md#场微分与低频)，故在对偶格上有
$$
  h^2\left|\partial_h Q_{h,L}(k)+Q_{h,L}(k)^2/M_L\right|
   \le C R^{2\epsilon'+\delta}\min\left\{
       R^{-2/3}(1+p)^{-2/3},\ R^{-1/3}(1+p)^{-4/3}\right\}.          \tag{6}
$$

## 传到体谱和真实变温

对 (6) 在 $[h,2h]$ 积分，按[有限图比较 (6)–(8)](spectrum.md#从有限周期传到体谱)传给体谱，$M_L$ 换成 $m$ 的额外误差在 (6) 中至多 $C R^{-1}(1+p)^{-4}$。频率插值可在整个基本盒进行，用 $Rk$ 的任意固定阶导数界和 $O(R^{-\delta})$ 格距即可。于是该文 (8) 右端换成 (6) 右端乘 $R^2$。对 $p$ 充分小，取 $\epsilon',\delta$ 比 $\epsilon$ 充分小，按[倒数的二阶系数](spectrum.md#由倒数的二阶系数确定刚度)得到 (1) 前两行在此范围成立。求四阶余项用 $2/3<2$，向较大场的级数仍可和。

固定小 $c>0$ 后，在 $|k|$ 足够小而 $p\ge c$ 时，从 $v=|k|^2/c^2$ 向下比较到 $h$。对 (6) 右端两项都可独立作逐段 Gronwall，所需的指数条件分别为 $2-2/3>2/3$ 和 $2-1/3>4/3$。起始误差 $O(v^{-1+1/3-\epsilon/2})$ 也在这两个界内。$|k|$ 不小时直接用红外界。这证明第二行。两谱之和至多 $C R^2/(1+p)^2$，在 $p=\sqrt R$ 左右分积，费用至多
$$
      C R^\epsilon\left(R^{1/3}\int_0^{\sqrt R}(1+p)^{-2/3}\,dp+
                      R^{2/3}\int_{\sqrt R}^\infty(1+p)^{-4/3}\,dp\right).
$$
由此得 (1)。

最后按[实源变温导数 (1)](source.md#结论)，取 $k=R^{-1}\mathbf e_1$，
$$
      R^{-2}Q_h(k)=\frac{m^2}{m+\rho}+O_\epsilon(R^{-2/3+\epsilon}),
      \qquad |\partial_\beta (R^{-2}Q_h(k))|\le C_\epsilon R^{1+\epsilon}.
$$
对温差 $u>0$ 取 $R=u^{-3/5}$，用 $m\in C^\gamma(J)$ 对 $\gamma<3/4$ 成立，得 (2)。同样用[变向实场下的能量方差 (2)](tilt.md#结论)，在 $\mu_t$ 下读 $V^{-1}\operatorname{Var}_{\mu_t} U$，$U$ 为无向近邻点积和。对实轴两次求导仍只付 $C_\epsilon R^\epsilon$，故
$$
                   |\partial_\beta^2 Q_h(k)|\le C_\epsilon R^{4+\epsilon}.
$$
实轴插值和传给体量用[同一套点源与加倍比较](source.md#传到体极限)，至多四枚点源读能量方差，频率插值时有限图的温度二阶偏导至多多付 $V^2$，增大阶数即可。该式本身仍不足以说明刚度的温度导数有界。
