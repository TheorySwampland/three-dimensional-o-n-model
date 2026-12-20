# 振幅平均下四点导数的严格因子

采用[自由鬼点](haar.md)的有限零场 XY 图。允许一枚高度数鬼点。图中的边强为 $\beta_{ab}\le J_*$。给定 $t_i=X_i^2=r_i^2$ 后第一色符号边强为 $J_{ab}=\beta_{ab} r_ar_b$。记 $G$ 为第一色**符号**二点。取边 $jl$，定义
$$
   D=\operatorname{Cov}_X(\sigma_o\sigma_g,\sigma_j\sigma_l),
      \qquad L=G_{oj}G_{gl}+G_{ol}G_{gj}.
$$
撇号表示对任一指定第一色 Ising 边强 $J_e$ 求导。假设 $j,l$ 的度数至多为 $d$，$\beta_{jl}\ge\beta_0>0$。由[四点导数的路径余量](ursell-path.md#结果)，
$$
                  (D')_+\le(1-\tfrac12\tanh^2 J_{jl}) L'.           \tag{1}
$$

## 可平均的权

$W$ 可取不读 $j,l$ 的振幅的任一非负函数，乘以下至多 $k$ 个因子。

* 任意点的 $r_x$ 或 $u_x=\sqrt{1-t_x}$。
* 任一色的任意符号单项式的期望。
* 同色两份符号单项式的协方差。

还允许对这样的权作非负和或积分。则存在只依赖 $k,d,J_*,\beta_0$ 的 $c>0$，使
$$
       \boxed{\qquad
            \mathbb E[W(D')_+]\le(1-c)\mathbb E[W L'] .
       \qquad}                                                      \tag{2}
$$
对全部其它振幅条件化后仍成立。没有对 $G_{og}$ 提出下界。

在 $j,l$ 两点将振幅平方任意换到 $[1/4,3/4]$，被改边的两色边强都至少保留四分之一。每一色的单项式期望或协方差都可按一份或两份整数流的非负展开来比较。协方差取第一份源为两表对称差，第二份无源，再去掉每个并图分量均含偶数枚第一表标记的部分。被去掉的部分可在每个分量中选路切换得到两表各自的分子。故只需看每份流的每条边取零、正奇或正偶三种情况，其权分别为 $1,\sinh J,\cosh J-1$。这三项在 $0\le J\le J_*$ 且 $J'\ge J/4$ 时各至少保留固定正比例，由零附近的一、二次展开和紧性即得。至多 $2d$ 条边改动，配分比和倒数也有统一上界。$L'$ 本身是二点和二点协方差乘积的非负和。因此每个 $W L'$ 在该改动下至少保留固定正比例。

给定其余振幅，$j,l$ 的联合条件密度相对于角先验有固定正下界，只需用所接边的能量振荡。故 $W L'$ 的积分中所列小盒占固定正比例。在其中 $J_{jl}\ge\beta_0/4$，用 (1) 即证 (2)。

## 用于振幅混合导数

令 $A=P_{og}$ 为给定振幅后的坐标二点，$U_{jk}=Q_{jk}\operatorname{Cov}(X_o,X_jX_k\mid t)$，与[角恒等式](haar.md)相同。若 $j\notin\{o,g\}$ 且 $k\ne j$，则
$$
 4t_jt_k A_{jk}
    =\sum_{l\sim j}J_{jl}r_o r_g
         \left[(\mathbf1_{\{k=l\}}+\mathbf1_{\{k\in\{o,g\}\}})D
                      +\sum_{z\sim k}J_{kz}\partial_{J_{kz}}D\right].
$$
这是先对 $r_j$ 再对 $r_k$ 用乘积法则。乘 $U_{jk}$ 后，含符号协方差导数的项可逐项用 (2)。事实上 $U_{jk}$ 给出 $r_jr_k$，两枚边因子再给出 $r_jr_k$，正好抵消分母 $t_j t_k$。因此对上面的权有
$$
 \begin{aligned}
   &\mathbb E\left[W U_{jk}\,
       \frac{J_{jl}J_{kz}r_or_g}{t_jt_k}(\partial_{J_{kz}}D)_+\right]\\
   &\qquad\le (1-c')\mathbb E\left[W U_{jk}\,
       \frac{J_{jl}J_{kz}r_or_g}{t_jt_k}\partial_{J_{kz}}L\right].
 \end{aligned}                                                      \tag{3}
$$
这里对每个 $jl$ 仍要求两个端点度数受控。

若要限制到磁化带 $A\in I$，记 $I^{-\epsilon}$ 为其中距补集至少 $\epsilon$ 的子带。则
$$
 \mathbb E[W\mathbf1_{\{A\in I\}}(L'-(D')_+)]
        \ge c_\epsilon\mathbb E[W\mathbf1_{\{A\in I^{-\epsilon}\}} L'] .
$$
只须将两点的新振幅平方各限制在距原值至多 $\delta$ 且属于 $[\delta/4,1-\delta/4]$ 的区间。对 $\delta$ 足够小，这样的变化使 $A$ 至多改变 $\epsilon/2$，因为所有改动边强之差为 $O(\sqrt\delta)$，坐标乘子也一样。权的比较常数及小区间的条件概率下界均允许依赖 $\delta$。对新振幅先取条件平均，再对原带内的旧振幅积分，即得结论。此版本也能用于 (3)。

式 (3) 只折减混合导数的一项，不处理显式振幅微分的第一项，也没有把测试向量的全局随机归一因子当成局部可比较的权。
