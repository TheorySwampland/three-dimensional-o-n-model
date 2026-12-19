# 双层交替圈与相位扭转

考虑有限图 XY 自旋 $s=(X,Y)=(\cos\theta,\sin\theta)$，非负铁磁耦合，固定非负纵场 $h=u+v$。两源支撑可以重合。记 $K_h(x,y)=\langle Y_xY_y\rangle_h$，$T=u^{\mathsf T} K_h v$，$T_0=u^{\mathsf T} K_0 v$。下文的 $K_0$ 是同一内图的自由零场核。这里不施加平移或临界假设。

## 交替圈

取一份带场角 $\theta$、独立一份零场角 $\theta'$，用
$$
\theta=\alpha-\delta,\qquad \theta'=\alpha+\delta .
$$
两个独立 Haar 角的这一满射同态保持积 Haar 概率。原边指数和源指数变成
$$
2J_{xy}(r_x\cdot r_y)(d_x\cdot d_y),\qquad h_x r_x\cdot d_x ,
\qquad r_x=(\cos\alpha_x,\sin\alpha_x),\ d_x=(\cos\delta_x,\sin\delta_x).
$$
按非负幂级数系数展开。给每条内边各取 $m_e$ 份带标号的副本，权重 $(2J_e)^{m_e}/m_e!$。每个顶点取 $p_x,q_x$ 条分别标为 $u,v$ 的外腿，权重 $u_x^{p_x}v_x^{q_x}/(p_x!q_x!)$。每层的每个点独立展开球面矩。总半度 $k_x=(p_x+q_x+\sum_{e\ni x}m_e)/2$ 非整数则权重零，否则每一层的每个半边配对张量系数是 $1/(2^{k_x}k_x!)$。每条外腿令两层在该处接通。全部线均闭合，每圈给出颜色因子 $2$。除以 $Z(h)Z(0)$ 得概率。

每个有外腿的圈 $C$ 必须穿越偶数条外腿，沿圈历次穿越的方向交替。用 $L_C$ 记圈上外腿总数，不计内部步数，$a_C,b_C$ 分别为两类外腿数。给每圈选定一个行进方向，给外腿标交替的正负号 $\sigma$，置 $d_C=\sum_{j\in C\cap u}\sigma_j=-\sum_{j\in C\cap v}\sigma_j$。更换起点或方向不影响以下结论。

## 对齐与正交插入

有精确恒等式
$$
\boxed{\quad T=\mathbb E\sum_C d_C^2,\qquad
 T_0=\mathbb E\sum_C a_C b_C .\quad}                           \tag{1}
$$
从而
$$
T_0-T=2\mathbb E\sum_C \#\{(i,j)\in (C\cap u)\times(C\cap v):\sigma_i=\sigma_j\}.   \tag{2}
$$
对全部外腿，
$$
\boxed{\quad h^{\mathsf T}(K_0-K_h)h
=\mathbb E\sum_C L_C(L_C-2).\quad}                           \tag{3}
$$

**证明。** 第一份的 $u$ 源转角 $\varphi$，在相应外腿把单位矩阵换成二维旋转矩阵 $R(\varphi)$。逆方向经过外腿用转置，圈的颜色因子成为 $2\cos(d_C\varphi)$。因此相对角配分比为
$$
Z_{u,v}(\varphi)/Z(h)=\mathbb E\prod_C\cos(d_C\varphi).
$$
负二阶导数用[相对角恒等式](../../../lee/phase/angle.md)给出 $T$，也可由总体转角分部积分 $K_h h=\langle X\rangle_h$ 直接算出。这给 (1) 第一式。

改为在第二份加场 $s u+t v$。因 $\cos(\alpha+\delta)=r^{\mathsf T} S d$，$S=\operatorname{diag}(1,-1)$，每条原 $u,v$ 外腿矩阵分别成为 $I+sS,I+tS$。故
$$
\frac{Z(su+tv)}{Z(0)}
=\mathbb E\prod_C
\frac{(1+s)^{a_C}(1+t)^{b_C}+(1-s)^{a_C}(1-t)^{b_C}}{2}.           \tag{4}
$$
此处左侧是零场内图的外场配分比，第一份带场因子已约去。取 $\partial_s\partial_t$ 在零点，左侧为 $T_0$，右侧给出 (1) 第二式。由于 $d_C^2=-\sum_{i\in C\cap u,j\in C\cap v}\sigma_i\sigma_j$，立即得到 (2)。令 $s=t$ 取二阶导数，得到 $h^{\mathsf T}K_0 h=\mathbb E\sum_C L_C(L_C-1)$。另把第一份源整体伸缩，给出 $\mathbb E\sum_C L_C=h^{\mathsf T}\langle X\rangle_h$。相减得 (3)。所有微分都可在有限图上按指数展开逐项进行，任意有限次外腿数矩均可积。

