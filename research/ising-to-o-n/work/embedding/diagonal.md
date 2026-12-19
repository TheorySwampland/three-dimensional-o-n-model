# 从一格剩余力到端角响应的对角项

本页把[逐点放开](release.md)中的对角读数改为一整面共同改变的正场。在任意有限图上，交互压强等价于一个半正定矩阵的迹积分。对三维平板，在一个固定正场区间，此积分由**一格**剩余力而非总剩余压强控制。

## 一般图

取有限铁磁 XY 图上的两组不交顶点 $A,B$。在 $A$ 的每个点接一个独立角标签，耦合 $h>0$ 相同，先全对齐。以 $+$ 表示把 $B$ 全固定到零角，以 $0$ 表示保留 $B$ 自由积分。允许另有相同的非负纵场背景，先取背景在 $A$ 上为零。用 $Z_+(h),Z_0(h)$ 表示两配分函数。记 $m_i=\langle X_i\rangle$、$K_{ij}=\langle Y_iY_j\rangle$，这里 $X_i=\cos\theta_i,Y_i=\sin\theta_i$，下标 $+,0$ 表示对应条件。

在 $A$ 的端角上分别取 Hessian，定义差矩阵及压强差

$$
 D(h)=h\operatorname{diag}(m_+-m_0)+h^2(K_0-K_+)_{AA},
 \qquad
 I(h)=\log\frac{Z_+(h)Z_0(0)}{Z_0(h)Z_+(0)} .
$$

对角矩阵只取 $A$ 上分量。则 $D(h)$ 半正定且逐项非负，并有

$$
 \boxed{\quad
 h I'(h)\le\operatorname{Tr}D(h)\le 2h(1+h) I'(h) .
 \quad}                                                        \tag{1}
$$

半正定性由[端角 Rayleigh 比较](../lee/phase/rayleigh.md)对 $B$ 加无穷场得到。逐项非负由纵向均值单调及[横向核关于正场的反单调性](../lee/response.md)得到。特别地，若无背景场，所有矩阵元之和等于两组端点的曲率 $T_h$，其中 $A$ 用强度 $h$ 的端场，$B$ 用固定角。确实，放开 $B$ 后共同转动 $A$ 的角没有代价。

### 单点估计

为证 (1) 的上界，先允许任意非负纵场，取其中 $h_i=u>0$。对任意 $j\ne i$，有
$$
 0\le \operatorname{Cov}(\cos 2\theta_i,X_j)
 \le 2(u^{-1}+2)\operatorname{Cov}(X_i,X_j).
                                                                    \tag{2}
$$

令 $F(u)=Z^2\operatorname{Cov}(X_i,X_j)$，其余场固定。由两副本半和、半差角 $\alpha,\delta$ 的表示，
$$
 F(u)=2\int\sin\alpha_i\sin\delta_i\sin\alpha_j\sin\delta_j
 \exp\left[
  2\sum_{xy} J_{xy}\cos(\alpha_x-\alpha_y)\cos(\delta_x-\delta_y)
  +2\sum_x h_x\cos\alpha_x\cos\delta_x
 \right]d\alpha\,d\delta .
$$

