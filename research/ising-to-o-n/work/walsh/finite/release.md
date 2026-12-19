# 放开第三标签时的整数修正

在有限铁磁 XY 图上取非负纵场 $u,v,w$，令 $h=u+v$。各场接到一个角度零的外部标签，三标签分别记为 $L,R,C$。记
$$
 T_0=u^{\mathsf T}K_hv,\qquad K=K_{h+w},\qquad
 \gamma=u^{\mathsf T}Kv,\quad
 \alpha=u^{\mathsf T}Kw,\quad \beta=v^{\mathsf T}Kw,\quad
 S=\alpha+\beta.
$$
旋转 $C$ 到 $\theta$ 时的配分函数除以原对齐配分函数记为 $F(\theta)$。令 $p_n$ 为其第 $n$ 个 Fourier 系数，$p_0=\int F(\theta)d\theta/(2\pi)$。有
$$
 \boxed{\qquad
 p_0 T_0\le\gamma+\alpha\beta,\qquad
 p_0\ge \max\left(1-S,\frac1{2\pi}\int_{-\pi}^\pi e^{-S\theta^2/2}d\theta\right).
 \qquad}                                                         \tag{1}
$$
当 $S$ 小时，上式控制加上 $w$ 所造成的相对变化和二次项。它可以与[相位 Rayleigh 比较](../../lee/phase/rayleigh.md)的 $T_0\le\gamma+\alpha\beta/S$ 合用。

## 三个整数

按边展开有向整数流，通常内部点守恒，三个标签的净出量分别为 $U,V,W$。在零角以流权归一，$U+V+W=0$ 且三者同翻号对称。由对数配分函数的标签角混合导数，
$$
 \gamma=-\mathbb E UV,\quad\alpha=-\mathbb E UW,\quad
 \beta=-\mathbb E VW,\quad S=\mathbb E W^2,\quad
 p_n=\mathbb P(W=n).
$$
所以 $p_0\ge1-S$，另一下界是[任意相位二次界](opposite.md)的积分。条件于 $W=0$ 等价于把第三标签放开，作为一个额外的自由顶点积分。原图不含 $w$ 时可以把此顶点视作孤立。由 Rayleigh 单调性加上通向它的边后两端扭转不减，因此
$$
 p_0 T_0\le -\mathbb E[UV\mathbf1_{W=0}]
 =\gamma+\mathbb E[UV\mathbf1_{W\ne0}].                            \tag{2}
$$
只有 $|W|\ge2$ 才可能在最后一项贡献正值，因为 $U,V$ 是整数。对任何实 $\lambda$，
$$
 UV\le -W\big(\lambda^2U+(1-\lambda)^2 V\big)
$$
两边差为 $(\lambda U-(1-\lambda)V)^2$。故只需证明
$$
 0\le\mathbb E[-UW\mathbf1_{|W|\ge2}]\le S\alpha, \qquad
 0\le\mathbb E[-VW\mathbf1_{|W|\ge2}]\le S\beta .                   \tag{3}
$$
取 $\lambda=\beta/S$ 便得 (1)，$S=0$ 时直接由 (2) 得到。

## 一条带标记的角因子

证明 (3) 时先用[单点回归的多变量稳定逼近](site.md#单点条件角的正分式)，此处保留三个外部标签，所有普通点作积分。每条边的近似都是非负 Laurent 系数的乘积，因而仍有三个整数的概率解释。以下暂略去逼近下标。对有限逼近有
$$
 F(\theta)=\prod_\ell(1-s_\ell+s_\ell\cos\theta),\qquad
 0<s_\ell<\tfrac12,\qquad\sum_\ell s_\ell=S.
$$
保持 $C$ 角为 $\theta$，对 $L$ 的角求导后把 $L,R$ 角置零，按同一对齐分母归一。由标签导数的正留数分解，
$$
 \mathrm i\,\mathbb E[U e^{\mathrm i W\theta}]
 =\sin\theta\sum_\ell b_\ell F_{\setminus\ell}(\theta),\qquad
 b_\ell\ge0,\qquad \sum_\ell b_\ell=\alpha .                      \tag{4}
$$
$F_{\setminus\ell}$ 表示去掉第 $\ell$ 个因子。最后一个等式在零角再求导得到。设其对称概率系数为 $q_{\ell,n}$，方差为 $S-s_\ell$。比较 (4) 的 Fourier 系数，
$$
 \mathbb E[-U\mathbf1_{W=n}]
 =\tfrac12\sum_\ell b_\ell(q_{\ell,n-1}-q_{\ell,n+1}).
$$
特别地，
$$
 \mathbb E[-UW\mathbf1_{|W|\ge2}]
 =\sum_\ell b_\ell(1-q_{\ell,0}+q_{\ell,2})
 \le\sum_\ell b_\ell(S-s_\ell)\le\alpha S.
$$
第一个不等式只用整数概率的 $1-q_0+q_2\le\sum_n n^2 q_n$。表达式也直接非负。$V$ 一侧相同。将逼近阶数送至无穷，标签角函数及固定阶导数一致收敛，故全二阶矩和 $|W|=1$ 的项均收敛。这证明真实 XY 模型的 (3)。

若只需 $\alpha\beta$ 的对称放宽式 $S^2/4$，可完全略过 (4)。直接用 $UV\le(W^2-\mathbf1_{W\text{ 奇}})/4$，以及
$$
 \mathbb P(W\text{ 奇})=\tfrac12(1-F(\pi))
 \ge \tfrac12(1-e^{-2S})\ge S-S^2.
$$
中间一步来自每个实根因子的 $1-2s\le e^{-2s}$。

## 多个标签与尺度用途

将 $w$ 拆成多个非负场并分别接到不同的第三组标签，净出量为 $W_j$。令 $W=\sum_j W_j$，(1) 对左侧将 $p_0$ 换为 $\mathbb P(\forall j,\ W_j=0)$ 后仍成立。确实，放开所有这些标签时 Rayleigh 比较仍适用，(2) 的误差项改在某个 $W_j\ne0$ 上计算；其中 $|W|\le1$ 的项仍非正，(3) 对总数 $W$ 不变。此时各标签全零的概率一般小于 $p_0$，其直接下界为 $1-\sum_j\mathbb E W_j^2$。

作为单标签应用，若 $T_0>0$，$0<\delta\le1$ 且 $\gamma\le(1-\delta)T_0$，则
$$
 S\ge\min\{\delta/2,\sqrt{2\delta T_0}\},\qquad S\le w^{\mathsf T}m(h).
$$
第一式由 $(\delta-S)T_0\le S^2/4$，第二式由正场横向核单调。这是达到给定屏蔽比例所需的场代价下界。反向地，若能在分隔面选择 $w$ 使 $S\le\delta/2$ 且达到该衰减，则 $T_0\le 2\alpha\beta/\delta$。三维临界尺度上这样的屏蔽构造仍然欠缺。
