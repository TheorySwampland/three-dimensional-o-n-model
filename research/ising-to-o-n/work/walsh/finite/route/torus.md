# 单分量反射与双盖的二阶恒等式

记 $G$ 为有限无自环图，$s_x=(X_x,Y_x)$ 为单位圆自旋，$J_e\ge0$，纵场 $h_x\ge0$，指数为 $\sum_e J_e s_x\cdot s_y+\sum_x h_xX_x$。给每条边指定 $b_e\in\mathbb F_2$，在这条边的一个端点插入 $R^{b_e}$，其中 $R(X,Y)=(X,-Y)$。记反射与普通配分之比为 $\Theta_b(h)$。以 $b$ 为换页指标构造双盖 $\widetilde G_b$，两张上的场、边强度均从 $G$ 拉回，置

$$
Q_b(h)=\frac{Z_{\widetilde G_b}(h)}{Z_G(h)^2}.
$$

## 两次矩

有一个 $[0,1]$ 值随机变量 $p_b$，使

$$
Q_b(h)=\mathbb E p_b,\qquad
\Theta_b(h)^2=\mathbb E p_b^2,\qquad
\boxed{Q_b(h)\le\Theta_b(h)\le\sqrt{Q_b(h)}.} \tag{1}
$$

**证明。** 取两份角为 $\alpha+\delta,\alpha-\delta$，积 Haar 概率在这一满射同态下不变。无换页、无反射时，每对边的指数为 $2J_e\cos(\alpha_x-\alpha_y)\cos(\delta_x-\delta_y)$，每对纵场项为 $2h_x\cos\alpha_x\cos\delta_x$。按边次数 $m_e$、场次数 $t_x$ 展开，令

$$
I_{m,t}(b)=\int\prod_{e=xy}
   \cos(\alpha_x-(-1)^{b_e}\alpha_y)^{m_e}
          \prod_x\cos(\alpha_x)^{t_x}\,d\alpha.
$$

按[球面偶矩配对](../../../embedding/association/reflection.md)，每条闭圈的权为 $2$ 乘以其 $b$ 总和为零的指标。两条场腿之间的开路收缩为一，因 $R$ 固定纵向。于是 $0\le I_{m,t}(b)\le I_{m,t}(0)$。令

$$
\mathbb P(m,t)=\frac{I_{m,t}(0)^2}{Z_G(h)^2}
\prod_e\frac{(2J_e)^{m_e}}{m_e!}
\prod_x\frac{(2h_x)^{t_x}}{t_x!},
\qquad p_b=\frac{I_{m,t}(b)}{I_{m,t}(0)}
$$

并忽略分母为零的项。换页只反射差角 $\delta$，两份同插反射则同时反射 $\alpha,\delta$。两个积分分别为 $I_{m,t}(0)I_{m,t}(b)$ 与 $I_{m,t}(b)^2$。各展开绝对收敛，故得 (1)。若两张同时插反射 $c$ 且换页指标是 $b$，同一论证还给

$$
Q_b(h)\Theta_{\widetilde G_b,c}(h)=\mathbb E[p_c p_{b+c}], \tag{2}
$$

左边的 $c$ 按投影拉回。特别地 $Q_b\Theta_{\widetilde G_b,c}\le\Theta_c\Theta_{b+c}$。

## 单层事件和同调秩

原图单层的球面偶矩配对给 $\Theta_b(h)$ 等于每一闭圈 $b$ 总和为零的概率。它也等于在 $Y$ 投影的 FK 图中每一开放闭路 $b$ 总和为零的概率。确实，给定 $a_x=|X_x|$，两组符号为独立铁磁 Ising。第一组场是 $h_x a_x$，第二组零场、边强度为 $J_{xy}\sqrt{1-a_x^2}\sqrt{1-a_y^2}$。按[反射的符号展开](../../../embedding/association/reflection.md)即得。单层圈与投影 FK 的图律不同，(1) 中的 $p_b$ 又是双层共同次数下的条件概率。

