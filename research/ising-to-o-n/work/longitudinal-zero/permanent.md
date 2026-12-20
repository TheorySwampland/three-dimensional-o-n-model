# 逆 M 矩阵的积和式比较，公共指标数可随参数线性增长

设 $A$ 是实对称正定矩阵，$A^{-1}$ 的非对角元非正。对 $\alpha>0$ 及指标集 $S$ 记
$$
    p(S)=\sum_{\pi\in\mathfrak S(S)}\alpha^{\#\mathrm{cyc}(\pi)}
                                      \prod_{i\in S}A_{i,\pi(i)},
         \qquad p(\varnothing)=1 .
$$
沿用[积和式与球面两键](../continuity/permanent.md)的记号。以下只对指标置换作计数，不要求 $2\alpha$ 为整数。

## 结论

设 $K$ 是公共指标集，$m=|K|$，$b,c$ 是 $K$ 外两个不同的指标。定义
$$
   \sigma_m(\alpha)=\sum_{d=0}^{m-1}
                  (d+1)\frac{(m-1)^{\underline d}}{\alpha^d},
       \qquad \eta_m(\alpha)=\frac{m}{\alpha}\sigma_m(\alpha),
$$
下划线表示下降阶乘，零阶为一，$m=0$ 时两者取零。若 $\eta_m(\alpha)\le1$，则
$$
     \boxed{\quad
         p(K+b+c)p(K)-p(K+b)p(K+c)
          \ \ge\ (1-\eta_m(\alpha))\,\alpha A_{bc}^2 p(K)^2 .
     \quad}                                                           \tag{1}
$$
特别地，以下条件充分，
$$
                         \alpha\ge \frac{3+\sqrt5}{2}\,m .             \tag{2}
$$
对任意两个不嵌套的集合 $S,T$，若 (2) 对 $m=|S\cup T|-2$ 成立，则逐格相乘得 $p(S\cup T)p(S\cap T)\ge p(S)p(T)$。这是与[至多五个公共指标的结果](../continuity/trace.md#五个公共指标)互补的范围，允许公共指标数任意大，但与 $\alpha$ 有关。它没有解决固定 $\alpha$ 时对一切阶数的符号。

## 圈的插入

对正对角合同 $A\mapsto DAD$，(1) 各项都乘相同正数。可设 $A_{ii}=1$。逆 $M$ 条件给
$$
                      A_{ij}\ge A_{ik}A_{kj}\ge0.                    \tag{3}
$$
确实 $A$ 逐项非负，且对第 $k$ 个高斯坐标条件化后的协方差仍为一个 $M$ 矩阵的逆。也可直接用分块求逆和非负级数。以下可先设所有元素严格正，因可把精度矩阵的非对角元同时略减后再取极限。

写 $w(C)=\alpha\prod_{i\to j\in C} A_{ij}$ 为有向置换圈的权，单圈顶点也允许，权为 $\alpha$。$S(C)$ 为圈在 $K$ 内用到的点。取全部在 $K+b$ 内通过 $b$ 的圈 $C$，令
$$
                       B_C=w(C)p(K\setminus S(C)).
$$
这就是 $K+b$ 上 $b$ 所在圈恰为 $C$ 的总权。若把 $c$ 插在边 $k\to j$ 中间，权乘
$$
                         h_c(k,j)=\frac{A_{kc}A_{cj}}{A_{kj}}
                                      \ge A_{kc}^2                    \tag{4}
$$
其中用了 (3)。这个规则也适用于 $k=j=b$。令 $P$ 为 $K+b+c$ 上 $b,c$ 同圈的总权。由删去 $c$ 的唯一逆操作，
$$
              P=\sum_C B_C\sum_{k\to j\in C}h_c(k,j)
                   \ge \alpha A_{bc}^2 p(K).                         \tag{5}
$$
下界只保留 $b,c$ 组成一个二圈的情况。令 $P_1$ 为 $P$ 中 $c$ 的直接前驱不等于 $b$ 的部分。由 (4)，
$$
                  \sum_C B_C\sum_{k\in S(C)} A_{kc}^2\le P_1 .
                                                                        \tag{6}
$$

## 只需比较有交点的两圈

对 $S\subseteq K$ 记 $g_c(S)=p(S+c)/p(S)$。按 $b,c$ 是否同圈分开，有恒等式
$$
 \frac{p(K+b+c)p(K)-p(K+b)p(K+c)}{p(K)}
           =P-\sum_C B_C\big(g_c(K)-g_c(K\setminus S(C))\big).        \tag{7}
$$
这里第二项包含两个圈远程相互作用产生的全部影响。以下用低阶结论把它从上面压到**直接有交点**的情形。

对 $m$ 归纳，$m=0$ 是 $\alpha A_{bc}^2$。因 $\eta_j$ 随 $j$ 不减，严格较小公共集的格点不等式均可用。因此对 $K$ 的任意两个子集 $U,V$，
$$
                    p(U)p(V)\le p(U\cap V)p(U\cup V),                \tag{8}
$$
只需用公共集不超过 $m-2$ 的情形。将 $g_c(K)$ 按 $K+c$ 内的 $c$ 圈 $D$ 展开。若 $S(D)\cap S(C)=\varnothing$，则由 (8)
$$
           \frac{p(K\setminus S(D))}{p(K)}
              \le\frac{p(K\setminus(S(C)\cup S(D)))}
                       {p(K\setminus S(C))}.
$$
故该圈在 $g_c(K)$ 中的项至多是它在 $g_c(K\setminus S(C))$ 中的项。相减后只保留相交圈，用交点并集界得
$$
       g_c(K)-g_c(K\setminus S(C))
          \le\sum_{k\in S(C)}
             \sum_{D\ni c,k} w(D)\frac{p(K\setminus S(D))}{p(K)} .    \tag{9}
$$
这一步不需要选取穿过一串其它圈的路径，因而避免了相遇多次时对正项的重复任意拼接。

## 在交点保留两条弧

固定 $k\in K$，取含 $c,k$ 的有向圈 $D$，另有 $d$ 个点。由 (3) 沿两条弧分别压缩，边权乘积至多 $A_{kc}^2$。在 $p(K)$ 中只保留 $S(D)$ 的 $d+1$ 个点全为单圈的情形，得
$$
                w(D)\frac{p(K\setminus S(D))}{p(K)}
                                \le A_{kc}^2\,\alpha^{-d}.
$$
从 $c$ 出发，先按次序选取 $d$ 个不同点，再在 $d+1$ 个位置中把 $k$ 插入，故候选圈数为 $(d+1)(m-1)^{\underline d}$。代入 (9)，乘 $B_C$ 求和，结合 (6) 给
$$
                 \sum_C B_C\big(g_c(K)-g_c(K\setminus S(C))\big)
                                  \le \sigma_m(\alpha)P_1 .           \tag{10}
$$

最后在 $P_1$ 中把 $c$ 的直接前驱 $k$ 从圈中摘去，改成单圈，所得仍属于 $P$。若 $k$ 的原前驱是 $i$，原权与新权之比为
$$
                        \frac{A_{ik}A_{kc}}{\alpha A_{ic}}
                                            \le 1/\alpha .
$$
给定新置换及 $k$ 可唯一恢复，所以即使有多个候选前驱，也有 $P_1\le(m/\alpha)P$。用 (7)、(10) 和 (5) 即得 (1)。若 $m/\alpha=x<1$，则 $\sigma_m(\alpha)\le(1-x)^{-2}$。取 $x\le(3-\sqrt5)/2$ 得 $x/(1-x)^2\le1$，证成 (2)。
