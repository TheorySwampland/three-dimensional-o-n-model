# 从高通二次型的方差排除高斯性

本页使用自旋长度恒等式的一个机制。把每个大盒分为固定个小盒。若**各点值减去其所在小盒平均的平方和**满足带常数的高斯方差上界，且二点平方核在缩放后不会集中于小尺度，则小盒自旋和不可能同时趋于高斯。这里允许常数大于一，不需四阶核在任意二次张量空间上半正定。

以下证明三个结果。有限盒判据是无条件代数式；无限格点结论用了明确列出的额外假设；有符号二次型上界在任意自由树上可证，甚至无须指定盒分割。尚未在三维临界 XY 格点证明该方差上界。

## 有限盒判据

令 $s_x$ 为 $N$ 分量单位向量，联合律对全局 $O(N)$ 不变。先限任意有限指标集 $D$。记
$$
G_{xy}=\mathbb E(s_x\cdot s_y),\qquad
Q(U)=\sum_{x,y\in D} U_{xy} s_x\cdot s_y,\qquad
\mathcal B(U)=\operatorname{tr}(U G U G)
$$
其中 $U$ 是实对称矩阵。相应的 $N$ 个独立实高斯场分量协方差各为 $G/N$，由 Wick 公式，其 $Q(U)$ 的方差是 $2\mathcal B(U)/N$。定义
$$
\mathcal K(U)=\frac{2}{N}\mathcal B(U)-\operatorname{Var} Q(U).
$$

取任意不交非空块覆盖 $D$，$P$ 为块内常数的正交投影，即每块 $B$ 内 $P_{xy}=1/|B|$，块间零。令 $D_0=I-P$。因 $Q(I)=|D|$，有
$$
Q(D_0)=\sum_{B}\sum_{x\in B}\left|s_x-|B|^{-1}\sum_{y\in B}s_y\right|^2,
\qquad
\mathcal K(P)=\frac{2}{N}\|PGP\|_{\mathrm F}^2-\operatorname{Var}Q(D_0).
\tag{1}
$$
$\|\cdot\|_{\mathrm F}$ 表示 Frobenius 范数。故若
$$
\operatorname{Var}Q(D_0)\le C\mathcal B(D_0),
\tag{2}
$$
则
$$
\mathcal K(P)\ge \frac{2}{N}\|PGP\|_{\mathrm F}^2-
 C\|G-PGP\|_{\mathrm F}^2.
\tag{3}
$$
用到 $\mathcal B(D_0)=\|D_0G D_0\|_{\mathrm F}^2\le\|G-PGP\|_{\mathrm F}^2$。式 (2) 只需对选定的块高通矩阵成立。它是一个方差型 Hanson–Wright 条件，在此不主张相应的尾概率估计。

对 XY 取 $z_x=e^{i\theta_x}$，令
$$
J(xu;yv)=\tfrac12\left[G_{xy}G_{uv}+G_{xv}G_{uy}
 -\mathbb E z_x z_u\bar z_y\bar z_v\right].
$$
则
$$
\mathcal K(U)=2\sum_{x,y,u,v} U_{xy}U_{uv} J(xu;yv).
\tag{4}
$$
这是将 $Q(U)=\sum U_{xy} z_x\bar z_y$ 展开的结果。铁磁零场自由 XY 上的 $J$ 逐项非负，由[双副本计数](../switch/identity.md)或[匹配表示](../sector/matching.md)成立。设 $m$ 为最小块基数，$F=\sum_{x\in D}s_x^1$，$V=\sum_{x,y\in D}G_{xy}$。利用 $mP_{xy}\le1$、(4) 和旋转不变性有
$$
-\kappa_4(F)
=\frac38\mathcal K(\mathbf1\mathbf1^{\mathsf T})
\ge\frac38 m^2 \mathcal K(P),
\qquad
\frac{-\kappa_4(F)}{\operatorname{Var}(F)^2}\ge\frac{3m^2}{2V^2}\mathcal K(P).
\tag{5}
$$
在 Ising 中 $\mathcal K(U)$ 直接是以 $U_{xy}U_{uv}$ 加权的负四阶累积量，逐项非负由 Lebowitz 不等式给出。(5) 的末式系数改为 $m^2/V^2$。这些系数不依赖块尺度。

