# 纯虚偏移的同号双盖与立方绕数

取三维最近邻铁磁 XY 模型，固定 $0<\beta<\infty$，零外场。沿用[环绕与热迹](../continuity/winding.md)的定义，$W_n$ 是边长 $n$ 的周期立方体上第一方向的守恒整数净流，$p_n$ 为其零偏移单位体积对数配分函数，$p_\infty$ 为体压强。标准柱的端角曲率 $\mathcal T_R$ 和横截面热迹 $H_B(n)$ 见该页。

**定理。** 以下条件等价。

* $\sup_R\mathcal T_R<\infty$。
* 对每个实数 $s$，所有偶数 $n\ge4$ 上 $\sup_n\mathbb E e^{s W_n}<\infty$。
* 存在一个 $s_0>0$，使 $\sup_{k\ge2}\mathbb E e^{s_0 W_{2^k}}<\infty$。
* $\sup_{k\ge2}\operatorname{Var}W_{2^k}<\infty$。
* 二进立方体上 $\inf_{k\ge2}\Pr(W_{2^k}=0)>0$。
* 二进立方体上 $\inf_{k\ge2}\mathbb E(-1)^{W_{2^k}}>0$。
* 二进立方体上，一个固定自旋投影的 FK 图没有第一方向奇绕开放回路的概率一致远离零。
* 所有偶数 $n\ge4$ 上，$0\le p_n-p_\infty\le C n^{-3}$。
* 对所有偶数 $n,L_1,L_2\ge4$，$n\le\min(L_1,L_2)$，横截面 $B$ 是 $L_1\times L_2$ 周期方格时，$H_B(n)\le C|B|/n^2$。
* 纯虚时间偏移的[体压强增量](../lee/potential.md)满足 $g_\beta(\mu)=O(|\mu|^3)$，$\mu\to0$。

