# 有限的一侧预测代价推出全格距二点正规变化

**条件定理，待复核。** 三维最近邻自由 XY 固定在 $\beta_\chi$，先取自由热力学极限。以下把[平面磁化差](duration.md)和[行列式离差](determinant.md)接成原格上一条统一有号界。这里不要求每个窗的有号差非负，允许负部付出一侧线性预测的任意固定倍数。代价必须对全体有限窗一致。结论是**全格距**的二点正规变化，不选复返样本作为假设。此格点界尚未证明。

## 输入

用平面增量 $D_j$ 的协方差 $\langle D_i,D_j\rangle=h_{i-j}$，见[矩阵定义](determinant.md#格点上的量)。在它们的实 Hilbert 空间中，$P_m$ 是投到 $\{D_j:j\ge m\}$ 实闭线性张成的正交投影。它只用平面的磁线性数据，不得直接换成给定整个未来自旋的非线性条件期望。

对任意有限支撑实序列 $k_0,k_1,\ldots$，置
$$
 \begin{aligned}
 V(k)&=\sum_{j\ge0} k_j D_j,\qquad
 W(k)=\sum_{j\ge0}(j+1/2) k_j D_j,\\
 Q(k)&=\langle V(k),W(k)\rangle,\qquad
 \mathcal E(k)=\tfrac12\|V(k)\|^2+
                      \sum_{m\ge1}\|P_m V(k)\|^2 .
 \end{aligned}
$$
$\mathcal E(k)$ 总有限。考察以下单侧输入，$C$ 只要求为有限正常数。
$$
                      \boxed{\quad Q(k)\ge-C\mathcal E(k).\quad}       \tag{1}
$$
若 (1) 成立，则对某一 $1<p<2$，任取 $r>0$ 有
$$
 \frac{X_{rR}}{X_R}\to r^p,\qquad
  X_R^{-1}\sum_x G(x)\delta_{x/R}\longrightarrow
                          C_p|y|^{p-3}dy .                           \tag{2}
$$
测度为温和分布收敛，$C_p$ 由单位立方盒的质量为一确定。全体盒归一磁场的聚点都具有这一二点，无接触项。不要求高阶有唯一极限。

## 先白化平面增量

用 [Toeplitz 公式 (1)](determinant.md#结论) 的 $d_n$，令 $b_n=nd_n$ 于 $n\ge1$，$b_0=0$，$h$ 的对数平均另记 $\ell_0$。令
$$
      A(z)=\exp\left(\ell_0/2-\sum_{n\ge1}d_n z^n\right)
             =\sum_{n\ge0}A_n z^n,\qquad
      U(z)=1/A(z)=\sum_{n\ge0}u_n z^n .
$$
则 $|A(e^{i\omega})|^2=h(\omega)$ 几乎处处。以下两条系数性质可从同一交错得到。

* $A_n\le0$ 对 $n\ge1$，$|A_n|$ 递减，$\sum_{n\ge1}|A_n|\le A_0$。
* $u_n$ 是 $[0,1]$ 上某有限正测度的 $n$ 次矩。因此 $u_n$ 与 $u_n-u_{n+1}$ 均非负递减。

事实上，对离散逼近把[对数系数证明](determinant.md#对数系数的正表示)中每对零极点换为单位圆盘上的因子
$$
               \frac{1-r_j z}{1-s_j z},
       \qquad 1\ge r_1>s_1>r_2>s_2>\cdots\ge0.
$$
末分母消失即取 $s_j=0$。$A$ 是这些因子之积乘正常数。部分分式中，$U$ 在 $1-r_jz$ 处的分子系数为正，常数项非负。$A$ 在 $1-s_j z$ 处的分子系数为负，若有多项式一次项则其斜率为负。这给出系数结论，$A$ 的绝对和界由 $A(t)\ge0$ 于 $0<t<1$ 即得。取离散逼近极限不改结论。特别
$$
                  \sum_{n\ge0}(n+1)|A_n|^2<\infty                   \tag{3}
$$
因递减绝对可和的序列满足 $n|A_n|\le C$。

将 $D_j$ 等距映到正幂 Hardy 空间内的 $z^j A(z)$，系数取实。像的闭张成为整个实系数 Hardy 空间。为见此，$A(z)U(rz)$ 在 $r\uparrow1$ 时按 $H^2$ 范数趋于一。逐点收敛在几乎处处的圆周边界成立。并且由 $U$ 的矩表示，
$$
  |U(r e^{i\omega})|\le C |U(e^{i\omega})|        \qquad (1/2\le r<1,\ \omega\ne0).
$$
确实对每个 $t\in[0,1]$ 有 $|1-rte^{i\omega}|^2\ge r|1-te^{i\omega}|^2$，而 $1/(1-te^{i\omega})$ 全在同一闭象限，可在积分内取绝对值至多损失 $\sqrt2$。这给支配收敛。固定 $r$ 时 $U(rz)$ 可用多项式一致逼近，故得到常数一，再平移得到全部单项式。于是 $P_m$ 在这个表示下只是删掉前 $m$ 个系数。

记 $g=A*k$，因而
$$
 \boxed{
 \begin{aligned}
    \mathcal E(k)&=\sum_{n\ge0}(n+1/2)g_n^2,\\
    Q(k)&=\sum_{n\ge0}(n+1/2)g_n^2+\sum_{0\le m<n} b_{n-m}g_mg_n .
 \end{aligned}}                                                       \tag{4}
$$
第一式由投影及 (3)，第二式对 $A(z)\sum k_j z^j$ 作 $z\partial_z$，用 $-z A'(z)/A(z)=\sum b_n z^n$。可逐系数计算再与 $g$ 配对，因 $g$ 绝对可和，$0\le b_n\le1$，显示的两项都绝对收敛。

## 足够多的有限差分

(1) 经 (4) 也适用于任意**和为零**的有限序列 $g$。确实可令 $k=U*g$。写 $g(z)=(1-z)P(z)$，$P$ 为多项式。$(1-z)U(z)$ 的非常数系数是 $u_n-u_{n-1}$，绝对值递减可和，故 $k$ 绝对可和且 $\sum(n+1)k_n^2<\infty$。截短 $k$ 时，卷积所得 $g$ 在这两种范数分别收敛。第二种情形对误差 $v$ 用
$$
   \|\sqrt{n+1}(A*v)_n\|_2\le
    \|\sqrt{n+1} A_n\|_2\|v\|_1 +\|A\|_1\|\sqrt{n+1}v_n\|_2 ,
$$
由 (3) 即得。故允许先截短再取限。

令 $x_{-1}=0$，$x_n$ 在 $n\ge0$ 任意有限支撑，$g_n=x_n-x_{n-1}$。由 $d_n$ 的 Laplace 表示，函数 $B(t)=t\int e^{-tu}\eta(u)du$ 在对数坐标下有一致一阶导数界，故
$$
                   |b_{n-m}-b_n|\le C_0 m/n\qquad(0\le m<n).
$$
对 $m\le n/2$ 用导数界，余处用 $0\le b_j\le1$。从而将 (4) 的非对角系数换成 $b_n$ 的误差至多 $C_1\sum(n+1)g_n^2$，因为除以 $\sqrt{(m+1)(n+1)}$ 后绝对值至多 $C\sqrt{m+1}/(n+1)^{3/2}$，行和与列和均有界。换后非对角和即
$$
 \sum_{n\ge1} b_n g_n x_{n-1}
     =-\tfrac12\sum_{n\ge0}(b_{n+1}-b_n)x_n^2
                         -\tfrac12\sum_{n\ge1} b_n g_n^2 .
$$
所以 (1) 蕴含存在某个 $D>0$，使
$$
       \sum_{n\ge0}(b_{n+1}-b_n)x_n^2
                \le D\sum_{n\ge0}(n+1)(x_n-x_{n-1})^2 .             \tag{5}
$$
若问题只涉及有号估计，(5) 本身也已足够。

## 一维二次型的递推

令 $c_n=D(n+1)$，$\psi_{-1}=0,\ \psi_0=1$，解
$$
    c_{n+1}(\psi_{n+1}-\psi_n)
        =c_n(\psi_n-\psi_{n-1})-(b_{n+1}-b_n)\psi_n .                \tag{6}
$$
由 (5)，$\psi_n>0$。确实，右端减左端的二次型在每个有限初段都是正定的。若非零有限支撑向量取到零，与任意测试的极化项也为零，在其末个非零坐标之后紧接的坐标处单独测试即矛盾。顺次展开 $0,\ldots,n$ 的三对角主子式，它等于 $(\prod_{i=1}^{n+1}c_i)\psi_{n+1}$，故为正。

写 $y_n=b_n+c_n(1-\psi_{n-1}/\psi_n)$。由 (6)，
$$
           y_{n+1}= y_n-
             \frac{(y_n-b_{n+1})^2}{c_{n+1}+y_n-b_{n+1}},
    \qquad c_{n+1}+y_n-b_{n+1}=c_{n+1}\psi_{n+1}/\psi_n>0 .          \tag{7}
$$
因此 $y_n$ 不增且非负。为见后者，若某一步已负，则往后由 $b_{n+1}\ge0$，
$$
           y_{n+1}\le\frac{c_{n+1}y_n}{c_{n+1}+y_n}<0,\qquad
           -\frac1{y_{n+1}}\le-\frac1{y_n}-\frac1{c_{n+1}} .
$$
$\sum 1/c_{n+1}$ 发散，矛盾。于是存在 $a\ge0$ 使
$$
        y_n\downarrow a,\qquad
        \sum_{n\ge0}\frac{(y_n-b_{n+1})^2}{n+1}<\infty .             \tag{8}
$$
后式直接在 (7) 求和并用 $y_n\le c_0$。

对数导数界迫使 $b_n\to a$。否则每个偏离固定量的充分大下标周围都有固定相对长度的区间，$b$ 在其上仍偏离一半，取互离子列与 (8) 矛盾。故 $B(Rt)\to a$ 在每一正紧段上一致，按[余弦差换元](variance.md#线性窗内的标度)得 (2)，$p=2-2a$。已有[严格指数的非高斯子列](../../non-gaussianity/recurrence/strict.md)也具有同一二点，由此得 $1<p<2$。

(8) 是一个强于普通正规变化的副结论。若 $y_n$ 很慢地趋向极限，未必有 $\sum(b_n-a)^2/n<\infty$，故本页不要求[行列式余项](variance.md#有界上界)有界。定理把未证部分留给 (1) 或 (5)，没有把单个平面的 Markov 性当成所有平面读数只需线性预测。
