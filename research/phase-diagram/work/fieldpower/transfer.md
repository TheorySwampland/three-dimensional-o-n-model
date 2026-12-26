# 弱场幂次取到原上界时的两种传输

研究推导，待复核。沿用[球面投影前缀](prefix.md)的记号。三维齐次偶周期图，$N\ge3$，$\beta$ 在正紧区间，$0<h\le1$。用 $M$ 表示有限图每点磁化，$G_{id}=\langle Y_iY_d\rangle$ 为原图的横向核。令
$$
       u=M^{1/5},\qquad s=M/h,\qquad
       \mathbb E=P_i/P_i(1),\quad x=m_i,\quad y_j=m_j,\quad
       w_j=h\sum_d K_{jd},\quad U_j=E_a(z_i\bar z_j).
$$
这里 $i$ 任意固定。$K$ 是正交补的一轴二点，$T$ 是给定平方半径后活动平面的 $Y$ 二点。下面只用到 (1) 中的假设，尤其不要求任何随温度的单调性。

## 结论

假设存在固定 $b>0$，使
$$
                      h(M-h M')\ge b M^{16/5}.                     \tag{1}
$$
取 $M$ 充分小。存在常数 $c>0$ 使 $t=cu$ 满足
$$
                     \Pr(x>2t)\asymp u^6.
$$
令 $F=(x-t)_+\wedge t$。在前缀、半径和一个点 $j$ 的联合空间上定义两份测度
$$
 \begin{aligned}
   d\mu &=\frac2D K_{ij} y_j\,\partial_jF\,d\mathbb P,\\
   d\nu &=\frac2D T_{ij} w_j\,\partial_jF\,d\mathbb P ,
 \end{aligned}                                                       \tag{2}
$$
对 $j$ 用计数测度，$\mathbb P$ 是 $\mathbb E$ 对应的概率。两式归一常数相同，$D\asymp u^8$。任给固定 $\epsilon>0$，除各自概率至多 $\epsilon$ 的部分外，
$$
 \boxed{\begin{array}{lll}
    \mu\ \text{下}& U_j\asymp y_j/u,& w_j\le C u^5 K_{ij},\\
    \nu\ \text{下}& U_j\asymp u y_j,& K_{ij}\le C u^5 w_j .
 \end{array}}                                                        \tag{3}
$$
常数允许依赖 $b,\epsilon$ 及模型参数范围。第一行还有一个同时适用于全部空间点的界。存在同一个事件 $E$，$\mu(E)\ge1-\epsilon$，其上第一行的 $U_j$ 比较成立，且
$$
         \boxed{\qquad
         \int_E \frac{K_{jd}}{K_{ji}}\,d\mu\le C G_{id}
                           \quad\text{对每个 }d .
              \qquad}                                               \tag{4}
$$
对 $d$ 求和后是 $Cs$。因而 (3) 的两种传输对应于正交补第 $j$ 行截然不同的位置。以 $K_{ji}/\sum_d K_{jd}$ 表示该行给 $i$ 的归一质量，第一行至少是 $c/s$，第二行至多是 $C M^2/s$。

## 在转动公式里保留一枚末端

对 $k\ge1$ 写
$$
      G_k(i,j)=E_a(z_i^k\bar z_j),\qquad
      L_k(i,j)=\frac{G_k(i,j)-H_k(i,j)}{2k}
              =\frac1k E_a(Y_j\Im z_i^k).
$$
特别 $L_1=T$，且 $L_k\ge0$。在实配对中，$Y_j$ 只能与 $i$ 的一枚腿相连，选择数消掉分母 $k$，其余 $k-1$ 枚同号腿都去场端。对圆周作共同旋转还有 $h\sum_j L_k(i,j)=C_k(i)$。

对每个 $d$ 有
$$
 \begin{aligned}
    \mathbb E [L_k(i,d)F]
       &=\mathbb E [K_{id} C_{k-1}(i)F]
             +2\sum_j\mathbb E [K_{dj}L_k(i,j)\partial_jF],\\
    \mathbb E [C_k(i)F]
       &=\mathbb E [w_i C_{k-1}(i)F]
             +2\sum_j\mathbb E [w_jL_k(i,j)\partial_jF].
 \end{aligned}                                                       \tag{5}
$$
第一式只需对 $Z_d\Im(z_i^k)F/k$ 作 $Y,Z$ 共同转动，场不动。再对 $d$ 乘 $h$ 求和即为第二式。与[复转动 (3)](prefix.md#带荷转动)比较，得到
$$
   \sum_j\mathbb E[K_{ij}H_{k-1}(i,j)\partial_jF]
           =\sum_j\mathbb E[w_j L_k(i,j)\partial_jF].
                                                                    \tag{6}
$$
这些公式对其它递增光滑 $F(a)$ 也成立。上述分段线性截断取递增光滑逼近即可。给定 $\gamma,\rho$ 后，$m_i$ 在平方半径内部解析且随 $a_i$ 严格递增，后一点由显式半径和正场的 Ginibre 比较可见。因此截断的两个转折点是零测集。

还要用以下固定末端的上界
$$
                         \mathbb E L_k(i,d)
                              \le C_k M^{k-1} G_{id}.               \tag{7}
$$
确实，先不除 $P_i(1)$，像[加回一枚同号荷](prefix.md#加回一枚同号荷)那样反向接回前缀。除 $i$ 到 $d$ 的指定路径外，现在共有 $k$ 条从 $i$ 到真实场腿的指定路径。插回的那一条一定通到场腿，放宽这一个标号限制只改变固定倍数。反向代价是 $i$ 的普通度数的二次多项式，$d=i$ 时计入该处多出的一枚外腿即可。

从这 $k$ 条路各取下末端的一枚真实场腿，保留其位置和系数 $h$。用横向复标签 $Y+\mathrm i Z$ 标在 $i$ 的 $k+1$ 枚外腿，用共轭标签标在 $d$ 和取下的各场端。放宽配对限制后均为非负项。固定所有末端时的度数多项式可由[有限荷的局部度数矩](../disorder/charge.md#有限荷下的局部度数)吸收。那里对 $Y,Z$ 平面用固定余荷的占用矩，在正交补中保留真实 $X$ 场，放大局部参数只付有界因子。取下的 $k$ 枚场腿本身至多使度数改动 $k$。最后对末端求和，用[横向同号矩界](../disorder/move.md#在球面图上固定一个横向平面)中取一张源表 $h\mathbf1+\lambda e_d$ 的一次 $\lambda$ 系数，或直接用[逐项配对上界](../../../ising-to-o-n/work/phase-diagram/wick.md)，得到 $C_k M^k G_{id}$。除以 $P_i(1)\asymp M$ 即得 (7)。

## 选择截断

由[投影式 (2)](prefix.md#前缀测度)、平移和 (1)，
$$
   \mathbb E[x A_i]\gtrsim u^{11},\qquad
   \mathbb E C_k(i)\le C_k u^{5k}.
$$
单位圆周的[二次幂比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)乘回半径后给
$$
        A_i\ge x^4,\qquad C_3(i)\ge x A_i^2\ge x^5 A_i.
$$
因此在 $x\le 2cu$、$x\ge Bu$、$A_i\ge B u^4$ 三部分，$x A_i$ 的积分依次至多为 $C c u^{11}$、$C B^{-4}u^{11}$、$C B^{-1}u^{11}$。取 $c$ 小、$B$ 大，剩余部分的概率至少是 $c' u^6$。相反上界只用 $A_i\ge x^4$。

由 (5)、(6) 在 $k=1$ 时的公式，(2) 的两份质量可取
$$
              D=\mathbb E[(x-w_i)F].
$$
其中 $\mathbb E[x F]\asymp u^8$，上界用 $x\mathbf1_{x>t}\le t^{-3}A_i$，下界用刚证的概率。又
$$
          \mathbb E[w_i F]\le t^{-3}\mathbb E[w_i A_i]
                             =t^{-3}\mathbb E C_3(i)\le C u^{12}.
$$
这就证明了归一断言。

## 两种权强制的角相关

以下隐去 $i,j$，将 $U_j,y_j$ 写成 $U,y$。由 (5)、(6) 和 $F\le t$，有
$$
 \begin{aligned}
    \int H_1/y\,d\mu &=\int L_2/T_{ij}\,d\nu\le C u^3,\\
    \int H_2/y\,d\mu &=\int L_3/T_{ij}\,d\nu\le C u^8 .
 \end{aligned}                                                       \tag{8}
$$
给 (5)、(6) 换用 $k=1$ 和递增测试 $A_i F$，舍去 $\partial_j A_i$ 的非负项，得到
$$
    \max\left\{\int A_i\,d\mu,\int A_i\,d\nu\right\}
          \le \mathbb E[x A_i F]/D\le C u^4 .
$$
最后用 $xA_i\le A_i^{4/5}C_3(i)^{1/5}$ 和 Hölder。故两份测度下都可限制到 $A_i\le C_\epsilon u^4$，且各自 (8) 中的比值都满足相应逐点上界，所失质量任意小。

以下几条都在单张条件圆周上。三点比较给 $xy\le U\le y/x$，双角 Gram 给
$$
 \begin{gathered}
       H_1 U\ge x^2 y^2,\qquad H_2 y\ge x^2 H_1^2,\\
       G_2 y\ge x^2 U^2,\qquad G_3 U\ge x^2 G_2^2 .
 \end{gathered}                                                       \tag{9}
$$
确实在[移动偶极](../disorder/move.md#圆周上的三点)的
$C(p+q)C(p-q)\ge C(p)^2 C(q)^2$ 中分别沿 $j$ 或 $i$ 移动一个标签，场端都在共同鬼点。乘回半径时右侧只可能多出至多一的因子。另有 $H_k\le C_k(i)y$，由[同号比较](../anisotropy/harmonic.md#改变场强的两个界)或圆周逐路削弱。

在 $\mu$ 下，$H_1\le C u^3 y$，故 $U\gtrsim y/u$。在 $\nu$ 下，$G_2=4 L_2+H_2\le C(u^3 U+u^4 y)$，其中用了 $0\le 2T_{ij}\le U$。结合 $G_2\ge x^2 U^2/y$，即得 $U\lesssim u y$。这里两边都用了 $t<x<2t$。

## 正交补的位置

在上一段 $\mu$ 的保留部分，(9) 给
$$
         G_3\ge x^6 U^3/y^2\gtrsim u^3 y,\qquad
         H_3\le C_3(i)y\le x A_i y\lesssim u^5 y .
$$
故在这一同一事件 $E$ 上 $L_3\gtrsim u^3 y$。对每个 $d$ 用 (5) 首行和 (7) 有
$$
   \int_E\frac{K_{jd}}{K_{ji}}\,d\mu
       \le \frac C{u^3 D}\mathbb E[L_3(i,d)F]
       \le C u^{-10} M^2 G_{id}.
$$
这就是 (4)，乘 $h$ 求和后用 Markov 给 (3) 第一行的 $w_j$ 界。

在 $\nu$ 的保留部分，(9) 则给
$$
               H_2\ge x^6 y^3/U^2\gtrsim u^4 y
                                \gtrsim u^3 T_{ij}.
$$
因此该部分上 $K_{ij}/w_j$ 关于 $\nu$ 的积分至多为
$C u^{-3}\int (H_2/y)d\mu\le C u^5$。再用 Markov 即得第二行。

两种权的总质量相同，但它们在点 $j$ 和半径表上的分布可以不同。以上推导未把 (3) 的两行同时施加在一份样本上。要排除 (1)，仍需利用这两份权来自同一个径向导数的限制。
