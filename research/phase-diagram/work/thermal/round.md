# 小到零场的整盒模长与能量矩

三维最近邻单位球面，$N\ge2$，逆温度在有序集内给定紧区间 $J$。取二次幂边长 $L$，$V=L^3$，正周期立方盒，沿固定方向取场 $h\ge0$。令
$$
       U=\sum_{e=ij}s_i\cdot s_j,\qquad
       B=\left|V^{-1}\sum_i s_i\right|^2 ,
$$
无向边只计一次，$[F]=F-\mu F$。以下为研究推导，待复核。

## 结论

对每个固定 $1\le p<\infty$，有
$$
   \boxed{\qquad
       \|[B]\|_p\le C_p/L,\qquad
       \|[U]\|_p\le C_p\sqrt V\log(2L)
          \qquad (0\le h\le L^{-3/2}).\qquad}                    \tag{1}
$$
场只须取到 $L^{-2+\delta}$，这里顺带取了较大范围。第一项使用共同转动不变量，可以越过单纵向自旋的全图方向涨落。后续用它将[有序温度导数](derivative.md)传至严格零场的周期谱。

## 固定精度的零场集中

记 $m=m_*(\beta)$。任意固定 $d>0$，有
$$
                \Pr_0(|B-m^2|>d)\le C_d e^{-c_d L}.                \tag{2}
$$
用 $A_n=V^{-1}\sum_x |\overline s_{x+\{0,\ldots,n-1\}^3}|^2$。固定充分大的二次幂 $n$，零场每个平移不变态的这项局部平均均值都在 $[m^2,m^2+d/4]$。这是由[态分类](../../../ising-to-o-n/work/continuity/sphere.md)及[定向态的红外界](../../../ising-to-o-n/work/continuity/ergodic.md)，后者给误差 $O(1/n)$。按[环面上的经验更新](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)，$|A_n-m^2|>d/2$ 的概率至多 $C e^{-cV}$。对温度列取收敛子列及局部更新即可保持紧集上的一致性。

$A_n-B$ 等于各分量 $V^{-1}(X,W_n X)$ 之和，$W_n$ 为 $n$ 块均值的平方乘子，另将常数模置零。$0\le W_n\le1$，$V^{-1}\operatorname{tr} W_n\le n^{-3}$。由[周期位移高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)，在 $W_n^{1/2}X$ 上可用协方差参数 $\Sigma=C W_n(-\Delta)^\dagger$。有 $\|\Sigma\|\le C L^2$、$\operatorname{tr}\Sigma\le C V/n$，按频率大小是否超过 $1/n$ 分开即可。用独立标准实高斯线性化正平方，取 $t=c L^{-2}$ 充分小，有
$$
      \log\mu_0 e^{t(X,W_n X)}\le -\tfrac12\log\det(I-2t\Sigma)
                                      \le C t V/n .
$$
先选 $n$ 使每个分量的 $C/n\le d/(4N)$，再以 $dV/(2N)$ 为阈值得 (2)。

## 把已有投影估计降到对数场量

记 $H=hV$。先预给证明所需的有限组矩阶、条件累积量阶和可和尾指数。取 $C_0$ 充分大，令
$$
                C_0\log(2L)\le H\le L^{3/2}.                       \tag{3}
