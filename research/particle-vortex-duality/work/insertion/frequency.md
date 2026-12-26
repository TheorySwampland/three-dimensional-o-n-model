# 不预设流上界的四阶下界频率

**研究推导，待复核。** 三维零场最近邻自由 XY，先取 $\beta=\beta_\chi$。采用[分离流二点的尺度比例](../current/coverage.md)及[磁四点的正下密度](../../../ising-to-o-n/work/non-gaussianity/selection/density.md)的记号，
$$
 \begin{gathered}
       R_j=2^j,\quad u_j=\log_2(X_{2R_j}/X_{R_j}),\qquad
       X_R=\sum_{|x|_\infty\le R}\langle z_0\bar z_x\rangle,\\
       S_j=\sum_{|x|_\infty\le R_j}z_x,\qquad
       d_j=1-\frac{\langle|S_j|^4\rangle}{2\langle|S_j|^2\rangle^2}.
 \end{gathered}
$$
令 $\mathcal A$ 是一个在共同紧支、光滑拓扑中紧的实向量测试集，其中**每一枚**测试都不是梯度。用逐键线积分，记
$$
       k_j=\inf_{A\in\mathcal A}\operatorname{cum}_4 X_{1/R_j}(A).
$$
亦可令测试包含每枚 $tA(t\,\cdot)$，$1\le t\le2$，从而在每个入选格距上覆盖其连续的两倍区间。另一例为任意有限维测试空间模掉梯度后，选一个线性截面及其中任意范数的单位球面。

## 任意长区间

对任意 $\epsilon>0$ 有
$$
   \boxed{\quad
    \lim_{\lambda\downarrow0}\limsup_{l\to\infty}\sup_{i\ge0}
         \frac1l\#\{i\le j<i+l:
                      \epsilon\le u_j\le2-\epsilon,\ k_j\le\lambda\}
                                                  =0 .
         \quad}                                                       \tag{1}
$$
若把区间内的条件 $\epsilon\le u_j\le2-\epsilon$ 换成 $d_j\ge\epsilon$，结论仍成立。这里未要求方差上界、周期压力上界或四次矩有极限。特别有固定 $c>0$ 使
$$
       \boxed{\quad \liminf_{l\to\infty}
          \frac1l\#\{1\le j\le l:\ d_j\ge c,\ k_j\ge c\}>0 .\quad}    \tag{2}
$$
可在相同集合附加[任意固定有限距离带的两种流二点下界](../current/recurrence.md#任意二进长区间的比例)，只需相应降低常数和比例。

## 磁二点排除两个端点

在任意长度趋于无穷的二进区间内取平移表经验极限，同时记录磁场律、盒单位的磁二点位移测度及分离密度，$u_j,d_j$ 和紧化到 $[0,\infty]$ 的 $k_j$。所需紧性、根表的实现及不变性见[平移表](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#用磁场律作为表中坐标)、[磁盒质量](../current/coverage.md#平稳极限中只须删去白噪声)及[盒指标的矩](../current/recurrence.md#任意二进长区间的比例)。使用原格的四阶 Gram 正性，故 $k_j\ge0$。

记根二点为 $C$，$C(Q_1)=1$。设 $p$ 为 $u_0$ 对平移不变事件的条件期望。按[双向指数](../../../ising-to-o-n/work/non-gaussianity/spectrum/stationary.md#双向指数)，几乎每个根有
$$
             0\le u_0\le2,\qquad
             C(Q_s)=s^{p+o(1)}
                         \quad(s\downarrow0,\ s\to\infty).
$$
该文中经验均值的特定取值在这里不需要。$p=0$ 时 $u_0=0$，场是白噪声。$p=2$ 时 $u_0=2$，磁二点为无质量自由协方差，磁场由[重构上的调和判别](../../../ising-to-o-n/work/os/vector/infrared.md)为高斯。两端都有 $d_0=0$。于是 (1) 中的任一根条件均几乎必然给 $0<p<2$。

在内点没有磁二点接触，且 $G(r)>0$。由磁谱表示，$rG(r)$ 在 $r\downarrow0$ 时单调增加。若上界有限，将有 $C(Q_s)\le C' s^2$ 于所有小 $s$，与 $p<2$ 矛盾。因此
$$
                     \lim_{r\downarrow0}rG(r)=\infty .                \tag{3}
$$
根由趋于无穷的原格下标实现。[四阶长波下界在固定尺度的版本](lower.md#荷表-gram-的空间求和)即给 $k_0>0$。这里可让 $A$ 随下标变化。否则取逼近下确界的测试，按紧性再取光滑收敛列，极限测试仍有一个固定小球的旋度分量严格不为零。所引证明的所有 Taylor 估计、磁因子和中心都可共同选，故给同一正下界。完全没有用流的四阶连续性。

于是每份这样的经验极限都给 $\{\epsilon\le u_0\le2-\epsilon,k_0=0\}$ 和 $\{d_0\ge\epsilon,k_0=0\}$ 零概率。若 (1) 失败，取门槛趋零及长度趋无穷的反例极限，对每个固定 $n$ 的相应闭集 $k_0\le1/n$ 仍有同一正概率下界，矛盾。由[磁四点正下密度 (1)](../../../ising-to-o-n/work/non-gaussianity/selection/density.md#结论)即得 (2)。

## 在同一非高斯根上放大或缩小

特别可选择[双向复返非高斯磁场](../../../ising-to-o-n/work/non-gaussianity/recurrence/strict.md)，其两端 $G(r)=r^{-q+o(1)}$，$1<q<2$。在实现这个磁场的任意原格列 $a\downarrow0$ 上，对每个 $\delta>0$ 都有 $c_\delta>0$，使每个固定 $L>0$ 满足
$$
    \liminf_{a\to0}\inf_{A\in\mathcal A}
      \operatorname{cum}_4 X_a(L^{-1}A(\cdot/L))
                       \ge c_\delta\min(L^\delta,L^{-\delta}) .         \tag{4}
$$
在两端用[随波长增长的四球](lower.md#让四个小球也随波长增长)，有限中间段用 (3)。有限个旋度开球及测试邻域覆盖 $\mathcal A$ 即得一致性。在任一无接触且内点指数 $0<p<2$ 的平稳根，按[密度的幂次](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#谱与密度的幂次)有 $q=3-p$，相同结论成立。

以上长区间结论只去掉指示条件内相对总长为零的例外步。没有证明在给定的热变温列有相同的原格频率。若热磁场列的分离极限本身满足 (3)，固定测试的同列下界则由所引四球证明直接给出。
