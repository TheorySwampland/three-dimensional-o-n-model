# 平均一荷的局部制备与可容许的荷方差

**条件定理，研究推导待复核。** 使用[近乎确定的局部换荷](preparation.md)的齐次单侧律与候选实时间网。允许一只任意大小的有界双锥中的局域操作，有限个 Kraus 元 $C_j$，各有确定整数荷 $b_j$，$\sum C_j^* C_j=1$。从真空出发记
$$
       p_j=\|C_j\Omega\|^2,\qquad
       \mathcal C=\sum_j\|H^{1/2} C_j\Omega\|^2,\qquad
       \Pr\{Q=b\}=\sum_{j:b_j=b}p_j .
$$
$Q$ 是输出态的总磁荷标签。可限为有各阶有界平移导数的操作。用 $h=h_*(t)$ 表[恒源半宽](../current/width.md#结论)，$m_n$ 表可见点荷质量。固定平均值 $E Q=1$，允许结果有正、零或负荷。

## 惩罚方差

对任意 $\lambda\ge0$ 有精确公式
$$
   \boxed{\quad
        B(\lambda):=\inf_{E Q=1}\{\mathcal C+\lambda\operatorname{Var} Q\}
             =\inf_{n\ge1}\left\{\frac{m_n}{n}+\lambda(n-1)\right\}.
          \quad}                                                    \tag{1}
$$
这里均值条件是严格等式，未把每次结果都要求为一。特别
$$
       B(0)=h,\qquad B(\lambda)=m_1\quad(\lambda\ge m_1).
$$
在严格正的 $\lambda$ 上，$B$ 是凹的局部分段线性函数，右斜率为达到下确界的最小 $n$ 减一，左斜率为其中最大者减一。若 $\mathcal Z=\{n:m_n=0\}$，则在 $h=0$ 下
$$
       B'(0+)=
        \begin{cases}
             l-1,& \mathcal Z=l\mathbb Z,\quad l\ge1,\\
             +\infty,&\mathcal Z=\{0\}.
        \end{cases}                                                 \tag{2}
$$
不论 $h$ 的值，$B'(0+)$ 都等于达到 $m_n/n=h$ 的最小正整数减一，无达到者时为无穷大。

**证明。** 设右端为 $a$，则 $m_n+\lambda n^2\ge(a+\lambda)n$ 对每个整数成立。对非正整数右边非正。按输出概率平均，用 $\mathcal C\ge E m_Q$ 得所需下界。

对 $n\ge2$，取[荷 $n$ 的两结果操作 (1)](preparation.md#近乎确定的两种结果)，成功率 $p>1/n$。以概率 $1/(np)$ 用该操作，其余保持恒等。混合只须将各 Kraus 元乘相应概率的正平方根。所得 $Q$ 恰好以概率 $1/n$ 取 $n$，其余为零，方差为 $n-1$，平均能量趋于 $m_n/n$。对 $n=1$，取成功率 $p\uparrow1$ 的一荷操作，另混合一份固定的二荷操作，其均值 $a_2>1$，所需混合概率 $(1-p)/(a_2-p)$ 趋零。均值恰为一，方差趋零，平均能量趋于 $m_1$。这就给上界，包括 $\lambda=0$。在 $\lambda>0$ 的紧段，只有有限多条线能比 $m_1$ 更低。若零点右导数有界，则取极小值的 $n$ 在趋零时有界，故其中至少一条线在零点取等。反向选择达到的最小 $n$ 即得斜率。$\mathcal Z$ 是子群由[谱加法 (2)](../mass/addition.md#结论)得到，故有 (2)。

## 直接限制方差

令
$$
     F(V)=\lim_{\epsilon\downarrow0}
       \inf_{E Q=1,\ \operatorname{Var}Q\le V+\epsilon}\mathcal C,
                                               \qquad V\ge0 .
$$
有
$$
  \boxed{\quad
     F(V)=\sup_{\lambda\ge0}\{B(\lambda)-\lambda V\}
          =\inf_{\substack{\alpha_n\ge0,\ \sum_{n\ge1}\alpha_n=1\\
                            \sum_{n\ge1}(n-1)\alpha_n\le V}}
                         \sum_{n\ge1}\alpha_n\frac{m_n}{n} .
       \quad}                                                       \tag{3}
$$
右端可以只用有限支持的权。事实上这些权用 (1) 的上界制备再混合，各份平均都恰为一，故方差和能量都作凸组合。$F$ 下界为中间式显然。最右端的下确界是不增凸函数，且在零点右连续，因为 $\sum_{n\ge2}\alpha_n\le V$。无限尾可以移回 $n=1$，方差只减且能量改变量趋零。故用所有斜率非正的支撑线就得此函数，而截距恰为 $B(\lambda)$。这给 (3)。对 $V>0$ 还可去掉定义中的 $\epsilon$，先用严格更小的值再由凸性取极限。未断言存在真空中输出恒为一的严格有界定位、有限能量操作。

若 $h=0$，则 **$m_1=0$ 当且仅当某个 $V<1$ 有 $F(V)=0$**。更精确地，
$$
       \inf\{V:F(V)=0\}=B'(0+) .
$$
确实 $B(0)=0$，故 $\sup_{\lambda>0}B(\lambda)/\lambda=B'(0+)$。若 $\mathcal Z=\{0\}$，即便允许任意一个固定有限方差，制备费用仍严格正，所有费用趋零的平均一荷制备必有方差发散。此时在任一这样的序列上有
$$
     \sum_{1\le |j|\le K}|j|\Pr(Q=j)\to0\quad(K<\infty),
                \qquad E[Q_+\mathbf1_{Q>K}]\ge1-o_K(1),
$$
第二式的误差对每个固定 $K$ 沿制备序列趋零。这直接由 $\mathcal C\ge E m_Q$ 及均值条件得到。没有对混合前的成功事件数施加下界。

## 对门槛的限制

因 (3)，$F(V)$ 的全部曲线在实质量参数上不增。对 $0\le V<1$ 有
$$
                    (1-V)m_1\le F(V)\le m_1.
$$
所以所有这些有限方差问题的零费用门槛都等于单位零隙门槛。对一般有限 $V$，该门槛等于 $1\le n\le\lfloor 1+V\rfloor$ 的点荷零隙门槛之最小值。移除方差上限，$\lim_{V\to\infty}F(V)=h$，其零费用门槛可能再降低。取任一给定的 $v\in(0,1)$，若能在 $h(t)=0$ 时从大荷制备提取一批能量仍趋零、平均恰为一、方差上极限至多 $v$ 的局域操作，就可推出 $m_1(t)=0$。目前的取样稀释给 $n-1$ 的方差，不能提供所需提取；对独立复制后只取一次伯努利成功作随机选择仍有同一问题。
