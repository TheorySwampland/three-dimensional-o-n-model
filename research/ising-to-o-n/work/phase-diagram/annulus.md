# Q1　重入所必需的远距负响应

考虑三维最近邻单位球面铁磁，$3\le N<\infty$。以下依赖[零场分类与连续性](../continuity/sphere.md)、[正场旋转界](../ising-ii/positive.md)以及[三分量](../os/vector/qubit.md)和[更高分量](../os/vector/energy.md)的两窗比较。结论是重入的必要条件。

在[零场双窗差分](../continuity/radius.md)中，近端键不能靠混合直接丢弃。这里改用有序区内部一系列短温区，可把任意固定距离内的所有键和足够远的所有键同时拿掉。留下的负增量还必须发生在全部坐标绝对值的联合律上，即便允许把每个点的任何单点函数从能量中扣掉。

## 一次下降

写 $m=m_*$。取紧区间 $K\Subset(0,\infty)$，$[a,b]\subset K$，$\delta=b-a>0$，假设 $m(a)>0$ 且 $m(b)=m(a)/2$。在边长 $n$ 的偶周期立方体上加均匀实场 $hX$，$0<h\le1$。约定
$$
 M=\langle X_0\rangle_{\beta,h,n},\quad C_d=s_u\cdot s_v\ (d=uv),\qquad
 D_d=\frac{\operatorname{Cov}_{\beta,h,n}(X_0,C_d)}{M},\qquad
 r_d=\min\{\operatorname{dist}(0,u),\operatorname{dist}(0,v)\},
$$
距离取环面图距离。存在只依赖 $K,N$ 的正常数 $c,C$，使得对充分小的 $h$，再取充分大的偶数 $n$，有
$$
 \int_a^b\sum_{L\le r_d<U}D_d\,d\beta\ \le\ -\tfrac12\log 2
 \quad\left(
 L\in\mathbb Z_{\ge0},\ \delta L^3\le c,\quad
 U\in\mathbb N,\ U\ge C h^{-1}\log(2/h),\ U>L
 \right).                                                        \tag{1}
$$
场强阈值可以依赖 $a,b$，体积阈值可以依赖 $h,a,b$。允许先定 $U$ 再取 $n>4U$。

**证明。** 对轴向正场做全局旋转，有 $M=h\sum_i K_{0i}$，$K_{0i}=\langle Y_0Y_i\rangle\ge0$，$Y$ 是任一横轴。特别 $K_{00}>0$。有限配分直接给
$$
 \int_a^b\sum_d D_d\,d\beta=\log M(b,h,n)-\log M(a,h,n).             \tag{2}
$$
在给定端点取任意 $h_j\downarrow0$ 和充分大的 $n_j$。周期压强 $p_n$ 以每点为单位，极限 $p$ 满足 $\partial_h^+p(\beta,0)=m(\beta)$，见[压强支撑式](../os/vector/trade.md)。要求 $p_{n_j}$ 在 $0,h_j,2h_j$ 与极限的差都至多 $h_j^2$，对每个 $j$ 都可令全部充分大的偶数满足。用左右两个长度 $h_j$ 的割线夹住 $M$，得 $M\to m(\beta)$。对两端同时使用，(2) 至多为 $-3\log 2/4$。

对每条键有 $D_d\ge-\langle C_d\rangle\ge-1$。事实上 $\langle X_0 C_d\rangle\ge0$，将铁磁边和正场指数逐坐标幂展开，偶矩非负，奇矩消失即可。因 $r_d<L$ 的边数至多 $C_0 L^3$，取 $C_0 c\le(\log2)/8$，这部分积分至少 $-(\log2)/8$。这个估计含入射边，未假设近端与测试读数独立。

两窗比较给 $|\operatorname{Cov}(X_0,C_d)|\le C_1(K_{0u}+K_{0v})$，远窗常数对 $\beta\in K$ 和 $h\le1$ 一致。正场旋转界中的非负权取 $f_i=e^{\lambda\operatorname{dist}(0,i)}$，$\lambda=\log(1+h/(12\max K))$。保留该式右端的 $f_0 M$，即
$$
 h\sum_i f_i K_{0i}\le M+6\beta(e^\lambda-1)\sum_i f_iK_{0i}.
