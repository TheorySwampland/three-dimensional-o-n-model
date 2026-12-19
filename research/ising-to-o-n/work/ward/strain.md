# 从闭面荷到无迹对称梯度上的多重 Ward 恒等式

这里延续 [collar.md](collar.md) 的假设。结论覆盖所有相互分离的、由紧支撑向量场生成的无迹对称梯度测试。允许其支撑不连通、有许多孔洞，且各孔洞内的共形作用不同。每个测试的格点实现可以放在其支撑的任意小邻域中。几个测试同时出现时，除了自旋的变分，还会产生其余应力测试的正确变分。

这个子空间仍然严格小于全部对称无迹测试。最后给出它缺失的方向及对 $C_T$ 的影响。

## 三维相容性算子

记 $\mathcal E\eta=\frac12(\partial_i\eta_j+\partial_j\eta_i)-\delta_{ij}\operatorname{div}\eta/3$。称 $h=\mathcal E\eta$，$\eta\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 为相容应变。为避免符号混淆，$K_\xi$ 保留给 [collar.md](collar.md) 中作用于自旋测试函数的共形生成元。下文 $\Delta_x$ 是空间 Laplace 算子。

给定光滑紧支撑对称无迹 $h$，置

$$
v_j=\partial_i h_{ij},\qquad
G_{ki}=\partial_k v_i+\partial_i v_k-\Delta_x h_{ki}
        -\frac12\delta_{ki}\partial_jv_j,\qquad
C_{\ell ki}=\partial_\ell G_{ki}-\partial_k G_{\ell i}.
\tag{1}
$$

$C$ 是这里选取规范下的线性化 Cotton 张量。三维共形变形复形及横向无迹方向的背景见 [Beig，1996](https://arxiv.org/abs/gr-qc/9606055)。下面直接给出所用的欧氏空间推导。

先设 $h=\mathcal E\eta$，写 $\omega=\operatorname{div}\eta/3$、$B_{ij}=(\partial_i\eta_j-\partial_j\eta_i)/2$、$g_i=\partial_i\omega$。用独立变量 $y$，记 $r=y-x$。定义在每个 $x$ 处以 $y$ 为变量的共形 Killing 多项式

$$
J_\eta(x;y)_j=\eta_j(x)+B_{ij}(x)r_i+\omega(x) r_j
                +(g_i(x)r_i)r_j-\frac12|r|^2 g_j(x).
\tag{2}
$$

对 $x$ 微分有

$$
\partial_{x_k} J_\eta(x;y)_j
=A_k(h)(x;y)_j
=h_{kj}+(\partial_i h_{kj}-\partial_j h_{ki})r_i
 +G_{ki} r_i r_j-\frac12|r|^2G_{kj}.
\tag{3}
$$

事实上由定义

$$
\partial_i\partial_j\eta_k
=\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}
 +\delta_{jk}g_i+\delta_{ik}g_j-\delta_{ij}g_k.
$$

对 $k$ 取散度再取迹，得 $\Delta_x\omega=\partial_i v_i/2$ 与 $\partial_i\partial_j\omega=G_{ij}$，代入 (2) 即得 (3)。这也说明 $\mathcal E\eta=0$ 的任一连通开集上，$J_\eta$ 对 $x$ 为常量，$\eta(x)$ 是同一个全局共形 Killing 多项式在该开集的限制。若 $\eta$ 紧支撑且 $\mathcal E\eta=0$ 则 $\eta=0$。

对任意对称无迹 $h$ 将 (3) 的右边定义为共形 Killing 代数值一形式 $A(h)$。由逐项求导，

$$
(\partial_\ell A_k-\partial_k A_\ell)_j
=C_{\ell ki}r_i r_j-\tfrac12 |r|^2C_{\ell kj}.
\tag{4}
$$

具体地，常数项抵消，一次项系数为

$$
\partial_\ell\partial_i h_{kj}-\partial_\ell\partial_j h_{ki}
 -\partial_k\partial_i h_{\ell j}+\partial_k\partial_j h_{\ell i}
 +G_{kj}\delta_{\ell i}-G_{ki}\delta_{\ell j}
 +G_{\ell i}\delta_{kj}-G_{\ell j}\delta_{ki}.
$$

这是对两对指标分别反对称且交换两对不变的张量，收缩 $\ell=i$ 后由 (1) 为零。三维中这迫使全部分量为零，可将两对反对称指标分别用 $\epsilon_{\ell kp},\epsilon_{ijq}$ 对偶为对称矩阵 $M_{pq}$，收缩给出 $(\operatorname{tr}M)I-M=0$。二次项正是 (4) 的右边。

所以

$$
h\in\mathcal E C_c^\infty\quad\Longleftrightarrow\quad
dA(h)=0\quad\Longleftrightarrow\quad C(h)=0.
\tag{5}
$$

