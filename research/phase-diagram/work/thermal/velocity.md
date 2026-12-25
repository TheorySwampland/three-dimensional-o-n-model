# 含一份真实近邻能量的变场累积量

沿用[均值方向微分](motion.md)和[平滑频带](packet.md)的三维模型，$N\ge2$，$\beta$ 在有序集内任意紧区间 $J$，$h=R^{-2}$，取 $R$ 充分大。使用平滑乘子 $W_n,D_n,A_n$，每份 $X_n$ 都扣去**当前**场的均值。以下为研究推导，待复核。

## 结论

取表 $\mathcal I=(U,X_{n_1},\ldots,X_{n_{r-1}})$，$r\ge2$，$n_i\le R$。记
$$
    F_{\mathcal I}(H)=V^{-1}\kappa_H(\mathcal I),\qquad
                      d_r=3(r-2)/2 .
$$
在齐次场上读出的场导数及每点体量按[体量规则](motion.md#体量与插值规则)理解，$(F_{\mathcal I})_j$ 指 $j$ 枚场波各微分一次，$j=0$ 指原量。给定 $0<b<3/2$，取 $\delta>0$ 充分小。有 $R|k_l|\le c R^\delta$ 时的一致界
$$
 \boxed{\begin{aligned}
    R^{-d_r}|(F_{\mathcal I})_j|
        &\le C_{r,j}R^{-b}
                  && (r\ge3,\ j\ge0\ \text{或}\ r=2,\ j\ge1),\\
    R^{-d_r}|(\mathcal V F_{\mathcal I})_j|
        &\le C_{r,j}R^{-b} &&(r\ge2,\ j\ge0),\\
    |F_{U,X_n}|&\le C n^{-b},\qquad
    |F_{U,X_n}(h)-F_{U,X_n}(0+)|\le C R^{-b}.
 \end{aligned}}                                                     \tag{1}
$$
末行只指齐次场。常数可依赖于 $J,N,b,c,\delta$。另外
$$
       \left|\left(\frac{\mu_H U}V\right)_j\right|
                       \le C_{j,\epsilon}R^{-2+\epsilon},\qquad j\ge1.
                                                                    \tag{2}
$$
此处 $U$ 是每条普通近邻边计一次的完整点积和。本页只需两轮估计，第一轮先取 $b<1$。全程允许 $\delta$ 取任意更小的正数。

## 加一枚或两枚自旋

所有矩估计先在 $L\asymp R^{1+\eta}$ 的二次幂周期盒中证明，$\eta>0$ 可按阶数和所需的任意小幂损失缩小。记 $\mathcal A$ 为一张非空表，或只含平滑 $X_n$，或还含一份 $U$。记 $d=|\mathcal A|$。对任意两枚单腿
$$
      S=\sum_x e^{\mathrm i k\cdot x} b_1\cdot s_x,\qquad
      S'=\sum_x e^{\mathrm i k'\cdot x} b_2\cdot s_x ,
$$
定义
$$
  C_{\mathcal A}=V^{-d/2}\kappa(\mathcal A),\qquad
  P_{\mathcal A}(S)=V^{-(d+1)/2}\kappa(\mathcal A,S),\qquad
  Q_{\mathcal A}(S,S')=V^{-(d+2)/2}\kappa(\mathcal A,S,S').
$$
此处 $C_{\mathcal A}$ 在二阶以上与 $R^{-d_d}F_{\mathcal A}$ 相差至多 $R^{C_d\eta}$ 的归一化倍数，$d_d=3(d-2)/2$。所有量均允许实场波倾斜，再在零处取任意固定阶的场导数，记号如下表。场波和额外单腿的频率满足上述限制，$c$ 可放大固定倍。每条估计允许再乘 $C_\epsilon R^\epsilon$。

| 表 | $\lvert (C_{\mathcal A})_j\rvert$，$j\ge1$ | $\lvert (P_{\mathcal A})_j\rvert$，$j\ge0$ | $\lvert (Q_{\mathcal A})_j\rvert$，$j\ge0$ |
| --- | --- | --- | --- |
| 仅 $X$，两轮 | $1$ | $R^{1/2}$ | 不用 |
| 含 $U$，第一轮 | $1$ | $R^{1/2}$ | $R$ |
| 含 $U$，第二轮 | $R^{-1/2}$ | $1$ | $R^{1/2}$ |

