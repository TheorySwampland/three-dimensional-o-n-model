# 用普通桥的时间增长选择长段与短段

**研究推导，待复核。** 三维临界球面模型，任意固定有限 $N\ge2$。按[二荷纪录比较](regular.md)取态和规范。这里的 $n$ 是二进指标，$N$ 固定为分量数。记
$$
      x_j=\log_2 X_{2^j},\qquad y_j=\log_2(2^{3j}b_{2^j}),
      \qquad Y_j=\delta j+\max_{0\le i\le j}(y_i-\delta i)
$$
并固定 $0<\delta<5/6$。这里 $Y_j$ 是平滑的对数时间，不是二荷二点的盒和。称 $j$ 为 $p$ 纪录，若 $y_j-pj$ 达到从零开始的历史最大值，可取等。

## 包络和磁化率

每个 $p>\delta$ 的纪录恰是 $Y_j-pj$ 的纪录。因为在不刷新 $\delta$ 纪录时，$Y_j-pj$ 严格下降。若 $v$ 为 $\delta$ 纪录，则
$$
             \boxed{\quad Y_v=y_v,\qquad
                Y_v-Y_u\le x_v-x_u+C_\delta\quad(0\le u\le v).
                    \quad}                                         \tag{1}
$$
事实上令 $s=2^v$，$r=2^u$，取 $\rho=3-\delta$。在 $s$ 处有 $B(s)\lesssim b_s$，对 $l\le r$ 用[单向荷比 (1)](regular.md#结论)得
$$
       q_s X_r\lesssim
                  \sum_{\substack{l\le r\\l\ {\rm 二进}}}l^3 B(l)
                           \lesssim_\delta r^3 B(r)\asymp 2^{Y_u}.
$$
首壳可用固定半径一的正性，求和用 $B(l)\le(r/l)^\rho B(r)$。又 $q_s X_s\asymp s^3 b_s$，相除即得 (1)。这一步不要求 $u$ 为任何纪录。

对一般 $v\ge u$，若 $(u,v]$ 内有 $\delta$ 纪录，对最后一个用 (1)，剩余长度按斜率 $\delta$ 计。若没有则全用这一斜率。由[滑动红外](../../continuity/endpoint.md#方差单位和场)有
$$
     \delta(v-u)\le Y_v-Y_u\le2(v-u)+C,\qquad
                 (1-o(1))v\le Y_v\le2v+C .                          \tag{2}
$$
下界用[逐点二荷下界](current.md)。因而 $\delta$ 纪录无穷。特别当 $p\in(\delta,3/2)$ 且 $v$ 为 $p$ 纪录时，对所有 $l\le s$，
$$
            X_l/X_s\lesssim(l/s)^p,\qquad
               b_l/b_s\lesssim(s/l)^{3-p}.                          \tag{3}
$$
分别由 (1) 和纪录定义给出。

## 只要求在二荷纪录末端有总余量

假定存在 $c_*>0$，使一列趋于无穷的 $\delta$ 纪录 $n$ 满足
$$
                            y_n\le(2-c_*)n .                        \tag{4}
$$
给定短段的固定长度 $k_0$ 和固定代价 $c_0>0$。短段从 $p_0=5/6$ 纪录起向内取。长段从 $p=1+\eta$ 纪录起向内取，长度为 $k$。若一段是 $(u,v]$，长段的代价取 $\frac12(x_v-x_u)-\tau k$。允许要求一个短段的内端到下一长段的外端之间至少留出任意固定间隔 $J$。则可取充分小的 $\eta,\tau>0$、再取充分大的 $k$，在 $[0,n]$ 选择互不交叠的这两种区间，使总代价 $\Lambda$ 满足
$$
                \boxed{\quad \Lambda\ge y_n-n+c n .\quad}           \tag{5}
$$
$c>0$ 固定。参与选段的尺度都满足 (3)，相应 $p$ 分别为 $5/6$ 或 $1+\eta$。任意有界个区间的代价可以略去。

具体使用[原来的两个长度选择](../growth/budget.md#两种长度)，把该文的磁化率对数替换为 $Y$。按 (1)，在一个长段对 $Y$ 的实际增量付一半时，用 $x$ 的增量替换每段只少至多 $C_\delta/2$。为列清 (4) 允许的余量，记长段外的总长度为 $B$，这部分的 $Y$ 增量为 $Z$。由先取长段、再于空档内选短段的同一贪心规则，
$$
 \begin{gathered}
           Z\le p B+O(k),\qquad
           Y_n-Y_0-Z\le 2(n-B)+O(n/k),\\
    \Lambda-(y_n-n)\ \ge\
       n-\tfrac12 y_n-\tfrac12 Z+\mu(Z-p_0 B)_+
                  -\tau n-O\big(k+(1+J)(n/k+1)\big).
 \end{gathered}
$$
其中 $\mu=\min(1/4,c_0/(H_0 k_0))$，$H_0$ 是 (2) 的一步上界。取 $\eta<\mu(1-p_0)/4$。当 $B\le c_* n/4$ 时，末行除误差以前至少为 $(c_*/2-pc_*/8)n-O(k)$。当 $B>c_* n/4$ 时，用长段增量上界，所得主项至少为
$$
        B-Z+\mu(Z-p_0B)_+-O(n/k+1)
           \ge (\mu(1-p_0)-\eta)B-O(k+n/k+1).
$$
选 $\tau$ 小、$k$ 大即得 (5)。这里没有把空档长度按倍率支付。

若[磁窗条件方差](amplitude.md#单个共同纪录)沿所有普通、二荷共同合格的上指数二序列集中，则 (4) 成立。否则沿一列 $\delta$ 纪录 $y_n/n\to2$，由 (1) 有 $x_n/n\to2$，而 $2^{3n} b_{2^n}^2=2^{2y_n-3n}=2^{(1-o(1))n}$，与[二荷盒和限制 (3)](amplitude.md#上指数二的前缀)矛盾。此处集中是额外前提。

(5) 对应的是[普通桥时间切口](cut.md)所需的总代价。它本身不证明该实验中的一步保留率。
