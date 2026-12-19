# 重叠场的有符号环表示与条件 Lee–Yang 定理

以下在任意有限无自环铁磁 XY 图、零外场、自由边界下成立。定向数采用[双副本记号](../switch/identity.md)。结论包括全阶条件 Lee–Yang 性、固定图的四点负累积量公式和两个重叠场之间的混合恒等式。它们不能直接给出未经条件化的重叠场的 Lee–Yang 性。

## 两个重叠场

取原模型独立副本 $z=e^{i\theta},z'=e^{i\theta'}$，定义
$$
O_x=\cos(\theta_x-\theta'_x),\qquad
P_x=\cos(\theta_x+\theta'_x).
$$
如[开迹构造](../ising-i/trace.md)取 $\theta=\alpha+\delta,\theta'=\alpha-\delta$，于是 $O_x=\cos 2\delta_x,P_x=\cos 2\alpha_x$。对边重数 $m$，$N_q(m)$ 为带编号副本的净流 $q$ 定向数。定义总图概率
$$
\nu(m)=Z^{-2}\prod_e\frac{(J_e/2)^{m_e}}{m_e!}\,N_0(m)^2.
$$
其中 $Z$ 是原模型配分函数。只考虑 $N_0>0$ 的偶图。给定 $m$ 后可构造条件独立同分布的两个实场，使其无条件联合律等于 $(O,P)$。这句话涉及辅助空间上的表示，不是说角积分中逐项出现的 $\prod_e\cos^{m_e}\nabla_e\delta$ 一定是非负密度。

先定义单层归一化泛函
$$
\mathcal L_m(F)=\frac{2^{\sum m_e}}{N_0(m)}
\int F(\delta)\prod_{xy}\cos^{m_{xy}}(\delta_x-\delta_y)\prod_x\frac{d\delta_x}{2\pi}.
$$
则 $\mathcal L_m(e^{iq\cdot\delta})=N_q(m)/N_0(m)$。在原双角作用量 $2\sum J_{xy}\cos\nabla_{xy}\alpha\cos\nabla_{xy}\delta$ 逐边展开即可得到 $\mathbb E[F(O)H(P)]=\mathbb E_\nu[\mathcal L_m(F(\cos2\delta))\mathcal L_m(H(\cos2\delta))]$。奇度图因同时平移某一角 $\pi$ 消失。以下证明限制到实重叠场时 $\mathcal L_m$ 确为概率。

## 有符号环

记 $2d_x$ 为 $m$ 在 $x$ 的度。对所有半边逐点无向配对，按 $2^{\#\text{闭圈}}$ 归一化取样。每个圈独立取公平符号 $\sigma_\ell$。在每个点 $x$ 对 $d_x$ 个配对段及两份余量取独立的
$$
(L_{x,1},\ldots,L_{x,d_x},A_x^+,A_x^-)
\sim\operatorname{Dirichlet}(1,\ldots,1,1/2,1/2).
$$
若第 $j$ 个段属于闭圈 $\ell(x,j)$，则
$$
O_x\ \overset{\rm law}=\ \sum_{j=1}^{d_x} L_{x,j}\sigma_{\ell(x,j)}+A_x^+-A_x^-.
\tag{1}
$$

证明时把每条边的余弦写成两实分量点积并展开。每个颜色在各点须有偶数个半边。若在 $x$ 分别有 $2p,2q$ 个，单点积分为
$$
\int\cos^{2p}\delta\sin^{2q}\delta\,\frac{d\delta}{2\pi}
=\frac{(2p-1)!!(2q-1)!!}{2^{p+q}(p+q)!}.
$$
分子正是同色配对数，分母与颜色无关。每个无色闭圈可独立选择两种颜色。再插入 $\cos 2\delta_x$ 的函数时，$\cos^2\delta_x$ 的条件律成为 $\operatorname{Beta}(p+1/2,q+1/2)$。由 Dirichlet 合并分量性质，这就是所有正圈段的 $L_{x,j}$ 连同 $A_x^+$ 的和。结论成立，余量差也可再分解成绝对值乘独立公平符号。条件在 $m$ 上重复两次整个构造即可得到 $O,P$。

## 多元稳定性

对任意一组复数 $h_x^+,h_x^-$，置
$$
\mathcal Z_m(h^+,h^-)=\mathcal L_m\exp\left[\sum_x(h_x^+e^{2i\delta_x}+h_x^-e^{-2i\delta_x})\right].
$$
若所有变量实部严格为正，则 $\mathcal Z_m\ne0$。事实上，写
$$
B_m(u)=\prod_{xy}(u_x+u_y)^{m_{xy}}.
$$
由 $\cos(\delta_x-\delta_y)=(e^{2i\delta_x}+e^{2i\delta_y})/(2e^{i(\delta_x+\delta_y)})$，
$$
N_0(m)\mathcal Z_m
=[u^d]B_m(u)\exp\left[\sum_x(h_x^+u_x+h_x^-/u_x)\right].
$$
系数按 Laurent 级数理解。先把右侧换成多项式的系数
$$
[u^{d+n\mathbf1}]B_m(u)
\prod_x(1+h_x^+u_x/n)^n(u_x+h_x^-/n)^n.
$$
所有 $u,h^+,h^-$ 实部为正时，多项式的各因子均不等于零。特别是两个右半平面数相乘不能为负实数。逐变量求导和令 $u_x=0$ 保持这种稳定性或产生恒零函数，理由分别是单变量对数导数的实部为正及 Hurwitz 定理，亦见[单点谱证明](../lee/response.md)。常数项 $N_0(m)>0$ 排除恒零。由单位多圆周上的一致收敛，系数在外场紧集上一致趋向目标函数，再用 Hurwitz 即得结论。

因此对 $w\ge0$，$O_w=\sum_xw_x O_x$ 的条件矩母函数 $\mathcal Z_m(tw/2,tw/2)$ 只有纯虚零点。允许零权时先以正权逼近。它是实偶函数，因为全部 $\delta$ 同时平移 $\pi/2$ 会翻转重叠。上述多项式限制到同一直线后也为实偶多项式，故配对相反零点并用 $1+s\le e^s$ 后取极限得到
$$
\mathbb E[e^{t O_w}\mid m]\le e^{t^2 V_m/2},
\qquad V_m=\mathbb E[O_w^2\mid m]
=\frac12\sum_{x,y}w_xw_y\frac{N_{2x-2y}(m)}{N_0(m)}.
\tag{2}
$$
公式包括 $x=y$。这里没有对带符号的任意角函数主张概率正性。

## 四点的图内切换

用 $a,b,c,d$ 表示四条带标签外腿。把 $q_i$ 依次记作 $a+b-c-d,a+c-b-d,a+d-b-c$，配对为 $ab|cd,ac|bd,ad|bc$。对边副本集合 $S$，记 $n_i(S)=N_{q_i}(S)$，$W_i(S)=(n_j(S)+n_k(S)-n_i(S))/2\ge0$，其中 $\{i,j,k\}=\{1,2,3\}$。非负性由[定向配对](../switch/identity.md)给出。下式的 $S\sqcup T=m$ 表示带标号边的有序拆分。以 $\kappa_4^m$ 表示条件联合累积量，有

$$
-8N_0(m)^2\kappa_4^m(O_a,O_b,O_c,O_d)
=2\sum_{S\sqcup T=m}\ \sum_{i\ne j}W_i(S)W_j(T).
\tag{3}
$$

证明如下。对同图两套定向，把方向相同和相反的边分开，净荷取半和与半差，即得
$$
N_0(m)N_{2q_i}(m)=\sum_{S\sqcup T=m} n_i(S)n_i(T),\qquad
N_{2a-2b}(m)N_{2c-2d}(m)=\sum_{S\sqcup T=m} n_2(S)n_3(T).
$$
其余配对依次轮换。四点矩是 $\sum_iN_{2q_i}/(8N_0)$。代入累积量，交换 $S,T$ 对称化，再代 $n_i=W_j+W_k$ 即为 (3)。同址标签无需拆成不同格点。

## 共享总图与四阶波动

令 $D_\ell=\sum_{x,j:\ell(x,j)=\ell}w_x L_{x,j}$，并把每个点的 $w_x|A_x^+-A_x^-|$ 作为一项独立补充到 $D$ 列表中。记 $R=\sum D_\ell^2$，$T=\sum D_\ell^4$。由独立符号求和与两次条件独立的构造，
$$
\begin{aligned}
V_m&=\mathbb E[R\mid m],\\
\mathbb E O_w^4&=3\mathbb E R^2-2\mathbb E T,\\
\mathbb E O_w^2 P_w^2&=\mathbb E V_m^2,\\
\mathbb E T&=\tfrac12(3\mathbb E O_w^2 P_w^2-\mathbb E O_w^4)
+\tfrac32\mathbb E\operatorname{Var}(R\mid m).
\end{aligned}
\tag{4}
$$
设 $H_i=\mathbb E e^{i q_i\cdot\theta}$ 是原模型复四点函数，则
$$
\mathbb E O_w^4=\frac38\sum_{a,b,c,d}w_aw_bw_cw_d H_1^2,\qquad
\mathbb E O_w^2P_w^2=\frac14\sum_{a,b,c,d}w_aw_bw_cw_d H_2H_3.
$$
由原双副本分开旋转，第一式只留两正两负外腿，第二式在 $O,P$ 中各留一正一负即可。若将各 $H_i$ 换成同协方差复高斯的两项 Wick 和，(4) 最后一行的首项为 $3\operatorname{tr}((\sqrt w G\sqrt w)^4)/4$。这只是对标的代数读数，需要另证相关四点平方和的极限，不能仅由分布弱收敛代入。

(2) 对[重叠极点判据](overlap.md)给出新的充分条件。只要 $\mathbb E_\nu\exp(\lambda_*^2 V_m/(2b^2))$ 统一有界，便能控制极点处的压力。已知 $\mathbb E V_m=2b^2$，而 (4) 和复 Wick 界给 $\mathbb E V_m^2\le4(\mathbb E V_m)^2$。前两阶矩不能推出上述指数矩。特别地，
$$
\kappa_4(O_w)=\mathbb E\kappa_4^m(O_w)+3\operatorname{Var}(V_m).
$$
即使图内的四阶量由 (3) 逐项非正，混合后仍须处理方差。这里没有证明三维临界图上这个最后的控制。
