# 保留穿越桥的首达高度，普通上增长至少为 $20/19$

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md)及[周期极限态](../../continuity/sphere.md)。沿用[首次接触的抽样](quantitative.md#两种首交及门槛)，不用 W。这里得到
$$
                  \boxed{\qquad x=\limsup_R\log_R X_R
                                  \ge 20/19 .\qquad}                \tag{1}
$$
反设 $x<u=1+e<20/19$，$e>0$。记 $\lambda=3-u$、$A=\sqrt{X_R/R^3}$。沿宽二荷纪录，在充分大偶周期图抽平面平方振幅表 $a$，给定 $a$ 后独立取留盒穿越桥 $P:w\to f$ 和留盒探测桥 $Q:w\to y$。$P$ 首次达到高度 $h=y_1$ 时到达 $y$，$Q$ 在末步才首次达到同一高度。$|h|\le R/4$，两侧体积概率窗各除以 $A$。取[两种首交 (2)](quantitative.md#两种首交及门槛)中的质量 $B_y,c_y$、联合质量 $\Xi_y^a$、条件概率 $r_y$，以及 $t_y=g_a(y,f)/a_y$。各尺度先取热力学极限。

## 同一前缀只计一次每层的首次访问

以 $j$ 表 $Q$ 首次碰到 $P$ 的首达前缀的位置，令 $E_0=\{|j-y|_\infty<K\}$，$1\le K\le R/8$，$j$ 因而与终窗支撑分离。令
$$
       U_a^{\rm step}=\int_{\mathcal C}d\mu^a_{ww}(S)
                         \max_h\#\{\text{路 }S\text{ 在高度 }h\text{ 的访问}\}.
$$
按[盒内访问与时间](cell.md#从两条路上的短步链得到五条路的共同访问)的同一证明逐层使用[真实面时间 (1)](../replica/recordtime.md#任意一层的局部时间)，有 $\mathbb E_a U_a^{\rm step}\lesssim R^{u-1}$。确实 $p\le x<u$ 留有严格余量，可将任意小幂及对数吸收。总访问数的例外尾可直接用[边数奇偶的 Poisson 上界](../replica/recordtime.md#所有段同时的速度)按 Cauchy 处理。

在 $j$ 取两份入步以前的前缀，计入步权，不计 $j$ 的停留。此前两条路停留的支撑互离，且都在 $h$ 以下或该层上。以 $\eta$ 记 $P$ 的这份前缀。已知 $a,\eta$ 后，让
$$
     L_y(\eta)=\int d\mu^{a-T(\eta)}_{jf}(S')
        \ \mathbf1_{\{\eta S'\text{ 留盒，且首次达到高度 } y_1
                                      \text{ 时到达 } y\}} .
$$
在所考虑的事件上要求首达不早于 $P$ 的这次入 $j$，可在定义中再加此限制。给定 $\eta$ 后，$P$ 的后段仍用它本来的表。先对 $Q$ 进入 $j$ 以后的路放开全部要求，至多付 $g_a(j,y)$。用同一角图上的不等式
$$
             g_a(j,y) g_a(j,f)\le a_j g_a(y,f).                    \tag{2}
$$
确实固定终窗中的一枚点，给定 $j$ 处方向后把它旋到第一轴。两个别点的第一坐标积均值不小于各自第一坐标均值的积，由 XY 的余弦 Ginibre 对两条到 $j$ 的角差即得。第二坐标积均值非负，因固定第一坐标后第二坐标的符号是无场铁磁 Ising，$j$ 的第二坐标为零。加起、恢复半径、求和终窗即为 (2)，也允许 $j=y$。

于是 $Q$ 的后段只付 $t_y/t_j$，因为 $a_y\le1$。两个已读前缀改到共同角表，照[最高层拼合](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)反向一臂。这次只补 $j$ 上一次**无时间标记**的停留，以一份访问编号标记该处，付出的体积至少 $c a_j$。给定拼合路 $S$ 及在 $j$ 的第 $l$ 次访问标记，可恢复原 $P$ 的前缀 $\eta_l$，包括原先的时间。记拼合路最高层为 $H$，则
$$
 \begin{aligned}
           c_y B_y r_y(E_0)&\lesssim t_y D_y ,\\
 D_y&=\int_{\mathcal C,\,H\le y_1}d\mu^a_{ww}(S)
       \sum_{l:\,|j_l-y|_\infty<K}
                       \frac{L_y(\eta_l)}{g_a(j_l,f)} .
 \end{aligned}                                                       \tag{3}
$$
这里 $l$ 遍历整路的所有访问，$j_l$ 为对应位置，$\eta_l$ 读到这次入步。分母来自 $a_j t_j$。原拼合之前的限制可放开，新增的访问也用对应真实前缀定义 $L_y$。零分母处取零。

对固定拼合路及一次访问 $l$，涉及的高度至多 $2K+1$ 个，同一高度的各个 $y$ 事件在 $L_y$ 中互斥。因此
$$
           \sum_{|y-j_l|_\infty<K} L_y(\eta_l)
                \le (2K+1)g_{a-T(\eta_l)}(j_l,f)
                \le (2K+1)g_a(j_l,f).
$$
另一方面能参与求和的标记高度都在 $[H-K,H]$。代回 (3)，得
$$
       \sum_y D_y\lesssim K^2 U_a^{\rm step},\qquad
        \boxed{\quad
        \left(\mathbb E_a\sum_y B_y r_y(E_0)\right)^2
                \lesssim K^2 R^{u-1}\mathbb E_a\sum_y t_y^2 .
         \quad}                                                     \tag{4}
$$
末步用 $B_y\lesssim c_y t_y$ 及 Cauchy。这里不需要先对 $L_y$ 取局部二点上界，因而保留了同一高度只选到一点的限制。

## 连接远处的位移和

取 $\alpha=3/25$，$K=R^\alpha$。按[终窗平方和 (3)](../continuation/predict/growth.md#单个终窗的平方和)，(4) 至多 $C R^{2\alpha+5u/3}=o(R^2)$。关于 $E=E_0^c$，用[逐次降低门槛](quantitative.md#逐次降低门槛)的三类计算，改动参数如下。

* 在[按位移多选游程 (3)](displacement.md#多选固定个数)把 $u$ 换成当前值。取 $n=6$，$\beta=\lambda/12-1/12=(1-e)/12$。两端指数 $u-1-\beta$ 及 $2u-\lambda-2\beta=(19e-1)/6$ 均严格为负。故该证明给出任意固定 $\omega<1$ 的连续接触列结论，固定所需距离下限以后只须把阶数取得足够大。这里用到的是连续子列。
* 令 $\omega<1$ 充分接近一，使[连接段 (3)](tree.md#交错的长段和连接段)的 $\Gamma>0$，因为它在一的极限是 $(1-19e)/6$。有 $\lambda-u=1-2e$ 和 $(\lambda-u)\alpha>2e$。取 $2e<\theta<(\lambda-u)\alpha$。
* 在[三类门槛](quantitative.md#逐次降低门槛)中先取 $t_0,a_0$ 充分小，使 $t_0<\omega\alpha$ 及 $u(a_0+t_0)/\omega<(\lambda-u)\alpha-\theta$。再取 $a_1$ 充分大，使 $a_1\Gamma>5+2(u+1/12)/\omega$，最后取固定 $J$ 充分大使 $(\lambda-u) J a_0/2>5+u(a_1+t_0)/\omega$。其余选法不变。

这样[位置计数 (5)](quantitative.md#远处按长游程删步)在三类中的上界，除 $C_m R^3 A^3$ 外分别是 $o(R^{-\theta})$、$O(R^{-2})$、$O(R^{-2})$，均有足够余量支付有限个对数幂。故
$$
       \mathbb E_a\sum_y\Xi_y^a(E)\lesssim R^3 A^3 R^{-\theta},
          \qquad
      \left(\mathbb E_a\sum_y B_y r_y(E)\right)^2
                        \lesssim R^{2u-\theta}=o(R^2) .
$$
结合近处与 $\mathbb E_a\sum_y B_y\gtrsim R$ 矛盾。这证明 (1)。若后续位移和与远段估计有改进，可在 (4) 改用[终窗的混合四次矩 (1)](../continuation/report/growth.md#结论)，得到近处的充分条件 $2\alpha+(u-1)+6-34(3-u)/15<2$。
