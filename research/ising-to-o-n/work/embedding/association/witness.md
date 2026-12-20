# 若有纵向自由场，弱单点权必产生远距负关联

取三维最近邻铁磁单位球面模型，$N\ge 5$，固定有序温度和磁化为 $me_X$ 的平移遍历态 $\nu$，$m>0$。令 $Y$ 为一个横向坐标，取
$$
 V=\frac{X+\sqrt{N-1}\,Y}{\sqrt N},\qquad q=V^2,\qquad \bar q=\nu(q_0).
$$
以 $a_L$ 表示[纵向红外振幅](../../continuity/ergodic.md)。下文给出只要求对两个格点的协方差作下界的判据。它不用高维球面全图的振幅格条件。单点权全是严格正的仿射因子 $1+u q_i$ 的乘积，允许在同一点重复，特别是关于 $q_i$ 的对数凹权。这里不把它们当成关于 $V_i$ 的对数凹权。

## 有限图的必要现象

固定三个开长方体 $A,B,D$，$D=(0,1)^3$，$\bar A,\bar B\subset D$，两者距离正且体积均正。以 $A_R,B_R,D_R$ 记放大 $R$ 后的格点集，允许用半开约定。取 $\delta\in(0,1/2)$ 任意小。

**定理。** 若 $a_L>0$，则对 $P=V$ 和 $P=q$ 分别都有如下结论。存在有限的 $t>0$、正整数 $b,k$ 和常数 $\gamma>0$，使得每个充分大的二进尺度 $R$ 都能找到点 $i,j$ 和一份权 $W$，满足
$$
 \operatorname{Cov}_{\nu^W}(P_i,q_j)\le -\gamma/R,
 \qquad \nu^W=\frac{W\nu}{\nu W}.                                    \tag{1}
$$