如[局部强场估计](../ising-i/face.md#正项与局部次数)，按实坐标展开，非零项的各坐标幂均为偶数。所以 $F(u)=\sum_{k\ge0}a_k u^k$ 的系数非负。把 $i$ 的两个场副本删去，偶幂角矩只增不减，得 $k(k-1)a_k\le4 a_{k-2}$。若 $F(u)>0$，按 $a_k u^k/F(u)$ 归一化，则 $\mathbb E k(k-1)\le4u^2$，进而 $uF'(u)/F(u)\le1+2u$。另一方面，直接微分给
$$
 2F'(u)=Z^2\operatorname{Cov}(\cos 2\theta_i,X_j).
$$
这证明 (2)，零分母时所有系数都为零。常数不需要图的度数界。

将 $B$ 的场从零升到无穷，对 (2) 沿此线段求和积分，再用 $2Y_i^2=1-\cos2\theta_i$，得
$$
 0\le K_0(i,i)-K_+(i,i)
 \le(h^{-1}+2)(m_{+,i}-m_{0,i}).
$$
故每个对角项都在 $h(m_{+,i}-m_{0,i})$ 与 $2h(1+h)(m_{+,i}-m_{0,i})$ 之间。对 $i$ 求和即得 (1)。

## 平板的强场区间

取有限自由柱 $[-m,n+m]\times B_R$，$m\ge1,n\ge2$，横截面大小记为 $M=|B_R|$。所有键强 $\beta>0$，无背景场，取 $A=\{0\}\times B_R$，$B=\{n\}\times B_R$。另令 $A^-=\{-1\}\times B_R$，以 $I(C,B)$ 表示两整组顶点 $C,B$ 硬钉扎的交互压强，即[逐点表示 (5)](release.md#一整板的望远镜化)左侧。则

$$
 \boxed{\qquad I(A^-,B)\le I(\beta)\le I(h)\le I(A,B)
 \qquad (h\ge\beta).\qquad}                                    \tag{3}
$$

中间两项的顺序和最后一项由 Ginibre 及硬钉扎极限得到。为证第一项，先只把 $B$ 加到有限纵场 $v\ge0$。对每个 $j\in B$ 比较两种模型的 $X_j$ 均值。固定 $A^-$ 时，$A$ 及其右侧的条件图恰是在 $A$ 施场 $\beta$ 的右半柱。保留这些正场并把左边删去的顶点和边接回来，均值按 Ginibre 不减。此时两模型均值都减去只有 $B$ 施场 $v$ 的同一完整柱均值，再沿 $v$ 从零到无穷积分，即得第一项。这里没有假设任意交互压强都随加边增大。

以 $t_j(R)$ 为同横截面两端固定、长度 $j$ 的总角曲率。同一顺序还给
$$
 t_{n+1}(R)\le T_h\le t_n(R),\qquad h\ge\beta .
                                                                    \tag{4}
$$
这次直接用 Rayleigh 比较删去或接回 $A$ 左侧的图即可。

取 $m\to\infty$ 后再取 $R\to\infty$，$I(A,B)/M$ 与 $I(A^-,B)/M$ 的极限分别为 $d_n,d_{n+1}$，可由[平板热核末节](../ising-i/heat.md#对剩余力的意义)的主特征向量投影得到。记 $\Pi_n=d_n-d_{n+1}$，$s_n=\lim_R t_n(R)/M$。由 (1)、(3) 得
$$
 \boxed{\begin{aligned}
 \limsup_{R\to\infty}\limsup_{m\to\infty}
 \frac1M\int_\beta^\infty
 \frac{\operatorname{Tr}D(h)}{2h(1+h)}\,dh &\le \Pi_n,\\
 d_{n+1}
 \ \le\ \liminf_{R\to\infty}\liminf_{m\to\infty}
 \frac1M\int_0^\beta\frac{\operatorname{Tr}D(h)}h\,dh
 &\le \limsup_{R\to\infty}\limsup_{m\to\infty}
 \frac1M\int_0^\beta\frac{\operatorname{Tr}D(h)}h\,dh
 \le 2(1+\beta)d_n .
 \end{aligned}}                                                \tag{5}
$$
所有积分先在有限图上做。第一行在任意固定有界强场区间都给出一格剩余力的上界，第二行把总剩余压强归结为较弱的场。对三维临界点，[零刚度及平板判据](../continuity/onset.md)给出 $\Pi_n=o(n^{-2})$，故强场区间的对角代价已小于目标尺度。尚未证明弱场区间 $O(n^{-2})$。

## 强场中的端口分散

取正整数 $r$，对 $i,j\in A$ 用横向最大范数。由半正定性，
$$
 \sum_{|i-j|_\infty\le r} D_{ij}(h)
 \le (2r+1)^2\operatorname{Tr}D(h)
$$
其中左侧为有序点对之和，用的是 $2D_{ij}\le D_{ii}+D_{jj}$。所以在固定 $\beta\le h\le H$ 上，局部项总量除以 $M$ 再积分的上极限至多 $2H(1+H)(2r+1)^2\Pi_n$。全矩阵的对应总量下极限至少为 $(H-\beta)s_{n+1}$。因此若在某列上 $\Pi_n/s_{n+1}\to0$，任何 $r^2\Pi_n=o(s_{n+1})$ 的窗口都只占消失比例。此结论针对对齐两板间角响应的**矩阵差**，不主张每个给定重数的端口转移矩阵都满足相同的界。
