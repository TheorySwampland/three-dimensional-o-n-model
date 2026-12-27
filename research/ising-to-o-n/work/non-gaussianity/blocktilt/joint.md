# 真格点上的混合系数与无色圈中心矩

**研究推导，待复核。** 用[近对扣除](dimer.md)的三维零场最近邻模型，固定有限整数 $N\ge3$，偶周期磁化率端点及周期选态。假设 W 和[区间增长 (A)](dimer.md)，沿 $3/2<\rho<2$ 的二荷纪录取[混色磁链](../duplicate/mixed.md#混色的分离极限)的共同子列，先热力学再格距。下文在真实格点扣二点，允许各窗重叠。

## 任意固定数目的磁腿

令 $T(x)$ 为光滑紧支实对称无迹矩阵窗，$f_i$ 为光滑紧支实向量窗，写
$$
   V_R=\sum_x\frac{s_x^\top T(x/R)s_x}{R^3 b_R},\qquad
   X_R(f)=\sum_x\frac{\sqrt2 s_x\cdot f(x/R)}{R^3\sqrt{g_R}},
       \qquad F_R=\prod_{i=1}^m X_R(f_i).
$$
$G$ 为磁核，在向量上逐分量作用，$\alpha$ 为一访系数。令 $A(t)$ 为[纯张量的分离级数](../fock/tensor.md#二点扣除)，即 $k$ 次系数为按 $T^{\otimes k}$ 积分的分离 $\langle W_{[k]}\rangle/k!$。有
$$
 \boxed{\quad
 e^{-t^2\langle V_R^2\rangle/2}
           \left\langle e^{t V_R}F_R\right\rangle
      \xrightarrow[\text{逐项}]{}
 A(t)\sum_{\pi}\prod_{ij\in\pi}
             \langle f_i,G_t f_j\rangle,\qquad
          G_t=\sum_{n\ge0}(\alpha t)^n G(TG)^n .
       \quad}                                                       \tag{1}
$$
$\pi$ 遍历磁腿的完全匹配。右端在零点附近解析。格点真实磁矩 $\langle F_R\rangle_{tV_R}$ 在零点各阶导数因此趋于去掉 $A(t)$ 后的导数。这里先固定每一阶，未在格点左端要求一致解析半径。

为证，按[扣除的定义](dimer.md#真实二点扣除)将标量矩写成带 $m$ 枚普通腿的 $\langle W_{[k]}\prod_j X_j\rangle$，$X_j=\sqrt2 s_{x_j}\cdot u_j/\sqrt{g_R}$，$u_j$ 为单位色。沿用该文 (1) 的位置测度和反射约定，对固定 $k,m$ 有某个 $\eta>0$ 使
$$
 \begin{aligned}
   \Big\|\Big\langle W_{[k]}\prod_j X_j\Big\rangle\Big\|_{L^{1+\eta}}
                       &\le C_{k,m},\\
   \Big\|\,\Big\| W_{[k]}\prod_j X_j\Big\|_\vartheta
                                  \Big\|_{L^{1+\eta}}&\le C_{k,m,h}.
 \end{aligned}                                                       \tag{2}
$$
第二行所有标签在同侧且距面至少 $hR$。验证如下。

* 取最近距时计入全部位置，但只选出两端都是张量的孤立近对。普通腿也能用同锥方向线性展开，在[普通偶极背景](dimer.md#留出第一根腿)中每根只添一枚可选腿，自成单点块，不配辅助腿。未定标价格取 $\sqrt{g_{s_j}}$，$s_j$ 为到最近其它标签的距离，在 $[1,R]$ 中截断。
* [背景二次系数 (7)](dimer.md#在有背景的式子上扣二点)的证明不变。确实两次选取仍至多两枚双荷，用该文 (3) 即可。和普通标签配对的另一处距它至少 $c s_j$，所以逐端开根时可取上述价格。近对只选一处时的出组边仍能在该端收缩到外距的价格。普通标签不在固定背景里，故内部系数比较无新项。
* 由[普通增长 (1)](../twoplane/regular.md#结论)，每根普通腿定标后代价至多 $C(R/s_j)^{\rho/2}$。在[位置求和](dimer.md#位置可积性)中，新增二圈的指数和至多 $3\rho/2<3$，是指含普通腿而无需改箭的二圈。由两个非孤立张量单点组成的二圈仍按旧法改箭，第三点可为普通腿。更长圈的总指数仍至多为长度乘 $\rho$。反射两表也按原法取同侧截距，遂得 (2)。

在互离位置由混色磁链，带磁腿的连通矩只保留两根磁腿，它们之间有一条经过该块所有张量的开链。给定 $n$ 枚张量和磁端顺序，链的反向不重复计数，每个次序贡献 $\alpha^n G T_1 G\cdots T_n G$ 的核，其中矩阵依次取该次序。其余纯张量块在扣除二点后合为相应的 $W$ 全矩。按 (2) 可先去掉所有碰撞，再由互离极限积分。开链各边的局部奇性至多 $C|x|^{-\rho}$，可逐叶积分，纯张量部分由分离级数绝对可积。各链次序数及标签分配的阶乘正好给出 (1)。固定紧盒上 $G$ 的积分算子有界，$T$ 有界，故链式级数在零点附近收敛，$A(t)$ 的收敛由分离级数给出。$A(0)=1$，除法逐项成立。反射内积可同样用 (2) 传递，两侧各在自己内部扣二点。

## 中心二次和的全部固定矩

对光滑实紧支窗 $v$，用[无色真空圈](../nullcone/wide.md#高次和)，令
$$
    S_{j,R}(v)=\sum_\gamma L_{\gamma,R}(v)^j,\qquad
            Z_{2,R}(v)=S_{2,R}(v)-\mathbb E S_{2,R}(v).
$$
则
$$
      \boxed{\qquad
       \sup_R\limsup_{\rm vol}\mathbb E|Z_{2,R}(v)|^p<\infty
                       \qquad(1\le p<\infty).
           \qquad}                                                  \tag{3}
$$
沿[共同编号](../nullcone/wide.md#共同编号与单圈的测度)的共同聚点，$Z_{2,R}(v)$ 的分布极限由[中心二次和](cancel.md#二次和的中心极限)给出，并且与各窗的 $S_{j,R},\,j\ge3$ 的所有混合矩都收敛。

确实，将 $T=v\operatorname{diag}(a)$，$a$ 为非零实向量且 $\sum_i a_i=0$。以 $\xi$ 为在 $a_1,\ldots,a_N$ 上按编号均匀抽取的值，记 $\kappa_j$ 为其累积量，$\kappa_2>0$。在有限格点由[无色圈独立染色](../coloring/limit.md#给定颜色)得形式恒等式
$$
   e^{-t^2\langle V_R^2\rangle/2}\langle e^{tV_R}\rangle
     =\mathbb E\exp\left(
       \tfrac12\kappa_2 t^2 Z_{2,R}(v)
         +\sum_{j\ge3}\frac{\kappa_j}{j!}t^j S_{j,R}(v)\right).
                                                                    \tag{4}
$$
格点总时间确定有界，逐阶求积合法。取 $4l$ 次系数，左端由 (1) 有界，右端有首项
$(\kappa_2/2)^{2l}\mathbb E Z_{2,R}^{2l}/(2l)!$。
其余项中 $Z_{2,R}$ 次数都小于 $2l$，而[高次和 (1)](../nullcone/wide.md#高次和)使所有 $j\ge3$ 的 $S_{j,R}$ 具有全部固定阶一致矩，因 $3(3-\rho)>3$。取绝对值后由 Hölder 及 Young 将低次项吸收，即得 (3)。有号窗的极限可用正负部分及极化，或直接对近对采用有号权的方差估计。由高一阶矩一致可积，联合依分布收敛给出上述混合矩收敛。

(4) 的右端因而可逐项换成圈极限，此级数的期望系数恰为 $A(t)$ 的系数。尚未从 (3) 得到 $Z_{2,R}$ 的一致指数矩。
