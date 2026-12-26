# 从单盒恢复返回两道硬边界的传递指数

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。假设[全格距非零磁极限 W](../normalization.md)与[标准柱曲率有界 H](../../os/vector/twist.md)。沿用[内外接线的记号](../smoothing/ladder.md)，$W_j(s,R)$ 为 $Q_s$ 与 $\partial Q_R$ 各接成一个自由角后的相对角第 $j$ 谐波。写
$$
 \lambda_j=\sup\{\eta:\ \sup_{1\le s<R}(R/s)^\eta W_j(s,R)<\infty\},
 \quad a_r^2=E[z_0\bar z_{re_1}],\quad b_r^2=E[z_0^2\bar z_{re_1}^2],
 \quad h=\Delta,\quad d=D_2 .
$$
由[严格端点](../endpoint/coincidence.md)和[二荷单位](../pole/harmonic.md)，$1<2h<d<3/2$，$a,b$ 正规变化指数分别为 $-h,-d$。

有以下单向推论。
$$
 \boxed{\quad
 \text{单盒 (P)}\quad\Longrightarrow\quad\lambda_2=d
 \quad\Longrightarrow\quad \lambda_2>2h
 \quad\Longrightarrow\quad
 W_1(s,R)\asymp a_R/a_s\quad(1\le s<R).
 \quad}                                                            \tag{1}
$$
第一步更有对任意**固定** $L\ge 1024$ 的无损上界
$$
      \limsup_{s\to\infty}W_2(s,\lfloor Ls\rfloor)\le C L^{-d},     \tag{2}
$$
常数独立于 $L$。末步的普通角谐波上界对全部整数半径同时成立，不必另付小半径或倍率的次幂。按[固定强度回推](../tilt/iterate.md)与[正场压强的柱上界](../surface/warm.md)，在 W 下可用[一只自由环上的正场压强检验](../winding/replace.md)同时给出 H 与 (P)。下面从 $\lambda_2>2h$ 出发的推导不使用 (P)、正场检验或共形。

## 一份有界的端角密度

固定 $R=\lfloor Ls\rfloor$，用 $A=Q_s$，$B=\partial Q_R$，$I=\partial Q_{2s}$，$J=\partial Q_{\lfloor R/2\rfloor}$。对 $C=A,B$ 依次取 $D_C=I,J$。将 $C$ 上每个角固定为同一个 $\theta$，以积 Haar 为参考，令
$$
   H_C(\theta)=
   \frac{p(C=\theta\mid D_C)}{p(C=\theta)},\qquad
   U_{C,j}=\int e^{ij\theta}H_C(\theta)\frac{d\theta}{2\pi}.
