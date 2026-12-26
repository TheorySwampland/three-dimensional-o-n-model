# 退火指数质量不随选向纯态转动

研究推导，待复核。三维最近邻球面，固定有限 $N\ge2$，$\nu$ 为空间立方对称且有整点面反射正性的平移不变零场 Gibbs 态。尤其可取任一有序点的选向纯态，由纵场正的周期逼近保证这些性质。记录固定 $a=1,2$ 维块的长度，取 $a<N$，不要求垂直于磁化。沿用[平层切段](mass.md#先切出一个平层)的 $K_{B,\gamma}^r$，$\gamma>0$ 任意固定。$H^\nu_\gamma(x)=\nu K^r_{\infty,\gamma}(0,x)$。先平均再取指数质量。

## 只看有限平层

设 $l\ge1$，$S$ 为 $[0,l]\times\mathbb Z^2$ 的任意有限诱导子图，$u,v$ 分别在首末面。定义
$$
             m_{\rm lay}^\nu=\inf_{l,S,u,v}
                          \frac{-\log\nu K^r_{S,\gamma}(u,v)}l .
$$
有
$$
 \boxed{\quad
    \lim_{n\to\infty}\frac{-\log H^\nu_\gamma(n e_1)}{n}
       =\lim_{n\to\infty}
          \frac{-\log\max_{|x|_\infty=n} H^\nu_\gamma(x)}{n}
       =m_{\rm lay}^\nu .
        \quad}                                                       \tag{1}
$$
这一数值对原态的任意共同内部旋转不变。特别在同一有序点，各选向纯态、各方向的固定秩投影共用一个值，记为 $\bar m_a(\gamma)$。当 $R=|x|_\infty\ge3$，
$$
   \boxed{\qquad
            H^\nu_\gamma(x)\le C_\gamma R^4
                                  e^{-m_{\rm lay}^\nu (R-2)} .
       \qquad}                                                       \tag{2}
$$
$C_\gamma$ 在正紧区间可统一。因此若退火的第一分量磁化率为 $\widehat\chi^\nu_\gamma=\sum_x H^\nu_\gamma(x)$，则
$$
              \widehat\chi^\nu_\gamma
                           \le C\big(1+(m_{\rm lay}^\nu)^{-7}\big).
                                                                    \tag{3}
$$
取值零时右侧按无穷处理。单点有限作用及方向增耦合使 $H$ 与去掉振幅的单位方向点积平均一致可比，故 (1) 的两个极限也可去掉振幅。

证明 (2) 时在任意大有限自由图给定 $r$，取从原点到 $x$ 的单色配对链，停在第一次抵达 $\partial Q_R$。按先到达的面分组，暂取正第一坐标面。标记最后从层零走向层一的步，以及首次走入层 $R$ 的步。这两步之间整个段都在 $Q_R$ 与 $[1,R-1]\times\mathbb Z^2$ 的交中。用[受限段的上界 (3)](mass.md#先切出一个平层)，丢掉首尾两段的核。标记步至多 $C R^4$ 种选择，每一项按平层定义支付。体积趋于全格得 (2)。这比先使两端的全路留在更大截断盒所需的条件更少。

反向用[真实记录的平层反射 (4)](mass.md#用记录的面反射拼接)。对任意所列平层，把相应有限核沿第一坐标交替反射 $2j$ 次，记乘积为 $F_j$。则
$$
    0\le F_j\le K_{\infty,\gamma}^r(u,u+2jl e_1),\qquad
                      \nu F_j\ge(\nu K^r_{S,\gamma}(u,v))^{2j}.
                                                                    \tag{4}
$$
补足有界步数只损失固定倍，故 (1) 成立。下面对 (4) 只使用 $F_j$ 读到的细管。

## 共同转角只需次线性的空间代价

固定内部一个旋转平面，$R_t$ 为其中转角 $t$ 的矩阵。$n=2jl$，先固定 $l,S$ 及两个面端。取有限支撑 $\psi_i\in[0,1]$，在 $F_j$ 读到的全部位置为一，且
$$
                       E(\psi)=\sum_{ik:i\sim k}
                              (\psi_i-\psi_k)^2=o(n).
$$
例如在第一坐标的 $[0,n]$ 取一，向两端各用 $n$ 步线性降到零。再乘一个横向因子。设 $w$ 为覆盖给定平层横截面的固定半径，$b$ 为横向最大模距离，使用
$$
          \left[\frac{\log(n/(w\vee b))}{\log(n/w)}\right]_+ .
$$
在横向每个半径 $b>w$ 只有 $O(b)$ 条径向边，给出 $O(n/\log(n/w))$。横向因子的平方和至多 $C_w n^2/\log^2(n/w)$，故纵向费用更小。

令 $U_t$ 在每个点转动 $t\psi_i$，$\Delta_t$ 为转后作用减原作用。局部 DLR 换元给
$$
            \nu[(F\circ U_t)e^{\Delta_t}]=\nu F.
$$
对任一 $b>0$，由每边转角的二阶 Taylor 余项，
$$
                    -b\Delta_t-\Delta_{-bt}
                         \le C\beta (b+b^2)t^2 E(\psi).
$$
故 $\nu e^{-b\Delta_t}\le e^{C\beta(b+b^2)t^2 E(\psi)}$。对 $0<p<1$ 取 $b=p/(1-p)$，用 Hölder 及 $F_j\le1$ 得
$$
      ((R_t)_*\nu) F_j=\nu(F_j\circ U_t)
          \le (\nu F_j)^p \exp(C_{\beta,t,p}E(\psi)).
                                                                    \tag{5}
$$
把 (4) 的下界用于左边，右边用 (4) 的逐表上界。取对数除以 $n$ 后先送 $j\to\infty$，再送 $p\uparrow1$，得
$$
               m_{\rm lay}^\nu\le
                   -l^{-1}\log ((R_t)_*\nu)K_{S,\gamma}^r(u,v).
$$
取下确界并反向转动即知相等。有限个平面转动足够。这里仅以固定横截面的细管作试验，整条无限图的记录律可以互相奇异。

(1)–(5) 不涉及给定典型记录后的指数质量。特别是[横向符号的正质量](../doubling/speed.md#结论)和[横向圆周的正质量](../doubling/radius.md#结论)可以与退火质量极小同时出现。
