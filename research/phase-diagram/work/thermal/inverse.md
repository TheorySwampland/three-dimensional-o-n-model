# 整个基本盒上的横向倒数

沿用[同频角流余项](residual.md)，三维最近邻单位球面、有限整数 $N\ge2$、有序紧区间 $J$。本页使用[实倾斜下任意频率的涨落](wave.md)，将该文 (1) 中的 $w^2$ 和频率限制同时去掉。以下为研究推导，待复核。

## 结论

令 $R=h^{-1/2}$，$s^2=4\sum_{i=1}^3\sin^2(k_i/2)$，
$$
       B_h(k)=\frac{M^2/Q_h(k)-hM}{s^2},\qquad B_h(0)=\rho(h),
       \qquad Q_h^*(k)=\frac{m^2}{mh+\rho|k|^2}.
$$
在整个基本盒 $[-\pi,\pi]^3$，对每个 $0<b<1$ 和每个 $\epsilon>0$ 一致有
$$
      \boxed{\begin{aligned}
          h|\partial_h B_h(k)|&\le C_b R^{-b},&
             |\partial_\beta B_h(k)|&\le C_\epsilon R^{1/2+\epsilon},\\
          |B_h(k)-\rho|&\le C_b(R^{-1}+|k|)^b,&
             |\partial_\beta Q_h(k)|&\le C_\epsilon R^{1/2+\epsilon} P(k),\\
          |Q_h(k)-Q_h^*(k)|&\le C_b (R^{-1}+|k|)^{b-2},&
            \int|Q_h^2-(Q_h^*)^2|\,d\lambda
                                     &\le C_\epsilon R^\epsilon .
      \end{aligned}}                                                 \tag{1}
$$
$P(k)=R^2/(1+R|k|)^2$，$d\lambda=d^3k/(2\pi)^3$。特别，$B_h$ 一致趋于零场的连续乘子 $B_0$，$B_0(0)=\rho$，在原点外 $B_0(k)=m^2/(s^2 Q_0(k))$，取零场横向谱的连续代表。

## 用本阶的场导数控制显式系数

仍写 $F(k)=J(k)-u(k)Y(k)$，$u(k)=sB_h(k)/M$。除非专门说明，沿用[两枚角流的混合累积量](residual.md#两枚角流的混合累积量)的表和归一化。给出需要替换的步骤。

* 由 $|u(k)|\le C s$ 及[任意频率的涨落 (1)](wave.md#结论)，单频率实倾斜 $\mu_t$ 下 $\|[F(k)]_t\|_q\le C_{q,\epsilon}\sqrt V R^\epsilon$，因为 $s\sqrt{P(k)}\le C$。于是两枚流的实轴估计中不再有 $w^2$，原文 (5) 中也不再有 $w$。对 (5) 还可直接用原场下的矩。记 $\mathcal I$ 含 $d$ 个 $U,X_n$ 标签，则
$$
   V^{-(d+2)/2}|\kappa(F,\mathcal I,Y(-k))|
       \le C_{d,\epsilon} R^\epsilon \min(R^{1/2},\sqrt{P(k)}).
                                                                  \tag{2}
$$
  后一项用 $Y$ 的二阶及其余标签的高阶。空表用同频正交性给零。
* 从而[大块平方 (10)](cascade.md#大块与场微分)的估计只要 $C_{r,\epsilon} R^{5/2+\epsilon} l^{-3}$，在分拆项用 (2) 的 $R^{1/2}$ 项。对于 $r\ge3$ 含一份足够大 $X_n$ 的表，仍有 $C_{r,\epsilon}R^{5/2+\epsilon} n^{-7/2}$ 的直接界。频率从有限图到体量的插值按[原文的细节](residual.md#频率比较的细节)，$Q$ 的双侧比较和高阶插值在全部基本盒都适用，基本盒的边界只需单侧插值。
* 真实场微分时，设对所有固定 $r\ge3$ 已有 $|C_h(\mathcal J)|\le C_r R^{-b_0}$。初始可取 $b_0=-\epsilon$。令 $a<1$ 充分靠近一，$b<(7a-5)/2$，$b_1=\min(b,b_0+(1-a)/2)$。**先只对 $r=2$ 使用**[场微分 (13)](cascade.md#从下一阶回到本阶)，取 $l\asymp R^a$。因为此时显式导数项为零，得
$$
          h|\partial_h B_h(k)|\le C R^{-b_1},
$$
  其中接触项的 $h$ 导数乘 $h$ 为 $O(R^{-1})$。故 $h|\partial_h u(k)|\le C s R^{-b_1}$，不需要对 $1/s$ 作估计。
* 现在对 $r\ge3$ 取场导数，显式项用刚得到的系数界和 (2) 的 $\sqrt P$ 项，在原文 (6) 第二行的归一化下只付 $C_{r,\epsilon}R^{-b_1+\epsilon}$。所以同一轮积分后，对每个 $r\ge3$ 得 $|C_h(\mathcal J)|\le C_r R^{-b_1+\epsilon}$，包括全部频率。选 $\epsilon<(1-a)/4$，在达到 $b$ 之前每轮至少提高 $(1-a)/4$ 或直接达到 $b-\epsilon$。最终指数可任意靠近一。此处只用上一轮的三阶界控制二阶导数，再用本轮的二阶导数控制本轮的显式项，没有预先使用待证的高阶改善。

由此得到[原角流累积量 (6)](residual.md#两枚角流的混合累积量)在所有频率的版本，右边没有 $w^2$。特别对温度求导时另添一枚 $U$，显式 $\partial_\beta u$ 仍由正交性消失，得到 (1) 第一行。

## 刚度和横向谱

当 $R|k|\le1$ 时，由[原低频比较](residual.md#刚度和横向谱)已有 $|B_h(k)-\rho|\le C_b R^{-b}$。当 $R|k|>1$ 且 $|k|$ 充分小时，从场 $|k|^2$ 出发，按 (1) 第一行的场导数向小场积分，得 $C_b|k|^b$。较大频率用 $B_h$ 有界。第一行也给出 $B_0$ 的一致极限，原点以外由横向谱的零场极限识别，或在固定离零紧集上用 $Q_h$ 的双侧界和局部收敛识别。

再用 $Q_h=M^2/(hM+s^2 B_h)$，分母至少 $c/P(k)$。由[磁化的热导数](derivative.md#结论)及 $s^2=|k|^2+O(|k|^4)$ 得 $\partial_\beta Q_h$ 及谱误差的界。最后 $Q_h+Q_h^*\le C P$。在 $|k|=1/R$ 两侧积分，平方差绝对积分至多 $C_b R^{1-b}$，即得 (1)。
