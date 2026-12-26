# 大点荷的完整无质量行列式

**研究推导，待复核。** [细层行列式](local.md)在参考比中只留小量。这里计算保留全部长度回路时出现的几何项。这是确定联络上复高斯标量的费用，真实 GG 还有规范积分和标量自相互作用。

## 结论

令 $L\to\infty$，$\epsilon\to0$，任意相对速度。在最细无限格取固定有限个点 $p_i$，物理位置 $z_i$，有
$$
       z_i/L\longrightarrow x_i,\qquad
       n_i/L^2\longrightarrow b_i\ne0,\qquad
       \sum_i n_i=0 .
$$
$x_i$ 互异，$n_i$ 为整数。取[无质量行列式](../lattice/determinant.md#结论) $\mathcal D(q)$，$q=\sum_i n_i\delta_{p_i}$，对应于实际 Coulomb 面。宏观磁通场按单位荷总通量一读取，
$$
       V_i(y)=\frac{b_i(y-x_i)}{4\pi|y-x_i|^3},\qquad V=\sum_i V_i,
       \qquad
       P(V)=\lim_{r\downarrow0}
        \left[\int_{\min_i|y-x_i|>r}|V|^{3/2}\,dy
              -\frac{\sum_i|b_i|^{3/2}}{\sqrt{4\pi}}\log(1/r)\right].
$$
这里半径取欧氏距离。积分在无穷远收敛，近点 $|V|^{3/2}-|V_i|^{3/2}=O(1+|y-x_i|^{-1})$，故 $P$ 有限。以 $q_i^\circ$ 为两点 $|n_i|,-|n_i|$ 的参考表，位置除以 $L$ 后趋于 $0,e_1$，$V_i^\circ$ 为其整个 Coulomb 场。则
$$
 \boxed{\quad
       \lim L^{-3}\left(\mathcal D(q)-\tfrac12\sum_i\mathcal D(q_i^\circ)\right)
           =\sqrt{4\pi}\,\alpha\left(P(V)-\tfrac12\sum_iP(V_i^\circ)\right),
           \qquad \alpha=\frac{\eta(3/2)}{4\pi}.
       \quad}                                                       \tag{1}
$$
$\eta$ 为 [Dirichlet eta 函数](index.md#结论)。例如两点 $b,-b$ 的距离为 $D$ 时，右侧为 $2\alpha|b|^{3/2}\log D$，由空间换元即得。这里用的是线性 Coulomb 场，未对有给定散度的场作三半次积分的极小化。

为记下逐点定标，令 $\mathfrak a$ 为[时长一的布朗桥面积向量](bridge.md#逐点有限常数的大荷极限)，
$$
 \begin{aligned}
        W_t(v)&=(2\pi t)^{-3/2}
                     E^{\rm br}_0[1-\cos(2\pi t\,v\cdot\mathfrak a)],\\
        v_1(z)&=z/(4\pi|z|^3),\qquad
        c(u)=-|u|^{3/2}\int_{\mathbb R^3}
                          W_1(v_1(z))\log(|u||z|^2)\,dz.
 \end{aligned}
$$
同一推导给出
$$
 \boxed{\quad
    \lim L^{-3}\left\{\mathcal D(q)-
         \sum_i\big[\Delta_{n_i}\log(1/\epsilon)+b[n_i]\big]\right\}
         =\sqrt{4\pi}\,\alpha P(V)+\sum_i c(b_i).
       \quad}                                                       \tag{2}
$$
$b[n]$ 是格点逐荷常数，与比值 $b_i$ 分开记。因 $c$ 是偶函数，(2) 给 (1)。两式也允许先去格距再送 $L$。在这个次序，(2) 左边花括号直接换成[布朗回路有限部分](../lattice/fusion.md#布朗回路的有限部分) $F_{\boldsymbol n}(Lx)$，也可在每个 $L$ 取实际连续位置除以 $L$ 趋于 $x$。确实[格点行列式的全表证明](../lattice/fusion.md#逐点常数和全表公式)在每个固定荷表、最小格步距离趋无穷时给出此去格距极限。该证明的 $R=o(g^{-1/3})$ 用于从真实配分换到行列式，行列式本身的求和只要求各点格步距离趋无穷。逐个 $L$ 对行列式取足够准的对角列即得所述次序。

## 两端的时间界

把 $\mathcal D(q)$ 写成 $\sum_l A_l(q)/l$，$A_l$ 已包含回返概率，奇数步为零。时间取 $t=t_l=l\epsilon^2/3$，用[单荷桥估计 (2)](bridge.md#单荷回路)的 $s=\sqrt3/\epsilon$。则 (2) 左边极限内的表达式等于
$$
      \sum_{l\ {\rm 偶}}
          \frac{A_l(q)-\mathbf1_{t_l\le1}\sum_i A_l[n_i]}{l L^3}
                     +O(\epsilon^{2\sigma}).                       \tag{3}
$$
这里 $\Delta_m=2C_m$ 使 $\Delta_m\log\sqrt3-C_m\log3=0$。下列估计在充分大的 $L$ 和充分小的 $\epsilon$ 上同时成立，常数可依赖极限点表，
$$
 \begin{aligned}
   |A_l(q)-\textstyle\sum_i A_l[n_i]|&\le C L^3 t^{1/4}
                                              &&(0<t\le1),\\
                          A_l(q)&\le C L^3 t^{-1/2}
                                              &&(t\ge1).
 \end{aligned}                                                       \tag{4}
$$
对第一式，单荷相位损失至多 $C L^3$，限制在格步距离 $\ge c L/\epsilon$ 的根点则至多 $C L^4\sqrt l\,\epsilon/L\le C' L^3\sqrt t$，由[单荷的尾部界](point.md#比较每长度的损失)。将单位复相位逐个乘入，交叉误差至多各对相位减一的模长乘积之和。每对至少一端在上述远区，用 Cauchy–Schwarz 即得。

为证第二式，取物理半径 $R\ge C_0L$。碰到半径 $2R$ 球的闭路，按所有根点求和连同回返概率的质量至多
$$
             C\left(\frac{R^3}{t^{3/2}}+\frac R{\sqrt t}\right).
$$
确实两个半程各按长度至多 $(R/\epsilon)^2$ 切段，每段使其碰球的格根集合期望大小至多 $C(R/\epsilon)^3$，用自由运动最大位移三阶矩及另一半的转移概率上界 $Cl^{-3/2}$ 即得。

用沿有限条坐标路径的标准实弦势 $A_C$，弦的带重数总长为 $O(L^3/\epsilon)$ 格步。取一枚外截断乘子，半径 $R$ 内为零、$2R$ 外为一，乘得 $A_{\rm out}$。由[格 Green 核差分](../convex/pole.md#紧支的确定场)，在距原点 $r\ge R/\epsilon$ 格步时，弦势及一阶差分至多 $C(L^3/\epsilon)r^{-2}$ 及 $C(L^3/\epsilon)r^{-3}$，故
$$
      \|A_{\rm out}\|_2^2\le C L^6/(\epsilon R),\qquad
      \|D A_{\rm out}\|_2^2\le C\epsilon L^6/R^3 .
$$
不碰球时只需该势。其闭路相位损失至多
$$
    C\min\left(\sqrt l\,\|D A_{\rm out}\|_2^2,\,
                    l^{-1/2}\|A_{\rm out}\|_2^2\right).
$$
前者用[桥的面积界](../gauge/coulomb.md#闭游走的充分条件)。后者先用正交投影去掉梯度，闭路读数不变，再用[半桥鞅界](../lattice/determinant.md#连接与远端回路)。在 $1\le t\le L^6$ 时取 $R=C_0 L t^{1/3}$ 用前者，在 $t>L^6$ 取 $R=C_0 L^3$ 用后者。两种情形加上碰球质量都至多 $C L^3/\sqrt t$，证明 (4)。

## 固定时长只见局部常场

取偶数 $l$ 使 $t_l\to t\in(0,\infty)$。有
$$
       \frac{A_l(q)}{2L^3}\longrightarrow
                               \int_{\mathbb R^3} W_t(V(y))\,dy .   \tag{5}
$$
对任一单荷 $A_l[n_i]$ 同样成立，右端取 $V_i$。证明先把格根 $p$ 换成 $y_p=\epsilon p/L$。若 $y_p\to y$ 不在荷点上，对根点周围任一固定物理半径的立方，实 Coulomb 面在这里满足
$$
      \epsilon^{-2}*F=2\pi V(y)+o(1),\qquad
      |\nabla_{\rm lat}F|\le C_y\epsilon^3/L .
$$
前者用[格面通量渐近](../lattice/holonomy.md#格面通量替换)，后者用格核二阶差分。常场和实面之差在盒内为实闭表，按[坐标累加](../lattice/string.md#每一回路长度的相位损失)得差势，键值为 $o(\epsilon)$，所有一阶差分为 $o(\epsilon^2)$，常数可依赖该盒。将两半程停在出盒之前，自由步进中的鞅项二阶矩为 $l\,o(\epsilon^2)$，漂移上界为 $l\,o(\epsilon^2)$，均趋零。每半的桥密度有界，盒半径送大时出盒概率一致趋零。因此可把闭路相位换成常场 $2\pi V(y)$ 的相位，模 $2\pi$ 的整数弦不影响结果。

按固定偶数 $J$ 将桥的两半各分 $J/2$ 段，用弦替代每段。对常场，用各段从段首起的线性径向势，弦积分为零。在自由运动中各段实积分是鞅差，每段二阶矩至多 $C_t|V(y)|^2/J^2$。这是每步的线性系数平方受已走位移平方控制，条件均值为零。先在半程内求和再用桥密度，舍入成多边形的相位因子误差至多 $C_t|V(y)|/\sqrt J$。布朗桥同理。固定 $J$ 时，分点由[偶格局部极限定理](../lattice/holonomy.md#定量的桥比较)趋向时长 $t$ 的布朗桥分点，故再送 $J$ 即得常场闭路因子的期望极限。其相位为 $2\pi t\,V(y)\cdot\mathfrak a$。

最后 $P_0(S_l=0)=2\epsilon^3(2\pi t_l)^{-3/2}(1+o(1))$。把各根期望按体积 $(\epsilon/L)^3$ 的小胞延拓，紧区域内用有界收敛即可，包括荷点邻域。距原点 $H L/\epsilon$ 格步以外的根点，由各单荷尾和相位三角不等式给归一尾至多 $C_t/H$，$H$ 充分大。由此得 (5)。

在 (3) 中偶长度网格的时长间隔是 $2\epsilon^2/3$，权 $2/l$ 恰是该间隔除以 $t_l$。故 (4) 和 (5) 以阶梯函数收敛给出
$$
    \int_0^\infty\frac{dt}{t}
       \int_{\mathbb R^3}\left[W_t(V(y))
                      -\mathbf1_{t\le1}\sum_i W_t(V_i(y))\right]dy . \tag{6}
$$
时间两端的离散尾分别受 $C t_{\rm 小}^{1/4}$ 和 $C t_{\rm 大}^{-1/2}$ 控制。

## 时长减除换成空间减除

由面积向量的旋转不变性和 $t$ 的换元，
$$
       \int_0^\infty W_t(v)\,\frac{dt}{t}
                    =\lambda |v|^{3/2},\qquad
       \lambda=\int_0^\infty
                \big(1-E\cos(u\,e_1\cdot\mathfrak a)\big)u^{-5/2}\,du .
$$
积分在两端有限，因为面积向量有二阶矩，可用两半桥的自由运动二阶矩。又
$$
       \int W_1(v_1(z))\,dz
               =\frac{\lambda}{4\sqrt\pi}
               =\frac{\alpha}{2}.
$$
第一式在球坐标取 $u=1/(2|z|^2)$。第二式是[归一单荷桥的极限](bridge.md#逐点有限常数的大荷极限)及[指数首项](index.md#结论)。故 $\lambda=\sqrt{4\pi}\,\alpha$。

在 (6) 中先将每个 $\mathbf1_{t\le1}$ 换成 $\mathbf1_{|y-x_i|\le1}$。此时可交换积分，值为 $\lambda P(V)$。为说明绝对可积性，对任意 $v,w$ 有
$$
   |W_t(v+w)-W_t(v)|\le
     C t^{-3/2}\min\{t|w|,\ t^2|w|(|v|+|w|)\}.
$$
两界分别用余弦的一阶界和正弦在零消失，再用面积向量前两阶矩。乘 $dt/t$ 积分至多 $C|w|(|v|+|w|)^{1/2}$。在第 $i$ 点附近取 $v=V_i$ 而 $w=V-V_i$ 有界，所得空间上界可积。其余紧集及无穷远直接用非负项的积分，球相交也只多出有界场项。

还需加回每点的
$$
   \int_0^\infty\!\frac{dt}{t}\int dy\,
    W_t(V_i(y))\big(\mathbf1_{|y-x_i|\le1}-\mathbf1_{t\le1}\big).
$$
代入 $y=x_i+\sqrt{|b_i|t}\,z$，空间测度乘权变成 $|b_i|^{3/2}W_1(v_1(z))dz$。两枚指示的差积分为 $-\log(|b_i||z|^2)$，绝对值积分也等于该对数的绝对值。由 $W_1(v_1(z))\le C\min(1,|z|^{-4})$ 可积，故结果正是 $c(b_i)$。这证明 (2)。

## 紧支确定背景

(2) 也适用于[宏观点表的紧支背景](local.md#可用的紧支背景)，将 $\mathcal D(q)$ 换成该紧支圆周联络的全部长度回路和，$V$ 换成相应宏观极限场。具体只需下列条件。

* 圆周键在半径 $C L$ 外为一。改动自标准 Coulomb 弦势的实势差平方可和，外差分为 $F-F_C$，其中 $F_C=\sum_i U_i$，$\|F-F_C\|_2^2\le C\epsilon L^3$。
* 在荷点外的宏观紧集上，$\epsilon^{-2}*F$ 一致趋于 $2\pi V(y)$，一阶格差分 $|\nabla_{\rm lat}F|\le C\epsilon^3/L$。$V-V_i$ 在第 $i$ 点附近有界。取上述紧支构造时可选固定宏观光滑截断，格核差分的极限与坐标累加的 Riemann 和保证这些条件。

确实在 (4) 第一式中，改动的单独回路损失由桥的面积界至多 $C\sqrt l\,\epsilon L^3\le C'L^3\sqrt t$，再用二阶范数的三角不等式得到所需 $t^{1/4}$。第二式直接用 $R=C_0 L$ 的碰球质量。固定时长 (5) 的外尾只须控制远根到达支撑，在 $|y|>H$ 处以半桥最大位移的四阶矩给 $C_t |y|^{-4}$ 的可积上界。其余原样成立。相同位置和荷值的两份背景作差时，$c(b_i)$ 也都抵消。
