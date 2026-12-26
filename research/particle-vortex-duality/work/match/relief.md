# 点荷自由能在去格距和红外放大后的极限

**条件定理，研究推导待复核。** 采用[单点局部费用](nucleus.md)的全部记号与 (2) 的小密度条件。$x_i,b_i,\rho=\sum b_i\delta_{x_i}$ 及 $\mathcal E$ 取[三半次有限部分](../current/end.md#两种截断)的约定。这里仍固定不同的点和非零的中性实荷。目标在 $\mathbb R^3$ 上先用 $y$ 表第一重宏观坐标，再取 $x=y/T$ 观察真流。

## 只减逐点自能

在位置 $T x_i$ 放置 $b_i$，以 $g_i(y)=b_i(y-Tx_i)/(4\pi |y-Tx_i|^3)$，$g=\sum_i g_i$。在第一重坐标取 $V=g+w$，其中 $w\in L^2$ 无散。置
$$
    \mathcal A_{N,T}(V)=
          \sum_{i<j}\frac{b_i b_j}{4\pi C T|x_i-x_j|}
              +\int\left(\frac{|w|^2}{2C}+R_N(V)\right)dy .         \tag{1}
$$
其余取无穷。这里保留相互 Coulomb 能，和[扣去全部 Coulomb 项](../bound/macroscopic.md#结论)的记号差第一项。

以 $s=\sqrt T$，定义
$$
          D_{N,T}(b_i)=d_{N,i}(s)+W_i(s,T)
$$
使用[点核及环费用](nucleus.md#不指定外球数据的点核)相应的荷。定义第二重坐标下的费用
$$
   \mathcal B_{N,T}(v)=\mathcal A_{N,T}(V)-\sum_i D_{N,T}(b_i),
                   \qquad v(x)=T^2 V(Tx).                          \tag{2}
$$

在 $T,N\to\infty$ 且 $T^6\xi_N\to0$ 时，$\mathcal B_{N,T}$ 在强缓增分布拓扑有共同紧性，且
$$
        \boxed{\qquad
             \mathcal B_{N,T}\ \xrightarrow{\ \Gamma\ }\ \mathcal E .\qquad}      \tag{3}
$$
在此取 $S^3$ 上场限制到有限图后得到的费用，限制前后的有限费用密度一一对应。对于任意固定实 Schwartz 窗 $F$，同时在两边减去 $v(F)$ 仍有上述结论。因此极小值收敛，任意近极小列趋于唯一极小场。特别是 $N$ 先于 $T$ 的上下极限也适用，选逼近内层上下极限的 $N$ 时可以附加 $T^6\xi_N\to0$。

## 切开原来的自由能

在 (1) 的定义域内，$s$ 远小于各点距。令 $\Omega^T_p$ 表避开 $T x_i$ 各半径 $p$ 球的区域。则
$$
 \begin{aligned}
     \mathcal A_{N,T}(V)
       &=\lim_{\delta\downarrow0}
            \left(\int_{\Omega^T_\delta} A_N(V)
                           -\sum_i\frac{b_i^2}{8\pi C\delta}\right)\\
       &=\int_{\Omega^T_s} A_N(V)
            +\sum_i\left[d_{N,i}(s)+\Delta_i\right],\\
 \Delta_i&= Q_{N,s}^{(i)}(V-g_i)-e_{N,i}(s)\ge0 .
 \end{aligned}                                                     \tag{4}
$$
$Q$ 的球心作对应平移。

首式只须展开二次项。对 $g_i$ 在自己的 $\delta$ 球内置零，所得是平方可积梯度，与 $w$ 正交。去掉其他小球造成 $o(1)$。两不同点的交叉项可积，分部积分给 $b_i b_j/(4\pi T|x_i-x_j|)$，每一份自身平方积分为 $b_i^2/(4\pi\delta)$。余项在小球内按固定层有界。第二式由[球内分解 (3)](nucleus.md#不指定外球数据的点核)得出，$V-g_i$ 在相应球内确实平方可积且无散。

固定 $0<\delta<1$ 充分小使各半径 $2\delta$ 的球在 $x$ 图互离。由 (4)，满足 $\mathcal B_{N,T}(v)\le M$，$M\ge0$ 时，
$$
 \int_{\Omega^T_s} A_N(V)+\sum_i\Delta_i
                  \le M+\sum_i W_i(s,T)\le M+C_1(1+\log T).
$$
在 $\Omega^T_s\setminus\Omega^T_{\delta T}$ 将 $A_N$ 改成 $A$，误差至多 $C_1\xi_N(T^3+1+M+\log T)$，由二次下界及 (1) 的全密度比较。用环上的球面通量 Jensen 得
$$
 \begin{aligned}
 &\int_{\Omega^T_{\delta T}} A_N(V)+\sum_i\Delta_i
       +\sum_i \int_{s<|y-Tx_i|<\delta T}
                           \big[A(V)-A(g_i)\big]\,dy\\
 &\hspace{5mm}\le
       \mathcal B_{N,T}(v)+\sum_i W_i(\delta T,T)
                   +O\big(\xi_N(T^3+1+M+\log T)\big).
 \end{aligned}                                                     \tag{5}
$$

左边三组费用均非负，最后一组限制到任意子环也非负。$W_i(\delta T,T)\to B_i\log(1/\delta)$。故 $\mathcal B_{N,T}$ 有共同下界。这个计算保留了从 $s$ 到 $T$ 的真实径向费用，没有将小密度渐近的相对误差乘上无界的对数长度。

## 极限中不丢端点

在 (5) 先固定一份小 $\delta_0$，得 $\sum_i\Delta_i\le C_2(1+M)$。由[点核的一阶质量界 (5)](nucleus.md#不指定外球数据的点核)有
$$
 \int_{|x-x_i|<s/T}|v(x)|\,dx
       \le\frac{C_2}{T}\left[1+M+s(1+M+\log T)^{2/3}\right].        \tag{6}
$$
在 $s/T<|x-x_i|<\delta_0$ 中按二进半径切环，最后一段可不完整。每环的 $A$ 费用至多 $C_2(1+M)$，因 (5) 控制余量，径向主项在单环上有界。由 $A(z)\ge c|z|^{3/2}$ 以及共形缩放，外半径 $h$ 的一环中 $\int|v|\le C_3 h(1+M)^{2/3}$。故对于 $M$ 一致有界的列，所有端点小邻域的一阶质量一致趋零。

在 $\Omega_{\delta_0}$ 上，按 (5) 有
$\int T^3 A_N(v/T^2)\le C_2(1+M)$。对偶函数为 $T^3 G_N(H/T)$。若 $|H|\le K$，极值的密度变量由二次下界落在固定球中，故 $G_N(H/T)\le G(H/T)+C_K\xi_N$。再用 $G_N(h)\le C|h|^2/2$ 及 (2) 的共轭式，
$$
        T^3 G_N(H/T)
              \le C_K\big(|H|^3+T^2\sqrt{\xi_N}\,|H|\big).           \tag{7}
$$
确实余项可取 $O_K(\min(T^3\xi_N,T|H|^2))$。取 $H$ 为沿 $v$ 方向的 $(1+|x|)^{-4}$ 给出加权一阶质量统一界。因此由局部弱星紧性、尾部快降和有界光滑族的局部预紧性，在强缓增分布拓扑相对紧。固定有限费用的原像各为局部可积场，故这些估计可直接对向量测度使用。

在 $M$ 允许增长时还可取 $H$ 为 $a(1+|x|)^{-4}$ 乘同一方向。任意固定 $a>0$ 代入 (7) 与 Fenchel，结合 (6) 及中间各环的界，对 $F$ 在任一固定 Schwartz 有界集得到
$$
                    |v(F)|\le\tfrac12 M+C_F
$$
只须 $a$、再 $T$ 充分大。取 $M=\max(0,\mathcal B_{N,T}(v))$，故任一有界倾斜次水平集仍落在共同有界的原费用集中。

## 两个方向的逼近

设费用有界且 $v$ 趋于 $v_\infty$。对每个避开各 $\delta$ 球的光滑紧支对偶窗用 (5)，在 (7) 左边取局部一致极限 $c_*|H|^3$，其中 $c_*=4/(27a_*^2)$。取测试上确界得
$$
       \liminf\mathcal B_{N,T}(v)
               \ge a_*\int_{\Omega_\delta}|v_\infty|^{3/2}
                                       -B\log(1/\delta).
$$
散度约束在有限图中保持，各端由 (6) 和逐环和式无额外点项。无穷远处由三半次积分有限，无散条件经过[对数切口](../current/end.md#消去梯度)继续成立。令 $\delta\downarrow0$ 得 (3) 的下界。

反向先取除各点外光滑、在各 $2\delta$ 球内纯径向、在有限图紧支的 $v_\infty$。在 $\Omega^T_s$ 取 $V(y)=T^{-2}v_\infty(y/T)$。各 $s$ 球用[无额外费用的壁接合 (5)](nucleus.md#找到一段接近纯径向的环)，误差 $o(1)$，且边界处恰等于 $g_i$。因此新场属 (1) 的定义域，所减 $g$ 包括其它点的光滑贡献。由 (6) 缩回后强分布收敛。

在 $s$ 与 $\delta T$ 之间每端付 $W_i(s,\delta T)+o(1)$，因为 (1) 的全密度比较乘固定倍 $T^3$ 趋零。更外用紧支有界场及 $T^3 A_N(v/T^2)\to a_*|v|^{3/2}$ 的局部一致收敛。所以 (4) 减去全部 $D_{N,T}$ 后趋于
$$
                    a_*\int_{\Omega_\delta}|v_\infty|^{3/2}
                        -B\log(1/\delta)=\mathcal E(v_\infty).
$$
对任意有限费用目标，再用[保留径向端的逼近](../current/end.md#保持纯径向端的逼近)并对角化。此处加权一阶界保证相关有界集上可用可数个光滑窗度量化收敛。因而 (3) 成立。倾斜只额外配对一个连续线性读数，由已证紧性极值和近极值场的结论随即得到。

$s=\sqrt T$ 只是一种分界选择。关键在于 $D_{N,T}$ 是各端分别确定、与点位及其余端完全无关的数，且对反荷不变。下文用相同模的反荷对把它们逐个消去。
