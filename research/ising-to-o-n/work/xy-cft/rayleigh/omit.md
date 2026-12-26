# 删去任意有限维报告后仍可预测缺失坐标

**条件定理，研究推导待复核。** 取三维最近邻 $\beta_\chi$ 零场自由 XY，假设非零全格距磁极限 W。用[一、二荷的严格幂](../endpoint/coincidence.md)、[真实磁源的带号上盖](../smoothing/wave.md)和[三次平移 Fisher 检验](../risk/floor.md)。下文只从**未删**的报告预测缺失坐标。误差有全部固定阶矩，常数不随盒长、正精度或所删方向改变。

## 结论

实分量二点归一为 $\delta_{ab}|x-y|^{-q}$，$q=2\Delta\in(1,3/2)$。在任意有界立方体 $Q$ 给出白报告
$$
                         Y=\sqrt t\,\Phi+G,\qquad t>0 .
$$
$G$ 为两色标准白噪声。给定 $L^2(Q;\mathbb R^2)$ 中任意确定的 $d$ 维子空间 $E$，记 $\mathcal A=\sigma(Y(h):h\perp E)$。令 $Y_E$ 表 $E$ 中任一组正交归一基的报告向量。对 $1\le p<\infty$，
$$
   \boxed{\quad
        \big\|Y_E-E[Y_E\mid\mathcal A]\big\|_{L^p(\ell^2)}
                \le C_p\,d^5 .
   \quad}                                                           \tag{1}
$$
$d\ge1$，右侧的幂只取方便的上界。把左边的 $Y_E$ 换成 $\sqrt t\,\Phi_E$ 仍成立。若再给其它资料，预测残差按条件 Jensen 至多多付因子二，方向仍须预定。

取每个方向 $h_i$ 支在固定单位盒的任意 $d$ 个正交方向，(1) 给出
$$
    \left\|\Phi_E-E[\Phi_E\mid\mathcal A]\right\|_{L^p(\ell^2)}
                           \le C_p d^5/\sqrt t .
$$
当 $t\to\infty$ 时只用正交补即可恢复这些真磁窗。这是定量表述，允许方向随 $t$ 改变。相同二点的高斯信号对某些低频方向不具有这个性质。

## 局部三次读数

按真场伸缩白化，长度单位改为 $t^{-1/(3-q)}$，方向作 $L^2$ 等距换元，故只证 $t=1$。边长小于一的盒上，用二点行和及[带号磁窗](../smoothing/wave.md)直接上盖每个单位方向的全部矩。以下将盒分成相同边长在 $[1,2]$ 的立方胞，以 $x$ 表胞心。把每个方向 $h$ 分解为逐胞均值和逐胞零均值部分 $h_0,h_1$，两色分开。则
$$
                   \|Y(h_1)\|_p\le C_p\|h_1\|_2 .                  \tag{2}
