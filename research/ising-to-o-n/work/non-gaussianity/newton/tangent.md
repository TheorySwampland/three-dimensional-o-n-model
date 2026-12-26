# 用普通磁增长的上指数选磁链

**研究推导，待复核。** 采用[普通磁纪录](magnetic.md)的三维最近邻零场铁磁球面模型、固定有限 $N\ge3$、偶周期磁化率端点、极限次序及 $X_R,g_R,b_R,x,p$。假设 W，即按自身方差定标的各子列极限都有磁四点 Wick 分解。用 $1<x\le2$，下界例如由[两处首交](../returnpath/power.md)给出。不要求在其它尺度排除纯接触。

以下各在一列普通磁纪录的半径 $R\to\infty$ 上取[完整磁链](../tensor/apply.md)的共同极限。$G(t),K(t)$ 为距离 $t>0$ 的一荷、二荷核，分别用 $g_R,b_R^2$ 归一，故 $G(1)=K(1)=1$。两种选列都可在格点保留任一预定的
$$
           b_l\lesssim (R/l)^\nu b_R\quad(1\le l\le R),\qquad
                           5-2x<\nu<3 .                             \tag{1}
$$
由[纪录转换 (2)](magnetic.md#纪录转换)，只需选择 $1<\ell<x$ 使 $5-2\ell<\nu$，并让 $X_l/X_R\lesssim(l/R)^\ell$ 于 $1\le l\le R$。用磁链时可把 (1) 的指数放大到 $(3/2,3)$。二荷径向性用[二荷相对旋转](../../../../phase-diagram/work/neutrality/record.md)在记录指数小于 $5/2$ 时的结论。若 $\nu\ge5/2$，以下关于 $K$ 的式子只需轴值 $K(t)=K(te_1)$，不要求二荷径向性。特别无论 $\nu$ 如何，均有
$$
             G(t)=\frac1t\int_{[0,\infty)}e^{-mt}\,\mu(dm),\qquad
                     \tfrac12 G(t)^2\le K(t)\le2G(t)^2
                              \qquad(t>0).                          \tag{2}
$$

## 第一种选择，两端双向回归

可以取得一列及 $\beta\in[x,2]$ 使
$$
     \boxed{\qquad
          G(t)=t^{\beta-3+o(1)},\qquad
          K(t)=t^{2\beta-6+o(1)}
                              \quad(t\to0,\ t\to\infty).
            \qquad}                                                \tag{3}
$$
可同时使 $(G(2^kt)/G(2^k),K(2^kt)/K(2^k))$ 沿两个方向的子列 $k\to\pm\infty$ 回到 $(G(t),K(t))$，正紧区间上一致。这里把[二荷回归纪录](../onset/recurrent.md)的 $\beta\ge p$ 提高到 $\beta\ge x$。

令 $U_j=\log_2 X_{2^j}$，
$$
 H_j=\max_{0\le i\le j}(U_i-\ell i),\qquad h_j=H_j-H_{j-1},
                \qquad D_j=H_j-U_j+\ell j .
$$
$h_0=0$，其余 $h_j$ 非负有界，因为盒和固定倍率可比。在 $U_n/n\to x$ 的列上 $H_n/n\to x-\ell$，下界取 $i=n$，上界来自上指数定义。将 $(h_j,D_j,U_j-U_{j-1})$ 和所有正有理 $t$ 的轴值比 $g_{\lfloor 2^j t\rfloor}/g_{2^j}$、$b_{\lfloor 2^j t\rfloor}^2/b_{2^j}^2$ 一起紧化，允许 $D_j$ 和轴值比取无穷。缺项任意补齐。按[纪录上升量的平稳化](../onset/recurrent.md#只对纪录上升量取平稳极限)，沿此列取平移经验律的极限，选遍历分量使 $\bar h=\mathbb E h_0\ge x-\ell$。

每个 $h_j>0$ 的典型样本位置都由真正的 $\ell$ 磁纪录逼近。选择典型的 $h_0>0$ 样本，从逼近原点的纪录取 (1) 及磁链。任何固定整数 $k$ 的
$$
              M_k=\lim X_{2^k R}/X_R
                   =\frac{\int_{Q_{2^k}}G(|y|_2)\,dy}
                          {\int_{Q_1}G(|y|_2)\,dy}
$$
存在且严格正。这里用固定倍率比值的紧化与磁旋转，原点质量由普通纪录消去。样本中 $h_k>0$ 的每个 $k$ 上有
$$
          M_k\asymp 2^{3k}G(2^k)
$$
且常数与 $k$ 无关，因为 $R$ 与 $2^k R$ 都可按同一普通纪录比较轴值及盒和。沿正负两个方向的这些 $k$ 用恒等式
$$
        \log_2 M_k-\ell k=\sum_{j=1}^k h_j+D_0-D_k ,
$$
其中负 $k$ 取负向和。这时两个 $D$ 均为零。由遍历定理得到 $\log_2 M_k/k\to\ell+\bar h=\beta$。这些指标在两方向都有正密度且同向相邻指标的比值趋一，故按 $G$ 递减夹逼，再用 (2) 得 (3)。由 $tG(t)$ 递减知 $\beta\le2$。

回归由双向 Poincaré 回归，按轴值递减与连续性从有理数上的收敛得到局部一致。回归位置还可保持 $h_k$ 有正下界，故各次都能以同一常数的格点纪录实现。若 $\beta=2$，如[原回归证明](../onset/recurrent.md#读两端增长)，平稳的非负增量
$-\log_2(2G(2^k)/G(2^{k-1}))$ 的平均为零，故几乎处处恒零，$G(t)=1/t$。若 $\beta<2$，则 $\mu$ 无零原子，总质量无限，正质量支撑积聚到零。没有从 $\beta\ge x$ 推出相等。

## 第二种选择，在上指数处接触幂函数

另可取一列使
$$
       \boxed{\qquad G(t)\le t^{x-3}\quad(0<t<\infty),
                       \qquad G(1)=1 .\qquad}                      \tag{4}
$$
这里保留常数一。令 $\delta=2-x$，$d\pi(m)=e^{-m}\mu(dm)$。则 $\pi$ 是概率，且
$$
 \boxed{\quad
       \int e^{-u m}\,d\pi(m)\le(1+u)^{-\delta}\quad(u>-1),\qquad
           \mathbb E_\pi m=\delta,\quad
                    \operatorname{Var}_\pi m\le\delta .
       \quad}                                                       \tag{5}
$$
故 $x=2$ 时此选择也是牛顿核。$x<2$ 时排除了无质量原子，若 $\mu$ 只有一个质量，则必为 $2-x$。这里不同时要求 (3)。

为证，先注意 $\limsup_n\log_n g_n=x-3$，其中 $n$ 取全部正整数。上界由 $g_n\lesssim X_n/n^3$，下界取[达到上指数的普通纪录](relay.md#无需-w-的预算)。令 $0<\epsilon<x-\ell$。取任意晚的整数 $r$ 使 $r^{3-x+\epsilon}g_r$ 达到历史最大，再在整数 $l\ge r$ 上最大化 $l^{3-x-\epsilon}g_l$ 得 $R$。前一量沿子列发散，后一量趋零。两次选择合用给
$$
        g_l/g_R\le
       \begin{cases}
         (R/l)^{3-x+\epsilon}& l\le R,\\
         (l/R)^{x-3+\epsilon}& l\ge R .
       \end{cases}
$$
首式与轴向上界求和得 $X_l\lesssim R^3 g_R(l/R)^\ell$ 于 $l\le R$。因此 $X_l/X_R\lesssim(l/R)^\ell$。取最接近的较小二进半径，普通纪录仍成立，因盒和固定倍率可比，故有 (1) 及磁链。再取 $R$ 与二进半径之比收敛的子列，按这个固定倍率重定标。$g,b$ 在此倍率的局部一致收敛与正性由分离格差和磁链保证，故原整数 $R$ 上仍有 (1)、(2)。令 $\epsilon\downarrow0$ 并让 $r\to\infty$ 即得 (4)。

由 (2) 直接在 $t=1+u$ 代入 (4)，得到 (5) 首式。两边在 $u=0$ 取等，故一阶导相同，对数的二阶导左边不大于右边。由于 $u=0$ 是内点，所有这些导数均可在积分内计算，得到后两项。
