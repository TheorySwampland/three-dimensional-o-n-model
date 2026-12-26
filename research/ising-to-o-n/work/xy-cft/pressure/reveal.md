# 逐个给出带号纵向真值

取[无界曲率纪录与真中面](longitudinal.md)，允许根据已读记录逐次选新点 $i\in J$，给出其带号纵向真值 $X_i$。选点可有独立随机性，且不重复。令 $\mathcal F$ 为当前历史，记
$$
       b_i=\mathbb E[Y_i(F+G)\mid\mathcal F],\qquad
       A=\mathbb E[(F+G)^2-X_{u+v}\mid\mathcal F].
$$
下文给 $A$ 的单步增量界。它只用揭示前的 $b_i$，免去[连续观测](pick.md#揭示纵向坐标时的一阶充分条件)最后的无限精度尾。研究推导，待复核。

## 一步与全程

记 $M$ 是下文构造的非负鞅，初值一致有界，且 $M\ge1$。每个 $\epsilon,K>0$ 都有
$$
 \boxed{\qquad
     \frac{|A_{\rm new}-A|}T
        \le C_{\epsilon,K} R^\epsilon M^{1/4}\frac{b_i}{\sqrt T}
                            +C_{\epsilon,K}R^{-K}.
        \qquad}                                                       \tag{1}
$$
这是对所有可能新读数的一致界。因而若存在 $\eta>0$ 使全程
$$
                  \frac1T\sum_j b_{i_j}(\mathcal F_{j-1})^2
                           =O_{\mathbb P}(R^{-\eta}),                 \tag{2}
$$
则给定最终记录，中面局部角似然路径仍依概率趋于无条件正态试验。

具体地，$A$ 是鞅，$A_0=0$。由极大不等式 $\sup_j M_j=O_{\mathbb P}(1)$。取 $2\epsilon<\eta$、$K>2$，式 (1) 使 $A/T$ 的可预测二次变差趋零，因步数至多 $C R^2$。在下一次可预测二次变差会越过给定正门槛之前停下，再令门槛趋零，得 $A_{\rm end}/T\to0$ 依概率。利用[二阶检验](longitudinal.md#一项检验决定整条局部似然)即得结论。适应选点只在给定的每条历史中指明有限个已固定坐标，故对数凹性等条件结论仍成立。

## 一枚光滑倾斜

记 $L_J(z)$ 为**对横向同时反号已取平均**的真中面似然。即在每份 $J$ 上把共同角 $\alpha$ 和 $-\alpha$ 的似然等权混合，再写成 $z=1-\cos\alpha$ 的函数。记
$$
       U=L_J'(0),\qquad V=L_J''(0),\qquad
       M=\mathbb E[1+(U/T)^2+|V|/T^2\mid\mathcal F].
$$
$A=\mathbb E[U\mid\mathcal F]$。由[正态角轨道的谱矩](orbit.md#一随机轨道的自相关)及[角二阶逼近](longitudinal.md#一项检验决定整条局部似然)，$M$ 初值一致有界。对于 $V$，在 $\alpha=0$ 的四阶导数是 $3V-U$，而关于 $\sqrt T\alpha$ 的四阶导数是 $Q_T^2$ 的四阶导数，按 Leibniz 展开及 Cauchy，绝对一阶矩只用到 $Q_T$ 至四阶导数的二阶矩。这些由至八阶谱矩控制。

在历史 $\mathcal F$ 后，把整份零角后验按 $e^{s X_i}$ 倾斜，$s$ 任意实数，用下标 $s$ 记倾斜后的量。所得图只增加一个实纵向场，故可用[圆盘估计 (1)](pick.md#一个圆盘中的两项变化)。其角配分相对零角之比恰是 $\mathbb E_s[L_J(z)\mid\mathcal F]$，因为新增权只读中面且保持横向反射。令 $B_s$ 为其角零点倒数平方和，则
$$
     B_s=A_s^2-\mathbb E_s[V\mid\mathcal F]\le e^{2|s|}T^2 M .
$$
另有 $0\le b_i(s)\le e^{2|s|}b_i$，因为给定全部纵向坐标时 $Y$ 符号为无场铁磁 Ising，$Y_i(F+G)$ 的条件均值非负。于是
$$
   |\partial_s A_s|\le b_i(s)\sqrt{1+2\sqrt{B_s}}
             \le C e^{3|s|}\sqrt T\,M^{1/4} b_i .                    \tag{3}
$$
这里 $\partial_s A_s$ 就是该图 $X_i$ 的二阶角响应 $D_i$。乘回归一化因子，得到
$$
  \left|\mathbb E[(U-A)e^{s X_i}\mid\mathcal F]\right|
                     \le C e^{5|s|}\sqrt T\,M^{1/4} b_i .
                                                                    \tag{4}
$$

## 从实指数测试恢复单点真值

设 $\nu$ 是 $[-1,1]$ 上反正弦概率，$p(x)$ 是 $X_i$ 的当前条件密度，相对于 $\nu$。因 $i$ 尚未读出，且无直接端场，$c\le p(x)\le C$ 一致成立。置
$$
         f(x)=p(x)\frac{\mathbb E[U\mid\mathcal F,X_i=x]-A}T .
$$
此函数的整延拓满足
$$
                |f(x)|\le C R^4 e^{C|x|},\qquad x\in\mathbb C.
                                                                    \tag{5}
$$
确实，先删去 $i$。写 $P=\sum_{j\sim i}J_{ij}X_j$、$Q=\sum_{j\sim i}J_{ij}Y_j$，把 $i$ 加回乘
$$
                e^{x P}\cosh(\sqrt{1-x^2}\,Q).
$$
$P,Q$ 一致有界。由条件期望的塔式性质，分子中 $U$ 可换成 $(F+G)^2-X_{u+v}$，与 $A$ 一样绝对值至多 $C R^4$。归一化只付固定倍数，且 $T\ge1$。这证明 (5)。

下面给出所需的初等逼近细节。若 (5) 成立，且
$$
      \mathcal M(s)=\int f(x)e^{s x}d\nu(x),\qquad
             |\mathcal M(s)|\le d e^{5|s|}\quad(s\in\mathbb R),
$$
则
$$
          \max_{[-1,1]}|f|\le C_{\epsilon,K}
                                (R^\epsilon d+R^{-K}).               \tag{6}
$$
取 $N=\lceil c\log R/\log\log R\rceil$，$c>K+8$，先假定 $R$ 充分大。由 (5) 和 Cauchy，$f$ 的 $N$ 阶 Taylor 截断在 $[-1,1]$ 上误差至多 $C R^4(C/N)^N$。将 $f$ 正交投影到次数不超过 $N$ 的 Chebyshev 多项式，正交归一基模至多 $\sqrt2$，故一致误差至多上述界乘 $2N+3$。因此只须估计其前 $N$ 阶矩，每个 Chebyshev 多项式的系数绝对值之和至多 $C^N$，由三项递推即可。

固定充分小的 $\gamma>0$，使 $c\gamma<\epsilon/3$。取 $L=N^{1-\gamma}$、$m=\lceil C_0 N\rceil$。在 $[-L,L]$ 上，$\mathcal M$ 的 $m$ 阶 Taylor 截断误差至多 $C R^4 e^L (e L/m)^m$，因其各阶零点导数至多 $C R^4$。将截断多项式按 $s/L$ 的 Chebyshev 基展开，每个单项式系数模至多为上确界的 $C^m$ 倍。因此 $0\le k\le N$ 时
$$
    |\mathcal M^{(k)}(0)|
       \le k!L^{-k} C^m\left(d e^{5L}
                         +C R^4 e^L(eL/m)^m\right).
$$
有 $k!L^{-k}\le N^{\gamma N}=R^{c\gamma+o(1)}$，
$C^{m+N} e^{5L}=R^{o(1)}$，且 $(eL/m)^m\le R^{-c\gamma C_0+o(1)}$。取 $C_0$ 充分大即可使矩误差在求和后仍为 $O(R^{-K})$，得到 (6)。小 $R$ 可用 (5) 放大常数。

将 (4) 除以 $T$，在 (6) 取 $d=C M^{1/4}b_i/\sqrt T$，再用 $p\ge c$，即得 (1)。这也给定量的不足之处。对每个预定点，$b_i(\mathcal F)$ 是非负鞅且初值 $\mathbb E X_i$，但 (2) 要控制的是许多点在各自揭示前的平方和。仅凭逐点初值及一臂上界还没有这个控制。