给定 $a$，第二组的 FK 律随 $a$ 随机递减。$a$ 的边缘律满足 FKG 格条件，证明同[幅度分解](../../../ising-ii/mixing.md)，第一组加入 $h_x a_x$ 后，混合偏导的非负性仍由 Ising 两个 Griffiths 不等式给出。这也说明 $h$ 增加时 $a$ 的密度比随 $a$ 递增，故 $\Theta_b(h)$ 随 $h$ 单调增加。条件关联和对 $a$ 的单调性给出第二组 FK 边的无条件正关联。因此对任意 $b,c$，

$$
\Theta_{b+c}(h)\ge\Theta_b(h)\Theta_c(h).\tag{3}
$$

在 $d$ 维最近邻周期长方体上令 $h$ 为常数，耦合按方向平移不变。按 $S\subseteq\{1,\ldots,d\}$ 同时反射各选定方向的接缝，记比值为 $\Theta_S$。对非空 $S$ 有

$$
\prod_{j\in S}\Theta_{\{j\}}
\le\Theta_S\le\min_{j\in S}\Theta_{\{j\}}.\tag{4}
$$

第一式由 (3)。对 $j\in S$，沿 $j$ 向作层转移，将 $S\setminus\{j\}$ 的接缝反射放在层内。所得 $K$ 为正算子，因其为逐点卷积核与层内指数半权的夹乘，卷积核有非负 Fourier 系数。反射绕向 $j$ 相当于将 $\operatorname{Tr}K^{n_j}$ 换成 $\operatorname{Tr}K^{n_j}U_R$，其中 $U_R$ 是层上整体反射的酉算子。后者至多为前者。逐次去除各向即得第二式。

在等边各向同性立方体上记 $\theta=\Theta_{\{1\}}$。用单层配对圈的模二绕向量张成 $L\subseteq\mathbb F_2^d$，也可以改用所有投影 FK 开放闭路的模二绕向量。两种情形均有 $\Theta_S=\mathbb P(\mathbf1_S\in L^\perp)$，故

$$
\boxed{\quad\theta\le\mathbb P(\dim L<d)\le(2^d-1)\theta.\quad} \tag{5}
$$

对 FK 还能用正关联得 $\mathbb P(L=0)\ge\theta^d$。此处没有断言单层圈族的不同事件正关联。

## 热迹与纵场比较

若 $b$ 是沿周期长度 $n$ 的一道接缝，横截面固定，耦合和纵场在此方向平移不变，记正转移 $K_h$ 的热迹为 $H_h(n)=\log\operatorname{Tr}(K_h/\|K_h\|)^n$。由双盖将长度变成 $2n$ 得

$$
H_h(n)\le -\log Q_b(h)=2H_h(n)-H_h(2n)\le2H_h(n).
$$

合用 (1) 得

$$
\tfrac12H_h(n)\le -\log\Theta_b(h)\le 2H_h(n).\tag{6}
$$

因此零场的三维立方临界问题 $\inf_n\Pr(W_n=0)>0$，由[热迹等价定理](../../../ising-ii/winding.md)，等价于任一种 (5) 的秩亏概率一致正。此时 $n$ 只取二进尺度即可。

还有一个弱场转移。任意非负纵场 $h$ 下取上述 FK 开放闭路事件 $E_b$，写 $F=h\cdot X$，$M(h)=Z_G(h)/Z_G(0)$。给定自旋后 $Y$ 投影的开边机制不随 $h$ 变化，故 $\Theta_b(h)=\mathbb E_0[1_{E_b}e^{F}]/M(h)$。于是

$$
\Theta_b(h)^2\frac{M(h)^2}{M(2h)}
\le \Theta_b(0)\le \Theta_b(h).\tag{7}
$$

第一式用 Cauchy–Schwarz，第二式用单调性。更直接地，场 $h$ 下 FK 律相对零场的联合自旋与开边律的相对熵为 $h\cdot m(h)-\log M(h)$，其中 $m_x(h)=\langle X_x\rangle_h$。按 $E_b$ 的二元划分可得

$$
\Theta_b(h)\log(1/\Theta_b(0))\le h\cdot m(h)+\log 2.\tag{8}
$$

所以只要 $h\cdot m(h)$ 一致有界，$\Theta_b(h)$ 一致正就等价于 $\Theta_b(0)$ 一致正。可以取随体积变化的常场或非均匀场。式 (1)–(8) 均为有限图推导，尚未证明临界点下任一所需概率的一致下界。