更一般地，在 $h_x>0$ 的各点给第二份加场 $t_xh_x$，对任意两个顶点取二阶偏导，得到
$$
h_x h_y K_0(x,y)
=\mathbb E\sum_C\sum_{i,j\in C:\ i\ne j}
\mathbf1_{x_i=x,\,x_j=y},
$$
其中 $x_i$ 是外腿 $i$ 的位置，允许 $x=y$。给每个外腿另按位置独立抛标为 $u,v$，(2) 也给出逐元版
$$
h_x h_y (K_0-K_h)(x,y)
=2\mathbb E\sum_C\sum_{i,j\in C:\ i\ne j}
\mathbf1_{x_i=x,\,x_j=y,\,\sigma_i=\sigma_j}.                  \tag{5}
$$
确实可以将 $h$ 任意细分为多个非负标签，对两种标签上的转角求混合导数，再将这两种标签只支撑在所要的两个位置。若位置相同，先将该点的场分为两份。式中外腿的方向有序计数已经包含这次拆分的系数。

与单层配对计数不同，$d_C$ 可以大于一，也可以在 $a_C,b_C$ 都大时为零。单层跨源路径数的分布不等于这里的交替圈数。

## 弱场的定量刚性

令 $h=t f$，$f\ge0$，$F=\sum f_x X_x$，$V=\mathbb E_0 F^2$，$D=-\kappa_4(F)$。由[单点谱表示](../../../lee/response.md)的总方向界及 (3)，
$$
0\le\mathbb E\sum_C L_C(L_C-2)
=t^2 V-t\langle F\rangle_{tf}\le t^4D/6.                       \tag{6}
$$
特别地，$\Pr(\exists C:L_C\ge4)\le t^4D/48$。若 $u=t f_1,v=t f_2$，$f_1+f_2=f$，则 $T_0=t^2 f_1^{\mathsf T}K_0 f_2$。记 $N_{11},N_{12},N_{22}$ 为恰有两外腿、两端标签对应的交替圈数。对 $0\le p,q,c\le1$，
$$
\begin{aligned}
\Big|\mathbb E[p^{2N_{11}} q^{2N_{22}}(pqc)^{N_{12}}]
-&\exp\big((p^2-1)u^{\mathsf T}K_0u/2+(q^2-1)v^{\mathsf T}K_0v/2
 +(pqc-1)T_0\big)\Big| \\
&\le t^4D\left(1/24+e^{t^4D/24}/12\right).                       \tag{7}
\end{aligned}
$$

为证明 (7)，将第一份 $u,v$ 源分别乘以 $p,q$，同时转相对角 $\arccos c$。该配分比等于
$\mathbb E\prod_C p^{a_C}q^{b_C}\cos(d_C\arccos c)$。在所有 $L_C\le2$ 时，该乘积就是 (7) 中的概率母函数单项式。其余样本上的绝对误差至多为 $2$。故根据 (6) 这一项贡献不超过 $t^4D/24$。

再用[两源高斯比较](../../../lee/phase/angle.md)中的逐项主化。把缩放并转角的配分函数除以 $Z(0)$，以及同向 $Z(h)/Z(0)$，两者与相应高斯值的差都至多 $e^{t^2 V/2}t^4D/24$。前者的源荷系数模逐项不超过 $h/2$，故同一误差适用。又 $Z(h)/Z(0)\ge e^{t^2V/2-t^4D/24}$，高斯比值至多一，作商误差至多 $e^{t^4D/24}t^4D/12$。

于是若固定 $t$，$t^4 D\to0$，且 $u^{\mathsf T}K_0u/2,T_0,v^{\mathsf T}K_0v/2$ 各自有有限极限，则三个圈数联合收敛到独立 Poisson 变量，均值分别是这三个极限。紧性来自 $\mathbb E\sum L_C\le t^2V$，式 (7) 内的参数覆盖开集，故由母函数唯一性得到结论。此结论仅指圈数与标签，没有给出几何轨迹的独立性。