尤其，只假设立方环面一个小参数的指数矩有界就已足够。方差条件也只用立方体，且只需二进边长。[零绕数质量定理](../ising-ii/winding.md)证明零原子条件与压强条件等价，[反射与奇偶差](association/reflection.md#奇偶差的等价判据)证明奇偶差、投影 FK 与零原子条件等价。投影 FK 的负对数概率在每一个有限周期柱上都[与热迹相差至多两倍](association/reflection.md#与双盖热迹的定量比较)。其他等价条件包括[环绕与热迹的定理二](../continuity/winding.md)中的三种形状上的相位代价上界。定量后果见[绕数尾界](association/tail.md)。以下是其余条件间的证明，尚未证明临界温度满足其中任一项。

## 同号纯虚双盖

令 $D$ 是任意有限图，边耦合 $J_e\ge0$，每条边取定向。每条有向边给定实数 $A_e$，考虑
$$
\mathcal Z_D(A)=\int\exp\!\left(\sum_e J_e
 \cos(\theta_{o(e)}-\theta_{t(e)}-\mathrm i A_e)\right)d\theta.
$$
角积分用积 Haar 概率。这里 $A$ 是纯虚偏移的实幅度。以 $\sigma_e\in\{1,-1\}$ 定义图的双盖 $\widetilde D$，正号边连接同一张，负号边交换两张。两条提升边的定向和偏移均从基图拉回，特别是偏移**同号**。则

$$
\boxed{\displaystyle
0<\mathcal Z_{\widetilde D}(A)\le\mathcal Z_D(A)^2 .}
\tag{1}
$$

证明将两张上的角写成 $\alpha+\delta,\alpha-\delta$。角变换为满射群同态，推前积 Haar 仍为积 Haar。每对边的指数合为

$$
2J_e\cos(\alpha_{o(e)}-\alpha_{t(e)}-\mathrm i A_e)
       \cos(\delta_{o(e)}-\sigma_e\delta_{t(e)}).
$$

按每条边的次数 $m_e$ 展开，有限 $A$ 上绝对收敛，因为模的指数上界可用 $2\sum J_e\cosh A_e$。得到

$$
\mathcal Z_{\widetilde D}(A)=
\sum_m\prod_e\frac{(2J_e)^{m_e}}{m_e!}\ U_m(A)V_m(\sigma).
$$

$U_m$ 是第一套余弦幂乘积的积分，$V_m$ 是第二套的积分。给每条边的 $m_e$ 个副本编号。令 $|m|=\sum m_e$。第一套展开成每个副本的两个方向，角积分只保留平衡定向，给出

$$
U_m(A)=2^{-|m|}\sum_{\omega\text{ 平衡}}
 \exp\!\left(\sum_e A_e I_e(\omega)\right)\ge0.
$$

对 $V_m$ 用实坐标 $s=(\cos\delta,\sin\delta)$；每条边的双线性收缩矩阵为 $\operatorname{diag}(1,\sigma_e)$。每点奇度则积分为零。偶度 $2k$ 时，球面积分给逐对 Kronecker 收缩之和除以 $2^k k!$，由二维标准高斯的方向与半径独立即可直接求得。给定各点配对后，每个圈 $\ell$ 的因子为 $1+\prod_{e\in\ell}\sigma_e$，按经过的副本重数计算。因此 $0\le V_m(\sigma)\le V_m(1)$。全为正号时是两个不相交的原图，比较后即得 (1)。常数项已给严格正性。

这一证明只在和角层留下纯虚偏移，差角层上的交换仍是普通实反射。因此无需将横向传递核当作自伴，也不引入[交替波形](../continuity/wave.md)中的界面。

## 横向加倍下的概率比较

在周期长方体上取双盖为某一方向长度加倍，负号边恰为这一方向的接缝。取独立两份无偏移样本，记沿另一条未加倍方向的绕数为 $W_1,W_2$。在上一节按无偏移的基图双份权抽 $m$，保留和角定向，差角配对按每圈权二抽取，记 $F$ 为每个差角圈都偶次经过加倍接缝。在此联合律下，和角定向的沿未加倍方向总绕数 $W_\alpha$ 与 $W_1+W_2$ 同分布。事实上，
$U_m(0)V_m(1)$ 也可写成两套平衡定向的计数乘 $4^{-|m|}$，两层同向时归入第一份物理流，异向时归入第二份物理流，均取和角方向，正好给出两独立物理流。条件于 $m$，和角定向与差角配对独立。

在未加倍方向的接缝取 $A_e=s$，其他边取零。由上述展开，双盖中的绕数 $W'$ 满足

$$
\mathbb P(F)=\frac{\mathcal Z_{\widetilde D}(0)}{\mathcal Z_D(0)^2},
\qquad
\mathbb E e^{s W'}=
\frac{\mathbb E[\mathbf1_F e^{s W_\alpha}]}{\mathbb P(F)} .
\tag{2}
$$

重要的是，$F$ 不依赖 $s$。所以对原长方体记 $a=-\log\mathbb P(F)$，直接得

$$
\log\mathbb E e^{sW'}\le 2\log\mathbb E e^{sW_1}+a,\qquad
\operatorname{Var}W'\le 2e^a\operatorname{Var}W_1 .
\tag{3}
$$

这里用到所有绕数均中心化。记基图中沿**即将加倍方向**的绕数为 $W_\parallel$。由[未偏移双盖恒等式](../continuity/winding.md#双盖恒等式)及[相位代价的二次上界](../walsh/finite/opposite.md#任意相位)，

$$
0\le a\le 2D_\parallel(\pi/2)\le\frac{\pi^2}{4}\operatorname{Var} W_\parallel.
\tag{4}
$$

也可直接看到中间一步。在两物理流加相反实相位 $\pi/2,-\pi/2$ 后，差角圈的乘积为 $\prod_\ell\cos(\pi w_\ell/2)\le\mathbf1_F$，求平均后左边是实相位特征函数平方。

## 从立方方差到热迹

假设二进立方体的方差不超过 $C$。把 $n=2^k$ 的三条边依次加倍。第一次 (4) 的上界为 $\pi^2 C/4$。由 (3)，在 $n,n,2n$ 形状上两条短边的绕数方差仍一致有界。用其中一条短边做第二次加倍，又由 (4)、(3) 得在 $n,2n,2n$ 上剩余短边的绕数方差一致有界。第三次加倍的 (4) 仍给常数上界。这也正是[波形判据](../continuity/wave.md#消去零场体压强)使用的三个形状，不过 (3) 在此只需方差。

每次加倍前后单位体积压强的差恰为 $a$ 除以新体积。故

$$
0\le p_n-p_{2n}\le C' n^{-3}.
$$

沿二进序列求和可得 $0\le p_n-p_\infty\le C'' n^{-3}$。未扭转时，各方向传递均为正算子，按本征值的 $\ell^p$ 范数单调性，单位体积对数配分函数随任一边长不增。因此夹在相邻二进尺度之间即可得到所有整数 $n\ge4$ 的同一上界。由[热迹和压强](../continuity/winding.md#热迹和压强)，这也给出定理中的热迹条件和三个形状上的统一小参数指数矩。

## 从小指数矩到三次增压

现在可取固定 $s_0>0$ 使 $\log\mathbb E e^{s_0 W_n}\le C_0$ 在所有偶数立方体上一致成立。固定这样的 $n$ 及 $\mu=s_0/n$，在每条正时间键上取 $A_e=\mu$。守恒将总偏移化成 $s_0W$。对时间长度 $n$ 和两个横向长度分别 $2^j n,2^k n$ 的矩形，用 $p_{n,2^j n,2^k n}(\mu)$ 表示带纯虚偏移的单位体积对数配分函数。保持时间长度不变，逐个横向加倍应用 (1)，得到

$$
p_{n,2^j n,2^k n}(\mu)
\le p_{n,n,n}(\mu)\le p_\infty+(C_0+C'')/n^3.
\tag{5}
$$

固定这一横截面 $B$，时间传递的每个荷 $q$ 本征值乘以 $e^{\mu q}$，仍为非负实数。最大本征值的对数除以 $|B|$ 至多为上式左侧。无偏移最大本征值的相应压强至少 $p_\infty$。因此

$$
\frac1{|B|}\sup_{q\in\mathbb Z}(\mu q-E_q(B))
\le (C_0+C'')/n^3 .
$$

任取固定的自由横截面 $B_R$，用其互不相交的平移副本尽量铺满这样的 $B$，先删掉未铺位置的边、不同小柱间的边和周期接缝边。由[纯虚偏移的单调性与平铺](../lee/potential.md#无限柱和横向平铺)，单位面积增压至少为小柱的面积比例乘小柱增压。这里先取无限时间极限，再取 $j,k\to\infty$，面积比例趋于一。对 $R$ 取上确界，得到

$$
g_\beta(s_0/n)\le (C_0+C'')/n^3 .
$$

由 $g_\beta$ 偶、凸且原点为零，选相邻的二进 $n$ 即得 $g_\beta(\mu)\le C_1|\mu|^3$ 在原点附近成立。事实上 (5) 只需要二进 $n$。

由[化学势等价定理](../lee/potential.md)，三次增压给出 $\sup_R\mathcal T_R<\infty$；再由[环面定理一](../continuity/winding.md#全部指数矩与固定端曲率)得所有固定参数的立方绕数指数矩一致有界。反向从全部参数取一个参数，再由 $\cosh x\ge1+x^2/2$ 得二进方差。零偏移压强条件、热迹条件各自也都给小参数指数矩，故上述各项互相等价。
