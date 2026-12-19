# 铁磁符号与四阶亏损的凸函数估计

本节只取 $N=2,3$ 的零场有限铁磁球面自旋，允许非均匀耦合。对任意非负实权 $f_i$，记

$$
 X=\sum_i f_i s_i^1,\qquad Y=\sum_i f_i s_i^2,\qquad
 V=\mathbb E X^2,\qquad D=3V^2-\mathbb E X^4 .
$$

若 $Z$ 是均值零、方差 $V$ 的高斯变量，则对任意实 $C^4$ 函数 $\varphi$，只要四阶导数有界，就有

$$
 \boxed{\quad
 |\mathbb E\varphi(X)-\mathbb E\varphi(Z)|
 \le \frac{D}{24}\|\varphi^{(4)}\|_\infty .
 \quad}
 \tag{1}
$$

若 $\varphi^{(4)}\ge0$，则 $\mathbb E\varphi(X)\le\mathbb E\varphi(Z)$。常数 $1/24$ 由 $\varphi(x)=x^4$ 取等。这是高斯比较的另一路线，不用 Lee–Yang。与[场论四点判据](fourth.md)相比，它在有限图上就给出定量控制，但下列证明没有覆盖四分量。

## 条件振幅与凸性

沿[分块方法](cluster.md)把第一轴单独分为一块，取 $r_i=(s_i^1)^2$。第二块是维数 $N-1\le2$ 的方向自旋。给定 $r$ 后两块独立，振幅律满足 FKG。$\mathbb E[Y^2\mid r]$ 随 $r$ 递减，因为它是非负权重、显式振幅和第二块同轴二点函数的和，后者对第二块的 Ising 或 XY 耦合递增。

固定任意凸函数 $H$，$\mathbb E[H(X)\mid r]$ 随 $r$ 递增。确实，条件第一块是耦合 $J_{ij}\sqrt{r_ir_j}$ 的零场 Ising 符号。按等号约束展开

$$
 e^{K\sigma_i\sigma_j}=e^K\left[e^{-2K}+(1-e^{-2K})\mathbf1_{\{\sigma_i=\sigma_j\}}\right].
$$

给定开边连通分区，各簇带独立公平符号，簇权重为 $a_C=\sum_{i\in C}f_i\sqrt{r_i}\ge0$。增大耦合可用使开边集合递增的耦合。为直接看出这一点，给定其他边，边的开概率在两端已连通时为 $p=1-e^{-2K}$，未连通时为 $p/(2-p)$，都随耦合和其余开边增加。用共同随机数作有限图热浴更新，零耦合边恒闭，取平稳极限即得所需耦合。

固定其他簇的和 $S$，$[H(S+a)+H(S-a)]/2$ 随 $a\ge0$ 不减。单簇加权上升由此成立。合并两个簇时，独立两符号给出振幅 $a+b$ 与 $|a-b|$ 的等概率混合，合并后只保留 $a+b$，也使凸期望不减。得证。故

$$
 \operatorname{Cov}(H(X),Y^2)\le0
 \qquad(H\text{ 凸}).
 \tag{2}
$$

同理，$Y$ 可用不同的非负涂抹。这一步用到了第一块的一维符号表示。对 $N=4$，若第一块取一维，另一块的三维方向模型没有在此证明所需的振幅 FKG。若取 $2+2$，则第一块不再是 Ising 符号。

## 转角恒等与插值

内部旋转给 $\mathbb E[X^2Y^2]=\mathbb E X^4/3$，以及对光滑 $q$，

$$
 \mathbb E[X q(X)]=\mathbb E[Y^2 q'(X)] .
 \tag{3}
$$

第二式由旋转 $Y q(X)$ 微分得到。取 $H(x)=x^2$，(2) 即 $D\ge0$。对任意实二阶光滑 $H$、$B=\|H''\|_\infty<\infty$，把 (2) 用于两凸函数 $Bx^2/2\pm H(x)$，可得

$$
 |\operatorname{Cov}(H(X),Y^2)|\le BD/6 .
 \tag{4}
$$

取独立 $Z$，置 $X_t=\sqrt t X+\sqrt{1-t}Z$。由 (3) 与高斯分部积分，

$$
 \frac d{dt}\mathbb E\varphi(X_t)=
 \frac12\mathbb E[(Y^2-V)\varphi''(X_t)]\qquad(0<t<1).
$$

对 $H_t(x)=\mathbb E_Z\varphi''(\sqrt t x+\sqrt{1-t}Z)$，有 $\|H_t''\|_\infty\le t\|\varphi^{(4)}\|_\infty$。代入 (4) 并积分得到 (1)。若四阶导数非负，则 $H_t$ 本身凸，用 (2) 得期望的不等号方向。四阶导数有界使有关函数至多多项式增长，端点极限由支配收敛处理。

作为另一种表示，对 $a\ge0$ 定义

$$
 d(a)=-\operatorname{Cov}((|X|-a)_+,Y^2)\ge0.
$$

因为 $\int_0^\infty (|x|-a)_+ da=x^2/2$，有 $D=6\int_0^\infty d(a)da$。若 $D=0$，则每个阈值上的亏损均为零。也可直接在 (1) 取 $\cos(tx)$，得

$$
 |\mathbb E e^{itX}-e^{-Vt^2/2}|\le Dt^4/24 .
$$

虚部由对称性为零。任意场极限只要保留相应混合矩和一致可积性，这些估计便可沿原子列取极限。对非负探针，四阶亏损趋零直接给出该涂抹的高斯性。
