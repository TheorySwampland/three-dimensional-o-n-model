# 平行正场中的矩阵方向比较

设 $X_i=\cos\theta_i,Y_i=\sin\theta_i$。本页证明在有限零场铁磁 XY 系统上加任意平行正场 $h_i\ge0$ 后，所有有符号线性测试的横向方差支配纵向方差。另给一个更强的带方向源单调性。两者均不直接比较加场前后的协方差迹。

## 结论

令 $m_i=\langle X_i\rangle_h$，$T_h(i,j)=\langle Y_iY_j\rangle_h$，$C_h(i,j)=\operatorname{Cov}_h(X_i,X_j)$。则

$$
\boxed{\quad T_h-C_h\succeq0.\quad}
\tag{1}
$$

该差甚至为完全正矩阵，即非负向量外积正和的极限。特别地，对任意实 $v$，

$$
\operatorname{Var}_h\Big(\sum_i v_i X_i\Big)
\le \operatorname{Var}_h\Big(\sum_i v_i Y_i\Big).
$$

**直接证明。** 加一个自由角顶点 $g$，通过 $ig$ 边与原系统相连，边耦合 $h_i$。对 $g$ 同时反向旋转全部角变量，恢复正场模型。新图上的电荷读数记为 $C(q)$，点积二点记为 $G^+$，则

$$
(T_h-C_h)_{ij}=G^+_{ig}G^+_{jg}-C(i+j-2g).
$$

取独立两流 $i-g,j-g$。两者之差为 $\alpha$ 层，和为 $\delta$ 层，外电荷分别为 $i-j$ 和 $i+j-2g$。只在 $\alpha$ 层放 $i,j$ 两个带号外腿并逐点均匀配对。总质量 $G^+_{ig}G^+_{jg}$，开迹访问 $g$ 的质量恰为 $C(i+j-2g)$，因在 $g$ 拆点并将从 $j$ 到 $g$ 的尾段反向后，两层拥有同样的电荷。故所求矩阵就是开迹避开 $g$ 的质量。

在[跨区闭迹分解](posterior.md)取 $R=\{g\}$ 且 $x=g$，由其中 (3) 得

$$
(T_h-C_h)_{ij}=\int (p_iU_i V_g)(p_jU_j V_g)\,d\rho.
$$

余图上的孤立 $g$ 没有可用边，这只会将 $V_g$ 化为电荷相容性的指示量。所有因子非负。相同推导允许 $i=j$，这时用同址的两个不同外腿。由此得到 (1)。

## 两个方向的源可以分开

定义

$$
\mathcal Z(a,b)=
\int \exp\!\left(\sum_{ij} J_{ij}z_i\bar z_j+
\sum_i (a_i z_i+b_i\bar z_i)\right)d\theta ,
\qquad K(a,b)=\log\mathcal Z(a,b).
$$

这里 $J_{ij},a_i,b_i$ 逐项非负，允许 $J$ 不对称。按有向流展开，积分为正实数。原模型取每条边两个方向各为原耦合的一半，$a=b=h/2$，此时 $-K_{aa}=-K_{bb}=T_h-C_h$，$K_{ab}=T_h+C_h$。下标为偏导矩阵。

**命题。** 固定 $a\ge0$，每个 $i$ 的 $\partial_{a_i}K(a,b)$ 均为 $b$ 的联合凹函数，且

$$
-\partial_{a_i}K_{bb}(a,b)\succeq0.
\tag{2}
$$

因 $K(0,b)$ 与 $b$ 无关，$-K_{bb}$ 在 $a$ 的正锥上从零出发按矩阵序单调增加。两个方向交换后结论仍然成立。

**证明。** 采用[圆自旋的有限二分匹配逼近](../sector/matching.md)。它对两个方向的耦合分别取不同非负值仍成立，因为每个 $J_{ij}$ 只通过 $\exp(J_{ij}\partial_{a_i}\partial_{b_j})$ 进入。先在任意有限二分图中给每个正点独立单体权 $a_i>0$，负点权 $b_j>0$。边权 $w_{ij}\ge0$。以 $Z_H$ 记包含单体的全部匹配权，$r_i(H)=Z_{H-i}/Z_H$。按覆盖根的方式分解，

$$
r_i(H)=\left(a_i+\sum_{j\sim i}
\frac{w_{ij}}{b_j+\sum_{k\sim j,\ k\ne i}w_{kj}r_k(H-\{i,j\})}
\right)^{-1}.
\tag{3}
$$

其中 $i,k$ 为正点，$j$ 为负点。函数 $F(t)=(a_i+\sum_j w_{ij}/t_j)^{-1}$ 对正 $t$ 坐标递增且联合凹。直接计算

$$
\tfrac12 F^{-2} D^2 F(t)[v,v]
=F\Big(\sum_j w_{ij}v_j/t_j^2\Big)^2-\sum_j w_{ij}v_j^2/t_j^3\le0
$$

用的是加权 Cauchy–Schwarz。于是按图的顶点数归纳，(3) 的内层坐标均为 $b$ 的凹函数，外层的复合仍凹。孤立根时该函数就是常数 $1/a_i$。因 $r_i=\partial_{a_i}\log Z_H$，同址克隆共用单体权时相应偏导只是各根读数之和，保留凹性。