## 临界自由态上的充分输入

采用[两尺度估计](../infrared/scale.md)的记号，$D=\{1,\ldots,R\}^3$，$X_R=\sum_{|x|_\infty\le R}G_{0x}$，$A_R=X_R/R^3$。假设对于所考察的一列 $R\to\infty$，
$$
\lim_{\delta\downarrow0}\limsup_R
\frac{\sum_{|x|_\infty\le \delta R}G_{0x}^2}{R^3 A_R^2}=0.
\tag{6}
$$
若 $X_s/X_R\le C(s/R)^{3/2+\eta}$ 对该列 $1\le s\le R$ 成立，$\eta>0$，则 (6) 成立。确实半径 $s$ 的二进壳上平方和至多 $C X_s^2/s^3$，按壳几何求和即可。全尺度平方泡图界可通过末壳正比例转化为这种严格下比界，见[两尺度估计末节](../infrared/scale.md#平方泡图接口)。

给定整数 $k$，把每边分成 $k$ 个长度相差不超过一的相邻区间，从而得到 $k^3$ 块，投影记 $P_{R,k}$。则 (6) 与二点函数逐坐标单调性蕴含
$$
\lim_{k\to\infty}\limsup_R
\frac{\|G-P_{R,k} G P_{R,k}\|_{\mathrm F}^2}{X_R^2}=0.
\tag{7}
$$
证明把 $G$ 截断到高度 $M A_R$。由轴向上界 $G(x)\le C X_{|x|_\infty}/|x|_\infty^3$，选 $M=C\delta^{-3}$ 即使改动全部位于距离 $\delta R$ 内。平方误差除以 $X_R^2$ 受 (6) 控制，正交投影不会增加此误差。截断后的核 $K$ 非负，沿六个自变量的每条坐标线均先递增再递减，单线总变差至多 $2M A_R$。一次区间平均的 $L^1$ 误差至多区间最大长度乘单线总变差，依次平均六个坐标并用 $L^1$ 收缩，得总误差至多 $12 R^5\lceil R/k\rceil M A_R$。乘逐点差的上界 $M A_R$，即得归一平方误差 $O(M^2/k)$。依次令 $k\to\infty$ 再令 $\delta\to0$ 即证。

此外 $cR^3 X_R\le V\le R^3 X_R$，由位移交叠和 $X_R\lesssim X_{\lfloor R/2\rfloor}$ 得到。因此
$\|P G P\|_{\mathrm F}\ge V/|D|\ge cX_R$，因为 $P\mathbf1=\mathbf1$。若 (2) 对上述每个固定 $k$ 和充分大的 $R$ 成立，常数 $C$ 与 $k$ 无关，即可选一个固定大 $k$，由 (3)、(5)、(7) 推出
$$
\liminf_R\frac{-\kappa_4(F)}{\operatorname{Var}(F)^2}>0.
$$
可将 $\mathbf1_D$ 换成在 $D$ 上大于等于一、支撑在直径 $O(R)$ 区域且一致有界的非负平滑窗。下界由逐项符号保留，分母由二点函数估计控制。

反过来，若该列存在高斯子列且 (6) 成立，则沿此子列必有
$$
\lim_{k\to\infty}\liminf_R
\frac{\operatorname{Var} Q(I-P_{R,k})}
     {\mathcal B(I-P_{R,k})}=+\infty.
\tag{8}
$$
事实上高斯收敛给出任一覆盖 $D$ 的固定非负平滑窗的归一化四阶亏损趋零。由 (4)、(5) 的逐项比较，对每个固定 $k$ 都有 $\mathcal K(P_{R,k})=o(X_R^2)$，再用 (1)、(7)。这里不需要先知道不连续指标窗的场收敛。较弱的 $\lim_{k\to\infty}\limsup_R \operatorname{Var}Q(I-P_{R,k})/X_R^2=0$ 也足以排除高斯性。

## 自由树上任意有符号矩阵

有限树上各边耦合 $\beta_v\ge0$，顶点 $v$ 的父点为 $p$，边指数为 $\beta_v s_v\cdot s_p$。选根后按父先子后的次序遍历，令
$$
t_v=\mathbb E(s_p\cdot s_v),\qquad
\xi_v=s_v-t_v s_p,\quad d_v=1-t_v^2.
$$
根处 $\xi_o=s_o,d_o=1$。对任一 $O(N)$ 自由树，由逐叶积分，给定过去时 $s_v$ 的条件律只依赖 $s_p$，旋转不变性给出 $\mathbb E[\xi_v\mid\text{过去}]=0$ 与 $\mathbb E[|\xi_v|^2\mid\text{过去}]=d_v$。记 $s=T\xi$，则 $G=T\operatorname{diag}(d)T^{\mathsf T}$。置 $M=T^{\mathsf T}U T$。有
$$
Q(U)-\mathbb E Q(U)=\sum_v
\left[M_{vv}(|\xi_v|^2-d_v)+2\xi_v\cdot\sum_{u<v}M_{uv}\xi_u\right].
$$
方括号是鞅差。若 $\operatorname{Var}(|\xi_v|^2\mid\text{过去})\le L d_v^2$，按次序正交、$(a+b)^2\le2(a^2+b^2)$ 与条件 Cauchy–Schwarz 推出
$$
\operatorname{Var}Q(U)\le
2L\sum_v M_{vv}^2 d_v^2+8\sum_{u<v} M_{uv}^2 d_u d_v
\le \max(2L,4)\mathcal B(U).
\tag{9}
$$
这里 $U$ 是任意实对称矩阵，不要求非负或半正定。

对任意固定边耦合上界，$d_v$ 有正下界，$|\xi_v|\le2$，故可取统一 $L$。对于 $N\ge2$，实际上无须耦合上界。令 $s=\beta_v$，$r=s_v\cdot s_p$，$\alpha=(N-3)/2>-1$。$y=1-r$ 的密度正比于 $e^{-sy}y^\alpha(2-y)^\alpha$，$0<y<2$。当 $s\ge1$，对 $m=0,1,2$，
$$
\int_0^2 y^{m+\alpha}(2-y)^\alpha e^{-sy}\,dy\asymp_N s^{-m-\alpha-1}.
$$
下界在 $[0,1/s]$ 求出，上界在 $[0,1]$ 延长指数积分并另加 $[1,2]$ 上的 $O_N(e^{-s})$。因此 $d_v=(1+t_v)\mathbb E y\gtrsim_N 1/s$，$\operatorname{Var}(|\xi_v|^2\mid\text{过去})=4t_v^2\operatorname{Var}(y)\lesssim_N s^{-2}$。低耦合部分由紧性即可。Ising 在单边上 $t=\tanh s$，$Q$ 取 $(s_v-s_p)^2$ 时方差与 $\mathcal B$ 之比为 $(1+t)/(1-t)$，不能让 (9) 对无上界耦合保持统一常数。

这与[树上单泡估计](../sector/tree.md)使用相同的父子条件结构，但输出不同。这里处理全部二次型，付出一个与分量数及 Ising 耦合范围有关的常数。树上的关键是条件线性均值与确定的条件总方差。三维格点沿任意次序揭示时两者都需控制，其失败会在平方和中引入可预测的低频项。

## 高斯测试的等价表达

对实标量场 $X$，零均值，协方差 $C$，取独立的辅助高斯向量 $h$，均值零且协方差 $D_0$。则
$$
\operatorname{Var}(X^{\mathsf T}D_0X)-2\operatorname{tr}(D_0 C D_0 C)
=\tfrac13 \mathbb E_h\kappa_4(X^{\mathsf T}h).
$$
只需用高斯四阶公式对 $h$ 积分。对 $N$ 分量场，令 $h$ 的 $N$ 个分量独立，空间协方差仍为 $D_0$，则相应右边为 $\tfrac13\mathbb E_h\kappa_4(\sum h_i\cdot s_i)$，左边是 $\operatorname{Var}Q(D_0)-2\mathcal B(D_0)/N$。辅助高斯向量的每块坐标和为零。因此若走有符号线性源路线，只需平均四阶量的上界，不要求每个有符号源的四阶量非正。

## 在单点拼接下闭合

还有一种超出树的严格推广，不需要给树状拼接中的每块另付一次常数。对任意有限带全局 $O(N)$ 对称的单位自旋律 $H$，定义 $C(H)$ 为使
$\operatorname{Var}Q(U)\le C(H)\mathcal B(U)$ 对全部实对称 $U$ 成立的最优非负常数。若 $H,K$ 只在一点 $p$ 相交，在给定 $s_p$ 后两侧独立，且边缘仍分别是 $H,K$，则
$$
C(H\cup_p K)\le\max\{C(H),C(K),2\}.
\tag{10}
$$
零场自由球面自旋图的单点拼接满足这些假设，因为条件配分函数不依赖 $s_p$ 的方向。尤其不要求每块内部无回路。

证明对 $i\in H\setminus p$ 置 $x_i=s_i-G_{ip}s_p$，在 $K\setminus p$ 同样定义 $y$。联合正交对称给 $\mathbb E[x_i\mid s_p]=\mathbb E[y_j\mid s_p]=0$。在坐标 $(s_p,x,y)$ 中，点积协方差为 $\operatorname{diag}(1,G_x,G_y)$。可逆的线性换元同时改变二次型矩阵及协方差时保持 $\mathcal B$ 不变。忽略只乘 $s_p\cdot s_p$ 的常量系数，这一操作只会减小 $\mathcal B$。其余二次型唯一分解为 $Q_H(s_p,x)$、$Q_K(s_p,y)$ 和 $2\sum T_{ij}x_i\cdot y_j$。前两项给定 $s_p$ 的条件均值由正交对称性为常数，第三项给定任一完整侧的条件均值为零。因此三项中心化后两两正交。前两项分别套用原有常数。第三项记 $b_i=\sum_j T_{ij}y_j$。给定 $s_p$ 后，$x$ 的点积矩阵均值仍为 $G_x$。固定 $s_p$，取首轴为 $s_p$ 的正交标架，逐轴反射给
$\mathbb E[x_i^a x_j^b\mid s_p]=0$ 若 $a\ne b$。令 $A_a=\mathbb E[x^a(x^a)^{\mathsf T}\mid s_p]$，则 $0\preceq A_a\preceq\sum_b A_b=G_x$。于是
$$
\mathbb E\left[\left(\sum_i b_i\cdot x_i\right)^2\middle|s_p,y\right]
=\sum_a (b^a)^{\mathsf T}A_a b^a
\le\sum_a (b^a)^{\mathsf T} G_x b^a .
$$
再平均得第三项方差至多 $4\operatorname{tr}(T^{\mathsf T} G_x T G_y)$，而它在 $\mathcal B$ 中的贡献为 $2\operatorname{tr}(T^{\mathsf T} G_x T G_y)$。这证明 (10)。该证明也适用于奇异的 $G_x$。

另若两种律的密度比位于 $[e^{-b},e^b]$，则新律的方差至多为旧方差的 $e^b$ 倍，新协方差至少为旧协方差的 $e^{-b}$ 倍。写 $\mathcal B$ 为 $G\otimes G$ 作用在矩阵系数上的二次型，张量积保序给
$$
C(\text{新律})\le e^{3b} C(\text{旧律}).
$$
在每个双连通块中选一棵生成树，若删去的边耦合总和逐块至多 $D$，取 $b=2D$，再用 (10) 递归拼接。这给出整类带环图的统一界，包括各边耦合有界、环数和每个环的长度都可任意大的仙人掌图。它的限制在逐块的删边代价；对三维格点的大双连通块，该代价无统一上界。
