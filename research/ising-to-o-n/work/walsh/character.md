# 固定幅度的二元字符切换

本页用两个独立 $XY$ 副本。从离散符号进入时，一次切换就把四阶亏损写成可带标记的母测度。代价在于幅度仍然随机。以下有限图等式不假定热力学极限。

## 线性源与双访

设符号构型 $s$ 在有限维 $\mathbf F_2$ 线性空间上，先验均匀，权重为
$$
\exp\left(\sum_{e\in E} K_e(-1)^{\ell_e(s)}\right),\qquad K_e\ge0
$$
其中每个 $\ell_e$ 为线性泛函。源 $A$ 代表字符 $(-1)^{A(s)}$，期望写作 $g(A)$。加法一律在 $\mathbf F_2$ 上。设
$$
Z(A)=\sum_{n\ge0}\prod_e\frac{K_e^{n_e}}{n_e!}
\mathbf 1\left\{\sum_e n_e\ell_e=A\right\},\qquad g(A)=Z(A)/Z(0).
$$
这由逐边展开和字符正交性得到。对给定 $C$，让两批流的源分别为 $C,0$，把乘积权除以 $Z(0)^2$，得到总质量 $g(C)$ 的测度 $m_{C,0}$。令 $L$ 为两批流中至少出现一次的边泛函的线性张成空间。则任意源 $U$ 满足
$$
m_{C,0}(U\in L)=g(U)g(C+U).
\tag{1}
$$

证明时先固定两批总重数并逐边标号。若总源为 $C$，则把每条副本分给两批之一的选择形成一个二元线性空间，映射到第一批源的像恰为 $L$。给定像内任意源的原像大小都等于核的基数。重标号的二项式数与流权阶乘完全匹配。该论证保留任何总重数可测事件，且不需要对零质量扇区作条件化。

取 $C=A+B$，任意一组标记源 $D_x$，事件 $H_x=\{A+D_x\in L\}$。则
$$
\begin{aligned}
m_{C,0}(H_x)&=g(A+D_x)g(B+D_x),\\
m_{C,0}(H_x\cap H_y)&\le g(D_x+D_y)g(C+D_x+D_y).
\end{aligned}
\tag{2}
$$
第二式只需 $H_x,H_y$ 蕴含 $D_x+D_y\in L$。特别对所有 $w_x\ge0$，
$$
\left(\sum_x w_x g(A+D_x)g(B+D_x)\right)^2
\le g(C)\sum_{x,y}w_xw_y g(D_x+D_y)g(C+D_x+D_y).
\tag{3}
$$
这是对 $\sum w_x \mathbf1_{H_x}$ 作 Cauchy–Schwarz。与一般 Ising 访问不同，$H_x$ 仅由若干列的线性张成空间决定，不需要给它指定一条几何路径。

## 圆自旋

用[双副本坐标](../embedding/gram.md)
$$
u=(X+X')/\sqrt2,\quad p=(Y+Y')/\sqrt2,\quad
v=(X-X')/\sqrt2,\quad q=(Y'-Y)/\sqrt2 .
$$
条件于各点四个绝对值 $m$，符号先验在逐点乘积为正的集合上均匀。确实 $\theta=\alpha-\delta$，$\theta'=\alpha+\delta$，两个新角可独立取 Haar，坐标阵为
$$
\begin{pmatrix}u&q\\p&v\end{pmatrix}
=\sqrt2(\cos\alpha,\sin\alpha)^{\mathsf T}(\cos\delta,\sin\delta).
$$
固定四个绝对值即固定两组正余弦的绝对值。四个等可能独立的正余弦符号映到偶符号组，每组恰两个原像。零坐标为零测集。条件后是前节的模型，单点空间为三维二元空间，边泛函为同色两端符号乘积，耦合为原 $J_{ij}$ 乘两端该色绝对值。记条件期望 $\langle\cdot\rangle_m$，$\mathbb E_m$ 取真正的 Gibbs 幅度边缘。

取
$$
A_{ab}=u_a p_b,\qquad B_{cd}=v_c q_d,\qquad
H_x=\sin(2\alpha_x)=u_xp_x+v_xq_x .
$$
此处 $H_x$ 改指实值标记，符号为 $\operatorname{sgn}(u_xp_x)=\operatorname{sgn}(v_xq_x)$，即前节的同一个 $D_x$ 字符。把非负幅度系数吸入 (3) 的权，先对每个 $a,b,c,d$ 用 (3)，再对 $m$ 和各外腿用 Cauchy–Schwarz。固定 $f\ge0$，写 $U,P,V,Q$ 为各坐标按 $f$ 的和，$A=UP$，$B=VQ$，得到
$$
\boxed{
\left(\sum_x w_x\mathbb E_m[a_x(m)b_x(m)]\right)^2
\le\frac{-\kappa_4(X_f)}{6}
\sum_{x,y}w_xw_y\mathbb E_m\left[
 d_{xy}(m)c_{xy}(m)\right],
}
\tag{4}
$$
其中
$$
a_x=\langle A H_x\rangle_m,\quad b_x=\langle B H_x\rangle_m,
\quad d_{xy}=\langle H_x H_y\rangle_m,\quad
c_{xy}=\langle AB H_xH_y\rangle_m.
$$
所有条件量非负，由字符展开即得。因 $UV=(X_f^2-X_f'^2)/2$，$PQ=(Y_f'^2-Y_f^2)/2$，再由旋转对称 $\mathbb E X_f^4=3\mathbb E X_f^2Y_f^2$，有 $\mathbb E AB=-\kappa_4(X_f)/6$。

令 $G_{xy}=\mathbb E(s_x\cdot s_y)$，$r_x=(Gf)_x$。独立副本给出
$$
\mathbb E_m a_x=\mathbb E_m b_x=r_x^2/4,\qquad
\mathbb E_m d_{xy}=G_{xy}^2/2 .
\tag{5}
$$
例如 $H_x=X_x Y'_x+X'_xY_x$，与 $A$ 展开后只保留两项，每项为两份分量二点的乘积除以二。标记使用跨副本的二次谐波，因此单响应中没有单份自旋双电荷的融合损失。

## 尚缺的比较

(4) 中没有把条件期望的乘积换成期望的乘积。特别地，在给定 $m$ 后 $A$ 和 $B$ 分别占用 $\cos\delta$ 与 $\sin\delta$ 方向。二者条件响应可能因幅度场不同而偏向不同区域。要从这里得到单泡的量级，需先控制 $\mathbb E_m a_x b_x$ 的下界，再估计加权的 $\mathbb E_m d_{xy} c_{xy}$，或直接控制两者的比值。只有 (5) 并不充分。

同一 (3) 对普通 Ising 成立。令 $A=\sigma_a$、$B=\sigma_b$、$D_x=\sigma_x$ 时，线性可达条件就是普通二流并图中 $a$ 到 $x$ 的连通。这时第二式的四点上界可由多余连通成分造成损失。要得到更强的有序二访比较需额外的删簇步骤，不能只靠 (1)。
