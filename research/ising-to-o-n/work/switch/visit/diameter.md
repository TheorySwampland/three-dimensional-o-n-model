# 递增 Lipschitz 读数的分位间距

[交叉响应](transverse.md)还给出一个只关乎带噪振幅边缘律的必要条件。此处不要求谱隙、二阶矩一致上界或分离区域的联合密度界。只检验递增的 $1$-Lipschitz 读数的固定分位间距。为免单点的方差归一歧义，以下沿用前页的 $X_f$ 实方差为一，$q_i=\cos 2\theta_i$，$H=\sum w_i q_i$ 方差为一，$\sum w_i^2/d_i=1$。

## 有限图不等式

对概率律 $\pi$ 定义 $\mathcal D_p^+(\pi)$ 为下述 $b-a$ 的上确界。取任一坐标递增、欧氏距离下 $1$-Lipschitz 的实函数 $g$ 与两个实数 $a\le b$，要求
$$
\pi\{g\le a\}\ge p,\qquad \pi\{g\ge b\}\ge p .
$$

令 $O_T=(\sqrt{Td_i}\,q_i+Z_i)_{i\in I}$，记其分布为 $\pi_T$。写 $F=X_f^2$，$D=3-\mathbb EF^2$，$v=\operatorname{Var}(\mathbb E[F\mid q_I])$，$L=\mathbb E[FH]$。固定 $0<\ell\le1$。若 $L\ge\ell$，则有只依赖 $\ell$ 的 $p,c>0$，对任何 $T>0$ 有
$$
\boxed{\quad
 D\big(1+\log_+(v/D)\big)\ \ge \frac{cT}{1+\mathcal D_p^+(\pi_T)^2}.
 \quad} \tag{1}
$$
左端在 $D=0$ 时取零。特别地，假设 $D\to0$，则对任一固定 $T>0$，该分位间距至少按 $[D(1+\log(2/D))]^{-1/2}$ 的量级发散。