* $i,j$ 分别在 $A_R,B_R$ 的 $b$ 邻域中，故相距至少 $cR$。
* 权由下式给出，$\epsilon_x,\sigma_l\in\{-1,1\}$，$k'\le k$，
$$
 W=\prod_{x\in D_R}\left(1+\epsilon_x\frac tR(q_x-\bar q)\right)
      \prod_{l=1}^{k'}(1+\sigma_l\delta q_{z_l}).                      \tag{2}
$$
* 额外位置 $z_l$ 只在 $i,j$ 的 $b$ 邻域内。当 $P=V$ 时可只用 $j$ 的 $b$ 邻域。各位置可以重复。与 $q$ 无关的正倍数不影响倾斜，故第一组也可以写成 $1+u_xq_x$ 的乘积，$|u_x|\le 2t/R$。

特别地，由[轴场选择和周期逼近](../../continuity/face.md)可在同温度、齐次正纵场的普通有限周期图上得到相同的反例，将常数 $\gamma$ 减半即可。应先固定 $R$ 及上述权，再选足够小的正纵场、足够大的周期。因此，要排除 $a_L>0$，只须在两种 $P$ 中**任选一种**排除这种负协方差，甚至可以允许负部为 $o(1/R)$。这里没有证明所需下界。

## 单个仿射因子的传播

先给任意概率律 $\mu$ 上的有限维引理。设 $q_i\in[0,1]$，$F$ 为有界读数。记 $\rho(g)=\operatorname{Cov}_\mu(F,g)$，$J$ 为固定有限点集，$p$ 为 $q_J$ 的固定多项式，次数至多 $k$。假设对所有 $j\in J$，以及至多 $k$ 个 $1\pm\delta q_l$ 的乘积 $W$（$l\in J$），都有
$$
           \operatorname{Cov}_{\mu^W}(F,q_j)\ge-\eta,\qquad \eta\ge0 .
$$
则
$$
 |\rho(p)|\le C_{p,J,\delta}
       \left(\eta+\sum_{j\in J}(\rho(q_j)+\eta)\right).               \tag{3}
$$
常数与原律、$F$、$\eta$ 无关。

证明只对单项式按次数归纳。记括号为 $B_0$。一次时 $|\rho(q_j)|\le B_0$。设已知次数至多 $r-1$，对 $q_{l_1}\cdots q_{l_{r-1}}q_j$，取
$W=\prod_{a<r}(1+\sigma_a\delta q_{l_a})$。假设等价地给出
$$
 \rho(W q_j)\ge \mu^W(q_j)\rho(W)-\eta\,\mu(W).
$$
右端至少为 $-C B_0$；左端展开后除最高一次乘积外全部由归纳假设控制。最高项系数为 $\delta^{r-1}\prod_{a<r}\sigma_a$，可任选正负。因此目标项的协方差绝对值至多为 $C' B_0$，包括重复指标。这一步没有微分后再除以趋零的场。

对不交有限集 $I,J$，设 $p_I,p_J$ 分别是两边的固定多项式。若所有 $\operatorname{Cov}(q_i,q_j)$ 在两边各作至多相应次数的上述倾斜后均不小于 $-\eta$，则
$$
 \left|\operatorname{Cov}_{\mu}(p_I,p_J)\right|
 \le C\left(\eta+\sum_{i\in I,j\in J}
                    (\operatorname{Cov}_\mu(q_i,q_j)+\eta)\right).   \tag{4}
$$
事实上先以 $F=q_j$ 在 $I$ 上用 (3)，控制任意 $I$ 侧倾斜 $W$ 后的 $\operatorname{Cov}_{\mu^W}(q_i,q_j)$，此时在 (3) 中使用多项式 $Wq_i,W$。若 $W$ 已含最大次数的因子，归纳求 $Wq_i$ 时只需在假设中用这一次数的权。分母 $\mu W$ 有固定正下界。再对 $\mu^W$ 在 $J$ 侧应用 (3)，得 $\operatorname{Cov}_{\mu^W}(q_i,p_J)$ 的绝对值同样由右端控制。最后对 $I$ 侧任意 $W$ 逐个增加因子，用
$$
 \mu^{W(1+\sigma\delta q_i)}(p_J)-\mu^W(p_J)
     =\frac{\sigma\delta\operatorname{Cov}_{\mu^W}(q_i,p_J)}
                         {1+\sigma\delta\mu^W(q_i)} .
$$
所以 $\operatorname{Cov}_\mu(W,p_J)$ 的绝对值也有同一类界。这些 $W$ 线性张成次数不超过所需上限的全部多项式，得到 (4)。

## 二值弱观测

对局部读数 $F$ 及长方体 $C\subseteq D$ 写
$$
 S_C(F)=R^{-5/2}\sum_{x\in C_R}(F_x-\nu F).
$$
固定 $t>0$，令 $x_i=R^{-1}(q_i-\bar q)$，给定自旋后在 $D_R$ 内独立观测符号 $\epsilon_i$，其条件概率为 $(1+\epsilon_i t x_i)/2$。对每个固定 $t$ 都可取 $R$ 充分大。后验即 (2) 第一组因子的倾斜。对仅用 $\epsilon$ 作条件的协方差和方差加下标 $\epsilon$，用 $\mathbb E$ 表示联合期望。由估计量 $R^{-3/2}\sum_{i\in C_R}\epsilon_i/t$，
$$
 \mathbb E\operatorname{Var}_\epsilon S_C(q)
                    \le |C_R|/(t^2 R^3).                             \tag{5}
$$

若 $D_0$ 是某个单点多项式，且 $[D_0]\perp[q]$，则
$$
 \lim_{R\to\infty}
 \big\|\mathbb E(S_C(D_0)\mid\epsilon)\big\|_2=0.                      \tag{6}
$$
方括号是[单点联合自由场](../polynomial.md)的协方差 Gram 向量。这里不假定 $D_0$ 是 $q$ 的函数。给出[带噪观测证明](rank.md#高频观测的消去)对二值通道的修改。

取 $D$ 内二进小立方体的块常数投影 $P_l$，$Q_l=I-P_l$，把观测中的 $x$ 改为 $P_lx$ 得 $\epsilon^{(l)}$。两个信号逐点均至多 $R^{-1}$。以公平独立符号为参考，条件密度为 $\mathcal L_u(e)=\prod_i(1+t u_i e_i)$，且对任一对上述信号
$$
 \int \mathcal L_u\mathcal L_v\,d\mu_{\rm fair}
 =\prod_i(1+t^2u_i v_i)
 =e^{t^2\langle u,v\rangle}\left(1+O_t(R^{-1})\right).
$$
最后一步因 $\sum_i u_i^2 v_i^2\le R^{-1}$。取独立副本 $x'$。由 $q$ 的次高斯格林界，[高频估计 (4)–(6)](rank.md#高频观测的消去)逐字适用。具体地，可以先选固定 $l_0$，使 $Q_{l_0}$ 的一切子投影 $P$ 的
$\mathbb E\exp(\pm4t^2\langle Px,Px'\rangle)$ 一致有界，且
$$
 \lim_{l\to\infty}\limsup_R
  \mathbb E|e^{t^2\langle Q_l x,Q_l x'\rangle}-1|^2=0.
$$
把 $S_C(D_0)$ 截断到 $[-M,M]$ 并乘 $\mathbf1_{\{\|P_{l_0}x\|\le M\}}$ 得 $U$，其 $L^1$ 截断误差对充分大的 $R$ 一致趋零。于是
$$
 \begin{aligned}
 \sup_{|g|\le1}\big|\mathbb E U(g(\epsilon)-g(\epsilon^{(l)}))\big|^2
 &\le\big\|\mathbb E_x[U(\mathcal L_x-\mathcal L_{P_lx})]\big\|_2^2\\
 &=
 \mathbb E\!\left[UU'e^{t^2\langle P_lx,P_lx'\rangle}
        (e^{t^2\langle Q_lx,Q_lx'\rangle}-1)\right]+O_{M,t}(R^{-1}).
 \end{aligned}
$$
这里 $\mathbb E_x$ 对原自旋样本取平均，$U'$ 为独立副本。误差项有界及主项趋零均由低频截断、上述指数矩和 Cauchy 得出。

固定 $l$ 后，给定 $P_lx$ 的观测其任意 $|g|\le1$ 的期望是关于 $P_lx$ 的一致有界且 $C t$-Lipschitz 函数。事实上单一符号的平方根密度在 $|tu|\le1/2$ 的导数为 $O(t)$，乘积 Hellinger 距离的平方至多为各项平方和，再用总变差的 Hellinger 上界即可。$P_lx$ 的归一化块坐标和 $S_C(D_0)$ 有独立的联合高斯极限，故用紧集上有限网得
$\sup_{|g|\le1}|\mathbb E S_C(D_0) g(\epsilon^{(l)})|\to0$。先送 $R$、再送 $l$、最后去掉截断，得到 (6) 的 $L^1$ 版本。由单点多项式的统一四阶矩及条件 Jensen 得到 (6)。

## 消去一条横轴后的正协方差

写 $c=1/\sqrt N$，$d=\sqrt{1-c^2}$。由[横向无迹二次读数的零长波](../../os/vector/shear.md)，
$$
 [q]=c^2[X^2]+d^2[Y^2]+2cd[XY]=2cd[XY],
$$
因为各横轴平方的向量相同，且 $X^2$ 与全部横轴平方之和为一。故 $[q]\perp[X]$。令 $D_0=V-\alpha q$，其中 $\alpha$ 使 $[D_0]\perp[q]$，若 $[q]=0$ 则取 $\alpha=0$。横向反号给出
$$
 [D_0]=c[X]+d[Y]-\alpha[q],\qquad
 \|[D_0]\|^2\ge a_L/N .
$$
用 (6) 和全协方差公式，对每个固定 $t$，
$$
 \lim_R\mathbb E\operatorname{Cov}_\epsilon
       (S_A(D_0),S_B(D_0))
  =\|[D_0]\|^2\int_A\int_B\frac{dx\,dy}{4\pi|x-y|}.
$$
由 (5)，换回 $V$ 后上极限误差至多 $C/t$，其中 $C$ 与 $t\ge1$ 无关。因而 $a_L>0$ 时，存在 $\rho>0,t_0<\infty$ 使每个固定 $t\ge t_0$ 下都有
$$
 \liminf_R\mathbb E\operatorname{Cov}_\epsilon
               (S_A(V),S_B(V))\ge 2\rho.                             \tag{7}
$$

由[单轴绝对值的局部重构](axis.md#三维长波的局部重构)，存在仅依赖于固定模板 $J$ 上 $q$ 的多项式 $p$，使 $S_A(p),S_B(p)$ 与相应的 $S_A(V),S_B(V)$ 在 $L^2$ 下的上极限误差任意小。该证明对固定长方体沿用，有限程条件中心化误差仍是 $O(R^{-1})$ 的二阶范数，外邻点误差的[块最大相关界](../../continuity/maximal.md)只改变固定常数。由无条件二阶矩的一致界及 Cauchy，取一个与 $t$ 无关的 $p$，则 (7) 中把第二项换成 $S_B(p)$，或者同时将两项换成 $p$，右侧均仍可保留 $\rho$。

## 选出远点对

先考虑 $P=V$。对每个 $x\in A_R,y\in B_R$，在一次符号观测给定后使用 (3)，读数为 $V_x$，模板为 $y+J$。如果所有相关点对在全部符号观测及容许附加因子后都有协方差不小于 $-\gamma/R$，则取 $\eta=\gamma/R$，两端求和乘 $R^{-5}$，再取观测平均，得到
$$
 |\mathbb E\operatorname{Cov}_\epsilon(S_A(V),S_B(p))|
 \le C_{p,J,\delta}\big(\gamma+t^{-1}\big).
$$
这里 (3) 中未附加因子的单次协方差逐个平移求和，正好是 $S_A(V)$ 与 $S_B(q)$ 的后验协方差或其固定平移，故由 (5) 和 Cauchy 控制。模板的平移在 $D_R$ 内，(5) 也适用。常数不依赖 $t,\gamma,R$。

同理 $P=q$ 时对 $x+J,y+J$ 两个模板用 (4)，上界变为 $C_{p,J,\delta}(\gamma+t^{-2})$，左侧是两项都取 $p$ 的读数。取 $b$ 至少为模板直径和半径，$k$ 取两倍多项式次数。先选固定 $t$ 使第二项小于 $\rho/4$，再选 $\gamma>0$ 使第一项小于 $\rho/4$，就与 (7) 的替换版矛盾。若沿无界子列不存在 (1)，同一论证沿该子列仍矛盾，故每个充分大二进尺度都有所需权与点对。