为证逆向，$\mathbb R^3$ 单连通，闭的一形式 $A(h)$ 有原函数 $J(x;y)$，取在大球外为零的常数规范。它在 $y$ 上仍是共形 Killing 多项式。置 $\eta(x)=J(x;x)$，链式法则中对第一个变量求导得到 $h$，对第二个变量求导的无迹对称部分为零，故 $\mathcal E\eta=h$。$\eta$ 紧支撑，且由上面的唯一性确定。

## 多重分离插入

取两两不交的紧集 $S_1,\ldots,S_m$，每个 $h_i$ 为支撑于 $S_i$ 的相容应变。自旋测试函数 $f_b$ 光滑紧支撑并与所有 $S_i$ 分离。选取互不相交、避开自旋探针的任意小有界光滑开邻域 $U_i\supset S_i$，每个边界由有限个光滑连通闭面组成。这样的邻域可以在紧集的稍大邻域内取光滑截断的正则超水平集。

$\eta_i=\mathcal E^{-1}h_i$ 在 $U_i$ 外的各连通分支上等于全局共形 Killing 多项式，在无界分支上为零。在 $U_i$ 内每个连通分支暂时把它换为零。所成分片多项式 $Y_i$ 只在 $\partial U_i$ 跳跃。每个连通闭面 $\gamma$ 由 Jordan–Brouwer 分离定理围住有界侧 $D_\gamma$。令 $\xi_\gamma$ 为有界侧多项式减去无界侧多项式，这里说的是紧靠该面两边的多项式。于是

$$
Y_i=\sum_{\gamma\subset\partial U_i}\mathbf 1_{D_\gamma}\xi_\gamma.
\tag{6}
$$

沿从无穷远进入的路径逐面相加便可验证。所有 $D_\gamma$ 互不交或嵌套。对这个有限闭面族用 [collar.md 式 (4)](collar.md) 的共同选择，定义

$$
T_{a,U_i}(h_i)=\sum_{\gamma\subset\partial U_i}Q_{\gamma,a}(\xi_\gamma).
\tag{7}
$$

每个函数只依赖所选邻域边界的两层格点自旋。固定邻域时它对支撑在 $S_i$ 的相容应变线性。每个邻域是先固定再取 $a\downarrow0$，这里不需要在格距上移动边界的估计。

**结论。** 在自旋分布收敛且满足全局共形 Ward 条件下，

$$
W(h_1,\ldots,h_m;F)=
\lim_{a\to0}
\left\langle \prod_i T_{a,U_i}(h_i)\prod_b\Phi_a(f_b)\right\rangle,
\qquad F=\prod_b\Phi(f_b)
\tag{8}
$$

存在，只依赖各 $h_i$ 和 $F$，与邻域选择无关。它对测试多线性，在固定分离支撑上连续。若只取 $m=1$，则 $W(\mathcal E\eta;F)=\langle\delta_\eta F\rangle$，其中 $\delta$ 只需用 $\eta$ 在测试探针附近的值。

### 与邻域无关的有序积

引入两两交换的形式变量 $t_i$，令 $t_i^2=0$。对从无穷远到探针附近一点 $z$ 的路径 $x(s)$ 定义作用于测试函数变量 $y$ 的微分算子有序积 $P$，

$$
P'=P\sum_i t_i K_{A(h_i)(x(s);\,\cdot)(\dot x(s))},
\qquad P(0)=I.
\tag{9}
$$

可从所有支撑外同一个大球外部点开始。这里只需次数至多 $m$ 的有限迭代积分。该一形式是平坦的，由 (5) 各项闭，不同项支撑互斥且同项的平方为零，所以曲率的二次项也为零。路径无关性也可不借助一般平坦联络理论。按形式次数递归求 $dP=P\sum_i t_i K_{A(h_i)}$，每一阶右端由前一阶方程和上述相消而闭，在 $\mathbb R^3$ 上逐阶积分即可。$P(z)$ 在各支撑的共同补集的每一连通分支上为常量。

将每个 $f_b$ 分拆到补集的各连通分支内，在其所在分支取一点 $z_b$。此分拆可用有限个小球及光滑单位分解实现。则 (8) 的值为

$$
[t_1\cdots t_m]\ S_n\big(P(z_1)f_1,\ldots,P(z_n)f_n\big).
\tag{10}
$$