首列前两行：$d\ge2$ 时由[平滑频带矩 (3)](packet.md#频带的矩)在真实倾斜上用 Hölder 再作实轴插值，$d=1$ 时由[第一轮变场 (1)](packet.md#光滑截断与主要估计)。同一矩界给 $d\ge2$ 时 $|C_{\mathcal A}|\le C_\epsilon R^\epsilon$。首列末行只在已经证明 $b>1/2$ 的 (1) 和 (2) 后才用。这些体量估计传回有限盒也用同一[体量规则](motion.md#体量与插值规则)。

给一枚场导数 $D$，相应单腿为 $S$。由显式读数求导，
$$
      D C_{\mathcal A}
          = h\sqrt V P_{\mathcal A}(S)
            -\sum_{n\in\mathcal A}
                P_{\mathcal A\setminus n}(S(A_n D a)).               \tag{3}
$$
这里 $n$ 只遍历带编号的 $X_n$；$S(v)=\sum_x v_x\cdot s_x$。若唯一读数是 $X_n$，规定求和项为零，因为显式微分留下中心化单腿。其它场导数打到 $A_n D a$ 后，在齐次点只给一枚单频率单腿，系数至多 $C_\epsilon R^{-1/2+\epsilon}$。事实上[均值的频率界 (3)](motion.md#体量与插值规则)和 $D_n$ 的支撑给出
$$
     |A_n(k_I) a_I|
         \le C_\epsilon R^\epsilon n^{-1/2}\min(1,n/R)
                 \le C_\epsilon R^{-1/2+\epsilon}.
$$
用 $h\sqrt V\ge c R^{-1/2}$，按表长归纳即得第二列。再对 $P_{\mathcal A}(S)$ 增加一枚场导数，保留 $S$ 不动，(3) 变成 $P$ 与 $Q$ 的相同递推。只对含 $U$ 的表做，去掉任意多枚 $X$ 后始终还含 $U$。因此没有单独微分一枚 $X$ 留下两枚均值导数的情形。得到末列。

较短表上的频率只是固定多个已用频率的和，全部上界仍适用。这里必须保留 $R^{-1/2+\epsilon}$ 的增益，否则每次去掉一枚 $X$ 都会损失依赖 $\delta$ 的固定幂。

## 取出一份大块

以 $\sigma=0,1/2$ 分别标记第一轮和第二轮。若表 $\mathcal A$ 含 $U$，在其后插入 $H_l^\circ$，$R^{1-\delta}/2\le l\le R$，有
$$
 \boxed{\qquad
     \left|\left(V^{-(d+1)/2}
                 \kappa(\mathcal A,H_l^\circ)\right)_j\right|
             \le C_\epsilon R^{5/2-\sigma+\epsilon} l^{-3}.
 \qquad}                                                            \tag{4}
$$
把 $W_l$ 换成 $D_l$ 完全相同。写 $H_l^\circ$ 为两枚互反频率的中心化单腿乘积，系数 $W_l(k)/(2V)$，再对频率和轴求和。按累积量乘积公式，两枚单腿在同一组时，每一项去掉 Fourier 系数后为 $\sqrt V Q_{\mathcal A}$。分成两组时每项为 $\sqrt V P_{\mathcal A_1}P_{\mathcal A_2}$，两组都非空，且必有一组含 $U$。该分解在任意倾斜场都成立，已出现于连接函数中的单腿可以去掉中心化。因此取参数导数后仍由上表每项支付至多 $C_\epsilon\sqrt V R^{1-\sigma+\epsilon}$。由乘子支撑，新增单腿也在允许的频率范围内，$V^{-1}\sum W_l\le C l^{-3}$ 即得 (4)。

特别若 $\mathcal I$ 内有任一个 $n\ge R^{1-\delta}$，取出该份 $X_n$，得
$$
       R^{-d_r}|(F_{\mathcal I})_j|
            \le C_\epsilon R^{-1-\sigma+7\delta/2+\epsilon}.
                                                                    \tag{5}
$$
这里包括 $r=2,\ j=0$。在给定的轮次中，(4)、(5) 只使用上一节三列的起始界。

## 场微分与下一阶

取 $l$ 为不超过 $R^{1-\delta}$ 的最大二次幂。对 $r\ge2$ 用[单位长度微分 (2)](motion.md#单位长度给出的微分)并拆开[平方恒等式 (5)](packet.md#第一轮场微分)，在有限图上精确地有
$$
 \begin{aligned}
  \mathcal V C_{\mathcal I}={}&
   -h\sqrt V\left[
        V^{-(r+1)/2}\kappa(\mathcal I,H_l^\circ)
                  +\sum_{n<l}\sqrt n\, C_{\mathcal I,X_n}\right]\\
    &-\sum_{n\in\mathcal I} P_{\mathcal I\setminus n}
                                            (S(A_n\mathcal V a)).
 \end{aligned}                                                      \tag{6}
$$
第一行的频带和遍历二次幂，第二行只遍历已有的 $X$。第二行在所有场波参数为零时消失，取任何固定阶导数后，$A_n\mathcal V a$ 的非零系数至多 $C_\epsilon R^{-3/2+\delta/2+\epsilon}$。确实由[均值方向自身 (2)](packet.md#光滑截断与主要估计)，$\mathcal V a$ 各阶幅度至多 $C_\epsilon R^{-1+\epsilon}$；乘子非零要求 $n\ge c' R^{1-\delta}$。因此最后一行由第二列至多支付 $C_\epsilon R^{-1-\sigma+\delta/2+\epsilon}$。

对第一行用 (4)，传给体量，在下一阶项保留每点归一化，得到
$$
  R^{-d_r}|(\mathcal V F_{\mathcal I})_j|
       \le C_\epsilon R^{-1-\sigma+3\delta+\epsilon}
          +R^{-1/2}\sum_{n<l}\sqrt n\,
                 R^{-d_{r+1}} |(F_{\mathcal I,X_n})_j| .             \tag{7}
$$
后一项的系数正好为 $h R^{d_{r+1}-d_r}$，每个标号的频率仍为原来的频率。因此可直接在体量中迭代。估计 (5)、(7) 在任意固定 $c$ 下的格频率证明均可传到所需连续频率，见[频率插值](motion.md#体量与插值规则)。

设这一轮目标 $b<1+\sigma-7\delta/2$。起始时，所有 $r\ge3$ 的 $R^{-d_r}|(F_{\mathcal I})_j|$ 可用 $C_{r,j,\epsilon}R^\epsilon$，包括 $j=0$。若已有指数 $b_0$，则由 (7) 可把 $\mathcal V F_{\mathcal I}$ 的指数改为 $b_1=\min(b,b_0+\delta/2)$，因为 $R^{-1/2}\sum_{n<l}\sqrt n\le C R^{-\delta/2}$。由 (5) 及[频率传递](motion.md#频率小的时候减去零频)的 $d=d_r\ge3/2$ 情形，相同的 $b_1$ 回到 $F_{\mathcal I}$。具体地从 $R_0=\max(R_{\min},(\max n_i)^{1/(1-\delta)})$ 起用传递，$R<R_0$ 时直接有 (5)。这里若各次传播有任意小的损失，可起初取稍大的目标指数，或每轮只增加 $\delta/3$。有限次后得 (1) 的 $r\ge3$ 部分。每次用到的更长表和更高场微分阶数都是有限的。

再由 (7) 得 $r=2$ 的 $\mathcal V F_{\mathcal I}$ 界。对 $j\ge1$ 直接用[频率传递](motion.md#频率小的时候减去零频)中 $d=0$ 的版本和 (5)，用到场与均值共同旋转不改中心化的 $X_n$。对 $j=0$ 以 $M h\partial_h F_{\mathcal I}$ 解释 $\mathcal V F_{\mathcal I}$，得撤场误差，再从 $R=n$ 的 (5) 起步得到 $n^{-b}$。因此第一轮得到任意 $b<1$。

## 第二轮所需的能量起始界

先用第一轮 $b>1/2$。给 $\Phi=U$ 只留这一枚读数，(6) 除以 $\sqrt V$ 后最后一行没有项，因此对任意 $j\ge0$，
$$
   \left|\left(\mathcal V\frac{\mu_H U}V\right)_j\right|
      \le C_\epsilon h R^{5/2+\epsilon} l^{-3}
                   + h\sum_{n<l}\sqrt n\, |(F_{U,X_n})_j| .
$$
首项用 (4)，可令 $\delta<1/6$，故不超过 $C h$。第二项中 $j=0$ 用 (1) 的 $n^{-b}$，$j\ge1$ 用 $R^{-b}$，两种情况同样不超过 $C h$。应用[频率传递](motion.md#频率小的时候减去零频)的 $d=0$ 情形，目标取任意小于二的数，得 (2)。这就给出第二轮所需的全部起始估计。沿 (3) 到 (7) 重做，$\sigma=1/2$，于是得到任意 $b<3/2$ 的 (1)。

## 磁化的温度导数

在齐次场上有一个直接的加强。记 $M=M(\beta,h)$，$m=M(\beta,0+)$，则
$$
         \boxed{\qquad
          |\partial_\beta M-m'(\beta)|
                            \le C_\epsilon R^{-1+\epsilon}.
          \qquad}                                                   \tag{8}
$$
事实上，(6) 的单能量版本给
$$
     M\partial_\beta M
             =-\frac1V\kappa(U,H_l^\circ)-\sum_{n<l}\sqrt n\, F_{U,X_n}.
$$
首项由第二轮 (4) 至多为 $C_\epsilon R^{2+\epsilon}l^{-3}$。用 (1) 末行替换每档到撤场值，再补至无穷，代价至多 $C_b R^{1/2-b}+C_b l^{1/2-b}$。取 $b$ 充分近 $3/2$，$\delta$ 足够小，右侧即收敛到一份只读温度的和，误差 $C_\epsilon R^{-1+\epsilon}$。该极限等于 $m m'$ 由[磁化温度可微 (2)](derivative.md#结论)。最后用 $M=m+O(R^{-1})$ 及 $m$ 一致离零。
