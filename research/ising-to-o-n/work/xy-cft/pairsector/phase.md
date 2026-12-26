# 高低两权相差较大时的相位估计

**条件推导，待复核。** 同[两磁腿的应力投影](endpoint.md)。取 $M,N$ 为不小于一的二幂，记
$$
 R(M,N)=\{(h,k): M\le 2h<2M,\ N\le 2k<2N\}.
$$
选择 $\tau=1$。若 $B=0$，可按本场另选一个 $1<\tau<q$。后一个严格不等式将在[两条割线](cut.md)消去对数。对 $M\ge N$，
$$
 \boxed{\quad
 \sum_{R(M,N)} |c_{hk}|\,|\sin\pi(k-\Delta)|
        \le C e_{MN}(MN)^\Delta
                         \min\{1,(N^3/M)^{\tau/2}\},\qquad
                \sum_{M,N} e_{MN}^2<\infty .
         \quad}                                                     \tag{1}
$$
$M<N$ 时交换 $M,N$。两权差为偶整数，故正弦也可用另一权。这里及[另一份平面表示](../pairball/plane.md#一个混合核)中的 $c$ 仅差整体符号。对该文的 $T(e,\bar e)$ 同样有 (1)。

## 交叉正积分

按[四分之一圆和式 (3)–(5)](../stress/contour.md#在交叉通道计正权)，有
$$
                I(\rho)\le C_\tau \rho^\tau,\qquad 0<\rho\le1/2 .
$$
确实只须保留单态中 $m=2$ 的正项，其幂为 $d-2\ge1$。若 $B=0$，等号处没有质量，由[端点及后裔](../stress/regge.md#端点上的全部可见谱)即知。有界带内有限维，故可取某个严格大于一的 $\tau<q$，常数用一次 $\rho=1/2$ 的绝对收敛控制。

令 $\mu,\nu$ 为该处单态及交叉测度，则 $\mu\le 2\nu$。因为前者取两份同色点对的平均后平方，后者取包含不同颜色在内的四份平方平均，这一比较在每个联合谱投影上成立。设 $M\ge2N$，取 $\rho=N/M$，并把正积分中的变量限制在
$$
                           \frac1{8 N^2}<t<\frac1{4 N^2}.
$$
在 $R(M,N)$ 的各初级上，保留 $0\le i\le M,\ 0\le j\le N$ 的两份偶数升带。谱点为 $(h+2i,k+2j)$，正积分的相位恰为 $2\sin^2\pi(k-\Delta)$。因 $h_*(u)=((1-\sqrt u)/(1+\sqrt u))^2$，
$$
  h_*(\rho^2t)^{h+2i} h_*(t)^{k+2j}\ge c>0
$$
在所选区间上统一成立。其余前因子至少 $c(MN)^{-q}$。由[两方向升带和](../pairball/plane.md#变成指数和)每个初级得到至少 $c\lambda_{hk}\sqrt{hk}$ 的原始质量。于是
$$
 \sum_{R(M,N)}\lambda_{hk}\sqrt{hk}\sin^2\pi(k-\Delta)
              \le C_\tau (MN)^q N^2 (N/M)^\tau .                    \tag{2}
$$
这其实比使用 $N^3/M$ 再取 $\tau$ 次幂稍强，因 $\tau\ge1$。取
$$
       e_{MN}^2=\sum_{R(M,N)} |c_{hk}|^2/
                                   (\lambda_{hk}N(h)N(k)).
$$
右边的 $N(h)$ 是[权的 Gamma 比](plane.md#盘到半平面)。平方和有限及 $N(h)\lesssim\sqrt h$，配合 (2) 与去掉相位后的[原始质量界 (9)](../pairball/plane.md#变成指数和)，正给 (1)，也处理了 $M=N$。

## 同时计所有较小的频率

以下积分需使用 (2) 留下的 $N^2$，不再改写为 $N^{2\tau}$。若 $X\ge Y\ge1$，以 $(1+h/X+k/Y)^j\exp(-c h/X-c k/Y)$ 为权，对左端作全部频率之和，有
$$
  o_{c,j}\left((XY)^\Delta
                   \min\{1,Y(Y/X)^{\tau/2}\}\right)
                                  \qquad(X+Y\to\infty).           \tag{3}
$$
因为将块界按 $M,N$ 求和时，不取增益给两个正幂 $\Delta$，取增益给两个正幂 $\Delta-\tau/2,\ \Delta+1+\tau/2$。对 $M<N$，$N(N/M)^{\tau/2}$ 本身至少一。故每种求和都由正幂和指数尾控制。有限多块相对于任一所用上界都趋零，其余块的 $e_{MN}$ 可任意小。交换高低方向也成立。这里 $\tau<2\Delta$ 是取正幂所需的严格余量。
