# 半层的局部亲和度和短端双点矩

本节对[短区间采样](../../ising-ii/prism/comb.md)给出两种进一步的充分条件。第一种按支撑计算任意半层算子的实际配对成本，允许任意球面维数的非有界单点动能。第二种把短端矩改为实际自由柱内两个指定层的乘积的一阶绝对矩。两者都保留真实自由边界。本文没有证明一般 $N$ 临界自由立方体中的相应小量条件。

## 切面表示

沿用[短端](../short.md)的记号。横截面 $B$ 是两边长与 $L$ 同阶的自由矩形，时间柱两端相距 $2L$。记
$$
 T=U C_B U,\qquad A=T/\lambda,\quad
 v_j=A^j b,\qquad Z_j=\langle b,v_j\rangle,\quad H=-\log A .
$$
这里 $b$ 是端层的横向半权，$U$ 是乘以 $b$，$\lambda=\|T\|$，$C_B$ 是单点核 $C(x,y)=e^{\beta x\cdot y}$ 的张量积。单点先验为 $S^{N-1}$ 上均匀概率，$N\ge2$。$Z$ 已除去顶本征值的相应次幂。令
$$
 C_B^{1/2} U=W T^{1/2},\qquad
 G=W A W^*,\qquad K=-\log G,\qquad \alpha_y(M)=G^{iy} M G^{-iy}.
$$
$W$ 是酉算子。对半整数 $a=k-1/2$，$1\le k\le L/4+1$，记
$$
 m=L+k-1,\qquad j=L-k,\qquad
 u_d=W A^{d+1/2}b=\lambda^{-1/2} C_B^{1/2} U v_d .
