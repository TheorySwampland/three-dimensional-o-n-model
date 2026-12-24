# 逐频带变温与有序分支的比热

三维最近邻单位球面，任意固定整数 $N\ge2$，$J$ 为有序集内任一紧区间。沿用[变向实场频带](modulate.md)和[真实近邻能量矩](heat.md)。$p(\beta,h)$ 为每点压强，$e=\partial_\beta p$，$M=\partial_h p$，$h=R^{-2}$，$m=M(0+)$。以下为研究推导，待复核。

## 结论

在 $J$ 上，一致有
$$
 \boxed{\begin{aligned}
    |\partial_\beta M(\beta,h)|&\le C_\epsilon R^{19/70+\epsilon},\\
    |e(\beta,h)-e(\beta,0)|&\le C_\epsilon R^{-121/70+\epsilon},\\
    |p_{\beta\beta}(\beta,h)-p_{\beta\beta}(\beta,0)|
                                     &\le C_\epsilon R^{-8/35+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
$\epsilon>0$ 任取。对任意 $0<\gamma<86/105$、$0<\eta<1/2$、$0<\zeta<16/121$，
$$
       \boxed{\qquad
          m\in C^\gamma(J),\quad A,\rho,d\in C^\eta(J),\quad
                                   p(\cdot,0)\in C^{2,\zeta}(J).
           \qquad}                                                  \tag{2}
$$
这里 $A=m^2/\rho$，$d=(N-1)(m/\rho)^{3/2}/(16\pi)$。特别，零场的比热在有序分支内部连续，允许任一有限分量数。最后一项改进了[原有序分支的压强曲率 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/temperature.md#结论)。下面所有温度导数均先在小正场建立，所用区间可稍放大至仍在有序集中的紧区间。

## 刚度的变温

取 $Q_h$ 为正场一根横轴的协方差谱，令 $B_R=R^{-2} Q_h(R^{-1}\mathbf e_1)$。由[横向谱的余项和温度二阶导数](modulate.md#传到体谱和真实变温)，
$$
       |B_R-m^2/(m+\rho)|\le C_\epsilon R^{-2/3+\epsilon},
             \qquad |\partial_\beta^2 B_R|\le C_\epsilon R^{2+\epsilon}.
$$
在相邻两档 $R,2R$ 的差上用二阶差商估计一阶导数，步长 $R^{-4/3}$，再向下求和到固定尺度，得 $|\partial_\beta B_R|\le C_\epsilon R^{2/3+\epsilon}$。对温差 $u>0$ 取 $R=u^{-3/4}$。由[较早的磁化连续模 (2)](source.md#结论)，$m$ 已有严格大于 $1/2$ 的 Hölder 指数，故得到 (2) 的中间三项。

## 每个频带撤场的精度

对边长为二次幂 $n$ 的立方块 $B_n$，记
$$
  S_h(n)=\mu_h|\overline s_{B_n}|^2,\qquad
  F_h(n)=S_h(n)-S_h(2n),\qquad F_h^+(n)=S_h(n)-M(h)^2 .
$$
$h=0$ 用零场定向态。$w_n=W_n-W_{2n}$，$w_n^+=W_n$，$W_n$ 为块平均的 Fourier 乘子模平方。$Q_h^*(k)=m^2/(mh+\rho|k|^2)$，$d\lambda=d^3k/(2\pi)^3$。在 $n\le R$ 时，由[横向谱 (1)](modulate.md#结论)和[纵向块估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md)，
$$
     \left|F_h(n)-(N-1)\int w_n Q_h^*\,d\lambda\right|
                   \le C_\epsilon R^{2/3+\epsilon}n^{-7/3}.          \tag{3}
$$
$F_h^+,w_n^+$ 也同样成立。横向部分用 $\int W_n |k|^{-2/3}d\lambda\le C n^{-7/3}$，在 $|k|=1/n$ 两侧分别用 $W_n\le1$ 和 $\int W_n d\lambda=n^{-3}$。纵向部分是 $O(n^{-2})$，若 $2n>R$ 也可将 $2n$ 块拆小。

对 $R\ge n^{5/4}$ 有以下另一个估计，先限 $R\ge2n$，
$$
          |\partial_h F_h(n)|\le C_\epsilon R^{2/5+\epsilon}\sqrt n,
  \quad
          |F_h(n)-F_0(n)|\le C_\epsilon R^{-8/5+\epsilon}\sqrt n .
                                                                  \tag{4}
$$
在[两个频带的协方差](bias.md#两个频带的协方差)中，将被倾斜的读数取为 $n$ 级，用 $j$ 级频率倾斜。$n<n_1$，$n_1$ 为不超过 $R$ 的最大二次幂。由[实源频带 (5a)](modulate.md#实轴求导)的第二界，配对以外的累积量余项满足
$$
       |B_{jn}|\le C_\epsilon R^{2+\epsilon}\sqrt n /j^2 .
$$
确实 $R^4 V^{-1}\sum_k w_j(k) R^{-1}(1+R|k|)^{-1}\le C R^2/j^2$，末级用 $W_{n_1}$ 仍成立，见[带权和的估计](source.md#实倾斜和能量)。另一方面 $|B_{jn}|\le C\sqrt{jn}$。在 $j=R^{4/5}$ 附近分开按二次幂求和，合计至多 $C_\epsilon R^{2/5+\epsilon}\sqrt n$。配对本身的总和至多 $C n$，用纵横谱均至多 $C/|k|^2$、$w_n(k)\le C\min(1,n^2|k|^2)$ 和 $w_n(0)=0$。由 $n\le R^{4/5}$，该项也足够。用[单频带场微分及有限图比较](bias.md#只把一个频带传到零场)即得 (4) 首式，积分给出次式。

在 $R=n^{5/4}$ 对 $F_h(n)$ 合用 (3)、(4)，传至零场。$\int w_n|Q_h^*-Q_0^*|d\lambda\le C h n$，仍由刚才的 $w_n$ 界得到。于是
$$
       F_0(n)=\frac{(N-1)c_\Box A}n\,(1-1/2)
                                  +O_\epsilon(n^{-3/2+\epsilon}),
  \qquad
       S_0(n)=m^2+\frac{(N-1)c_\Box A}n
                                  +O_\epsilon(n^{-3/2+\epsilon}).    \tag{5}
$$
块常数 $c_\Box$ 和离散积分误差见[前一份零场不变块](bias.md#只把一个频带传到零场)。第二式由第一式求和得到。

## 两种二阶费用

在 $n\le R$ 时有
$$
 \begin{aligned}
     |\partial_\beta^2 F_h(n)|+|\partial_\beta^2 F_h^+(n)|
                    &\le C_\epsilon R^{4+\epsilon}/n^3,\\
     |\partial_\beta^k F_h(n)|
                    &\le C_{k,\epsilon} \sqrt n\, R^{3(k-1)/2+\epsilon}
                                         \quad (k\ge1,\ 2n\le R).
 \end{aligned}                                                      \tag{6}
$$
第一行在有限图用纵横分量的**中心化**谱，各项温度二阶偏导至多 $C_\epsilon R^{4+\epsilon}$，由[实轴上的能量方差](modulate.md#传到体谱和真实变温)对任一纵横分量适用。$W_n$ 的离散归一化和为 $n^{-3}$。第二行用[能量矩与变温差商 (3)](heat.md#变温差商)，其中 $B=2(\mathcal A_n-\mathcal A_{2n})$，由[不变块方差](shell.md#不变块)可取 $b=C\sqrt n$。两行都用[温度差商和加倍比较](source.md#传到体极限)传到体量，读数仅需边长至多 $2R$ 的块和磁化平方。

设 $n\le R\le n^{5/4}$。则
$$
       |\partial_\beta F_h(n)|+|\partial_\beta F_h^+(n)|
                  \le C_\epsilon R^{7/3+\epsilon} n^{-8/3}.           \tag{7}
$$
用 (3) 的值误差和 (6) 首行，温差步长取 $t=R^{-5/3}n^{1/3}$。代理项 $(N-1)\int w_n Q_h^*\,d\lambda$ 在这一步上改变量至多 $C_\eta t^\eta/n$，因为 $m,\rho$ 离开零且有上文的 $\eta<1/2$ 次模。除以 $t$ 后，$C_\eta t^{\eta-1}/n$ 在 $R^{4/5}\le n\le R$ 内被 (7) 控制，按 $\epsilon$ 取 $\eta$ 充分靠近 $1/2$ 即可。另两项均为 (7) 量级。$w_n^+$ 同理。

现在设 $R\ge n^{5/4}$，$R\ge2n$。写 $\Delta_R F(n)=F_{(2R)^{-2}}(n)-F_{R^{-2}}(n)$。由 (4)、(6) 得
$$
      \boxed{\qquad
        |\partial_\beta\Delta_R F(n)|
            \le C_\epsilon R^\epsilon\min\big(
               R^{-1/10}\sqrt n,\ R^{6/5} n^{-5/4}\big).
           \qquad}                                                  \tag{8}
$$
后一项用 (6) 第一行，在相邻两档之差上以值界和温度二阶界的几何平均控制一阶导数。前一项用 (6) 第二行的任意高阶。具体地，固定 $k$，步长 $R^{-3/2-1/(10k)}$，对值作 $k$ 点插值取一阶导数，主项与余项均至多
$$
                  C_{k,\epsilon'}\sqrt n R^{-1/10+1/(10k)+\epsilon'} .
$$
先令 $1/(10k)<\epsilon/2$，再取 $\epsilon'$ 充分小，即得 (8)。

## 求和与真实热响应

对每个足够大的 $n$，由 (7) 在 $R_0=n^{5/4}$ 出发，按 $R_j=2^j R_0$ 向上求 (8)。分界为 $R=n^{35/26}$，得
$$
  |\partial_\beta F_0(n)|+
       \sup_{R\ge n^{5/4}}|\partial_\beta F_{R^{-2}}(n)|
                          \le C_\epsilon n^{19/52+\epsilon}.
                                                                  \tag{9}
$$
这里起始项为 $O_\epsilon(n^{1/4+\epsilon})$。到分界前用第二项，之后用第一项，均以分界附近为主。任意倍比在 $[1,2]$ 间的末段同样适用 (8)。因 (8) 在固定 $n$ 时对 $R$ 可和，零场极限也有连续温度导数。有限多个小 $n$ 从固定小正场出发即可。若 $n^{5/4}\le R\le n^{35/26}$，求和只需到当前 $R$，得到更小的 $C_\epsilon R^{6/5+\epsilon} n^{-5/4}$。

用 $S_0(1)=1$，可写 $m^2=1-\sum_n F_0(n)$，长尺度的和由 (5) 控制。温差 $u$ 下，按 $n_*=u^{-1/(3/2+19/52)}$ 附近分开。短尺度对 (9) 积分，长尺度在 (5) 中对首项用 $A\in C^\eta$。总差至多
$$
        C_{\eta,\epsilon}\left(
           u n_*^{19/52+\epsilon}+u^\eta/n_*+n_*^{-3/2+\epsilon}
                            \right).
$$
这里给出 $\gamma<78/97$。为得到 (2) 所列更强的指数，还要同时使用相邻场的温度差和值界。

对 $n$ 足够大从 $R_0=n^{5/4}$ 出发。如上分解 $F_0(n)$ 成起始项及全部 $\Delta_{R_j} F(n)$。对起始项，温差至多 $C_\epsilon u n^{1/4+\epsilon}$，也至多 $C_{\eta,\epsilon}(u^\eta/n+n^{-3/2+\epsilon})$，用 (4)、(5)。在 $n=u^{-4/7}$ 两侧求和至多 $C_\epsilon u^{6/7-\epsilon}$，取 $\eta$ 充分靠近 $1/2$。对相邻场项，按 (4)、(8)，每项温差至多
$$
     C_\epsilon R^\epsilon \min\left(
                R^{-8/5} n^{1/2},\ u R^{-1/10} n^{1/2},
                              \ u R^{6/5} n^{-5/4}\right).
$$
三项按权重 $a,b,c$ 取几何平均，$b=1-a-c$，得
$$
          C_\epsilon u^{1-a}
                R^{\epsilon-1/10-3a/2+13c/10}
                    n^{1/2-7c/4}.
$$
在 $a=19/105$、$c=2/7$ 时，$R$ 和 $n$ 的幂除去 $\epsilon$ 均为零。对任何 $\gamma<86/105$，先将 $a$ 稍提高到仍小于 $1-\gamma$，再将 $c$ 稍提高并取 $\epsilon$ 充分小，使两个幂都严格负。按二次幂对 $R,n$ 求和即得 $m^2\in C^\gamma(J)$，因 $m$ 严格离开零，这证明了 (2) 首项。

对固定正场，用 $n_1\asymp R$ 为不超过 $R$ 的最大二次幂，
$$
           M(h)^2=1-\sum_{n<n_1}F_h(n)-F_h^+(n_1).
$$
在 $n\le R^{26/35}$ 时对 (9) 求和。$R^{26/35}\le n\le R^{4/5}$ 时用 (9) 后的截段界，$R^{4/5}\le n\le n_1$ 时用 (7)。这三部分的温度导数依次至多
$$
            C_\epsilon R^\epsilon\big(
                R^{19/70}+R^{19/70}+R^{1/5}\big) .
$$
从而得 (1) 首式。由正场下的 $\partial_h e=\partial_\beta M$ 向零场积分得第二式，零场极限用[压强温度可微性](../../../ising-to-o-n/work/continuity/sphere.md)。混合偏导的交换可先在有限图作，固定正场区间内用加倍比较与任意固定阶差商即可。

## 有序区的比热

$e(\beta,h)$ 本身是每点能量。由[变温差商 (3)](heat.md#变温差商)，
$$
              |\partial_\beta^k e(\beta,h)|
                       \le C_{k,\epsilon} R^{3(k-1)/2+\epsilon}
                                                  \qquad(k\ge1).
$$
对 $e(\beta,h)-e(\beta,h/4)$，值由 (1) 第二式控制。用步长 $R^{-3/2-(8/35)/k}$ 的 $k$ 点差商，与 (8) 同理，取 $k$ 充分大得
$$
           |\partial_\beta(e(\beta,h)-e(\beta,h/4))|
                                \le C_\epsilon R^{-8/35+\epsilon}.
$$
向小场求和，函数及导数均在 $J$ 上一致收敛，故 $p(\cdot,0)$ 有连续二阶导数，且 (1) 末式成立。再取 $k=2$ 的正场界，在温差 $u$ 下取 $R=u^{-70/121}$，得 $p_{\beta\beta}(\cdot,0)\in C^\zeta$ 对 $\zeta<16/121$ 成立。

在[开链终止率](ratio.md#终止率的实际变温)中，这也给出 $\alpha=m/(6\beta b)\in C^\gamma$ 对 $\gamma<86/105$ 成立。这里 $b$ 为最近邻二阶球谐。所有结论只在有序紧区间取得，尚未给出能延到假设中有限右端的一致常数或热导数的单侧符号。