**证明。** 取 $t=C D(1+\log_+(v/D))$，$C=C(\ell)$ 足够大。若 $t>T/2$ 直接成立。否则由[交叉式 (1)](transverse.md#交叉响应)，
$$
\operatorname{Cov}(\mathbb E[F\mid O_t],H)\ge3\ell/4.
$$
若 $D=0$，可取任意充分小的正 $t$。这里 $\widehat H$ 为奇函数，故将 $A$ 换成 $F$ 不改变该协方差。取 $K=K(\ell)$ 足够大，有
$$
\|F-\min(F,K)\|_2\le\ell/4 .
$$
事实上实分量的 Wick 矩上界给 $\mathbb E F^3\le15$，故取 $K\ge240/\ell^2$ 即可。用磁多项式的[有向开迹配对](mixed.md)也可得到所需的统一六阶矩。此处为保持关于 $q$ 的单调性，取
$$
F_0=\min\{\mathbb E[F\mid q],K\}.
$$
条件 Jensen 保证同样的截断误差界，即 $\|\mathbb E[F\mid q]-F_0\|_2\le\ell/4$。$U(y)=\mathbb E[F_0\mid O_t=y]$ 取值在 $[0,K]$，且由后验 FKG 逐坐标递增。因此
$$
\operatorname{Cov}(U(O_t),H)\ge\ell/2.
$$

用与全部原变量独立的标准高斯 $Z'$ 耦合两个强度，令
$$
O_t=\sqrt{t/T}\,O_T+\sqrt{1-t/T}\,Z',\qquad
g(y)=\mathbb E_{Z'}U(\sqrt{t/T}\,y+\sqrt{1-t/T}\,Z').
$$
则 $g$ 递增，$0\le g\le K$。因为 $Z'$ 与 $(H,O_T)$ 独立，有
$$
\operatorname{Cov}(g(O_T),H)\ge\ell/2,\qquad
\operatorname{Var}(g(O_T))\ge\ell^2/4 .
$$
对任意单位方向沿 $Z'$ 作高斯分部积分，得 $\operatorname{Lip}(g)\le K\sqrt{t/(T-t)}$。取 $g(O_T)$ 的中位数 $m$，则 $\mathbb E(g-m)^2\ge\ell^2/4$。由于 $|g-m|\le K$，至少一侧的偏差不小于 $\ell/4$ 的概率至少是 $p=3\ell^2/(32K^2)$。另一侧到中位数已有概率 $1/2$。以 Lipschitz 上界归一化 $g$，得到
$$
\mathcal D_p^+(\pi_T)\ge \frac{\ell}{4K}\sqrt{\frac{T-t}{t}}.
$$
这就给出 (1)。当 $D=0$ 时可令 $t\downarrow0$，与固定有限维分布的有限分位间距矛盾。

## 初始振幅上的形式

对 $S=(\sqrt{d_i}q_i)_{i\in I}$，记分布为 $\pi$。可在上式的耦合中直接取
$$
g_0(y)=\mathbb E_Z U(\sqrt t\,y+Z).
$$
它仍满足同样的协方差及分位条件，且 $\operatorname{Lip}(g_0)\le K\sqrt t$。因此还得到
$$
 D(1+\log_+(v/D))\ge \frac{c}{\mathcal D_p^+(\pi)^2}.\tag{2}
$$
用带噪声的版本可避免某些纯局部的几何障碍。由独立高斯 Poincaré 不等式，给定 $S$ 后任意 $1$-Lipschitz 读数 $g(O_T)$ 的方差至多一，故
$$
\mathcal D_p^+(\pi_T)\le 2\sqrt{2/p}+\sqrt T\,\mathcal D_{p/2}^+(\pi).
$$
证明是以条件均值替代 $g$，两端各留 $\sqrt{2/p}$ 的余量，再用条件均值关于 $S$ 递增且 Lipschitz 常数至多 $\sqrt T$。反向不需使用。

## 三维块上的条件

例如取 $I$ 为立方体，点数为 $n$，$\chi=n^{-1}\operatorname{Var}(\sum_{i\in I}q_i)$，$w_i=1/\sqrt{n\chi}$，$d_i=1/\chi$。在 $L$ 有正下界的序列，以下任一项都足以推出同窗四阶间隙。

* 对某固定 $T>0$，$Z+\sqrt{T/\chi}\,q_I$ 的全部坐标递增 $1$-Lipschitz 读数在减去其中位数后形成紧族。
* 在同一带噪分布下，任意两列概率均有正下界的下集与上集之间的欧氏距离一致有界。

两项等价。一个方向取水平集，另一个方向取到下集的距离，后者递增，因为把任一点逐坐标压到较小上界只会向下集移动。

若 $\chi$ 与振幅协方差矩阵的算子范数可比，则同一带噪输入的所有单位线性读数已有一致方差上界。并且在三维平移混合自由态上，任意两个分隔子块上的读数仍满足[最大相关上界](../../continuity/maximal.md)，常数与 $T$、$d$ 无关。事实上，给定原自旋后两边噪声独立，先将读数分别对本块噪声作条件平均，再用方差压缩即可。

最大相关控制两个互离区域各自的函数。这里所需的分位控制涉及一个可同时读完整块的函数。本页未从前一种估计推出后一种估计。对 $L\to0$ 的列，(1) 中的常数也不再一致，仍需其他机制。

## 只检验与一个线性方向的协方差

令 $U=H$ 或 $A=(X_f^2-Y_f^2)/2$。这两个量均已中心化。定义
$$
\mathcal W_U(T)=\sup\{\mathbb E[U g(O_T)]\colon
 g\text{ 逐坐标递增},\ \operatorname{Lip}(g)\le1\}.
$$
该量只比较有符号测度 $\mathbb E[U\,\mathbf 1_{O_T\in\cdot}]$ 的正负部分。给这两部分任一质量相同的运输方案 $\gamma(dx,dy)$，有
$$
\mathcal W_U(T)\le\int\|(x-y)_+\|_2\,d\gamma(x,y),
$$
其中 $x$ 对应正部分。因 $g(x)-g(y)\le g(x\vee y)-g(y)$，上界只收取逐坐标正向的位移。

**加强。** 在 (1) 的同一条件下，分别对 $U=H,A$ 有
$$
D(1+\log_+(v/D))\ge
\frac{c(\ell) T}{1+\mathcal W_U(T)^2}.
\tag{3}
$$

证明中将截断提高为 $\|\mathbb E[F\mid q]-F_0\|_2\le\ell^2/8$。上面的 $g$ 仍满足 $\mathbb E[H g(O_T)]\ge\ell/2$。另一方面，$\widehat A$ 为关于观测同时反号的奇函数，$\widehat F$ 的奇部恰是 $\widehat A$。因此
$$
\mathbb E[A g(O_T)]
\ge\mathbb E[\widehat A(O_t)^2]-\ell^2/8
\ge V(t)^2-\ell^2/8\ge 7\ell^2/16 .
$$
这里用 $\mathbb E H^2=1$，$\mathbb E A^2\le1$ 和 $V(t)\ge3\ell/4$。同一 Lipschitz 归一化即证 (3)。所以一个与 $H$、$A$ 都渐近无关的非集中方向不会妨碍这条检验。

若使用前页的 $b_i^U=\mathbb E[s_i U_\perp\mid O_T]$，全局旋转分部积分还给出
$$
\mathcal W_U(T)
\le \sqrt T\,\mathbb E\sqrt{\sum_i d_i (b_i^U)^2}.
\tag{4}
$$
事实上 $\mathbb E[U g(O_T)]=\sqrt T\sum_i\sqrt{d_i}\,\mathbb E[b_i^U\partial_i g(O_T)]$，用逐样本 Cauchy–Schwarz 即得。对 Lipschitz 函数先作独立高斯平滑，保留单调性与 Lipschitz 界，再以线性增长的可积控制取极限。只需横向向量欧氏范数的**一次绝对矩**有界。将向量先条件于完整 $q$，用 Jensen 还可改成
$$
\begin{aligned}
\mathcal W_H(T)&\le 4\sqrt T\,\mathbb E\sqrt{\sum_i d_i
\left(\sum_j w_j T_{ij}T'_{ij}\right)^2},\\
\mathcal W_A(T)&\le 2\sqrt T\,\mathbb E\sqrt{\sum_i d_i
\left((Tf)_i(T'f)_i\right)^2}.
\end{aligned}
$$
沿用前页 $T_{ij},T'_{ij}$ 的条件二点记号，标量 $T$ 仍是观测强度。这比先求向量平方范数的期望再开方更允许少量大值。两种窗口中任意一种满足 (4) 右边一致有界即够，尚未在临界 XY 模型证明这一点。

## 可逐点删去一批观测

(4) 中横向量的再条件化可以对各个 $i$ 选不同的邻域。对每个 $i$ 任选 $B_i\subset I$ 满足 $T\sum_{j\in B_i}d_j\le C_0$，不要求这些集合互不相交。令
$$
b_i^{U,-}=\mathbb E[s_i U_\perp\mid (O_{T,j})_{j\in I\setminus B_i}].
$$
则
$$
\mathbb E[(b_i^U)^2]\le e^{4 C_0}\,\mathbb E[(b_i^{U,-})^2],\qquad
\mathcal W_U(T)^2\le T e^{4 C_0}\sum_i d_i\mathbb E[(b_i^{U,-})^2].\tag{5}
$$
证明时固定保留的观测。令 $B=\mathbb E[s_i U_\perp\mid q]\ge0$，$b$ 为它在当前条件下的平均。若 $b=0$ 则新旧读数皆为零。否则，删去的一组观测在原条件律和用 $B/b$ 加权后的条件律下，各是若干单位协方差高斯的混合，均值均在半径 $\sqrt{C_0}$ 的球内。写二者密度为 $p,p_*$，添回观测后 $b_i^U=b p_*/p$。给定两个均值 $x,y$，相应高斯密度满足 $\int p_x^2/p_y=e^{\|x-y\|^2}\le e^{4C_0}$。再对两个混合分布独立积分，以 $(a,b)\mapsto a^2/b$ 的凸性即得第一式。第二式用 (4)。

例如同窗均匀权的 $d_i=1/\chi$ 允许对每个 $i$ 分别删除 $O(\chi)$ 个位置而仅付常数代价。也可进一步把 $b_i^{U,-}$ 换成给定 $I\setminus B_i$ 上无噪声振幅的同一条件期望，右端只会增大。若 $U=A$ 且磁窗与剩下的记录都在距 $i$ 至少 $r$ 的某一坐标半空间内，可再先给定该半空间的全体自旋。反射 Cauchy–Schwarz 给 $\|\mathbb E[s_i\mid\text{该半空间}]\|_2^2\le K(2r e_1)/2$，其中 $K(x)=\mathbb E z_0^2\bar z_x^2$，取距点 $r$ 的过点格面及相应坐标方向。半空间包含磁窗，故对任意 $p>1$，
$$
\mathbb E[(b_i^{A,-})^2]
\le \|A_\perp\|_{2p}^2 (K(2r e_1)/2)^{1-1/p}.
$$
这里用条件 Jensen、Hölder 及 $|s_i|\le1$。这一步限于半空间几何，不能把留在一个小球外的任意记录直接换成单一半空间。

分隔最大相关与紧性之间的逻辑区别见[隐藏方块例子](cloud.md)。该例还表明，检验与给定方向的协方差可以避开某些不相关的几何退化。

## 斜轴上的双簇割

这里给 (3) 一个不使用后验矩的几何上界。旋转实坐标，写
$$
P_i=(X_i+Y_i)/\sqrt2,\quad R_i=(X_i-Y_i)/\sqrt2,
\qquad u_i=P_i^2.
$$
于是 $q_i=2P_i R_i$，$A=2P_f R_f$。给定 $u$，两组符号为独立零场铁磁 Ising，在各自系统抽自由 FK 簇。构造二分图，第一组簇为左点，第二组簇为右点，点 $i$ 所在两簇记为 $C_i,D_i$。对 $i\in I$ 加边 $(C_i,D_i)$，容量 $4 d_i u_i(1-u_i)$。其余簇也保留为顶点。给定振幅和划分，左右簇符号 $\xi_C,\eta_D$ 独立公正。对 $U=A,H$ 有
$$
U=\sum_{C,D}a^U_{CD}\xi_C\eta_D,
$$
$$
a^A_{CD}=2\left(\sum_{i\in C} f_i\sqrt{u_i}\right)
\left(\sum_{j\in D} f_j\sqrt{1-u_j}\right),\qquad
a^H_{CD}=2\sum_{i\in I\cap C\cap D} w_i\sqrt{u_i(1-u_i)}.
$$

对任一顶点子集 $S$，写 $k_S$ 为其割容量。逐样本将系数矩阵任意分解为
$$
a^U=\sum_S a^S,\quad a^S_{CD}=0\quad\text{若 $C,D$ 在割的同一侧}.
$$
这里选择只用 $u$ 和划分。则
$$
\boxed{\qquad
\mathcal W_U(T)\le\sqrt T\,\mathbb E\inf_{(a^S)}\sum_S
\sqrt{k_S}\,\|a^S\|_{\mathrm F}.
\qquad}\tag{6}
$$
给定 $u$ 和划分，翻转 $S$ 内全部符号保律，且 $U_S=\sum a^S_{CD}\xi_C\eta_D$ 变号。使用同一噪声时观测位移恰为 $2\sqrt{Tk_S}$。用翻转前后两个期望的平均，任何 $1$-Lipschitz 的 $g$ 都满足
$$
|\mathbb E[U_S g(O_T)\mid u,\text{划分}]|
\le\sqrt{Tk_S}\,\mathbb E[|U_S|\mid u,\text{划分}]
\le\sqrt{Tk_S}\,\|a^S\|_{\mathrm F}.
$$
最后一步用了不同左右簇对的符号积正交。先对 $S$ 求和、逐样本取下确界再平均即证 (6)。下确界可测，因为可将各系数的拆分比例限于有理数后取稠密极限，零系数条目无需拆分。

特别地，每个 $(C,D)$ 可独立选其最小割，选到同一个割的所有系数只付平方和开方。仅保留逐项上界也给
$$
\mathcal W_U(T)\le \sqrt T\,\mathbb E\sum_{C,D} a^U_{CD}\sqrt{\min_{S\text{ 分开 }C,D} k_S}.
$$
该几何上界同样适用于[双份 Ising 重叠](ising.md#运输形式与双簇割)。本页没有证明这些随机割的期望满足临界尺度的一致界。

**割代价的下限。** 令 $e_{CD}$ 为 $C,D$ 间所有边的容量之和。矩阵 $L_{CD}=\sqrt{e_{CD}}$ 在任一割的支撑上均有平方和 $k_S$。因此
$$
\inf_{(a^S)}\sum_S\sqrt{k_S}\|a^S\|_{\mathrm F}
\ge\sum_{CD}a^U_{CD}\sqrt{e_{CD}}.
$$
特别是 $U=H$ 时，右端至少 $\sum_i 4w_i\sqrt{d_i}\,u_i(1-u_i)$，其平均是 $\sum_i w_i\sqrt{d_i}/2$。对均匀窗这个下限为 $\sqrt n/(2\chi)$。故若 $\chi=o(\sqrt n)$，即使允许上述全部拆分，逐样本翻转割也不能直接证出 $H$ 方向的一致上界。相同障碍适用于双 Ising 的 $H$，系数 $1/2$ 换成一。这一计算不约束先把随机划分平均后再运输的最优代价。
