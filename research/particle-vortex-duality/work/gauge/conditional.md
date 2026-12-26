# 给定模长后的磁通涨落与非齐次质量变动

**研究推导，待复核。** 采用[混合三槽与连续四阶公式](amputation.md)的参数和顺序。原格站模长为 $\rho_x$，$Y=J/c_e$，$G_\mu=(\mu^2-\Delta)^{-1}$，$B_h=(1-\Delta)^{-1}\operatorname{curl}h$，$T^\circ$ 为[中心化质量导数场](../diagonal/response.md#结论)。下面关于整段物理质量 $t$ 的记号沿用[整段构造](../diagonal/segment.md#结论)，$\lambda=\sqrt{1-t/(4\kappa)}$。先述 $t=\sigma e^2$ 的公式，整段换算见末节。

## 逐点负性

在每个细环面，任取实线性磁通读数 $Y(h)$。对每个站点 $x$ 与每个整数 $k\ge1$，
$$
\operatorname{Cov}(Y(h)^2,\rho_x^{2k})\le0.
\tag{1}
$$
在[双副本公式](duplicate.md#和差核)中插入两份差的乘积，
$$
2\operatorname{Cov}(Y(h)^2,\rho_x^{2k})
=\mathbb E[(Y(h)+Y'(h))(Y(h)-Y'(h))(\rho_x^{2k}-{\rho'_x}^{\,2k})].
$$
写 $a=(\rho+\rho')/2,\ \eta=(\rho-\rho')/2$。模长差的每一项是正系数乘 $a_x^{2k-j}\eta_x^j$，$j$ 为奇数。逐站交换两份半径后，能留下的键正弦对总次数必须为奇数，故每份同型乘积都带负号。两份磁通线性读数在分离的和差角上给同一个实函数，按同奇偶扇区整理后为平方。这证明 (1)。

令
$$
\mathcal K_e(h,g;\varphi)
=-e^{-1}\operatorname{Cov}(Y(h)Y(g),T^\circ(\varphi)).
$$
由 (1)，$\varphi\ge0$ 时它关于两个矢量槽半正定。先在热力学层律再在连续聚点取极限，此性质对有界紧支实 $\varphi$ 及实 $L^2$ 矢量窗成立。对有符号测试取正负部，或使用带权矩阵 Cauchy–Schwarz，有
$$
|\mathcal K_e(h,g;\varphi)|
\le\|\varphi\|_\infty
\mathcal K_e(h,h;1)^{1/2}\mathcal K_e(g,g;1)^{1/2}.
\tag{2}
$$
常量一先按[质量响应的盒和](../diagonal/response.md#结论)定义。对紧支测试，由正性可从有界截断单调趋至全空间。由[齐次导数 (4)–(5)](../diagonal/segment.md#结论)，这是在 $L^2$ 上一致有界的正型。一般 $h,g$ 由稠密性得到 (2)，常量一的延拓也等于对空间盒求和的极限。确实取递增大盒，所得正型在主宰范数内收敛于稠密子空间上的值，故在全空间弱收敛。

进一步有
$$
\mathcal K_e(h,h;1)\le C\int
 \min(1,|p|^2)|\Pi_T(p)\widehat h(p)|^2\frac{d^3p}{(2\pi)^3}
\le C\|\operatorname{curl}h\|_2^2 .
\tag{3}
$$
因为该乘子是 $2\partial_t\Sigma_{Y,t}$，由整段导数定理及其动量二阶导数版本一致有界，守恒消去纵向，反演及零频率消失给出原点二阶界。第二个上界在右侧有限时使用。由 (2)–(3) 可把[三槽主项 (1)](amputation.md#定理)的两个矢量槽扩到任意固定 $L^2$ 测试，标量槽有界紧支。右端对 $L^2$ 也连续，因为 $B$ 映到 $H^1$。

## 条件二次矩

有限环面上令 $V_\rho(h,g)$ 是给定所有 $\rho_x$ 时的磁通二次矩，$Q(h,g)$ 是相应无条件二次矩。对实 Schwartz 测试，置 $a_{hg}=B_h\cdot B_g$。则在依次取层极限、连续极限和弱耦合的意义下，
$$
\boxed{\quad
\frac{V_\rho(h,g)-Q(h,g)}{e}+T^\circ(a_{hg})
\ \longrightarrow\ 0\quad\text{于 }L^2 .
\quad} \tag{4}
$$
精确含义为，左侧平方期望在前两次极限中取上极限，最后令 $\ell\to\infty$ 得零。紧支实读数用有限格上的对应采样，$T^\circ$ 在该环面按其自身均值中心化。快速衰减测试可先取紧支逼近，或在每个固定层按绝对可和性作热力学极限，再由物理 $L^2$ 界逼近。此说法不需要假设给定全部细模长的条件概率在连续场上存在。

只需证明 $h=g$。记 $C=\langle a_{hh},G_\mu a_{hh}\rangle$。由[三倍方差下界](amputation.md#模长固定后的正性)、[连续四阶主项](amputation.md#定理)与[标量极限](../diagonal/radial.md#结论)，
$$
\limsup\frac{\operatorname{Var}V_\rho(h,h)}{e^2}\le4C,\qquad
\operatorname{Var}T^\circ(a_{hh})\to4C,\qquad
e^{-1}\operatorname{Cov}(V_\rho(h,h),T^\circ(a_{hh}))\to-4C.
$$
第三式使用了标量读数只依赖模长。三项相加即得 (4)，并给
$$
e^{-2}\mathbb E\kappa_4(Y(h)\mid\rho)\longrightarrow0 .
\tag{5}
$$
式 (5) 中被平均的条件截断量非负。混合式 (4) 由极化得到。这里及下文 $e^{-1},e^{-2}$ 分别表示电荷的一次及二次倒数。

## 条件生成函数

给定有限组实 Schwartz 测试 $h_j$，写 $h(z)=\sum z_j h_j$，下式省去 $z$。对任意复紧集有
$$
\boxed{\qquad
\mathbb E[e^{Y(h)}\mid\rho]=\exp(V_\rho(h,h)/2)+o_{L^1}(e^2).
\qquad}\tag{6}
$$
误差指先对紧集取上确界再取普通期望，极限次序同 (4)。

确实，固定半径后仍有[Maxwell 高斯支配和真空字符严格正性](../lattice/maxwell.md)，证明中半径积分换成点值即可。故固定紧集上各条件生成函数、条件二次矩都一致有界。对实测试，(4) 与标量二阶矩收敛给 $(V_\rho-Q)^2/e^2$ 的渐近一致可积性。对条件高斯指数作二阶展开得
$$
\mathbb E\exp(\pm V_\rho/2)
=\exp(\pm Q/2)\left[1+\operatorname{Var}(V_\rho)/8+o(e^2)\right].
$$
(5) 使右边恰与[无条件整函数展开](generator.md#定理)在实轴或纯虚轴上的值吻合到 $o(e^2)$。而在每个条件概率上，这两轴的真实指数期望都不小于相应的高斯值，由[同一半径下的双副本正性](duplicate.md#扇区与源)给出。所以对实轴与纯虚轴的每个固定向量有 (6)。

为说明复紧集结论，记 $F_\rho(z)=\mathbb E[e^{Y(h(z))}\mid\rho]e^{-V_\rho(h(z),h(z))/2}$。则 $|F_\rho(x+iy)|^4\le F_\rho(2x)F_\rho(2iy)$，两实函数的对数分别非负且凸，见[线性化正核](generator.md#线性化正核)。在包含所求紧集两倍的中心盒，只需控制两条实盒全部顶点上的值。由固定顶点的结论及一致上界，较大复盒的模至多 $1+Z_\rho$，其中 $Z_\rho\ge0,\ \mathbb E Z_\rho=o(e^2)$。沿复直线对 $F_\rho-1$ 用 Carathéodory 估计，即得较小盒上的 (6)。

## 联合源与局部质量

在原质量 $t=\sigma e^2$ 的任一连续聚点上，取实有界紧支 $u$，写
$$
\mathcal Z_e(z,u)=\mathbb E\exp\left(Y(h(z))+T^\circ(u)\right).
$$
[整段指数矩 (3)](../diagonal/segment.md#结论) 在充分弱耦合下给任意固定倍数的双边标量指数矩。则
$$
\boxed{\quad
\frac{\mathcal Z_e(z,u)}
{\mathcal Z_e(z,0)\mathcal Z_e(0,u)}
=1-2e\langle B_{h(z)}\cdot B_{h(z)},G_\mu u\rangle+o(e) .
\quad} \tag{7}
$$
这是任意固定有限组源在复紧集上的一致公式，也允许 $u$ 取有限组有界紧支窗的复线性组合。两个边缘的极限为高斯整函数，固定紧集上最终没有零点。

为避免在极限前使用过大的标量指数，可先把 $H(T^\circ)$ 取为有界连续函数。由 (4)、(6)，
$$
\begin{aligned}
\operatorname{Cov}(e^{Y(h)},H(T^\circ))
&=-\tfrac e2 \exp(Q(h,h)/2)\,
  \operatorname{Cov}(T^\circ(a_{hh}),H(T^\circ))+o(e) .
\end{aligned}
\tag{8}
$$
这里把 (6) 的误差放在 $L^2$ 中也为 $o(e)$，因为有一致上界；对高斯指数的 Taylor 一次余项用 (4) 的平方一致可积性及 $V_\rho-Q$ 一致有界，同样为 $o_{L^2}(e)$。因此 (8) 的误差至多 $o(e)\|H(T^\circ)\|_2$，可在连续聚点上按 $L^2$ 逼近一般 $H$。取 $H=\exp T^\circ(u)$，由标量高斯极限，
$$
\frac{\operatorname{Cov}(T^\circ(a_{hh}),H)}{\mathbb E H}
\ \longrightarrow\ 4\langle a_{hh},G_\mu u\rangle .
$$
这证明 (7)。同样可对 $H-\mathbb E H$ 使用 (8) 中的误差界。

**局部质量的二次阶。** 把真实裸质量平方在 $\epsilon x$ 处加 $e^2\epsilon^2\varphi(\epsilon x)$，$\varphi$ 固定实光滑紧支。在连续律上相应的概率倾斜为
$$
\frac{\exp[-(e/2)T^\circ(\varphi)]}{\mathbb E\exp[-(e/2)T^\circ(\varphi)]}.
$$
该倾斜也可先在环面作，均值常数抵消，再由[标量的局部指数矩](../diagonal/segment.md#结论)及同列收敛过极限。令 $\mathbb E^{[\varphi]}$ 为此律，则
$$
\boxed{\quad
\frac{\mathbb E^{[\varphi]}e^{Y(h(z))}}{\mathbb E e^{Y(h(z))}}
=1+e^2\langle B_{h(z)}\cdot B_{h(z)},G_\mu\varphi\rangle+o(e^2).
\quad} \tag{9}
$$
将 (7) 的余项视为 $u=s\varphi$ 的解析函数，在 $s=0$ 恰为零，故代 $s=-e/2$ 后误差为 $o(e^2)$。两次源微分给
$$
\mathbb E^{[\varphi]}Y(h)Y(g)-Q_e(h,g)
=2e^2\langle B_h\cdot B_g,G_\mu\varphi\rangle+o(e^2).
$$
取逐渐覆盖全空间的有界截断常量 $\varphi$，右端系数趋于 $2\mu^{-2}\int B_h\cdot B_g$，与[齐次质量斜率](amputation.md#只用参数差确定常数)一致。式 (9) 本身只对固定紧支变动取极限。

## 整段换算

在[整段质量](../diagonal/segment.md)下，采用[整段混合与四阶结果](../diagonal/exchange.md)，将 $B_h$ 换为 $B_h^\lambda=(\lambda^2-\Delta)^{-1}\operatorname{curl}h$，$G_\mu$ 换为 $G_{\mu\lambda}$。[标量自由极限](../diagonal/segment.md#结论)是 $2\lambda\phi_{\mu\lambda}$，故 (1) 的逐点符号及 (4)–(6) 的结构不变，而 (7)、(9) 及协方差差值中 $G_{\mu\lambda}$ 前另乘 $\lambda^2$。这里 (4) 的 $T^\circ$ 始终按真实物理单位读数。没有给出任意大小非齐次质量形变后的全分布。
