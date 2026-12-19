# 正场压强与稀疏的整数荷

这是一条检验三维 $XY$ 模型 $\beta_\chi=\beta_m$ 的途径。以下有限图恒等式、孤立荷下界及中间区间的必要条件可直接推出，末节所需的电阻增强尚未证明。与[给定两点端头](../infrared/sharpness/flow.md)不同，此处把一份正场和一份真空配对。一个图上有随机多个电荷，它们的协方差恰由正场横向核给出。

## 成对展开

有限自由盒中取最近邻边权 $\beta>0$、齐次纵向场 $0<h\le1$。$Z_h$ 是配分函数，$C$ 为零场单分量核，$T_h$ 为正场横向核，$m_i=\langle X_i\rangle_h$。置 $\Delta g_e=\langle s_x\cdot s_y\rangle_h-2C(x,y)$，其中 $e=\{x,y\}$。对边重数 $n$ 及顶点整数荷 $q$ 记

$$
A_q(n)=\int e^{\mathrm i q\cdot\theta}
\prod_{e=\{x,y\}}\cos^{n_e}(\theta_x-\theta_y)\,d\theta.
$$

$A_q$ 是给定重数逐条独立公平定向后的净出量为 $q$ 的概率。由双角变化 $(\theta,\theta')=(u-v,u+v)$，再展开 $e^{h\cos(u_i-v_i)}$，知

$$
\mathbb P(n,q)=\frac{A_q(n)^2}{Z_h Z_0}
\prod_e\frac{(2\beta)^{n_e}}{n_e!}
\prod_i I_{q_i}(h)
$$

是概率。所有被积项的展开在固定有限盒中绝对可和。条件于 $n,q$，在净出量 $q$ 的定向中取均匀分布，令 $j_e$ 为有向净流的条件均值。则 $\operatorname{div}j=q$，并有

$$
\beta\Delta g_e=\mathbb E\frac{j_e^2}{n_e},\qquad
\mathbb E q_i q_j=h m_i\mathbf1_{i=j}-h^2 T_h(i,j). \tag{1}
$$

仍约定 $0^2/0=0$。第一式由 $\cos(\nabla u_e-\nabla v_e)-\cos(\nabla u_e+\nabla v_e)=2\sin(\nabla u_e)\sin(\nabla v_e)$，配合 $n_e$ 标记即可。具体地，若 $n=k+\mathbf e$，$d_e=\delta_x-\delta_y$，则 $A_q(n)j_e/n_e=(A_{q-d_e}(k)-A_{q+d_e}(k))/2$，取参考方向时至多相差一个符号。代回平方并平移阶乘即得。第二式把每点场方向转角 $\varphi_i$，新旧配分函数之比等于 $\mathbb E e^{\mathrm i q\cdot\varphi}$。对角度求导即可。特别地，对于任意集合 $S$，正场 Ward 恒等式 $m_i=h\sum_j T_h(i,j)$ 给出

$$
\mathbb E\left(\sum_{i\in S} q_i\right)^2
=h^2\sum_{i\in S,j\notin S} T_h(i,j).
$$

这里有两个额外的概率解释。首先，$0\le\mathbb P(|q_i|\ge2)\le c h^2$。更精确地，

$$
\mathbb E q_i^2 \mathbf1_{\{|q_i|\ge2\}}\le \sum_{|k|\ge2}k^2 I_k(h)\le c h^2 .
$$

确实，先去掉 $i$ 的场，则原 $q_i=k$ 的权重至多为 $I_k(h)$ 乘去场配分函数，后者不超过 $Z_h$。第二，对 $i\ne j$，

$$
\begin{aligned}
\mathbb E q_i^2 q_j^2
&=\left\langle(hX_i-h^2Y_i^2)(hX_j-h^2Y_j^2)\right\rangle_h\\
&\le h^2\big(C(i,j)+m_i m_j\big)+3h^3. \tag{2}
\end{aligned}
$$

第一行取两点分别二次角度导数，第二行用[正场平行响应上界](response.md#正场与分离源)及单位自旋有界性。

## 孤立电荷

以下假设存在闭区间 $[a,b]\subset(\beta_\chi,\beta_m)$，$0<a<b$。由[临界区间的自由态估计](../infrared/sharpness/extension.md)有 $C(i,j)\le c/(1+|i-j|_\infty)$，且 $\chi=\infty$。记 $M=M_\beta(h)$ 为齐次场自由盒穷竭的中心磁化，单调性给 $m_i\le M$，而[横向核比较](transverse.md)给 $M^3\ge c h$，这些常数在 $[a,b]$ 上一致。

有常数 $\varepsilon,c_0,h_0>0$，使每个 $0<h<h_0$、$\beta\in[a,b]$，取

$$
L=\left\lfloor\varepsilon \min\{\sqrt{M/h},(hM)^{-1/3}\}\right\rfloor.
$$

在足够大的自由盒 $\Lambda$ 中，固定距外部足够深的点 $i$，有

$$
\mathbb P\big(|q_i|=1,\ q_j=0\ \text{对所有}\ 0<|i-j|_\infty\le 2L\big)\ \ge\ c_0 hM. \tag{3}
$$

要求的深度可依赖 $h,\beta$，先固定热力学参数再增长自由盒，因而不要求一致收敛率。

证明取深度使 $m_i\ge 3M/4$。由 (1) 及高电荷估计，$\mathbb P(|q_i|=1)\ge3hM/4-O(h^2)$。再由 (2)，同时有另一点带非零电荷的概率之和至多

$$
c\{h^2 L^2+h^2 M^2 L^3+h^3 L^3\}
\le c hM \left\{\varepsilon^2+
\varepsilon^3+\varepsilon^3 h/M^2\right\}.
$$

先取 $\varepsilon$ 足够小，再令 $h_0$ 小，因 $M^3\ge c h$ 即得 (3)。特别地 $L\gtrsim h^{-1/3}$。两种截断长度的较小值不能随意换成较大值。

## 压强预算

记 $\psi_\beta(h)=\lim_{\Lambda\uparrow\mathbb Z^3}(|\Lambda|h)^{-1}\log(Z_h/Z_0)$。由自由盒内部点的单调夹逼和有限体积导数积分，

$$
\psi_\beta(h)=\frac1h\int_0^h M_\beta(t)\,dt,\qquad
M_\beta(h)/2\le \psi_\beta(h)\le M_\beta(h).
$$

下界用 $M_\beta(t)/t$ 递减。令 $\Delta g(\beta,h)$ 为无限体积最近邻点积的正场增量。相同的夹逼对两种场的最近邻点积各自适用，故先对 $\beta$ 积分再取极限，有

$$
\psi_{\beta'}(h)-\psi_\beta(h)=
\int_\beta^{\beta'} \frac{3}{h}\Delta g(s,h)\,ds,\qquad
\mathcal E(\beta,h):=\lim_{\Lambda}\frac1{|\Lambda|}
\mathbb E\sum_e\frac{j_e^2}{n_e}=3\beta\Delta g(\beta,h).
$$

从而温度积分满足

$$
\int_a^b\frac{\mathcal E(\beta,h)}{h M_\beta(h)}\,d\log\beta
\ \le\ \log\frac{\psi_b(h)}{\psi_a(h)}
\ \le\ \tfrac13\log(1/h)+O(1). \tag{4}
$$

没有用到 $\beta$ 导数与热力学极限的逐点交换。

在 (3) 的孤立事件 $I_i$ 上，记 $\mathcal R_i$ 为从 $i$ 到 $|x-i|_\infty=L$ 外壳的电阻，电导为 $n_e$，只计盒 $B_L(i)$ 内边，外壳接成一个点。令 $A_{\Lambda,L}$ 为距盒外至少 $L+1$ 的点集，并置

$$
\overline{\mathcal R}(\beta,h)=
\liminf_{\Lambda\uparrow\mathbb Z^3}
\frac{\sum_{i\in A_{\Lambda,L}}\mathbb E[\mathbf1_{I_i}\,\mathcal R_i]}
     {\sum_{i\in A_{\Lambda,L}}\mathbb P(I_i)} .
$$

事件外取乘积为零。对每个样本，满足 $I_i$ 的中心互距大于 $2L$。每个相应的盒中 $j$ 在内部恰是一份由中心到外壳的单位流，取反号也无妨，故 Thomson 原理和不交性给 $\sum_i\mathbf1_{I_i}\mathcal R_i\le\sum_e j_e^2/n_e$。结合 (3)–(4)，得

$$
\int_a^b\overline{\mathcal R}(\beta,h)\,d\log\beta\ \le\
C\log(1/h).\tag{5}
$$

若某无界小场序列上，温区中一组正测度的 $\beta$ 都有 $\overline{\mathcal R}(\beta,h)/\log(1/h)\to\infty$，即由 Fatou 排除该区间。同一判据可以只给条件均流 $j$ 的能量作下界，甚至只保留各割上的代价 $\sum_{\ell<L}(\sum_{e\text{ 跨第 }\ell\text{ 割}} n_e\mathbf1_{j_e\ne0})^{-1}$。单纯知道三维图有大量孤立整数荷，仍不够推出超对数电阻。

## 混合泡图的另一判据

记 $B_h=\sum_x C(0,x)T_h(0,x)$。由 $T_h\le C$、$h\sum_x T_h(0,x)\le M$ 以及三维自由红外界，截到 $R=\lceil\sqrt{M/h}\rceil$ 得

$$
B_h\le C_1 R+C_2\,M/(hR)\lesssim \sqrt{M/h}.
$$

无限体积的横向核由总点积与平行二点分别取极限，行和界由有限体积 Ward 及 Fatou 即得。若能在候选区间内对某个 $0\le\gamma<2$ 一致证明

$$
\Delta g(\beta,h)\ \ge\ c\,
\frac{M^2}{(1+B_h)^\gamma}, \tag{6}
$$

则 (4) 左侧至少为常数乘 $(M/h)^{1-\gamma/2}\gtrsim h^{-(2-\gamma)/3}$，矛盾。甚至只须在正测度温度集上有这个估计。

这一步的障碍可从[逐步削弱](transverse.md)看到。原图上 $\log Z(h)-\log Z(0)$ 对一条边的导数就是 $\Delta g_e$，但沿一条开路弱化若干格点后，需要的是该弱化图上的正场增量。双副本展开对未归一化的 $\Delta g_e Z_h Z_0$ 给出正系数，能转移有限个固定削弱，直接推广到整条路径可能损失两份配分比。这里没有把 (6) 当作已知。