$$
用真零场的密度，不先把 $C$ 锁成一枚自由角。由[全对齐比较 (5)](../../ising-ii/annulus/twist.md#给定分隔界面)，$H_C(\theta)$ 至多为上下两组角全对齐时的联合密度比。两组间有相应半径的固定比例间隙，故按[同向压强](../../os/vector/twist.md)及[分片](../../lee/series.md#串联与分片)有
$$
              0\le H_C(\theta)\le C_*,\qquad E H_C(\theta)=1 .
$$
对外端亦可在大自由盒中先给内侧的 $J$，再送穷竭。$U_{C,2}$ 对内部共同反号为偶，均值为零。

由原格分隔，$E[H_A(\theta)H_B(\varphi)]$ 就是两处指定角的联合密度比。将两处各自按共同转角积分归一，恰为两端分别接线的相对角概率。所以
$$
          W_j(s,R)=
          \frac{E[U_{A,j}\overline{U_{B,j}}]}
               {E[U_{A,0}U_{B,0}]},\qquad
                      E[U_{A,0}U_{B,0}]\ge1 .                       \tag{3}
$$
下界由 Ginibre。确实对相对本端根角的各个角差用带非负 Fourier 系数的积 Fejér 核，再用两端余弦词的正关联，最后送核阶数到无穷。

## 先锁住倍率

由[单盒恢复 (P)](../entropy/grid.md)和[完整闭合壳](../entropy/close.md)，在格距 $1/s$ 下，可对半径 $3,L/3$ 的真内外表使用[分离密度的强一阶收敛](../pressure/kernel.md#结论)。两端各自与磁极限耦合，耦合之间独立。沿任一子列再取子列，使 $U_{A,2},U_{B,2}$ 在各自磁记录上的条件平均分别弱星收敛到 $F,G$。它们的上界为 $C_*$，均值为零。可在每份耦合中同时对原格角和磁场作一次公平共同反号，使两端条件平均及极限仍为偶。

把 (3) 分子写成独立耦合下的两端乘积乘真联合密度。密度可在 $L^1$ 中换成极限密度，此后先用有限个有界乘积函数逼近它，再逐侧用弱星极限。所以分子趋于 $E[F\bar G]$，此处已回到一份磁场。用[半周偶部的 $D_2$ 界 (5)](../witten/even.md)得到
$$
                        |E[F\bar G]|\le C L^{-d}.
$$
可把立方体嵌入欧氏球，倍率为常数倍的 $L$。对不足该估计起始倍率的有界区间用平凡上界。由 (3) 得 (2)。

任取 $0<\eta<d$，先取整数 $L$ 使 $C L^{-d}< L^{-\eta}$，再选起始半径。对所有大于起始半径的 $s$，由[共同转角传递 (3)](../wire.md#两张角表的共同转角)，在 $s,Ls,\ldots,L^m s\le R$ 处切分，末段只用一，就得 $W_2(s,R)\le L^\eta(s/R)^\eta$，其中 $m$ 取到最大。若 $s$ 更小，先跨到起始半径，调整一次常数。故 $\lambda_2\ge d$。反向由[两荷的下界 (1)](../channel/mesoscopic.md#接线的二次谐波)及 $b_R$ 正规变化即得。

## 两个固定间隔的吸收

只假设 $\lambda_2>2h$。由[相邻阶约束 (1)](../smoothing/ladder.md)有 $\lambda_1=h$。以下从接近 $h$ 的任意小损失出发，收回精确的 $a_R/a_s$。

取大整数 $L$，令 $r=Ls,\ t=Lr,\ R\ge128t$，并写
$$
        V_j(x,y)=W_j(4x,\lfloor y/4\rfloor),\quad
        H_1(s,R)=\frac{a_s}{a_R}W_1(s,R),\quad
        H_*(M)=\sup_{1\le y/x\le M} H_1(x,y)
$$
其中只取整数 $1\le x<y$，空集时取零。每个 $H_*(M)$ 由固定倍率比较有限。

在[硬端与两枚普通腿 (2)–(4)](../smoothing/ladder.md#在同一张图用两枚普通荷)中取 $k=1$，保留从 $t$ 或 $r$ 到 $R$ 的未估计因子，得
$$
 W_1(s,R)\lesssim
     \frac{a_R}{a_t}V_1(s,t)
   + \frac{a_r}{a_t} V_1(s,r)^2 V_1(r,R)V_1(s,t)
   + \frac{a_r}{a_t} V_1(s,r)V_2(r,t)V_1(t,R).                      \tag{4}
$$

取 $\zeta\in(2h,\lambda_2)$，固定 $\epsilon>0$ 足够小。$V_1(x,y)\lesssim_\epsilon (x/y)^{h-\epsilon}$，$V_2(x,y)\lesssim_\zeta (x/y)^\zeta$。对 $x=r,t$ 则用
$$
        V_1(x,R)\le C(a_R/a_x)H_*(R/r).
$$
以 $a_s/a_R$ 乘 (4)，由正规变化 $a_x/a_y\lesssim_\epsilon (y/x)^{h+\epsilon}$，逐项得到
$$
 H_1(s,R)
    \le C_{\epsilon,\zeta}
       \left[L^{4\epsilon}
         +\left(L^{-2h+6\epsilon}
                        + L^{2h-\zeta+4\epsilon}\right) H_*(R/r)\right].
$$
后两个指数同时为负。固定 $L$ 使 $H_*$ 的系数小于 $1/2$，小于 $128L^2$ 的倍率用固定倍率比较，得到
$$
                     H_*(M)\le C_L+\tfrac12 H_*(M)
$$
对每个有限 $M$ 成立。这就给出所求一致上界。下界仍用[接线下界 (1)](../channel/mesoscopic.md#接线的二次谐波)。

由[相对角曲率](../../lee/series.md#串联与分片)可将 (1) 的末项换成曲率的同阶界，只须限于 $R\ge 8s$。确实大倍率时 $W_1\le1/2$，余下固定倍率由 H 分片即可。

这只比较两个指定硬端的普通谐波。它没有给出任意弱外图的[命中转时间](../fractal/diagonal.md#命中与时间)，也没有把 (2) 改成所有半径上 $Cb_R/b_s$ 的无损上界。
