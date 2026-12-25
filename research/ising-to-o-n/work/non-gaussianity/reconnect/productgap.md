# 分离条带上固定秩的联合读数

**研究推导，待复核。** 使用[反号条件](../positive/oscillation.md#一个静态条件)的三维最近邻球面原态，固定有限 $N\ge3$，偶周期磁化率端点 $\beta_*$。这里只用第二轴的整层 Markov 性、坐标转移的联合谱锥及[任意带上的反号估计](../stair/residual.md#任意第二轴带上的频带估计)。与[连续分段](doublestep.md#结论)相比，本页允许几个条带上的非线性联合读取，另要固定秩和因子矩条件。

## 结论

写 $U,V,Z$ 为 $x,y,z$ 三方向的单位平移。固定整数 $J,r\ge1$，$c>0,\ C<\infty$，$\epsilon>0$。取 $n\to\infty$ 及 $|m|\le C n$。给 $J$ 份水平条带
$$
          |x-a_j|\le n/2,\qquad
             l_j\le y\le h_j,\qquad z\in\mathbb Z
$$
所有端点及 $a_j$ 可取整数，要求
$$
                D_j=l_{j+1}-h_j\ge c n,\qquad
                |a_{j+1}-a_j|\le C D_j .
$$
若 $F_{j,b}$ 是第 $j$ 条带中的任意读数，满足
$$
   f=\sum_{b=1}^r\prod_{j=1}^J F_{j,b},\qquad
       \|f\|_2=1,\qquad \max_{j,b}\|F_{j,b}\|_{4J+\epsilon}\le C ,
$$
则一致有
$$
          \boxed{\qquad
        \liminf_{n\to\infty}\|f+U^n Z^m f\|_2>0 .
                \qquad}                                             \tag{1}
$$
斜面上的固定多个分段只要满足以上位置条件即可使用。例如 $|s|\le1/16$ 时，可取长度至多 $n$ 且相邻段间隙至少 $c n$ 的固定批 $y$ 区间。各条带的读取在 $z$ 方向不需任何截断。

## 两端之间保持零极限

考虑左、右两组各 $k$ 份读数 $A_i,B_i$，分属 $y\le0$ 及 $y\ge D$，$D\to\infty$，$k$ 固定。每份有共同的 $4+\epsilon'$ 阶矩界，$\epsilon'>0$。定义
$$
             g(h)=\left\|\sum_i A_i V^{h-D}B_i\right\|_2^2 ,
                       \quad h\in\mathbb N .
$$
令 $\mathcal A$ 是矩阵 $(\overline{A_i}A_j)_{i,j}$ 给定 $y=0$ 整层的预测，$\mathcal B$ 是 $(B_i\overline{B_j})_{i,j}$ 给定 $y=D$ 整层的预测，后者再平移回 $y=0$。两份矩阵都是半正定的，Hilbert–Schmidt 范数均有共同的 $2+\epsilon'/2$ 阶矩。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，以 $P$ 表一步非负自伴 Markov 转移，有
$$
       g(h)=\mathbb E\operatorname{tr}[(P^h\mathcal A)\mathcal B] .
$$

先证若 $g(h)\ge b>0$，则所有 $h'\ge h$ 有 $g(h')\ge b'>0$，$b'$ 只依赖 $b,k$ 及共同矩界。事实上 $A=P^h\mathcal A$ 与 $B=\mathcal B$ 均为半正定，且仍有上述矩。可取某个固定 $M$，使 $\|A\|+\|B\|\le M$ 且 $\operatorname{tr}(AB)\ge b/4$ 有正的概率下界，范数为 Hilbert–Schmidt 范数。将这两份矩阵的有界范围按足够小的网格分开，取其中一格作为事件 $E$，使 $\mathbb P(E)$ 有共同正下界，而且每两点 $\omega,\omega'\in E$ 都满足 $\operatorname{tr}(A(\omega)B(\omega'))\ge b/8$。固定 $k$ 正是为该步保留统一的分格数。按转移的实概率核对两份样本积分，其余部分的迹积非负，因此
$$
         g(h')\ge(b/8)\langle\mathbf1_E,P^{h'-h}\mathbf1_E\rangle
                       \ge(b/8)\mathbb P(E)^2 .                     \tag{2}
$$
最后用转移的非负谱及常向量。

由此若 $g(D)\to0$，则每个 $0<t\le1$ 都有 $g(\lfloor tD\rfloor)\to0$。而
$$
              z\longmapsto
           \mathbb E\operatorname{tr}[(P^{zD}\mathcal A)\mathcal B]
$$
在 $\Re z>0$ 全纯且一致有界，由谱定理即得。整数幂取整在每个固定紧区只付 $O(D^{-1})$，可用全纯函数的一阶界。故按正常族与唯一延拓，
$$
                g(\lfloor tD\rfloor)\longrightarrow0
                                     \quad(0<t<\infty).             \tag{3}
$$
这里没有从 $g(D)$ 小推断单调性。

## 逐个对齐

假设沿子列 $f+U^n Z^m f$ 的二阶范数趋零。先在第一处间隙分开两组，把右边全部条带同时沿 $y$ 正向平移，使间隙从 $D=D_1$ 增加到 $\lfloor tD\rfloor$，$t\ge1$ 固定。平移前后都对各带作相同的乘积及求和。对 $f$ 用 $k=r$ 的 (2)，新范数有一致正下界。对 $f+U^n Z^m f$ 用 $k=2r$ 的 (3)，新范数仍趋零。这里每组的一份端读数都是至多 $J$ 份原因子的乘积，Hölder 给共同的 $4+\epsilon/J$ 阶矩。

再把右边全部条带沿 $x$ 同移 $a_1-a_2$，使第二条带与第一条带的中心对齐。上述两个范数的平方均只变化 $O(1/t)$。确实在矩阵配对中，只须对右端作用相应切向平移，转移与其对易。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，
$$
       \|P^{\lfloor tD\rfloor}(U^{a_1-a_2}-I)\|
            \le \sup_{E\ge0} e^{-\lfloor tD\rfloor E}
                                        C |a_1-a_2| E\lesssim 1/t .
$$
对 $\mathcal A,\mathcal B$ 用二阶界即得。令 $t$ 足够慢地趋于无穷，可同时保留第一份范数的正下界与第二份的零极限。

右侧各间隙及它们对应的中心差都未改变。按顺序对下一个间隙重复，仍是把该处右边全部条带一起移动。有限步后得到 $x$ 支撑宽度至多 $n$ 的一份读数，范数有一致正下界，却仍与其 $U^n Z^m$ 平移趋于相反。这违反[单带的频率估计](../stair/residual.md#任意第二轴带上的频带估计)，证明 (1)。

## 秩和间隙的限制

只靠 (2) 和 (3) 不能直接取任意增长的秩。以 $M$ 份独立平稳对称两态链为例，每步自相关 $e^{-1/D}$。$X_i,Y_i$ 是第 $i$ 份在间隔 $h$ 两端的符号，考虑
$$
        \frac1M\sum_{i=1}^M X_iY_i-e^{-1}.
$$
其平方均值为 $(e^{-h/D}-e^{-1})^2+(1-e^{-2h/D})/M$。取 $M,D$ 一起趋于无穷，在 $h=D$ 时趋零，在其它固定正倍率上仍有正极限。连所有系数的绝对和都有统一上界。这里仅说明两端零极限传递的限制，没有构造斜面反号。