$$
于是
$$
                  \sum_{r_d\ge U}|D_d|\le 12 C_1 h^{-1}e^{-\lambda U}.
$$
$C$ 取足够大，远端积分绝对值至多 $(\log2)/8$。从 (2) 去掉两端得到 (1)。

## 负响应必须来自绝对值的联合律

在同一环面加一个自由球面点 $g$，从它到每个原点集中的点接强度 $h$ 的边，此后不用外场。定住 $s_g$ 并整体转动可知 $M=\langle C_{0g}\rangle$，$D_d=\operatorname{Cov}(C_{0g},C_d)/M$。在增广图上记
$$
 R_i=(|s_i^1|,\ldots,|s_i^N|),\quad
 \mu=\mathop{\rm Law}((R_i)_i),\qquad
 T_{ij}(R)=\mathbb E(C_{ij}\mid R).
$$
给定 $R$，各轴符号是独立的零场铁磁 Ising 图，边强 $J_{ij}R_i^kR_j^k$。从而 $0\le T_{ij}\le1$。定义概率
$$
       d\widehat\mu=(T_{0g}/M)\,d\mu .
$$
对每个 $i$，包括 $g$，两律在 $R_i$ 的边缘完全相同。事实上对任意有界 $q$，把 $\langle C_{0g}q(R_i)\rangle$ 中所有自旋同时作 Haar 转动。点积不变，后因子的转动平均是常数 $\langle q(R_i)\rangle$。

对任意可积的单点和 $B_d(R)=\sum_i q_{di}(R_i)$，全协方差给出
$$
 \begin{aligned}
 D_d&=A_d+(\widehat\mu-\mu)(T_d-B_d),\\
 A_d&=\frac1M\sum_{k=1}^N\mathbb E_\mu
  \left[R_0^k R_g^k R_u^k R_v^k
   \operatorname{Cov}_{I_k}(\sigma_0\sigma_g,\sigma_u\sigma_v)\right]
  \ \ge0 .                                                       \tag{3}
 \end{aligned}
$$
最后的符号是标量 Ising 的第二 Griffiths 不等式。取两份独立符号，令 $p=(\sigma+\sigma')/2,q=(\sigma-\sigma')/2$。两副本权中的边项是 $2J(p_i p_j+q_i q_j)$，键的副本差是 $2(p_i q_j+q_i p_j)$。两个差的乘积取均值给两倍协方差。逐幂展开后各点先验是四个有向坐标单位向量上的均匀分布，每项非负。

因此 (1) 中可将 $D_d$ 换成 $(\widehat\mu-\mu)(T_d-B_d)$，上界原样保留。特别可扣除 $T_d$ 在 $L^2(\mu)$ 中到所有单点和闭包的正交投影，等式由有限图上 $T_{0g}/M$ 有界而延续。这里只在有限环带中作替换，没有把原协方差的远端衰减移给条件分解的任一项。

## 回到零场

若 Q1 失败，从一个有序点 $a_0$ 向右取首个零点 $b_*<\infty$。连续性保证 $b_*>a_0$。依次取右侧首个 $m(a_{j+1})=m(a_j)/2$ 的点。有 $a_j\uparrow b_*$，$\delta_j=a_{j+1}-a_j$ 可和，且各闭区间均在有序集内。对每段取
$$
 L_j=\lfloor(c/\delta_j)^{1/3}\rfloor,\qquad
 U(h)=\lceil C h^{-1}\log(2/h)\rceil .
$$
$L_j\to\infty$。对每个充分大的 $j$，所有充分小 $h$ 和随后充分大的环面，必有 $\beta\in[a_j,a_{j+1}]$ 使
$$
 \sum_{L_j\le r_d<U(h)}(\widehat\mu-\mu)(T_d)
    \ \le\ -\frac{\log 2}{2\delta_j}.                               \tag{4}
$$
这是带符号的整环带净和。允许任意单点扣除，并且每项下界为 $-1$（扣除不改期望差），所以负项数量也至少为 $(\log2)/(2\delta_j)$。

一个足够的目标是在这样的短区间上证明上述条件期望差之和的负部为 $o(L_j^3)$，甚至只需其区间平均有此上界。若保留 (3) 的 $A_d$，只需防止负项超过这一正项加上同样的容许误差。这里尚未得到这种比较。
