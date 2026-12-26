# 同一个长键检验分开阈值差与重入

研究推导，待复核。三维最近邻，固定有限 $N\ge2$。沿用[实际点积](distance.md)的 $D_\beta(x,h)$，零场取偶周期极限，写
$$
 P=P_\beta(h)=p_\beta(h)-p_\beta(0),\quad M=\partial_h P,\quad
 d=D_\beta(e_1,h)=\tfrac13\partial_\beta P.
$$
最后一步用平移不变态的键能唯一，见[选逆温度](../../../ising-to-o-n/work/periodic-threshold/response.md#选逆温度)。取充分大的固定 $L$，对每个 $\beta,h$ 读一个实变量
$$
 R=\lceil L P^{-1/3}\rceil,\qquad
 Y_\beta(h)=\min_{R\le |x|_2\le 2R}D_\beta(x,h).
$$
下文给出原模型中 $Y$ 的下界和温度积分判据。**还没证明判据所需的短键比较。**

## 长键的符号

* 若 $m_*(\beta)=0$，对所有充分小的 $h$ 有 $Y_\beta(h)\ge M^2/2$。常数 $L$ 及小场上限在正紧温区间上一致。
* 若 $m=m_*(\beta)>0$，有
  $$
        \lim_{h\downarrow0}\frac{Y_\beta(h)}{hR}
                    =\frac{(N-1)m^3}{8\pi\rho^2}>0.
                                                               \tag{1}
  $$
  这次收敛只在有序内部紧区间上一致。

第一条用[正场尺度外的长键](../../../ising-to-o-n/work/periodic-threshold/response.md#正场尺度外的所有长键)。说明一般方向及 XY。令 $G(x)$ 为零场点积二点，$X_l=\sum_{|x|_\infty\le l}G(x)$，$l=\lceil P^{-1/3}\rceil$。在 $m=0$，周期极限平移混合。[块最大相关](../../../ising-to-o-n/work/continuity/maximal.md)给 $X_s/s^3\le C(l/s)X_l/l^3$，$s\ge l$，由 $l$ 块的方差对数目为 $O((s/l)^3)$ 的块相加，每块与其它块的最大相关之和为 $O((s/l)^2)$。[盒子比较](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)给 $X_l/l^3\le C(P/h)^2$。[轴向平均](../../../ising-to-o-n/work/periodic-threshold/chord.md)给 $G(x)\le C X_s/s^3$，$s=|x|_\infty$。以上各步同样允许 $N=2$。故在指定环带上 $G(x)\le M^2/2$。正场点积至少为 $M^2$，$N\ge3$ 用[协方差支配](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)，$N=2$ 的余弦协方差用 Ginibre，正弦二点用给定余弦后的铁磁符号图。第二条直接由[长键小场式 (4)](distance.md#有序分支上所有长键的实际场响应)，因为此时 $P\sim m h$，$hR^2\to0$，且环带包含 $R e_1$。

## 若两阈值分离

固定 $1\le\tau<9/8$，记 $q=1+\tau/3$，$\epsilon=2-16q/11>0$。在 $Y>0$ 处置
$$
 U_\tau(\beta,h)=\frac{[d]_+}{P^{\tau/3}Y},\qquad
 V(\beta,h)=\frac{[-d]_+}{P}.
$$
$Y\le0$ 时将两个读数置零。特别在任一给定的正逆温度点，小场时定义中的删去条件最终都不用。若 $\beta_*<b<\beta_c$，则
$$
 \boxed{\qquad
    \int_{\beta_*}^{b}U_\tau(\beta,h)\,d\beta
       \le C h^\epsilon
           \exp\left(3q\int_{\beta_*}^{b} V(\beta,h)\,d\beta\right).
 \qquad}                                                            \tag{2}
$$
在这个区间 $Y\ge M^2/2\ge P^2/(2h^2)$。令 $T(\beta)=3\int_{\beta_*}^\beta V(\gamma,h)\,d\gamma$，则
$$
        (e^T P)'=3 e^T[d]_+,\qquad
  -\partial_\beta(e^T P)^{-q}
                 =3q e^{-qT}\frac{[d]_+}{P^{q+1}} .
$$
从左端积分，使用[任意分量数弱场下界](../disorder/average.md)给的 $P_{\beta_*}(h)\ge c h^{16/11}$，即得 (2)。对其它 $\beta$ 没有使用周期磁化率是否发散的信息。若有更强的 $P_{\beta_*}(h)\ge c h^a$，可直接改为 $\epsilon=2-aq>0$。

特别在 $\tau=1$，若负部积分有界，则几乎每个 $\beta\in(\beta_*,b)$ 沿二进小场有
$$
          [d]_+=o\big(h^{\epsilon'}Y/R\big)
                     \qquad(0\le\epsilon'<2/33).
$$
直接将 (2) 乘 $h^{-\epsilon'}$ 求和即可。对 XY 由 Ginibre 有 $V=0$。这个结论在每个固定的温度区间上选出几乎所有温度，无须在每个场强上重新挑一个最大点。

## 若有有序分支的有限右端

取分支内一点 $a$，有限右端为 $b$。则
$$
               \liminf_{h\downarrow0}\int_a^b V(\beta,h)\,d\beta
                                      =\infty.                      \tag{3}
$$
确实对每个 $\beta\in[a,b)$，由 (1)、[最近邻响应 (2)](distance.md) 和 $P/h\to m$ 有 $V\to[-m']_+/(3m)$。由 $m$ 在分支上光滑且在 $b$ 连续取零值，这一极限不可积。使用 Fatou 即可。特别地，(3) 只统计了那些**每一条指定长键都严格增大**而最近邻变小的温度。这里没有在 $b$ 处交换小场极限和积分。

## 还需哪一种比较

所以，以下两条合起来足以推出 $\beta>\beta_*\Rightarrow m_*(\beta)>0$。

* 对任一正紧区间 $I$，存在一列 $h\downarrow0$ 使 $\int_I V$ 有界。这一条即可排除重入。
* 在每个非退化正紧区间 $I\subset(0,\beta_c)$ 上，沿上一条可用的同一列场，某个 $1\le\tau<9/8$ 有 $h^{-\epsilon}\int_I U_\tau$ 无界。只要求在 $\beta_*$ 为内点或左端的区间上验证即可。这一条和第一条在该区间的版本给阈值重合。

例如对所有小场，若只在 $Y>0$ 时有
$$
          d+C(\beta)P\ge w(\beta)P^{\tau/3}Y ,
$$
其中 $C\ge0$ 局部可积，$w\ge0$ 在所需每个温区间的积分为正，便已足够。这里要在 (2) 的推导里改用 $T'=3C$，直接对 $(e^T P)^{-q}$ 积分即可。此例没有要求 $d$ 在所有温度非负，也没有要求 $\mathcal D_N$ 是区间。尚缺实际最近邻能量达到这种比较的机制。
