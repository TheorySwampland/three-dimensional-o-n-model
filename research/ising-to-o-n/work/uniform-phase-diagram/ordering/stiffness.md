# 三维球面模型中剩余刚度与磁化同时消失

三维最近邻单位球面铁磁，固定 $2\le N<\infty$ 和 $0<\beta<\infty$。记 $m$ 为最大体磁化，$g$ 为一个单位旋转平面的体化学势增压，$\rho_*$ 为[体刚度](../../continuity/pressure-stiffness.md)，在有序区选含磁化方向的平面。以下为研究证明，待复核。

## 结论

对全部这些 $N$，
$$
 \boxed{\qquad
       \inf_{t>0}\frac{2g(t)}{t^2}
       =\lim_{t\downarrow0}\frac{2g(t)}{t^2}
       =\rho_*=
        \begin{cases}
             0,&m=0,\\
             m^2/A_T,&m>0 .
        \end{cases}
       \qquad}                                                       \tag{1}
$$
$A_T$ 为纯态单个横向分量的牛顿核系数。**新的一项是 $N=3,\ m=0$。** 由[零磁化的正场幂上界 (1)](power.md#结论)有 $M(h)\le C h^\alpha$，$\alpha>0$，与[正剩余刚度所需的慢衰减 (1)、(7)](deficit.md)矛盾。其余各项分别由[体二次系数](../../continuity/pressure-reverse.md)、[正交平面的荷合并](../../continuity/charge-sum.md)和[圆周模型](../../continuity/onset.md)得到。

特别地，对于每个有限 $N\ge2$，$\rho_*(\beta)$ 在全部正逆温度上连续，取 $\beta_j\to\beta,\ t_j\ne0,\ t_j\to0$ 同时有 $2g_{\beta_j}(t_j)/t_j^2\to\rho_*(\beta)$。在 $m=0$ 时，所有平面的角流有[变温低频极限](../../continuity/thermal-limit.md)中的高斯白噪声结论。在[两个端点](../../continuity/sphere.md)分别固定温度、取严格零场时，体积平方根定标的流与任一方差规范的磁场子列极限独立。这里均直接用所引结论，三分量需要的零刚度已由 (1) 补足。

## 三分量的速度

设 $N=3,\ m=0$。沿 $X$ 加齐次正场，令 $\rho(h)$ 为 $XY$ 平面此时的刚度，$s_n$ 为零场相距 $n$ 步的两齐向固定面之间的单位面积角曲率。则存在 $c,C>0$ 使
$$
 \boxed{\qquad
       \rho(1/r)+r^2 g(1/r)+r s_r
                  \le C(\log\log r)^{-c},\qquad r\ge 16 .
       \qquad}                                                       \tag{2}
$$
末项只在整数处取。常数在固定正紧逆温度区间的全部零磁化点上一致。

为给出速度，保留[小正场的有限柱式 (4)–(6)](deficit.md#二保留小正场作倍增)的加性误差，不假定 $\rho_*>0$。仍取横宽 $l=\lceil t^{-4}\rceil$、时长 $l^3$。合并[平板上界 (1)](slab.md)后对 $0<t$ 充分小有
$$
    \left(1+\frac{c_0}{\log\log(1/t)}\right)\rho(h)
      \le \rho(\sqrt t)+C\left[t^{1/3}+\frac h{t^2}
               + t^{-20} M(h)^2+\frac1{(\log(1/t))^2}\right].
                                                                       \tag{3}
$$
确实物理平面的零偏移项至少为 $\rho(h)-O(t^4)$，闭环部分另减去的开链项至多 $C l^5 M(h)^2$。截断平方给闭环的相对增益至少为 $c_0/\log\log(1/t)$。此处所需一致性只用正场流的算子界、三次衰减以及有界边强，见[开链项 (4)](deficit.md#一开链的二次项)及[谱的局部紧性 (5)](../../continuity/crossover.md#一谱的局部紧性)。

取 $t=h^{\alpha/12}$，其中 $\alpha$ 用[磁化幂界](power.md)。记 $s=\log\log(1/h)$、$B=\log(24/\alpha)$ 和 $A(s)=\rho(\exp(-e^s))$。于是 (3) 给
$$
             (1+c_0/s)A(s)\le A(s-B)+C e^{-2s}
$$
对充分大的 $s$ 成立。取 $0<c<c_0/(2B)$。当 $s$ 足够大时，
$(1+c_0/s)s^{-c}-(s-B)^{-c}\ge c' s^{-c-1}$。由 $A\le\beta$，从长度 $B$ 的起始区间归纳即得 $A(s)\le C s^{-c}$。在[平板上界 (1)](slab.md)取场 $h=r^{-1/2}$，另两项随即得到。

## 荷谱与相图

在周期正方形截面、无限时间先取的柱中，令面积 $A=L^2$，$E_q$ 为单平面整数荷 $q\ge1$ 的首能量相对于真空的差。对任意一列 $q=o(A)$，
$$
      \frac{A E_q}{q(q+N-2)}
          \longrightarrow
          \begin{cases}
                 +\infty,&m=0,\\
                 1/(2\rho_*),&m>0.
          \end{cases}                                                \tag{4}
$$
零磁化分支用[次面积荷 (3)](../cylinder/spectrum.md)和 (1)，正磁化分支用[有序点的全分量系数](../ordered/charge.md)。因此[变温积分 (4)](../cylinder/spectrum.md)对三分量的任一假设重入区间也成立，不必在终点另设可和性。

式 (1) 不给出刚度随温度的单调性，尚不能由此排除重入。(2) 也还没有达到三次增压，或[单轴磁窗判据 (1)](../boundary/window.md)所需的控制。
