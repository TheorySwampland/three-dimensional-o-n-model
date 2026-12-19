# 轴向场中的能量协方差与潜热

在任意有限零场铁磁图上加实同轴场 $\sum_i h_i X_i$，沿用[轴向纯态路径](branch.md)中的坐标 $X,Y$。场强可变号。假定 $N\ge4$，写
$$
 C_{ij}=s_i\cdot s_j,\qquad K_{ij}=\langle Y_iY_j\rangle .
$$
下文对两个不交有限窗 $A,B$ 记 $\Delta_{AB}=\sum_{i\in A,j\in B}K_{ij}$。只需要窗大小、窗处的原耦合度和原场强绝对值有界，不限制两窗之间的距离或其余图的几何。

## 仿射单点权

固定含 $X$ 轴、维数至多 $N-2$ 的坐标子空间 $E$，另取 $Y\perp E$。设 $F,G$ 分别是 $A,B$ 中自旋投影到 $E$ 后的坐标多项式。则
$$
 |\operatorname{Cov}(F,G)|\le C_{F,G}\Delta_{AB}.                          \tag{1}
$$
此处 $Y$ 可为任意未用到的坐标，原场中其核与任一横向坐标相同。

**证明。** 每个坐标单项式可写成正仿射因子 $1+\sigma_i^k/2$ 的乘积的有限线性组合，$\sigma_i^k$ 表示 $E$ 中一个坐标。同一格点允许任意多个因子。每个因子在投影单位球上取值于 $[1/2,3/2]$，且对数凹。故在加入全部因子中的任意子族后，[余维二的协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)仍适用。给定除 $Y$ 外的投影，这些权不改变 $Y$ 符号的零场 Ising 律，且投影的密度比有统一界。于是倾斜后的 $Y_iY_j$ 均值仍至多为原来的 $C K_{ij}$，因给定投影后的读数非负。

设接下来要在 $i\in A,j\in B$ 各添一个因子 $f,g$。在当前权下有
$$
 \left|\log\frac{\langle fg\rangle}{\langle f\rangle\langle g\rangle}\right|
 \le 4|\operatorname{Cov}(f,g)|\le C K_{ij}.
$$
第一步用两个取对数的正数均至少为 $1/4$。对两组因子的前缀长度作双重望远镜，即得两乘积的对数交叉比上界。两乘积都一致有界，取指数得到 (1)，再由线性合并。这一步没有用多项式对实参数作微分时的插值估计。

## 两轴与能量

令 $F$ 为 $A$ 内的 $X_i$ 或 $C_{ij}$，$G$ 同样取于 $B$ 内。则
$$
 \boxed{\quad|\operatorname{Cov}(F,G)|\le C\Delta_{AB}.\quad}               \tag{2}
$$
展开两个点积。只涉及纵轴和同一个横轴的项可直接用 (1)。对于两个不同横轴 $Y,Z$，令 $W_{ij|kl}=\langle Y_iY_j Z_kZ_l\rangle$。给定全部 $X$ 坐标，余下方向是带点半径的零场球面铁磁，故横向同时旋转给
$$
 \langle Y_iY_jY_kY_l\rangle=W_{ij|kl}+W_{ik|jl}+W_{il|jk}.
$$
若 $i,j$ 在 $A$，$k,l$ 在 $B$，则 $|W_{ik|jl}|\le K_{ik}$，因为给定除 $Y$ 外的投影，$Y_iY_k$ 的条件均值非负，且 $|Z_j Z_l|\le1$。另一交叉配对同理。以未加权横向旋转对称性，纵向背景下 $\langle Z_kZ_l\rangle=\langle Y_kY_l\rangle$，因此只剩一个同横轴的协方差，仍由 (1) 控制。这里最多同时在 $E$ 中放一条纵轴与一条横轴，故覆盖 $N=4$。

对两个窗分别取
$$
 U_A=\sum_{i\in A}t_i X_i+\sum_{i<j\in A}v_{ij}C_{ij},\qquad U_B\ \text{同类}.
