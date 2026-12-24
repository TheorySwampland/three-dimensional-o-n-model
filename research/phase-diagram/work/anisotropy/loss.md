# 长管场上按行控制平方根差

**研究推导，待复核。** 对三维最近邻铁磁单位球面 $N\ge3$，设 $\beta\in\mathcal D_N$，$G$ 是零场偶周期极限中的点积，$g(r)=G(r e_1)$，$X_R=\sum_{|x|_\infty\le R}G(x)$。令
$$
       a=\frac{27-\sqrt{213}}{12}=1.033790\ldots,\qquad p=3-a .
$$
则
$$
 \boxed{\qquad
   \limsup_{R\to\infty} R^p g(R)>0,\qquad
   \limsup_{R\to\infty} R^{-a} X_R>0 .
       \qquad}                                                       \tag{1}
$$
对 $N=3,4$ 已有[更大的指数](../disorder/stiff.md)。这里把[轴向纪录的场](../disorder/crest.md)稍作增强。用[两个背景的半圆](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)在有限管内直接估计行和，不必对每个远点都付一次平方误差。

## 在管内收取总损失

沿用[局部探针](../disorder/probe.md#结论)的假设和记号。特别场为 $t\mathbf1_A$，$k_i=\sum_{j\in A}K_{ij}$，$K_{ij}$ 是零场的单轴二点，横向二点记作 $T_{ij}(t)$，$S$ 上界 $k_i$，$M=tS,\ \delta=S M^{6/5}$。则
$$
   \sum_{i,j\in A}
           \left(\sqrt{T_{ij}(t)}-\sqrt{K_{ij}}\right)^2
                     \le C |A| S\delta .                             \tag{2}
$$
确实，在半圆式 (4) 中一端取零，另一端取 $t\mathbf1_A$，以 $m_i(t)$ 记纵向一次矩，得
$$
     \sum_{j\in A}\sqrt{K_{ij}T_{ij}(t)}
                   \ge m_i(t)/t=\sum_{j\in A} T_{ij}(t) .
$$
所以第 $i$ 行的开方差平方和至多 $k_i-m_i(t)/t$。用[探针的式 (3)、(5)](../disorder/probe.md#总误差)，对所有行求和后此差至多
$$
       \int_0^t C |A| S (u S)^{6/5}\,\frac{du}u
                  \le C' |A| S\delta .
$$
有限支撑的全格版本同样成立，半圆式可固定 $A$ 传到极限，微分式的全格说明见该文末节。

特别是 $0\le w_{ij}\le1$ 的任意权都有
$$
 \begin{aligned}
    \tfrac12\sum_{i,j\in A}w_{ij}K_{ij}-C |A| S\delta
     &\le\sum_{i,j\in A}w_{ij}T_{ij}(t)\\
     &\le 2\sum_{i,j\in A}w_{ij}K_{ij}+C |A| S\delta .
 \end{aligned}                                                       \tag{3}
$$
这里的常数与支撑的长宽比无关。

## 取纪录及时间窗

已有序时 (1) 直接成立。否则反设 $r^p g(r)\to0$，按[局部上界的选择](../disorder/crest.md#选择局部上界)取无界的纪录列 $R$，令 $\ell=R^p g(R)$。对 $r\ge1$ 有
$$
       r^p g(r)\le\ell\max(1,(R/r)^{1/4}),\qquad \ell\to0 .
$$
该选法仅用切面下界及 $2-p<1/4$。取 $x=(x',x_3)$，$A=\{|x'|_\infty\le R,\ 0\le x_3\le L\}$，$L\ge R$，并置
$$
      S=C_0\ell R^a,\qquad
      b=\tfrac56(3a-2),\qquad M=R^{-b},\qquad t=M/S,\qquad
      n=\lceil R^{3-2a}\rceil .
$$
$C_0$ 足够大时 $k_i\le S$ 且 $\sum_i k_i^{16/5}\le C|A|S^{16/5}$。证明同[纪录列估计](../disorder/crest.md)，在三维距离小于 $R$ 时用 $p+1/4<3$，沿时间卷积后远处的二维求和用 $(p-1)16/5>2$。这里 $S\gtrsim R$，且
$$
      \delta=S M^{6/5}\asymp\ell R^{2-2a}\to0,
            \qquad S\delta\asymp\ell^2 R^{2-a}.                       \tag{4}
$$

取横截面测试 $\phi(x')=(1-8|x'|_\infty/R)_+$。定义 $\nu$ 为[长管时间平均](../disorder/rod.md)的聚点。固定时差时向上、向下分别移动有限层不影响平均的极限。以 $A_\infty=\{|x'|_\infty\le R\}$，$\sum_i^*$ 表示 $i\in A_\infty$ 第零层之和，记
$$
     \mathcal W=\frac{t^2}2\sum_i^*\sum_{j\in A_\infty}
                       [\phi(i')-\phi(j')]^2\nu(Y_iY_j).
$$
如[转角代价下界](../disorder/crest.md#转角代价的下界)，可取正比例第零层点 $i$ 和每点至少 $cR^3$ 个距它至多 $2R$ 的位移，端点均在管内，测试差绝对值至少 $1/2$，而 $G(j-i)\ge c\ell R^{-p}$。在有限管内对这些位移取 (3) 的下界，按时间长度除后送 $L\to\infty$。所用位移有限，且所有端点取在管内的限制只影响比例趋零的起末时间。由 (4)，
$$
       \mathcal W\ge c t^2 R^2 S - C t^2 R^2 S\delta
                          \ge c' t^2 R^2 S .                         \tag{5}
$$

[长管反射截断 (6)、远时差 (7)](../disorder/tube.md#转动与时间截断)给
$$
    \mathcal W\le C M^2+\sum_{|d|\le n}|c_{ZY}(d)-c_{XY}(d)|
                         + C(n^{3-2p}+ S M^2\delta).
$$
其中 $c_{AB}$ 是同一平面内由 $\nabla\phi$ 加权的角流的时间自相关，$X$ 是场轴，$Y,Z$ 为正交的空轴。远时差仍按原证明，平方误差在[探针式 (1)](../disorder/probe.md#结论)已经可用。近时差按[三个零向量](null.md)及[近处不再切边](../disorder/crest.md#近处不再切边)逐项上估。两条梯度边的端点均在管内，梯度乘积至多 $C R^{-2}$，所以近项至多
$$
     C M^2 R^{-2}\sum_i^*\sum_{j\in A_\infty,\ |j_3|\le n}\nu(Y_iY_j)
                \le C M^2 (n R^{2-p}+ S\delta).
$$
末步用 (3) 上界后取时间平均。零场项在每一层直接用 $G(x)\le C(1+|x|_\infty)^{-p}$，而 (2) 中的总误差只收取一次。

综上由 (5) 有
$$
       \frac{R^2}{S}\le
        C\left(1+n R^{2-p}+ S\delta+M^{-2}n^{3-2p}\right).
$$
右侧为 $O(R^{2-a})$，因为
$$
 (3-2a)+(a-1)=2-a,\qquad
 \tfrac53(3a-2)-(3-2a)^2=2-a .
$$
后一式等价于 $12a^2-54a+43=0$。左侧为 $R^{2-a}/(C_0\ell)$，矛盾。由[轴向局部平均 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)得第二个结论。这里仍须选纪录列，未得所有尺度的同一幂下界。
