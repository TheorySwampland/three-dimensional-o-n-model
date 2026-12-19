# 用远处的触面迹排除两种同时存在的牛顿核

取三维最近邻铁磁 XY，固定 $0<\beta<\infty$，零场无限体积自由态。沿用[平滑缝流](../ward/wall.md#输入与结论)的约定，

$$
 g(x)=\langle s_0\cdot s_x\rangle,\quad
 j_{xy}=\beta\sin(\theta_y-\theta_x),\quad
 G_0(x)=\frac1{4\pi|x|},\quad
 I_e=\text{沿有向边 }e\text{ 的 Fourier 整数净流}.
$$

第一坐标写成时间 $t$，横坐标 $z\in\mathbb Z^2$。置 $I_t(z)=I_{(t,z),(t+1,z)}$，取 $R\to\infty$ 的任意一列，$a_R>0$，$Y_R=R a_R$。本页利用离缝正距离处的协方差，避免先假设归一化缝流的平方一致可积。以下为研究推导，尚待复核。

## 结论

假定对每个固定 $B<\infty$，在 $|x|\le B R$ 上有

$$
 \frac{R}{a_R} g(x)\le C_B\left(\frac{R}{1+|x|}\right)^{1+\epsilon_s},
 \qquad
 \frac{R^3}{a_R} |\langle j_i(0)j_k(x)\rangle|
       \le C_B\left(\frac{R}{1+|x|}\right)^{3+\epsilon_j},
 \qquad 0\le\epsilon_s<\tfrac12,\quad 0\le\epsilon_j<1 .                    \tag{1}
$$

并且在离零紧集上一致有

$$
 \frac{R^3}{a_R}\langle j_i(0) j_k(\lfloor R x\rfloor)\rangle
       \longrightarrow -\rho\,\partial_i\partial_k G_0(x),\qquad \rho>0 .    \tag{2}
$$

**定理。** 对任一非零实光滑紧支切向测试 $\xi$，写

$$
 Q_R(\xi)=Y_R^{-1/2}\sum_z\xi(z/R)I_0(z).
$$

则有 $b,c>0$，使所给列上全部充分大的 $R$ 都满足

$$
 \boxed{\qquad \Pr(|Q_R(\xi)|>b)\ge c .\qquad}                              \tag{3}
$$

特别地，在 (1)、(2) 下，$a_R^{-1/2}R^{-5/2}\sum_x f(x/R)s_x$ 不可能按全阶矩收敛到两个独立、每分量核 $c_0G_0$、$c_0>0$ 的高斯自由场。确实，[平滑缝流 (4)](../ward/wall.md#输入与结论)在这个额外假设下给 $Q_R(\xi)\to0$ 依概率，矛盾。这里对 (3) 的证明本身不使用高斯极限。整个 $Q_R^2$ 族的一致可积性另由[分层标记证明](seam.md)得到。

## 两层的和与体积探针

取非零实光滑紧支 $\psi\ge0$，支在 $(1,2)$ 中。定义未归一化的两个整数流测试

$$
 \begin{aligned}
 S&=\sum_z\xi(z/R)\,[I_0(z)+I_{-1}(z)],\\
 H&=\frac1R\sum_{t\ge1,z}\psi((t+1/2)/R)\xi(z/R)
                 [I_t(z)+I_{-t-1}(z)] .
 \end{aligned}                                                            \tag{4}
$$

称为整数流测试只表示底层为整数净流，系数允许实数。以下先在无限自由态估计

$$
 \mathbb E[SH]\ge c_0'Y_R,\qquad \mathbb E H^2\le C Y_R .                    \tag{5}
$$

记 $K_{ef}=\mathbb E I_e I_f$，在非重合边上它等于 $-\langle j_e j_f\rangle$，见[电流谱](decay.md#空间正则化)。由 (2) 和支撑的严格分隔，

$$
 \lim_R Y_R^{-1}\mathbb E[SH]
 =4\rho\int\psi(t)\xi(y)\xi(z)\partial_t^2 G_0(t,z-y)\,dt\,dy\,dz>0 .
$$

正性由 $t>0$ 时 $\partial_t^2 G_0$ 的横向 Fourier 变换 $|p|e^{-t|p|}/2$ 得到。若 (2) 写成带有取整坐标的函数，可直接对实际格点位移除以 $R$ 后使用，层号中 $O(1)$ 的差异不改变极限。

上界只用紧区域内的 (1)。将 $H$ 的权记作 $h_e$，在正时间方向的边上等于 $R^{-1}$ 乘一个固定光滑紧支函数在缩放边中点的值，其余方向为零。取固定光滑紧支 $\chi$ 在原点的一个邻域内为一。对 $h_e\ne0$ 的时间边，以其中点 $x_e$ 定义格点函数
$$
 u_e(x)=(x_0-(x_e)_0)\chi((x-x_e)/R).
$$
$\nabla_f u_e$ 表示沿 $f$ 的终点值减起点值。守恒给 $\sum_f K_{ef}\nabla_f u_e=0$。因此
$$
 \mathbb E H^2=\sum_e h_e\sum_f K_{ef}(h_f-h_e\nabla_f u_e).
$$
括号在 $f=e$ 时为零，且支撑在 $|x_f-x_e|\le C R$，绝对值至多 $C(1+|x_f-x_e|)/R^2$。用 (1) 及 $\epsilon_j<1$，每个内和至多
$$
 C a_R R^{\epsilon_j-2}\sum_{1\le n\le C R} n^{-\epsilon_j}\le C a_R/R .
$$
再用 $\sum_e |h_e|\le C R^2$ 得 (5)。此步不需在平面和中排除质量逃逸。

## 顶点面折叠与两处标记

改在关于**顶点面** $t=0$ 对称的有限自由盒中工作，反射为 $\vartheta$。取[镜面折叠](../sector/fold.md#有限图的折叠参数)的定向 $\eta,\alpha$，正侧为红层，负侧反射后为蓝层，$\eta$ 保留两层折叠后的方向，$\alpha$ 反转蓝层方向。面内边平分耦合。给定折叠的无向带号重数，$\alpha,\eta$ 独立均匀，其中 $\eta$ 在所有点平衡，$\alpha$ 在正时间内点平衡而在面上完全自由。折叠后时间边 $(t,z)\to(t+1,z)$ 的 $\alpha$ 净量是
$I_t(z)+I_{-t-1}(z)$，因为负侧的空间反射及蓝层反号抵消。这正是使用 (4) 两层和的原因。

在所有内点把 $\alpha$ 的入、出半边作独立均匀双射，面上不配对。给定重数及无向配对，得到内部闭圈和两端都在面上的开迹，后者称触面迹。每一条迹、圈均独立公平取向。确实，各内点的配对分母是半度阶乘，与允许的方向无关，$\eta$ 仍不限制这些方向。

令 $k_x$ 为内点 $x$ 的半度，$N_x$ 为位于触面迹上的配对数，重复到访计重。若 $x\ne y$ 均为内点，则

$$
 \boxed{\quad
 \mathbb E N_x N_y\le C_\beta\big[
    g(x-\vartheta x)g(y-\vartheta y)+g(x-y)^2+g(x-\vartheta y)^2
                               \big].\quad}                                \tag{6}
$$

右侧可以直接用无限自由态。对 $x=y$ 有 $\mathbb E N_x^2\le C_\beta$。

**计数证明。** 在两点各选中一个位于触面迹上的配对。若二者属于不同迹，分别把从该迹起点到此配对的前段反向。若属于同一迹，只反转两个标记之间的段。反向只动 $\alpha$，$\eta$ 不变；把标记处的两个半边断开。其余每个内部配对仍然平衡。在两个标记处，未配对的两个半边同向。因此 $\alpha$ 的内部散度变为 $2\sigma_x x+2\sigma_y y$，$\sigma_x,\sigma_y\in\{1,-1\}$。在各标记处加两个带标签的外端，使其分别接上这两个半边。可以用第一个标签记录原先的入半边。给定所得到的记录，去掉标签、把两处半边各自接回即可读出原来的无向迹以及两标记是否同迹。按标签恢复原方向，再沿每条涉及的迹延伸，便唯一确定原有向配对。即使在同一顶点有别的访问也不影响记录。

原标记在 $x$ 的配对分母为 $k_x!$，带两外端后的配对分母为 $(k_x+1)!$；$y$ 同样。因此原质量至多为四种带荷图上 $(k_x+1)(k_y+1)$ 的未归一化积分之和，归一化始终除以真空配分函数。重数权未变，没有指定任何一条底边供插入。还原两层时，$\eta$ 平衡而 $\alpha$ 的两个净荷各为 $\pm2$，对应原图物理荷
$$
 p=\sigma_x(x-\vartheta x)+\sigma_y(y-\vartheta y).
$$
面上的 $\eta$ 仍平衡，故不产生额外荷。若以流的相反散度记 Fourier 角色，可将全部符号反转。

这两个半度因子可以用固定常数去掉。每个半度至多为对应两侧点的邻接有向计数之和。消去一个或两个有标号箭头，下降阶乘与箭头权分母抵消，留下至多两次相邻移荷。由[有界移荷](sharpness/charge.md#移动有限个单位荷)，各项至多为 $C_\beta$ 乘原荷 $p$ 的归一化积分。相同箭头的平方先分为二阶和一阶下降阶乘。内点邻接数一致有界。对 $p$ 用[同号荷配对](../sector/matching.md#二洞与四洞)，再将有限自由二点放大到全格，得 (6)。对角项直接用 $N_x\le k_x$ 和相同的无荷阶乘矩界。

令 $D_R$ 为正时间 $H$ 所用边的端点集，$N=\sum_{x\in D_R}N_x$。其体积 $O(R^3)$、高度与 $R$ 同阶，故由 (6) 及 (1)

$$
 \mathbb E N^2\le C\bigg(R^3+a_R^2 R^4
        + R^3 a_R^2 R^{2\epsilon_s}\sum_{1\le n\le C R} n^{-2\epsilon_s}\bigg)
 \le C a_R^2 R^4 .                                                         \tag{7}
$$

这里 $\epsilon_s<1/2$，且 (1) 取 $x=0$ 给 $a_R\ge c R^{-\epsilon_s}$，可吸收对角项。此上界对所有容纳支撑的对称自由盒一致。

## 不消失的概率

设无向迹圈记录为 $\mathcal F$，在每条迹圈 $\lambda$ 上任选参考方向，记实际方向为 $\varepsilon_\lambda=\pm1$。则
$$
 S=\sum_\lambda \varepsilon_\lambda d_\lambda,\qquad
 H=\sum_\lambda \varepsilon_\lambda h_\lambda .
$$

$h_\lambda$ 是按参考方向的 $H$ 沿迹读数。$d_\lambda$ 在内圈上为零，在触面迹上是两端 $\xi$ 值之差，所以 $|d_\lambda|\le2\|\xi\|_\infty$。定义 $V=\sum d_\lambda^2$。由条件独立，

$$
 \mathbb E[SH\mid\mathcal F]=\sum d_\lambda h_\lambda,\qquad
 \mathbb E[H^2\mid\mathcal F]=\sum h_\lambda^2 .
$$

一方面，$V\le\delta Y_R$ 上的交叉期望绝对值至多
$\sqrt{\delta Y_R}\sqrt{\mathbb E H^2}$。另一方面，在全部记录上有
$$
 \left|\sum d_\lambda h_\lambda\right|\le C N/R.
$$
确实只有触面迹参与，每次使用 $H$ 所读的一条边都能计给其始点处的一个配对，每对至多分到两次，单次权至多为 $C/R$。由 (7) 和 Cauchy–Schwarz，

$$
 \mathbb E[SH]\le
 \sqrt{\delta Y_R\,\mathbb E H^2}+
 C Y_R\Pr(V>\delta Y_R)^{1/2}.                                              \tag{8}
$$

固定每个充分大的 $R$，(5) 在充分大对称自由盒中以稍放宽的常数成立。确实，固定有限边的电流矩由有限个移荷 Fourier 矩给出，随盒穷竭收敛。故可取统一小 $\delta>0$，由 (8) 得 $\Pr(V>\delta Y_R)\ge c_1>0$。而独立公平号给
$$
 \mathbb E[S^2\mid\mathcal F]=V,\qquad
 \mathbb E[S^4\mid\mathcal F]\le3V^2.
$$

由 Paley–Zygmund，$\Pr(|S|>\sqrt{\delta Y_R/2})\ge c_1/12$。这时可完全忘掉配对，送盒穷竭。固定支撑的整数流向量在离散空间按律收敛，由各边计数的一致指数矩和下降阶乘矩收敛即可；也可先取闭事件再将阈值减半。无限自由态两层同律，故由并界得 (3)。

证明所用的一致二阶量是触面迹对**远处体积探针**的总绝对贡献。仅用缝附近的触面迹长度计数会遇到浅层代价。在 (8) 中内圈的体积读数即使很大，也不会出现在第二项。
