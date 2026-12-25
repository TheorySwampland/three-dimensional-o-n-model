# 任意边界下长符号臂的稀疏平均

研究推导，待复核。沿用[采样估计](surface.md)的记号，特别是 $N\ge2$ 固定、$m_*(\beta)=0$，$B_R=R^{2-\sigma}$。取 $A\subset Q_R$，$n=|A|\ge1$，$\delta=B_R/n$。对每个 $x\in A$ 各自预先选定一个单位向量 $e_x$。用这根轴在整张图作符号展开，给定自旋后每条边 $ij$ 以概率
$$
               1-\exp[-2\beta ((e_x\cdot s_i)(e_x\cdot s_j))_+]
$$
独立打开。不同轴之间无须指定耦合。记由 $\eta\in\mathcal P_R$ 生成的每份开边律为 $\widehat\eta_{e_x}$。

## 平均臂概率

若所有中心使用共同轴，令 $p=a$，允许各中心分别选轴则令 $p=c$。对 $1\le L\le R$，有
$$
 \boxed{\quad
    \frac1n\sum_{x\in A}
       \widehat\eta_{e_x}(x\longleftrightarrow\partial(x+Q_L))
       \le C\big[L^{-\theta}+\delta^{\,p\theta/(3+\theta)}\big].
 \quad}                                                        \tag{1}
$$
这里 $\partial$ 为内边界。右侧同样控制先给定投影绝对值、再取零场条件 Ising 全正外号时中心磁化的平均。特别地，在任意全格 Gibbs 态中，(1) 也上估入无穷开簇的平均概率，可取 $L=R$，任意平移大盒。

[Goel 定理 9.1 式 (9.1)](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=16)在三维、$N=2,3$、$\beta\le\beta_c$ 给出体平均趋零。这里得到一般分量数、各点不同确定轴与较稀疏集合上的幂次界。该文[定理 8.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=15)的前提则是固定轴的条件符号规格几乎处处唯一，所要求的是固定位置的极限。即使 (1) 对每根轴分别成立，也未排除一根轴的正负无穷簇共存。

## 只耦合绝对投影

先取共同轴 $e$，令 $r_i=|e\cdot s_i|$。对全正外号读数使用[平均磁化 (5)](sparse.md#正边界符号的平均)中的 $m^+_{x,j}(0)$。实际上
$$
                   \pi(m^+_{x,j}(0))\le C j^{-\theta}.           \tag{2}
$$
给定其余点的振幅，$m^+_{x,j}(0)$ 随 $r_x$ 不减，由铁磁 Ising 的 Griffiths 不等式。$r_x$ 的条件均值有固定正下界，因为给定所有其它完整自旋时单点密度已有正下界。故可从加权均值去掉 $r_x$，即得 (2)。

对 $1\le j\le R-1$ 写 $F_x=m^+_{x,j}(0)$，只读 $x+Q_{j+1}$ 上的振幅。改变振幅时，场和内边的改变总量至多 $C\sum_{i\in x+Q_{j+1}} |r_i-r_i'|$，故 $F_x$ 之差满足同一上界，直接沿直线求导即可。以
$$
       q_i=\#\{x\in A:i\in x+Q_{j+1}\}
$$
作[带权投影输运 (5)](surface.md#读稀疏窗)。其总和为 $n|Q_{j+1}|$，最大值至多 $|Q_{j+1}|$。由该文 (1)，所比较的 $\eta_{Q_{2R}}$ 与 $\pi_{Q_{2R}}$ 相对熵至多 $C B_R$。所以
$$
       \frac1n\sum_{x\in A}\eta F_x\le C(j^{-\theta}+j^3\delta^a).
$$
若 $e_x$ 随 $x$ 改变，保留上述 $q_i$，改用[整根自旋的带权耦合 (4)](surface.md#读稀疏窗)，每个 $F_x$ 只在对应集合出现不等自旋时才可能发生变化。因此上式仍成立，指数 $a$ 换成 $c$。全正边界磁化随 $j$ 不增。$\delta<1$ 且 $L\ge2$ 时，取 $j$ 为 $L-1$ 与 $\lfloor\delta^{-p/(3+\theta)}\rfloor$ 中的小者，得
$$
       \frac1n\sum_{x\in A}
              \eta\big(m^+_{x,L-1}(0)\big)
          \le C\left[L^{-\theta}+\delta^{p\theta/(3+\theta)}\right].
                                                                  \tag{3}
$$
这里各 $m^+$ 用相应轴。$L=1$ 或 $\delta\ge1$ 直接用一作为上界。

## 接回实际开边图

对每个 $x$ 固定 $x+Q_{L-1}$ 外的全自旋及盒内垂直于 $e_x$ 的投影。剩下的符号服从铁磁 Ising，外邻符号已给定。对这些符号开边后，边际权为独立边权乘以 $2^{k_0}$，$k_0$ 只数未触及外邻的簇，另要求没有开路连接外邻的两个异号点。这是所有外邻接线的随机簇律条件到上述递减事件，判定该事件时只走实际开边。接线律有 FKG，故根到外邻的递增事件在此条件下概率至多为无此条件的值，恰为相同振幅下的 $m^+_{x,L-1}(0)$。由 (3) 即得 (1)。

这里仅对 $\pi$ 一侧使用 (2)。实际外图的振幅既可能改变正外号磁化，也可能改变开边图中异号无穷簇相遇的概率，参考态的逐根结论不能直接移植。