取克隆极限。有限匹配多项式及固定阶偏导在非负实参数处按系数增加到相应积分，且极限的分母严格正。由此在严格正源上有凹性。由连续性延拓到边界，再由解析性得到 (2)。若将方向交换，同时转置 $J$ 即得另一侧。

这个论证也表明 $b\mapsto\partial_{a_i}K$ 是坐标递增的，故 $K_{ab}$ 逐项非负。在线性范围缩小到 $a=0$ 时，$\partial_{a_i}K(0,b)$ 恰为无源二点的线性组合，(2) 的内容超出了单纯的此项边界条件。

## 与单点删除的区别

对有正向源 $a=b=h/2$ 的物理系统，设 $G^0$ 是未加外场的点积二点函数。一般单点删除的[回归目标](../os/regression.md)是

$$
K_{ab}(h/2,h/2)=C_h+T_h\preceq G^0.
\tag{4}
$$

式 (2) 只控制两个同向源微分的 Hessian。式 (4) 中有两个反向的微分，不能从 (2) 直接读出。加场前后比较单个 $T_h$ 的矩阵序也不可信。取一个正强度二点图，$G^0_{12}=t\in(0,1)$，$r=\langle z_1^2\bar z_2^2\rangle$。在点 $1$ 加场，令 $v=(-t,1)$。给定 $z_1$ 后相角差独立于 $z_1$，故 $T_h(v,v)-T_0(v,v)=\frac12 (I_2(h)/I_0(h))(t^2-r)>0$；$t^2>r$ 可由双角变换，或单边 Bessel 级数在小正耦合下直接见到。相反，总和 (4) 对单点支撑的 $h$ 精确成立，因为
$G^0-(C_h+T_h)=m m^{\mathsf T}$。

## 一般匹配多项式不能直接给出迹比较

取两个正顶点、两个负顶点的二分图，边权矩阵为

$$
W=\begin{pmatrix}1&s\\s&1\end{pmatrix},\qquad 0<s<1.
$$

单体源多项式恰为
$Z=1+s^2+a^{\mathsf T}W b+a_1a_2b_1b_2$。
写 $K=\log Z$，$G=K_{ab}(0,0)=W/(1+s^2)$。取 $h=(1,0)$，$v=(-s,1)$，则 $v^{\mathsf T}Gh=0$。在 $a=b=t h$ 处，$\partial_{a,v}Z=\partial_{b,v}Z=0$，故

$$
v^{\mathsf T}K_{ab}(th,th)v
=\frac{1-s^2+t^2}{1+s^2+t^2}
>\frac{1-s^2}{1+s^2}=v^{\mathsf T}Gv
\qquad(t>0).
$$

可把 $h$ 的第二个分量略微抬高，仍严格违反比较。该图符合根递归与半正定比较 (2)，边权矩阵本身也正定。故仅使用一般二分匹配或其两个方向的单体源凹性不足以得出 (4)。单位圆有 $\partial_{a_i}\partial_{b_i}\mathcal Z=\mathcal Z$ 等额外结构，此处并未排除其比较。

## 同侧导数的 Riccati 估计

令 $N(a,b)=-K_{bb}(a,b)$，$m_i^b=\partial_{b_i}K$。当 $m_i^b>0$ 时，

$$
-\partial_{b_i}N\succeq
\frac{2}{m_i^b}N_{\cdot i}N_{i\cdot}.
\tag{5}
$$

在单根匹配图中，$r_i$ 等于正凹函数 $b_i+\sum_j w_{ij}r_j(H-i)$ 的倒数，因为 $j$ 为异侧根。倒数的 Hessian 至少是 $2\nabla r_i\nabla r_i^{\mathsf T}/r_i$。克隆求和时按 Cauchy–Schwarz 保留该式。将 (5) 先写成乘上 $m_i^b$ 的形式再取极限。即使在零点，不含右端的 $-\partial_{b_i}N\succeq0$ 仍由连续性成立。结合 (2)，$N$ 对 $a$ 递增、对 $b$ 递减，均按矩阵序解释。

例如固定正 $a$ 并沿 $b=t d$ 增加，$d\ge0$。对有限 $t$ 和 $N(t)$ 可逆的一段积分得

$$
N(t)^{-1}\succeq N(0)^{-1}
+2\int_0^t\operatorname{diag}_i\Big(\frac{d_i}{m_i^b(a,s d)}\Big)\,ds.
$$

此式只在所述正性和可逆性条件下使用。对物理场的方差差 $N_t=T_{th}-C_{th}$，由整体电荷守恒 $K(\lambda a,b)=K(a,\lambda b)$，在 $b$ 上微分两次得 $N_t=t^2 N(h/2,t^2 h/2)=t^{-2}N(t^2 h/2,h/2)$。于是 $0<s<t$ 时

$$
(s/t)^2 N_s\preceq N_t\preceq (t/s)^2 N_s .
$$

任意有符号方向的更精细估计见[单侧源的行列式表示](pencil.md)。