$$
说明此时使用[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)和[条件导数 (2)](band.md#条件导数的和)的理由。后者的证明只要求二次型的绝对行和一致有界，取原场为齐次纵场、纵轴为隐轴。这里需要调整的是原来的 $H\ge L^\delta$ 下界。

* [零频选择 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)对当前的 $H$ 直接给固定精度 $C e^{-cH}$。因而块集中、二次谐波和[场路的单边小值尾](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/anchor.md#一开链上的边副本)在尺度 $l\le c_*\min(H,\sqrt L)$ 仍有 $C e^{-cl}$ 界。这里只用到有限个固定精度，$c_*>0$ 可固定。该文最后用 $h^{-1}$ 支付截点外余项时，$h^{-1}\le L^3$，所需固定幂次由增大 $C_0$ 吸收。
* 在[条件符号截断尾](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/force.md#一在一个点先求和)中，将距离 $D'$ 截到 $\min(D,\lfloor L/10\rfloor,\lfloor(c_* H)^4\rfloor)$，这里 $D$ 是两点距离。固定分散盒的半径 $r$ 后再取 $c_*$ 足够小，使该文[分散盒的指数估计 (8)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#三共享投影的两份符号)中 $|t|n\le C_r(D')^{1/4}$ 被 $cH/2$ 控制。原证明逐字给出 $C\exp[-c\min(D^{1/4},H)]$。因而任意预先指定的固定幂次的可和尾均可保留。对[条件导数](band.md#条件导数的和)中有限次 Hölder 和生成树求和，先预备足够大的尾指数即可。
* [带质量的电阻证明](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#一到达壳或付出点质量)对任一预先指定的 $p_*$，只在 $s\le10\log(1/h)\le30\log L$ 需要退回[固定邻域的代价](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/resistance.md#二把指数代价限制到固定邻域)。其[好起点](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/resistance.md#一一个块中有正比例的起点)和[抽去路径的自由距离](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/depletion.md#三传到对数距离)中，每个所用盒的边长至多 $C_*s$，常数由 $p_*$ 及预备的指数代价决定。在自由距离证明中，对 $-\log m_i$ 作二阶矩截尾只须把原截点换成 $c_*\min(H,\sqrt L)$ 的固定小倍数。截点前的尾在条件化后至多为 $C e^{P s-c t}$，截点外用 $m_i\ge c h r_i^2$ 及振幅的负小次矩，仍能消去。故先选完这些固定常数，再取 $C_0$ 足够大，使所有 $C_*s$ 位于上述尺度内并胜过所需的固定幂次。更大的 $s$ 用原来带点质量的论证，完全不需放大盒子。单点密度、短环经验集中、自由距离次线性以及带权分部的确定性计算都不改动。温度的一致性同[有序紧区间](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#三体极限和温度的一致性)。

## 直接估不变量

在 (3) 中，取 $D=V B$ 或 $D=U$。写 $s_i=(T_i,z_i)$，$F=\mu(D\mid z)$，$b_i=m_i\partial_{z_i}F$，$m_i=\mu(T_i\mid z)$。以 $G_i=\mathcal R_i D$ 记各个 $T$ 向可见轴的完整转动导数。对边长 $l$ 的铺砌块 $C$，用[条件导数与先估块差 (2)、(3)](band.md#先估块差再用任意阶分部)，有
$$
 \begin{aligned}
      \|D-F\|_p&\le C_p\sqrt V,\qquad
                           \|b_i/m_i\|_{2p}\le C_p,\\
      \|\textstyle\sum_C b_i\|_{2p}&\le
             C_p\left(l^2+\|\textstyle\sum_C G_i\|_{2p}\right).
 \end{aligned}                                                       \tag{4}
$$
可先把 $p$ 放大成偶数。顶层 $C=\Lambda$ 时右端可改成 $C_p\sqrt V$。事实上此时转动导数和为零，代入该文乘子等式后没有跨界边，也没有可见实场，只有散度项 $C_p V\|\sum b_i\|_{2p}^{2p-2}$。

对 $D=U$，块中转动和只读跨界边，至多 $C l^2$。对 $D=V B$，每个转动分量对应反对称矩阵 $A$，且
$$
        \sum_{i\in C} G_i^A
              =2\sum_{i\in C} A(s_i-\overline s_\Lambda)
                                              \cdot\overline s_\Lambda .
$$
用周期非零频高斯支配，右侧的 $2p$ 阶范数至多 $C_p l^{5/2}$，没有 $H^{-1/2}$。将 (4) 代入带权分部。起点和顶层各至多付 $C_p\sqrt V$。中间尺度各级对 $U$ 付 $C_p\sqrt V$，对 $VB$ 付 $C_p\sqrt{V l}$。逐级求和再补 $D-F$，即得 (1) 在 (3) 内的估计。

## 不加场时也保留矩阶

固定目标阶数 $p$，先在 (3) 中证明到 $2p$ 阶并固定 $C_0$，令 $H_0=C_0\log(2L)$。对任意共同转动不变量，$H\le H_0$ 时的律是 (3) 下端的律乘
$$
      W(B)=\Phi(H\sqrt B)/\Phi(H_0\sqrt B)
$$
再归一，$\Phi(t)=\int e^{t X}\,d\sigma$。粗略的比值上界只给一个多项式。下面给出无幂次损失的传递。

在 $H_0$ 下写 $a=\mu B$，由 (2) 及 $H_0=O(\log L)$，$a\to m^2$，且 $|B-a|>d$ 的概率对任意固定 $d>0$ 至多 $C_d e^{-c_dL}$。令 $W_1=W(B)/W(a)$。在 $|B-a|\le d$ 上，取 $d$ 足够小保持 $B$ 离零，则
$$
                     |\log W_1|\le C_J H_0 |B-a| .
$$
再取 $d$ 充分小使 $2C_J H_0 d\le (\log L)/2$。在 $|B-a|\le L^{-1/2}$ 上 $W_1\to1$ 一致，在 $L^{-1/2}<|B-a|\le d$ 上用 (1) 的二阶矩给概率 $O(L^{-1})$。其余部分用指数尾及 $W_1\le e^{2H_0}$。所以 $W_1\to1$ 于二阶范数，归一后亦然。对 (3) 下端的 $2p$ 阶矩用 Cauchy 并重新中心化，得到 (1) 对全部 $H\le H_0$ 成立。
