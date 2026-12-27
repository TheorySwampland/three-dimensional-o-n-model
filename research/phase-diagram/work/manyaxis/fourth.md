# 用二荷窗控制全部角行和的四次方，原表超额降到五分之四

**研究推导，待复核。** 三维最近邻，固定 $N\ge3$，$m_*(\beta)=0$。使用[对数长度的变权投影式 (6)](cancel.md#在隐平面半径为零处允许奇权)、[角倍荷比较](../anisotropy/clock.md#角度的整数线性形式)及[两号标签的匹配估计](../tree/charge.md#返回真实多点矩)。以下不在角图上加实际易轴。只在证明中选一份随表的微小磁场。

## 结论

固定位置集 $S$，$n=|S|$，在原零场读出 $\ell_i=\log|\Pi_P\omega_i|$，其中 $P$ 是一个指定平面。设 $A,B$ 是只读这张表的两个事件，各有质量至少 $e^{-D}$。$0<\delta\le1$ 时，
$$
 \boxed{\qquad
   \inf_{x\in A,\ y\in B}
       \sum_{i\in S}(|x_i-y_i|-\delta)_+
              \le C n^{4/5}\,\delta^{-3/5}(1+D)^C .
       \qquad}                                                      \tag{1}
$$
常数只读 $N,\beta$。同样适用于充分大偶周期，周期的充分大可依赖支撑和 $D$。$D=n^{o(1)}$、固定容差时，给出 $n^{4/5+o(1)}$ 的双向超额。它在需要容差的情形改进[可见表整点不等费用](hamming.md#结论)的 $5/6$。这里仍然没有达到任意小幂。

## 一张表上的四次方

给出 $P^\perp$ 的所有坐标后，在完整圆周图中写
$$
     G_{ij}=\langle\cos(\theta_i-\theta_j)\rangle,\quad
     \chi_i=\sum_{j\in S}G_{ij},\quad
     B_j=\left\langle\left|\sum_{i\in S}e^{\mathrm i j\theta_i}\right|^2
                                                        \right\rangle .
$$
$B_j$ 与事件 $B$ 无关。对任意有限图和一张表，有
$$
                    \sum_{i\in S}\chi_i^4\le C B_1^2\sqrt{B_2}.
                                                                    \tag{2}
$$
确实取 $t=B_1^{-1/2}$，在单位角上临时加 $t X$，$X=\sum_{i\in S}\cos\theta_i$。角 Lee–Yang 给 $\langle e^{2tX}\rangle\le e$，因为 $\langle X^2\rangle=B_1/2$。正系数角矩给
$\langle\cos\theta_i\rangle_t\ge c t\chi_i$，直接保留分子的一次项。故
$$
        c t^4\sum_i\chi_i^4
             \le\sum_i\langle\cos(2\theta_i)\rangle_t
             \le e^{1/2}\sqrt{B_2}.
$$
第一步用[整数倍角下界](../anisotropy/clock.md#角度的整数线性形式)，第二步用 Cauchy 和无场角配分作参考。没有在这里对 $t$ 作确定权假设。

## 二荷窗的全部正矩

写 $\mathbb E$ 表真实取表平均。对每个 $p\ge1$，在充分大周期上，
$$
        \|B_1\|_p\le C p\, n^{5/3},\qquad
        \|B_2\|_p\le (C p)^C n^{4/3}.                               \tag{3}
$$
首式用[高斯行和 (1)](gaussianrow.md#条件后的矩)取空钉表。为证后式先取正整数 $p$。Jensen 给
$$
       \mathbb E B_2^p\le
           \mu\left|\sum_i e^{2\mathrm i\theta_i}\right|^{2p}
                  \le C^{4p}\mu\left|\sum_i Z_i^2\right|^{2p},
              \qquad Z_i=|\Pi_P\omega_i|e^{\mathrm i\theta_i}.
$$
末步将角矩按标签乘回长度，允许位置重合。

记 $K_{il}=1/(1+|i-l|_\infty)$。对 $p$ 处正位置 $x_j$ 及 $p$ 处负位置 $y_k$，每处各放两枚同号标签。对这些**带编号**的标签的每个完美异号匹配 $\pi$，写 $\prod_{\pi} K_{il}$ 表对应 $2p$ 条边的乘积。由[指派对偶和两号源](../tree/charge.md#返回真实多点矩)的同一证明，
$$
           \mu\prod_{j=1}^p Z_{x_j}^2\bar Z_{y_j}^2
                \le (C p)^{C p}\max_\pi\prod_\pi K_{il}.
$$
这里只用真实二点的点值红外界，在固定的有限支撑上先取足够大周期即可。以所有匹配之和上盖最大值。每份匹配在 $2p$ 个**位置编号**上给一个二正则二分图，包括重边二圈。长度 $2l$ 的一圈，对位置求和后恰给
$\operatorname{tr}(K^{2l})\le(\operatorname{tr}K^2)^l$。
所有圈相乘得到 $(\operatorname{tr}K^2)^p$。因每行 $\sum_{j\in S}K_{ij}^2\le C n^{1/3}$，故 $\operatorname{tr}K^2\le C n^{4/3}$。计入 $(2p)!$ 份匹配后取 $p$ 次根，即得 (3)。

## 任意适应整张表的梯度

设 $F(\ell)$ 有界 Lipschitz，几乎处处满足
$$
                  \max_i|\partial_i F|\le1/R,\qquad
                  \sum_i|\partial_i F|\le1/\delta .
$$
由 (2) 及 (3)，对 $p\ge2$，
$$
 \begin{aligned}
       \left\|\sum_i\chi_i|\partial_i F|^2\right\|_{p/2}
           &\le \left\|\left(\sum_i\chi_i^4\right)^{1/4}\right\|_{p/2}
                         \left\|\left(\sum_i|\partial_i F|^{8/3}
                                             \right)^{3/4}\right\|_\infty\\
           &\le \frac{(C p)^C n}{R^{5/4}\delta^{3/4}}=:B_p .
 \end{aligned}
$$
将 $Y=F-\mu F$ 的 $|Y|^{q/2}$ 代入[对数长度投影式](cancel.md#在隐平面半径为零处允许奇权)，取其中的奇权参数 $1/2$、全部常数权为一。由 Hölder，
$$
       \|Y\|_q^q-\|Y\|_{q/2}^q\le C q^2 B_p \|Y\|_q^{q-2}
                         \qquad (2\le q\le p).
$$
从真实二阶方差界起，按二次幂得到
$\|Y\|_p\le C p \sqrt{B_p}$，非二次幂向上取整。上述估计对全部这样的 $F$ 一致，故传给原无限体积态，零半径的点只在零测集内。

若 (1) 左侧至少为 $R$，取
$$
      F(v)=\min\left\{1,\
           \inf_{x\in A}\inf_{\|e\|_\infty\le\delta}
              \left(\frac{\|v-x-e\|_1}{R}
                                   +\frac{\|e\|_\infty}{\delta}\right)\right\}.
$$
这是两种范数下确界卷积给出的距离截断，同时有上述两种梯度界。$F$ 在 $A$ 为零，在 $B$ 为一。取 $p\in[2(1+D),4(1+D)]$ 为二次幂，有
$\|Y\|_p\ge \tfrac12 e^{-D/p}$。代入刚证的上界并整理得到 (1)。