$$
系数有界，$t_i$ 可变号，$v_{ij}\ge0$。则
$$
 \boxed{\quad|\operatorname{Cov}(e^{U_A},e^{U_B})|\le C\Delta_{AB}.\quad}    \tag{3}
$$
确实，加 $sU_A+tU_B$ 后，$0\le s,t\le1$，模型仍是实同轴场下的铁磁图，由[横向核的局部比较](branch.md#一轴向有限图极限的纯性)，倾斜后的 $\Delta_{AB}$ 至多为原来的常数倍。对 $\log\langle e^{sU_A+tU_B}\rangle$ 的混合导数用 (2) 并积分即可。(2)–(3) 都可传到有限图局部极限。

## 热力学支撑函数

取三维周期格上的常量正场 $h\in(0,1]$，体积 $V=L^3$，令 $\mathcal E$ 是全部键读数之和，无向边只计一次，$F$ 是全部 $X$ 分量之和，$m_L=\langle F\rangle/V$。逆温度在固定正紧区间内。则
$$
 \frac1V\operatorname{Var}(\mathcal E)\le C\,m_L/h .                      \tag{4}
$$
不交边由 (2) 求和，每一点最多参与六条边。相交边用常数及 $K_{ii}\ge c>0$，后一界来自给定其它自旋后的有界密度比。最后用 $h\sum_jK_{ij}=m_L$。同一证明适用于任意固定的 (3) 中局部读数的平移和，也允许各处平移分别乘以绝对值至多一的系数。

用[键能与磁化](trade.md)的支撑函数 $\Phi(t,\lambda)$，其中 $t$ 为温度方向，$\lambda>0$ 为场方向。记
$$
 \phi(t)=\Phi(t,1),\qquad m(t)=\partial_\lambda\Phi(t,1).
$$
有如下加强。
$$
 \boxed{\quad \phi\in C_{\rm loc}^{1,1}(\mathbb R),\qquad
 0\le\phi''(t)\le C m(t)\ \text{几乎处处}.\quad}                            \tag{5}
$$
取 $h\downarrow0$、$Lh\to\infty$ 的周期格，逆温度取 $\beta+ht$，以 $p_L$ 表示单位体积压强。有限图的
$$
 \phi_{L,h}(t)=[p_L(\beta+ht,h)-p_L(\beta,0)]/h
$$
逐点趋于 $\phi$。其二阶导数为 $h\operatorname{Var}(\mathcal E)/V$，由 (4) 一致有界。故导数在紧集上一致收敛到 $\phi'$。磁化 $m_L$ 在这些参数下逐点趋向 $m(t)$，因为[支撑函数对正场方向可微](trade.md#正场方向没有磁化跳跃)。在 (4) 上积分即可得 (5)。

若 $m_*=0$，则 $\phi$ 是一次函数，故 $e_-=e_+$，即**零场压强对逆温度可微**。一般地，$\phi'$ 连续且不减，极限为 $e_\pm$。在 $t=0$ 的可微性说明，具有最大磁化 $m_*$ 的所有平移不变 Gibbs 态有同一个每点键读数 $e_*=\phi'(0)$。此外，由齐次性及 (5)，
$$
 m(t)=\phi(t)-t\phi'(t),\qquad
 m'(t)=-t\phi''(t),\qquad
 m(t)\ge m_* e^{-Ct^2/2}.                                                \tag{6}
$$
末式在正负半轴上分别从零点积分。因 $m(t)$ 非负，取任意 $T>0$ 有
$$
 e_+-e_-=\int_{\mathbb R}\phi''(t)\,dt
 \le 2CT m_*+\frac{2m_*}{T}.
$$
在两侧尾部用 (6) 积分 $|t|\phi''$。特别地，**潜热至多是最大磁化的常数倍**，且
$$
 0\le e_+-\phi'(T),\ \phi'(-T)-e_-\le m_*/T .
$$
这些结论没有证明最大磁化本身为零。
