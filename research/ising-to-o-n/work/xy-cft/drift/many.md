# 同一正幂距离上的任意多个相遇点

**研究推导，待复核。** 取[普通桥的短段](short.md)与[删段首末跨度乘积](../virial/gap.md)的三维最近邻自由 XY、$\beta_\chi$、$Y_R=R^{o(1)}$ 和
$$
          X_l/X_R\le C(l/R)^{1+\alpha}
                           \quad(1\le l\le R),\qquad \alpha>0.
$$
写
$$
       L_s=\max_{2^j\le s}(2^j)^{3/2}a_{2^j},\qquad
       d(p,q)=\log L_{1+|p-q|_\infty},\qquad D=\log L_R .
$$
以下不等式中的对数均为自然对数。由[两侧裂腿 (1)](../virial/envelope.md)，
$$
     D\ge \delta\log R-O(1),\qquad
     0\le\log(L_s/L_l)\le\tfrac12\log(s/l)+C
                         \quad(s\ge l\ge1)
$$
有某个固定 $\delta>0$。

## 统一的分离指数

**有一个固定的 $\lambda>0$**，对任意整数 $m\ge1$，有 $\kappa_m>0$，使除去 $O_m(R^{-\kappa_m})$ 的独立桥质量，任一 $v\in Q_{R^{\kappa_m}}$ 上，若相遇表 $A\cap(B+v)$ 非空，则存在 $m$ 个两两距离超过 $R^\lambda$ 的相遇点。这里相遇表的分离指数不依赖 $m$。

把第一条步列 $A$ 上的相遇位置按时间排成 $p_1,\ldots,p_N$，每个相遇的 $A$ 步号列一次。若以全部时刻对排序，只需把同一步号中的位置重复若干次，不会改变下面所用的非零跳跃。

还有更精确的位置结论。给定 $m$ 和任意小的固定 $\xi>0$，可以同一方式要求存在至少 $m$ 个相邻相遇之间的跳跃，满足
$$
            d(p_i,p_{i+1})\ge D-\xi\log R .                          \tag{1}
$$
这只使用至多三段的乘积式。若增添[普通增长和荷比的联合纪录 (1)](../virial/slope.md)，那么任给 $b<1$，可要求 (1) 这些跳跃的实际长度都至少为 $R^b$。不同跳跃的起点之间此处只要求相距超过 $R^\lambda$。

先取 $v=0$，允许固定倍大窗。任给小常数 $\tau>0$。除去幂小质量后，在非空相遇表上可令
$$
          N\le R^\tau,\qquad A,B\subset Q_{R^{1+\tau}}.
$$
确实出盒用[六面触及](image.md#不损失的方向)，而 $N$ 的积分至多为两路相遇时刻对数的积分，后者 $\lesssim Y_R$，见[独立桥的计数](near.md#独立步列的形状比较)。因而任一 $d(p_i,p_j)$ 至多为 $D+\tau\log R$，取 $R$ 充分大。

对区间 $[a,b]\subseteq[1,N]$ 定义其两侧的亏损
$$
 \begin{aligned}
    \Delta_-&=
       \begin{cases}
        (D-d(p_{a-1},p_a))_+,&a>1,\\
          0,&a=1,
        \end{cases}\\
    \Delta_+&=
       \begin{cases}
        (D-d(p_b,p_{b+1}))_+,&b<N,\\
          0,&b=N .
        \end{cases}
 \end{aligned}
$$

以 $[1,a-1],[a,b],[b+1,N]$ 作为至多三个非空区间，在[历史乘积 (1)](../virial/gap.md)取 $\epsilon=\tau$。两侧非空区间的首末弦各至多花 $D+\tau\log R$，故
$$
            d(p_a,p_b)\ \ge\
                    D-\Delta_--\Delta_+-3\tau\log R.               \tag{2}
$$
若右端超过 $\log L_1$，必有 $a<b$。此时在 $[a,b]$ 中以空间距离最长的相邻跳跃 $(p_i,p_{i+1})$ 切成 $[a,i]$ 及 $[i+1,b]$。由三角不等式及 $N\le R^\tau$，
$$
           d(p_i,p_{i+1})\ge d(p_a,p_b)-\tau\log R.
$$
于是新切口的亏损至多为 $\Delta_-+\Delta_++4\tau\log R$。从整个相遇表出发，在深度 $j$ 的区间两侧，亏损各至多为 $4(2^j-1)\tau\log R$。选 $k$ 使 $2^k-1\ge m$，再选
$$
            4(2^k-1)\tau<\min(\xi,\delta/3).
$$
则前 $k$ 层的每一刀都可切且满足 (1)，每个切口的跳跃长度都超过 $R^\delta$。

任取两个切口 $i<j$。在 $A$ 上从 $p_i$ 到 $p_j$ 的这段步列包含 $p_{i+1}$，直径超过 $R^\delta$。由[相遇处的短弦 (1)](../virial/return.md)取 $\eta=\delta$，去掉幂小质量后，$p_i,p_j$ 的距离必超过 $R^\lambda$，其中 $\lambda$ 只取决于 $\delta$。上述删去的各项均可对 $v\in Q_{R^{\kappa_m}}$ 同时进行，只须以固定倍大端窗支配平移、缩小 $\kappa_m$ 支付求和即可。

对联合纪录，$Y_R=R^{o(1)}$ 及[联合纪录 (1)](../virial/slope.md)中的 $w_i\le R^{o(1)}, w_j\gtrsim1$ 给出某个 $\omega>0$ 使
$$
                L_l/L_R\le R^{o(1)}(l/R)^\omega,\qquad 1\le l\le R.
$$
故取 $\xi<\omega(1-b)$ 即得任意 $b<1$ 的断言。

## 不同交点的超对数下界

记 $J(v)=|A\cap(B+v)|$，按不同位置计。对任意固定 $B_0>0$ 有 $c>0$，除去 $O(R^{-c})$ 的质量外，
$$
       \boxed{\quad \forall v\in Q_{R^c},\qquad
                    J(v)=0\quad\text{或}\quad J(v)>B_0\log R .\quad}   \tag{3}
$$
事实上[多处近接 (2)](../axis/pack.md)取 $\delta'=\lambda/2$ 和 $M=1$，得到一个只依赖固定参数的 $n$，当 $J(v)\le B_0\log R$ 时，至多有 $n$ 个相距 $R^{\delta'}$ 的相遇点。对上面的结论取 $m=n+1$ 即得 (3)。

特别在[联合纪录集](../virial/slope.md)上，$P\{J(0)>0\}\ge d_j\ge\epsilon$，而[一阶矩估计](near.md#独立步列的形状比较)给 $\int J(0)\,dP\le C R^3K(Re_1)$，其中 $C$ 与 $B_0$ 无关。因此
$$
       \lim_{\substack{R=2^j\to\infty\\j\in\mathcal E}}
              \frac{R^3 K(Re_1)}{\log R}=\infty,\qquad
       \lim_{R\to\infty}\frac{Y_R}{(\log R)^2}=\infty .              \tag{4}
$$
后者由正下密度及位置单调性求和而来。具体说，对 $j\le\log_2 R$，在 $2^j/8<|x|_\infty\le 2^j/4$ 上用 $K(x)\gtrsim K(2^j e_1)$。其中有正比例的 $j\in\mathcal E$ 满足 $j\gtrsim\log R$。这些结论仍与 $Y_R=R^{o(1)}$ 相容。