证明是在路径上逐段穿越各 $U_i$。穿越一个连通分支时只有 $i$ 项出现，所以该段给出 $I+t_i K_{J_{\eta_i}(\mathrm{出口})-J_{\eta_i}(\mathrm{入口})}$。这正是沿路径各闭面跳跃因子的有序乘积，进入有界侧取 $I+t_iK_{\xi_\gamma}$，离开取其逆。可以选横截边界的路径，穿越数有限。沿嵌套树折返时相邻逆因子消去，留下从最外到最内的乘积，因而最内层导数先作用。将它们施于全体 $f_b$ 并取 $[t_1\cdots t_m]$，每种颜色只出现一次，正好等于展开 (7) 再用闭面导数矩公式的结果。这也说明在 $U_i$ 每个连通分支取任意一个固定共形 Killing 多项式代替零，结果不变。

式 (9) 只含 $h_i$ 的至多二阶导数。固定分离支撑上，可对有限个测试球各选一条固定路径。迭代积分与 $S_n$ 的连续性给出 (10) 的联合连续性。不同的测试选择若能放在共同的分离支撑内，可在同一邻域上直接验证多线性。

## 应力变分本身的 Ward 递推

若 $\xi$ 在 $\operatorname{supp}h$ 附近是共形 Killing 场，定义

$$
\mathcal D_\xi h=-\mathcal L_\xi h+2(\operatorname{div}\xi/3)h,
\tag{11}
$$

其中 $\mathcal L$ 为协变二阶张量的 Lie 导数。取 $[u,v]=u\cdot\nabla v-v\cdot\nabla u$。对共形 Killing 场 $\xi$，

$$
\mathcal D_\xi\mathcal E\eta=\mathcal E[\eta,\xi],
\qquad [K_\xi,K_\upsilon]=K_{[\upsilon,\xi]}.
\tag{12}
$$

第一式可由 $\mathcal E\eta=\frac12\mathcal L_\eta g-(\operatorname{div}\eta/3)g$ 与 $\mathcal L_\xi g=2(\operatorname{div}\xi/3)g$ 直接求出，第二式由测试函数变分的定义得到。若 $\xi$ 只在 $\operatorname{supp}h$ 附近是共形 Killing 场，(11) 仍保持相容性，因为 (12) 在该处局部成立，其他地方 $\mathcal D_\xi h=0$，故由 (5) 得到全局紧支撑原像。

在上述分离条件下，设 $W(;F)=\langle F\rangle$。则

$$
\begin{aligned}
W(\mathcal E\eta_1,h_2,\ldots,h_m;F)
&=W(h_2,\ldots,h_m;\delta_{\eta_1}F)\\
&\quad+\sum_{j=2}^m
W(h_2,\ldots,\mathcal D_{\eta_1}h_j,\ldots,h_m;F).
\end{aligned}
\tag{13}
$$

证明时在 (10) 每个探针的有序积中将颜色一的生成元向右移动到自旋因子旁。直接项之和在该探针附近为 $K_{\eta_1}$。每经过更内层的第 $j$ 色闭面 $\gamma$，按 (12) 出现一次交换子。将所有包围 $\gamma$ 的第一色闭面相加，所得交换子为 $K_{[\xi_\gamma,\eta_1]}$，其中 $\eta_1$ 取在该面附近唯一的共形 Killing 多项式。由于 $t_1^2=0$，没有重复取第一色的项。

这些交换子正是 $\mathcal D_{\eta_1}h_j$ 所需的闭面跳跃。事实上 $\eta_1$ 在 $U_j$ 每个分支上是固定共形 Killing 多项式 $\xi$。取 $\widetilde\eta=\mathcal E^{-1}(\mathcal D_{\eta_1}h_j)$，则 $\widetilde\eta-[\eta_j,\xi]$ 在该分支上是某个共形 Killing 多项式 $b$。在 (6) 中把 $\widetilde\eta$ 的该分支内部值替换为 $b$，而非零。跨越该分支的边界，跳跃即原跳跃与 $\xi$ 的括号。上节已证这种内部常量选择不影响 (10)，故第 $j$ 色交换子之和就是 (13) 的相应项。

取任意 $N$ 时推导均相同。对 $N=1$ 也不需要连续的内部旋转或在球面上微分。

## 剩余的横向方向

(5) 提供直接判据。若 $h=\operatorname{diag}(q,-q,0)$，在某开集内 $q$ 只依赖 $x_3$，则该开集内 $C_{311}=-\partial_3^3 q$。选取局部 $q=x_3^3$ 后再乘光滑紧支撑截断，就得到一个不在本构造范围内的测试。相容应变在紧支撑光滑测试拓扑中是闭子空间，不能用稠密性延拓到这个例子。

更具体地，若没有自旋探针，(10) 在 $m\ge1$ 时恒为零。即使有真实局部应力张量，分离的相容应变之间的二点配对也应因守恒而为零。这解释了为何 (13) 同时具有正确的应力变分和完全看不到 $C_T$。一般张量测试中的横向分量、开面密度和正定归一化仍未由闭面构造确定。