$$
二阶界由[格内去均值的低频估计](../risk/floor.md#每个盒内的所有方向)，高阶界仍用带号磁窗。所有 $L^2$ 窗在固定盒内可先用光滑窗逼近，因为二点行和有限。

固定待取的偶数 $p\ge2$。由[消去慢层](../risk/floor.md#消去慢层而保留常数平移)，每胞每色有一份相同模板的实奇三次多项式 $T_{x,c}(Y)$。只读胞内固定有限个实线性测试，写为若干单个 $Y(g_x)^3$ 与 $Y(g_x)$ 的线性组合。$g_x$ 是固定有界紧支光滑窗的平移，均在胞内。它的平均导数用另一枚模板 $k_x$ 表示，
$$
      E[\partial_h T_{x,c}(Y)]
                     =\langle h^c,k_x\rangle,\qquad
            \int k_x=\kappa>0 .
$$
这里 $\partial_h$ 是数据加 $h$ 的方向导数。每个 $c$ 单独有
$$
          \left\|\sum_x a_x T_{x,c}(Y)\right\|_p
                             \le C_p\Big(\sum_x a_x^2\Big)^{1/2}.    \tag{3}
$$

说明从二阶到 $p$ 阶。选取模板时在该文 (4) 用 $m>3p$。对任取 $p$ 枚胞心（可重复），设 $r$ 为各点到其余标签最近距离的最大值。若 $r$ 大，最孤立的一枚噪声在给定磁场后可单独积分，所得真场读数恰为消去慢层的那一枚。其余读数之积在四阶范数中有统一上界，可先积掉它们的全部噪声。于是全积期望绝对值至多 $C_p(1+r)^{-m}$，小 $r$ 用固定阶矩。对 $r\le u$ 的各组点，连距离不超过 $u$ 的边，每个连通分支至少两点。每个分支选一根后其余点的相对位置各至多 $C_p(1+u)^3$ 种，固定相对位置后按根求和，由 Hölder 给出该组权重积的上界 $\|a\|_2^{\#\text{该组}}$。按 $r$ 的二幂档求和，$m>3p$ 足够，得到 (3)。

## 三种局部估计

固定上面任一模板的一枚 $g_x$，简记 $U_x=Y(g_x)$。对于 $n$ 个不同胞心组成的任意集合 $I$ 及其上任意实权 $b$，有
$$
 \begin{aligned}
       \left\|\sum_I b_x U_x\right\|_p
           &\le C_p n^{(3-q)/6}\|b\|_2
              \le C_p n^{1-q/6}\|b\|_\infty,\\
       \left\|\sum_I b_x(U_x^2-EU_x^2)\right\|_p
           &\le C_p n^{1-q/3}\|b\|_\infty .
 \end{aligned}                                                      \tag{4}
$$
首式用胞间核 $K(x,y)=(1+|x-y|)^{-q}$ 的绝对行和至多 $C n^{1-q/3}$、二点及带号矩。第二行由[中心化偶词和 (3)](../concentration/parity.md#以二点矩阵控制中心化和)。确实两腿用窗的绝对值配对时费用至多 $C K(x,y)$，独立高斯部分也如此。取 $I$ 上均匀概率，词系数带入 $b_x$。因 $2q<3$，平方核的行和至多 $C n^{1-2q/3}$，恰得第二行。该文的估计可先在原格应用再取固定有限组窗的矩极限。这里和下节可把 $p$ 预先放大固定倍。

记 $A=Y_E$，$a=E[A\mid\mathcal A]$，$\xi=A-a$，$\iota:\mathbb R^d\to E$ 为所选基给出的等距映射。构造
$$
                   \widetilde Y=Y-\iota\xi .
$$
这份表可由 $\mathcal A$ 读取，因为每个 $Y(g_x)$ 都可分成正交补部分及 $\langle \iota^*g_x,A\rangle$。置
$$
          \delta_x=U_x-\widetilde Y(g_x)
                            =\langle \iota^* g_x,\xi\rangle .
$$
对 $\|b\|_2=1$，由 $\sum b_x\delta_x$ 正是 $\sum b_x U_x$ 对 $\mathcal A$ 的预测残差，故
$$
            \left\|\sum_I b_x\delta_x\right\|_p
                              \le C_p n^{(3-q)/6}.                  \tag{5}
$$
没有把 $\widetilde Y$ 当成与 $Y$ 同分布的样本。

## 先留下投影对角元小的胞

未知改动只在 $E$ 的 $d$ 个坐标内。具体地，向量 $(\delta_x)_{x\in I}$ 落在某个**确定的**秩至多 $d$ 的子空间，取此空间正交归一基 $v_1,\ldots,v_b$，$b\le d$。写
$$
                \delta_x=\sum_{j\le b}v_j(x)\eta_j,\qquad
              \|\eta_j\|_p\le C_p n^{(3-q)/6}
$$
由 (5)。投影对角元 $\ell_x=\sum_j |v_j(x)|^2$ 的总和至多 $d$。在
$I'=\{x\in I:\ell_x\le2d/n\}$ 上有 $|v_j(x)|\le(2d/n)^{1/2}$，且余集至多一半。

给任意确定权 $a_x'$，记 $a_*=\max_I|a_x'|$。有
$$
 \boxed{\begin{aligned}
   &\left\|\sum_{I'} a_x'(U_x^2-EU_x^2)\delta_x\right\|_p
       +\left\|\sum_{I'} a_x' U_x\delta_x^2\right\|_p
       +\left\|\sum_{I'} a_x'\delta_x^3\right\|_p\\
   &\hspace{35mm}\le C_p d^{9/2} a_* n^{1-q/2}.
 \end{aligned}}                                                     \tag{6}
$$
事实上展开 $\delta$，各个 $\eta_j$ 与所余随机和用 Hölder，不需独立性。按 (4)–(5)，三项分别至多
$$
 \begin{aligned}
     C_p a_* d(2d/n)^{1/2} n^{1-q/3} n^{(3-q)/6},\\
     C_p a_* d^2(2d/n)n^{1-q/6} n^{2(3-q)/6},\\
     C_p a_* d^3(2d/n)^{3/2} n\, n^{3(3-q)/6}.
 \end{aligned}
$$
三行在 $n$ 上的幂均为 $1-q/2$。对余下的 $I\setminus I'$ 重建其确定子空间和正交基，每轮位置数至少减半。由于 $1-q/2>0$，按三角不等式可在整个 $I$ 上使用 (6)。

最后给整套胞心上的任意 $\|a'\|_2\le C_*$，按
$C_* 2^{-l-1}<|a_x'|\le C_*2^{-l}$ 分组，$l\ge0$。每组位置数至多 $4^{l+1}$。将 (6) 相加，所得级数至多
$$
              C_p C_* d^{9/2} \sum_{l\ge0} 2^{-l(q-1)}
                       \le C'_p C_* d^{9/2}.                       \tag{7}
$$
此处用到严格的 $q>1$。各轮重选基只依赖预定的方向和位置。

## 同时恢复所有缺坐标

对任意 $h$ 定义
$$
     T_h(Y)=Y(h_1)+\sum_{x,c}\langle h^c,k_x\rangle T_{x,c}(Y).
$$
因模板支撑互离，权的二阶范数至多 $C\|h\|_2$，由 (2)–(3) 得 $\|T_h(Y)\|_p\le C_p\|h\|_2$。记平均导数为 $E\partial_u T_h=\langle h,M u\rangle$。则
$$
        \langle h,M h\rangle
              =\|h_1\|_2^2+\sum_{x,c}|\langle h^c,k_x\rangle|^2
                                  \ge c\|h\|_2^2 .
$$
确实每个胞上的常量分量可由与 $k_x$ 的配对恢复，误差用 $\|h_1\|_2$ 上盖，系数取决于固定的 $\kappa$ 和 $\|k_x\|_2$。注意 $M$ 可以依赖待证的 $p$。

将 $T_h(Y)-T_h(\widetilde Y)$ 精确展开。线性项恰给自身的平均导数。对一枚立方项，扣去其平均导数后为
$$
           U_x^3-(U_x-\delta_x)^3-3(EU_x^2)\delta_x
              =3(U_x^2-EU_x^2)\delta_x
                              -3U_x\delta_x^2+\delta_x^3 .
$$
所以 (7) 给
$$
   \big\|T_h(Y)-T_h(\widetilde Y)-\langle h,M\iota\xi\rangle\big\|_p
                      \le C_p d^{9/2}\|h\|_2 .
$$
将等式两端去掉给定 $\mathcal A$ 后的均值，$\widetilde Y$ 一项完全消去，$\xi$ 已中心化。于是
$\|\langle h,M\iota\xi\rangle\|_p\le C_p d^{9/2}\|h\|_2$。取 $h$ 遍历 $E$ 的正交基，由 $\iota^*M\iota\ge c I$ 得 (1)。信号版减去独立的 $G_E$ 即可。

## 给定正交补的条件密度

给 $\mathcal A$ 后，$Y_E-a$ 的密度 $p_{\mathcal A}$ 是标准高斯卷积。令
$V=E[|\sqrt t\,\Phi_E-a|^2\mid\mathcal A]$。由 (1) 有 $\|V\|_p\le C_p d^{10}$。因此逐条件有
$$
    (2\pi)^{-d/2}\exp[-(|u|^2+V)/2]
                   \le p_{\mathcal A}(u)\le (2\pi)^{-d/2}.          \tag{8}
$$
下界由 Jensen 及条件中心化。对两份给定相同正交补的独立补样，中心相同，相距的全部固定矩也只付 (1) 的代价。特别地，令
$B_{\mathcal A}=E[|Y_E-a|^2\mid\mathcal A]$，对每个固定 $p$ 有
$$
   \left\|\log\frac{(2\pi)^{-d/2}}
                   {p_{\mathcal A}(Y_E-a)}\right\|_{p}
                 +\|B_{\mathcal A}\|_p\le C_p d^{10}.
$$
这是随机位置和给定正交补后实际补样的界。它尚未给出对数的指数矩，也没有控制看完整报告后才选择的子空间。尤其不能把所删坐标同[凸输运切片](../interior/slice.md#一枚四维切片)中固定的其余高斯像坐标混同。
