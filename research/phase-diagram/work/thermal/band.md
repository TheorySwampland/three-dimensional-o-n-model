# 实倾斜后中心化频带的高阶矩

沿用[变向实场](tilt.md)的三维球面铁磁，任意有限 $N\ge2$，$J$ 为有序集中的紧区间。用[单频率倾斜 (3)](modulate.md#实场的均值在一块内变化多少)的 $L\asymp R^{1+\delta}$、$h=R^{-2}$、$\mu_t$，取 $0<\delta<1/10$，$V=L^3$。$\mu_t$ 的实场为 $h e+t h f_i Z$，其中 $Z$ 为纵向或任一横向，$f_i$ 为任一对偶格频率的余弦或正弦，$|t|\le t_0$。以下为研究推导，待复核。

用 $a_i=\mu_t s_i$，$\xi_i=s_i-a_i$。对每个二次幂 $1\le n\le R$，写
$$
     H_n=\tfrac12\sum_{B\in\mathcal B_n}|B|\,|\overline\xi_B|^2,
       \qquad \widetilde D_n=\mathrm{Av}(H_n-H_{2n})
$$
取嵌套铺砌后再对全部平移平均。这里 $n$ 即使达到最大档也用差，故 Fourier 乘子 $w_n(0)=0$。对任意固定 $2\le p<\infty$，
$$
 \boxed{\qquad
   \|\widetilde D_n-\mu_t\widetilde D_n\|_p
              \le C_p\sqrt{V n}\,(\log(2L)+\sqrt{L/R}).
     \qquad}                                                        \tag{1}
$$
二阶已由[频带平方 (4)](modulate.md#频带平方的方差)得到。这里容许对数，因而能在分部中直接估计完整旋转与条件导数的块差，不必在高阶矩上估计两枚场腿权的逆。

## 条件导数的和

先固定一种铺砌，记 $D=H_n-H_{2n}$。以下 $T_i$ 为[保留一根正场轴](tilt.md#保留一根正场轴)中隐去的分量，$s_i=(T_i,z_i)$，$r_i=|T_i|$。写 $\mu=\mu_t$，
$$
       F=\mu(D\mid z),\quad m_i=\mu(T_i\mid z),\quad
       b_i=m_i\partial_{z_i}F,\quad A_i=\operatorname{Cov}(D,T_i\mid z).
$$
对任意固定 $q\ge2$，
$$
 \begin{aligned}
      \|D-F\|_q&\le C_q\sqrt V,\\
      \|A_i/r_i\|_q+\|\partial_{z_i} F\|_q
                  +\sum_j\|\partial_{z_i} b_j\|_q&\le C_q .
 \end{aligned}                                                      \tag{2}
$$

给定 $z$ 后只余符号 $T_i=r_i\sigma_i$。对 $T_x$ 的任意固定阶条件累积量，允许在任意固定个点对 $z_j$ 微分，其各固定阶范数由
$$
              C\exp[-c\operatorname{diam}(S)^{1/4}]
$$
控制，$S$ 为所有原标签和微分点，允许重复。对无微分的式子，可将一枚 $T$ 换成对应的 $\sigma$。无微分时由[条件符号尾 (6)](tilt.md#两种指数界)和[分组相消](third.md#条件量的大小)。说明多次微分的情形。先加独立的 $T$ 源，求和所有微分点上的符号，对所余符号律的对数配分求各个参数导数。微分点之间的相邻连通分组各有有界点数。每组的局部配分在零源邻域是其半径的偶函数，逐变量按半径平方解析，零源时一致离开零。任意所需固定次对数偏导因而是只读该组邻点符号的一致有界函数，连同对同点所加 $T$ 源的导数也如此。余下各点源仍读各自的 $T$。对数配分的混合导数遂为有限项条件累积量之和，同一局部函数中合并的标签彼此距离有固定上界。若全部标签同在一项局部函数中，所需直径本已有限。其余情形把相隔的两组矩换成乘积后相消，用原符号律中有界个符号的协方差估计即可，因为未求和符号的联合律正是原符号律的边缘。

$D$ 是常数、系数有界的线性和及 $\sum_{x,y} d_{xy}s_x\cdot s_y$ 之和，$d$ 对称，$\sup_x\sum_y |d_{xy}|\le C$。给定 $z$，
$$
      \mu(T_x T_y\mid z)=m_x m_y+\operatorname{Cov}(T_x,T_y\mid z).
$$
对 $F$ 求一次导数，每项至少有一个端点到微分点带可和的尾，另一个端点按 $|d_{xy}|$ 求和。求两次导数时，若两个微分点落在同一均值或同一累积量内，则直径尾还可对第二微分点求和。若分开落在 $m_x,m_y$ 上，则对第二微分点用到其端点的尾，再用 $|d|$ 的行和界。显式可见坐标有同样结论，其导数只读同点。对 $b_j$ 的 $m_j$ 因子微分也只多可和尾。$A_i/r_i$ 用一枚额外的符号标签作相同的累积量分解。以上给出 (2) 第二行。

对 (2) 首行，取偶整数阶，展开各因子后按单个 $T$ 标签作条件累积量分拆。因子由一次或二次单项式减去自身条件均值组成，故每个因子必须有标签同其它因子进入同一累积量。以同一因子的两标签之间连一条 $|d_{xy}|$ 边，在每个累积量内选一棵树，边给拉伸指数距离尾。后者可由直径尾给出，缩小常数即可。经 Hölder，每个连通组绝对和至多 $C_q V$，因为各边有一致行和界，每组选一个根后沿生成树求和。组数至多为次数的一半，给出首行。

## 先估块差再用任意阶分部

以 $\mathcal R_i$ 表示在 $i$ 将 $T$ 分别向各可见轴转动的生成元，$G_i=\mathcal R_i D$。对边长为二次幂 $l$ 的铺砌块 $C$ 置
$$
             B_C=\sum_{i\in C} b_i,\qquad
             G_C=\sum_{i\in C}G_i .
$$
对偶整数阶 $q\ge2$ 有
$$
                  \|B_C\|_q\le C_q(l^2+h l^3+\|G_C\|_q).           \tag{3}
$$
按[完整自旋分部 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#一隐去纵向符号后的源)及[可见场新增项](tilt.md#分部与应用)，取 $w_i=\mathbf1_C(i)|B_C|^{q-2} B_C$，有
$$
    \mu|B_C|^q=\mu[(G_C\cdot B_C)|B_C|^{q-2}]
                 +\mu\sum_i A_i g_i(w),
$$
其中
$$
       g_i(w)=\operatorname{div}_i w_i+H_i^z\cdot w_i+
                          \beta\sum_{j\sim i}(w_i-w_j)\cdot z_j .
$$
$H_i^z$ 为真实场的可见部分，模至多 $C h$。边项只读跨出 $C$ 的边，散度由 (2) 的最后一项给出 $C_q l^3\|B_C\|_q^{q-2}$ 的总费用。用 Hölder，设 $x=\|B_C\|_q$，
$$
       x^q\le x^{q-1}\big(\|G_C\|_q+C_q(l^2+h l^3)\big)
                                +C_q l^3 x^{q-2}.
$$
即得 (3)。

现用[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)，按[变向场下的代表](tilt.md#两枚场腿与代表)适用。由于 $hL\le C$，(3) 的前两项在每级至多给 $C_q\sqrt V$，顶层用 $hV\ge L$。$G_C$ 的各阶范数照[频带平方 (4)](modulate.md#频带平方的方差)的分块恒等式，在 $l\le n$ 时上界为 $C_q l^3/\sqrt n$，在 $l\ge2n$ 时至多 $C_q(n/R)l^{5/2}$，因为[变向场任意权块界](tilt.md#结论)可取任意所需固定阶。相加给出
$$
         \|F-\mu F\|_p\le C_p\sqrt V
                      \big(\log(2L)+\sqrt n+n\sqrt L/R\big).
$$
补回条件中心化项，再平均铺砌，得 (1)。