$$
则[半整数测试](../../ising-ii/prism/sampling.md#在半步处采样)有
$$
 f_L^M(a+iy)=Z_{2L}^{-1}\langle u_m,\alpha_y(M)u_j\rangle,\qquad
 \langle u_m,u_j\rangle=Z_{2L}.
\tag{1}
$$
负半整数将 $m,j$ 交换。以下的局部成本对交换两端不变。

## 只留下支撑外的高斯记录

在每条竖边用标准 $N$ 维高斯概率，令单点映射
$$
 (\mathcal L f)(h)=\int e^{\sqrt\beta\,h\cdot s-\beta/2} f(s)\,d\nu(s).
$$
则 $\mathcal L^*\mathcal L=C$，故有等距嵌入 $J$ 使 $\mathcal L=J C^{1/2}$。将其逐点张量化。两个振幅
$$
 \psi_d=J_B u_d=\lambda^{-1/2}\mathcal L_B Uv_d
$$
逐点为正，平方范数为 $Z_{2d+1}$。令 $\mu_d$ 为密度 $\psi_d^2/Z_{2d+1}$ 的概率。它是两侧长度相同的自由柱在中心竖边上的辅助高斯记录分布。对概率 $\mu,\nu$ 写
$\operatorname{Aff}(\mu,\nu)=\int\sqrt{d\mu\,d\nu}$。

对 $S\subset B$ 定义
$$
 R_S(a)=
 \frac{\operatorname{Aff}(\mu_m|_{S^c},\mu_j|_{S^c})}
      {\operatorname{Aff}(\mu_m,\mu_j)}.
$$
此处限制号指相应坐标边际。则对于支在 $S$ 上的任意有界算子 $D$，
$$
\boxed{\quad
 |f_L^D(a)|\le R_S(a)\,\|D\|,\qquad
 1\le R_S(a)\le
 \min\left(e^{2\beta |S|},
       \frac{\sqrt{Z_{2m+1} Z_{2j+1}}}{Z_{2L}}\right).
 \quad}
\tag{2}
$$
$R_S$ 随 $S$ 的包含单调不减。第一个上界在有限支撑上已见 [comb](../../ising-ii/prism/comb.md#真实转移的局部读数) 式 (8)。中间量表示在完整亲和度上删掉待测坐标后增加的倍数。

证明时固定 $S^c$ 的高斯记录 $\xi$，把内侧保留在原切面的 Hilbert 空间。此时两个向量是
$$
 u_d^\xi=C_S^{1/2} F_d^\xi,\qquad
 F_d^\xi=\lambda^{-1/2}(\mathrm{id}_S\otimes\mathcal L_{S^c})(U v_d)(\,\cdot\,,\xi)\ge0 .
$$
外侧为等距嵌入，故
$$
 f_L^D(a)=
 \frac{\int \langle u_m^\xi,D u_j^\xi\rangle\,d\Gamma(\xi)}
      {\int \langle u_m^\xi,u_j^\xi\rangle\,d\Gamma(\xi)},\qquad
 R_S(a)=
 \frac{\int\|u_m^\xi\|\|u_j^\xi\|\,d\Gamma(\xi)}
      {\int\langle u_m^\xi,u_j^\xi\rangle\,d\Gamma(\xi)}.
\tag{3}
$$
后一式由 $\|u_d^\xi\|^2$ 正是未归一化平方振幅的外侧边际密度得到。此证明不假设 $C^{1/2}$ 的角度核非负。$C_S$ 的逐点界
$e^{-\beta |S|}\le C_S(x,y)\le e^{\beta |S|}$
给第一种粗估计，再对外积分用 Cauchy–Schwarz 得到第二种。单调性是亲和度的数据处理不等式。

更明确地在真实长度 $2L$ 的自由柱中，把 $\xi$ 的律写成
$$
 \pi(d\xi)=Z_{2L}^{-1}\langle u_m^\xi,u_j^\xi\rangle\,d\Gamma(\xi).
$$
令 $h(\xi)$ 为 $\mu_m,\mu_j$ 给定 $\xi$ 后的内侧条件亲和度。式 (3) 等价于
$$
 R_S(a)=\mathbb E_{\pi}[1/h(\xi)].
\tag{4}
$$
这里采用真实非对称桥的期望，不能把它换成 $\mu_m$ 或 $\mu_j$ 的平均。特别地不需要对任何钉扎的最坏情况取上确界。

## 单点动能的费用

写 $\lambda_0=\|C\|$，$K_x=-\log(C_x/\lambda_0)$，$K_S^0=\sum_{x\in S}K_x$。对任意固定 $0<t<1/2$，有 $C_{N,\beta,t}<\infty$，使
$$
 \|e^{t K_S^0}u_d^\xi\|\le C_{N,\beta,t}^{|S|}\|u_d^\xi\|.
\tag{5}
$$
事实上 $C^{1-2t}$ 具有有界连续核。将 $C$ 按球谐次数 $\ell$ 分解，本征值 $\lambda_\ell$ 为正，维数增长至多是固定多项式。由核的指数级数，次数低于 $\ell$ 的项在这一球谐空间为零，余项的算子范数至多 $e^\beta\beta^\ell/\ell!$。每一次数的投影核按加法公式和 Cauchy–Schwarz 受该次数维数控制。故任意正幂的核级数一致绝对收敛。又 $\lambda_0$ 为常向量的本征值，由正核行和即可验证。

(5) 的左侧平方至多为
$(\lambda_0^{2t}\|C^{1-2t}\|_{\rm kernel,\infty})^{|S|}(\int F_d^\xi)^2$。
右侧未乘常数的平方至少为 $\lambda_0^{|S|}(\int F_d^\xi)^2$，因为只保留各点常球谐的投影且其余算子谱非负。由 (5) 可得，对于任意非负整数 $r,s$，
$$
 \frac{|\langle u_m,(K_S^0)^r D(K_S^0)^s u_j\rangle|}{Z_{2L}}
 \le R_S(a)\, C_{N,\beta,t}^{2|S|}
     r!\,s!\,t^{-r-s}\|D\| .
\tag{6}
$$
这里按两端向量上的型理解。若只在 $S$ 的一小部分使用动能，(5) 中的常数指数也只需该部分的大小。确实可固定其余原自旋，或用 $C$ 其余坐标的正核作同样比较。对多个不同点动量幂，可用交换性按各点分别估计。

特别地，对固定 $S$ 的有界 $D$，所有阶的自由动能导数除以阶乘后仅花费 $C_S(2/t)^l\|D\|$。因为自由演化保持支撑，式 (6) 直接对二项展开逐项应用即可。这处理了单点高球谐本身，没有把完整 $K$ 的嵌套对易子替换成单点动能。

## 实时间尾和亲和度的联合条件

令 $S_l$ 为初始支撑的横向 $l$ 邻域。假设对某个 $d\in(0,1)$，所有 $|y|\le e^{-L^d}$ 有
$$
 \alpha_y(M)=D_0(y)+\sum_{l\ge1}D_l(y),\qquad
 \operatorname{supp} D_l(y)\subset S_l,\quad
 \|D_0(y)\|\le C_M,\qquad
 \|D_l(y)\|\le C_M |y|e^{-c l}\quad(l\ge1).
\tag{7}
$$
$D_0(y)$ 允许包含全部非有界单点动能引起的局部酉转动。若在全部目标半整数处还有
$$
 \log R_{S_l}(a)\le c' l+L^d,\qquad c'<c ,
\tag{8}
$$
则 (2) 逐项给 $|f_L^M(a+iy)|\le C'_M$。由 [comb](../../ising-ii/prism/comb.md#带短线段的半圆) 即得该类测试的常数极限。对全部一步插入成立时，得普通精确中心的平移不变性。允许把 (8) 换成
$\sum_{l\ge1} e^{-cl}R_{S_l}(a)\le C e^{L^d}$，
也可与[分层采样](../short.md#逐环带降低解析增长率)联合，按 $a$ 分配不同的指数余量。

(7) 在 [flow](flow.md) 的 Ising 物理切面或 [rotor](rotor.md) 的弱横向 XY 半层中，是有界相互作用的标准传播结论，使用时须保持算子和切面的选择一致。以半层为例，逐点动能在相互作用表象中仅作局部酉转动。将局部项按距初始支撑的截断作差，在 $|y|\le1$ 由 [energy](energy.md) 式 (5) 的 Duhamel 证明保留一个 $|y|$ 因子。这不证明一般分量数与各向同性临界耦合下的 (7)，更未给出 (8)。只使用 $R_{S_l}\le e^{2\beta |S_l|}$ 在二维横层上仍有半径平方的代价。

## 短端的两个真实层

下面不再需要 (7)。用普通整数层和[一步插入](../../ising-ii/prism/layer.md#一步插入) $D$。记 $S=T_D/\lambda$，有逐点界 $|S(x,y)|\le C_D A(x,y)$。取 $a=k-1/2>0$，$j=L-k$，$1\le k\le L/4+1$。在长度 $2L$ 的真实自由柱上，取距左端 $j$ 和距右端 $j$ 的两层 $X,Y$，其联合概率为
$$
 \mu_{j,k}(dx\,dy)=Z_{2L}^{-1} v_j(x) A^{2k}(x,y)v_j(y)\,dx\,dy .
$$
定义 $h_{j,r}=H^r v_j/v_j$，$r\ge0$。约定 $h_{j,0}=1$。置
$$
 C_{j,k,r}^2=\mathbb E_{\mu_{j,k}}
                    |h_{j,r}(X)h_{j,r}(Y)|.
\tag{9}
$$
这是一个真实双点乘积的一阶绝对矩。精确地，
$$
 C_{j,k,r}=\frac{\|A^k |H^r v_j|\|_2}{\|v_L\|_2}
  =\left\|\mathbb E\big[ |h_{j,r}(X)|\mid X_L\big]\right\|_{2,\rm prism},
\tag{10}
$$
其中 $X_L$ 是中间整层。第一个等式直接展开平方，第二个等式用中间层给定时两端等律且独立。由 Jensen，(9) 不超过单点在实际桥边际下的二阶矩。若已知离开绝对值后符号的抵消，在 (10) 中不用另估。例如
$$
 \mathbb E[h_{j,r}(X)\mid X_L]=h_{L,r}(X_L).
$$
这由 $A^k H^r v_j=H^r v_L$ 得到。

设 $M_0=C\log^2(2L)$ 足够大，使 $P_q=\log Z_q$ 在 $[L,3L]$ 的斜率绝对值至多 $M_0$，亦使 [comb](../../ising-ii/prism/comb.md) 式 (1) 成立。设
$$
 b_L=\frac{L\log L}{20M_0},\qquad
 p_L=\left\lceil20 M_0^2/\log L\right\rceil .
$$
若在上述全部 $j$ 有
$$
 C_{j,k,r}\le e^{r b_L},\qquad 1\le r<p_L ,
\tag{11}
$$
则 [comb](../../ising-ii/prism/comb.md) 式 (7) 成立。事实上在半整数处对 $f_L$ 求导，按把长端多出的 $k-1$ 步移给插入，得到
$$
 |f_L^{(l)}(a)|
 \le Z_{2L}^{-1}\sum_{r=0}^l {l\choose r}
       \|H^{l-r}v_L\|_2\,
       \|A^{k-1} S H^r v_j\|_2 .
\tag{12}
$$
第二个范数由 $S$ 的逐点支配至多为 $C_D C_{j,k,r}\|v_L\|_2$。第一个范数对 $s=l-r>0$ 有
$$
 \frac{\|H^s v_L\|_2}{\|v_L\|_2}
 \le (s/(eu))^s\,e^{M_0u}\le M_0^s ,
 \qquad u=s/M_0.
$$
这里 $s<p_L$，故 $u<L/2$，用到了 $\|H^s A^u\|\le(s/(eu))^s$。因此除以 $l!$ 后 (12) 的上界至多
$C_D e^{l b_L} \exp(M_0 e^{-b_L})$。负半整数把 $S$ 换成 $S^*$ 即可。此处没有把导数逐项放进绝对值后再对长端使用不对称的整个体积比。

只用**一个短端的一阶矩**还可控制 (12) 中没有长端导数的原始项。其精确有符号形式为
$$
 Z_{2L}^{-1}\langle v_L,A^{k-1} S H^l v_j\rangle
   =\mathbb E[D(X_{L+k-1},X_{L+k})h_{j,l}(X_{L+k})].
\tag{13}
$$
这里的时间顺序是从左至右。因而该项绝对值至多 $C_D\mathbb E |h_{j,l}(Y)|$。特别地，一阶导数仅用这条单点一阶矩和长端的 $M_0$ 界。对高阶导数的混合项，单点的一阶矩本身没有给出 (12) 所用的二阶范数。

## 只测局部条件协方差

还有比 (11) 更弱的形式。记 $D_*=D(X_{L+k-1},X_{L+k})$。在 (12) 的第二个范数中保留完整的符号时，
$$
 \frac{\|A^{k-1}S H^r v_j\|_2}{\|v_L\|_2}
 =\|\mathbb E[D_* h_{j,r}(Y)\mid X_L]\|_2
 \le C_D M_0^r+
   \|\operatorname{Cov}(D_*,h_{j,r}(Y)\mid X_L)\|_2 .
\tag{14}
$$
第一步是按层 Markov 性展开，第二步用 (10) 后的有符号投影及中央谱矩。因此只要求 (11) 对 (14) 的最后一个范数成立，允许每个固定 $D$ 自己的乘法常数，也足以得到 [comb](../../ising-ii/prism/comb.md) 式 (7)。真实边界导数中只影响远处全局归一化而不改变局部测试的部分已经消去。

(9)、(14) 也可用[分层采样](../short.md#逐环带降低解析增长率)的不同位置余量，具体只需替换[短端式 (5)](../short.md#半整数样本的单侧转移)对各阶的应用。本文没有给出 (11) 或 (14) 末项所需的无条件上界。

## 全转移的有界对易子

对 [layer](../../ising-ii/prism/layer.md#一步插入) 的实际测试，可以同时消去局部高角频和非对易横向势对**普通算子范数**的影响。这里不近似 $K$。设
$$
 M=|C_S^{1/2}a_0\rangle\langle C_S^{1/2}d_0|\otimes I_{S^c},
 \qquad a_0,d_0\in L^2((S^{N-1})^S).
$$
则有体积一致的
$$
 \boxed{\qquad
 \|\operatorname{ad}_{K}^{\,r}(M)\|/r!\le 2^r\, C_{S,N,\beta}
                              \|a_0\|_2\|d_0\|_2 .
 \qquad}
\tag{15}
$$
单侧 $\pm1/2$ 相似作用经极分解搬回物理层后，分别是
$$
\begin{aligned}
 W^* G^{1/2} M G^{-1/2} W
     &=U\big(|C_S a_0\rangle\langle d_0|\otimes I\big)U^{-1},\\
 W^* G^{-1/2} M G^{1/2} W
     &=U^{-1}\big(|a_0\rangle\langle C_S d_0|\otimes I\big)U.
\end{aligned}
\tag{16}
$$
第一式可先右乘 $T^{1/2}$，以
$T^{1/2}W^*=U C_B^{1/2}$ 和
$C_B^{1/2} M=(|C_S a_0\rangle\langle d_0|\otimes I)C_B^{1/2}$
验证，$T^{1/2}$ 的像稠密。第二式由交换 $a_0,d_0$ 后取伴随得到。$U$ 中不碰 $S$ 的横边在共轭中完全抵消，故两式有统一界。

在 $G$ 的本征向量有限组合之间看 $G^z M G^{-z}$。其矩阵元是有限个指数之和。$\Re z=\pm1/2$ 两侧由 (16) 与虚时间酉共轭给同一范数界，三线定理将之带到整个条带。于是对任意单位向量对的矩阵元，在开条带内得到有界解析延拓。零点取任意半径小于 $1/2$ 的圆周 Cauchy 估计后让半径上升到 $1/2$，即得 (15)。所得有界算子先在能量有限组合间实现对易子，再由图范数稠密性延拓。这个论证不使用 $C_S^{-1/2}$ 作为有界算子。有限个这样的 $M$ 的线性组合也可逐项处理。

(15) 直接给出
$$
 |(f_L^M)^{(r)}(a)/r!|
 \le 2^r C_{S,N,\beta}\|a_0\|_2\|d_0\|_2\,
      R_B(a).
\tag{17}
$$
例如令 $p_L,b_L$ 与 (11) 一致，若
$$
 \tfrac12(\log Z_{2L+2a}+\log Z_{2L-2a})-\log Z_{2L}
       \le r(b_L-\log 2),
$$
则目标导数界已成立。即使左边较大，也只剩振幅的归一化问题，不能用 (15) 自动推出局部支撑。另一方面，若第 $r$ 阶对易子除以 $r!$ 有按层局部分解 $D_{r,l}$，支撑在 $S_l$ 上，则
$$
 |(f_L^M)^{(r)}(a)/r!|
 \le\sum_l R_{S_l}(a)\,\|D_{r,l}\| .
$$
在中央板支撑的情形，可把 $R_{S_l}$ 各自换成它和[横板镜像界](board-cut.md)的较小者。该上界仍允许非对称的实际两端长度。

## 把短线段反推为任意阶界

以上的实时间判据也能直接给 [comb](../../ising-ii/prism/comb.md) 式 (7) 所要的导数，无需在算子域上逐项微分实时间级数。设对固定 $a$ 有
$$
 |f(a+iy)|\le C_1\quad (|y|\le\delta),\qquad
 |f(z)|\le C_1 e^{B_0}\quad(|z-a|\le\delta),
$$
其中 $0<\delta\le1/4$，$B_0\ge0$。则对所有 $r\ge0$，
$$
 \left| f^{(r)}(a)/r!\right|
 \le e C_1\left(\frac{8(1+B_0)}{\delta}\right)^r .
\tag{18}
$$
事实上，在单位右半圆上
$$
 h(\zeta)=\tfrac2\pi\arg\frac{1+i\zeta}{1-i\zeta}
$$
在虚轴直径为零，在圆弧上为一，且在 $|\zeta|\le1/2$ 时至多为 $4|\zeta|$。用此调和函数控制
$\log^+(|f(a+\delta\zeta)|/C_1)$，上界为 $B_0h(\zeta)$。左半圆按反射处理。取半径 $\delta/(8(1+B_0))$ 的圆周，Cauchy 估计即得 (18)。

由自由端界可取 $B_0=C M_0(1+|a|)$。于是，若 (7)、(8) 给出全部半整数上 $\delta=e^{-L^d}$ 的短线段界，(18) 便给各阶导数除以阶乘后增长不超过 $e^{r(L^d+C\log L)}$ 乘固定常数。这比 $e^{r b_L}$ 所允许的代价小。相同推论适用于[横板判据](board-cut.md) 式 (6) 覆盖的位置，局部代价为 $L^d+C |a|/\log^2(2L)+C\log L$。
