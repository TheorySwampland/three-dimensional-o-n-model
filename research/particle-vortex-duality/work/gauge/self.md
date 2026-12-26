# 单流二阶修正中的局部核与两条传播线

**研究推导，待复核。** 本页用[末层展开](expansion.md)的内盒矩递推多保留一个系数。在选参数时，粗指数衰减率中有一项可在选 $d$ 之前保留。这使不明的局部二次项与矢量加径向的传播能够分开。

## 有限环面上的二阶式

仍用 $E_0=e^{-\ell}=e\sqrt d$，$O_*$ 允许乘 $\ell$ 的固定多项式。$C=H^{-1}$，$U_k$ 为经典能量的 $k$ 阶导数，$R_k$ 为[其余光滑项](expansion.md#附加的已有输入)在零处的导数。定义
$$
\begin{aligned}
t_i&=(R_1)_i+\tfrac12\sum_{jk}(U_3)_{ijk}C_{jk},\\
K_{ij}&=-(R_2)_{ij}-\tfrac12\sum_{kl}(U_4)_{ijkl}C_{kl}
             +\sum_k(U_3)_{ijk}(Ct)_k,\\
V_a&=U_3(Ca,\cdot,\cdot).
\end{aligned}
$$
$V_a$ 是对称矩阵，$a$ 为末层标签的线性测试。令 $\bar K$ 是对 $K$ 的全粗格平移平均。对两枚粗面对应的标签表 $a=(0,D^*w),\ b=(0,D^*w')$，直径至多 $\ell^2/100$，真实读数记作 $X_a,X_b$。则
$$
\boxed{\quad
\mathbb E X_a X_b
=a^\mathsf T C b+(Ca)^\mathsf T\bar K(Cb)
+\tfrac12\operatorname{Tr}(V_a C V_b C)+O_*(E_0^3).
\quad} \tag{1}
$$
矩阵 $C,U_3$ 本身在粗格平移下不变，见[标签的三阶式](label.md#粗细三阶恒等式)。如果 $a$ 只测粗面，则 $Ca$ 只占键槽，故 $V_a$ 只剩站对键与相反的一块。在迹中二者给相等贡献，正好抵消系数 $1/2$。以下记站对键矩阵为 $J_a$，迹项即
$$
\mathcal B(a,b)=\sum_{i,j,k,l}(J_a)_{ij}(C_s)_{ik}(C_B)_{jl}(J_b)_{kl}.
\tag{2}
$$
$i,k$ 为站点，$j,l$ 为键，$C_s,C_B$ 是标签 $C$ 的相应两块。

## 形式计算与线性项的去除

用[高斯平移的证明](expansion.md#读取四次系数)中的 $W_1,W_2$ 及纯形式变量 $u$。对源 $j$，忽略与源无关的常数，形式生成函数的对数到 $u^2$ 为
$$
\tfrac12 j^\mathsf T Cj-u\,\mathbb E W_1(G+Cj)
+u^2\left[-\mathbb E W_2(G+Cj)
+\tfrac12\operatorname{Var}W_1(G+Cj)\right],\qquad G\sim\mathcal N(0,C).
$$
故线性系数是 $-u t^\mathsf T Cj$，二次导数在 $u=1$ 截断求和后是 (1) 前三项，暂用 $K$ 代 $\bar K$。具体地，$W_2$ 给 $K$ 的前两项。$W_1(G)$ 与 $U_3(Ca,Cb,G)$ 的协方差给末项。两个二次高斯多项式 $U_3(Ca,G,G)/2$ 与 $U_3(Cb,G,G)/2$ 的协方差给 (2)。

从形式原矩传到真实矩时须处理两个形式一阶矩的乘积。这里给出不要求 $R$ 平移不变或共轭不变的办法。对一个固定方向的单面 $a$，记 $m_z=-t^\mathsf T C a_z$，$a_z$ 为其所有平移。由 (2) 型导数绝对和界及 $C$ 的行和，$\max_z|m_z|=O(E_0)$。真实单面在每个位置均有零均值。对[双向倾斜](expansion.md#双向比较)的平移和改用
$$
\sum_z \operatorname{sgn}(m_z)\,\widehat F_z ,
$$
$\widehat F_z$ 是同一方向的截断主值面角。该真实期望仍为零。符号是各有限环面预先定下的确定数。因其模不超过一，式 (3) 的每一步都适用，无分量中心的内盒一阶矩按[有限递推](expansion.md#有限阶递推)是 $m_z+O_*(E_0^3)$。取两向比较得到
$$
\frac{1}{\mathcal V}\sum_z |m_z|\le O_*(E_0^3).
$$
因此对任意相对平移，形式两个均值之积的平移平均只有 $O_*(E_0^4)$。再对二阶原矩用相同的双向比较和极化，改回真曲率的误差见[面角耦合](coarse.md#回到真曲率)。得到 (1)。在整个推导中不对有符号分量展开直接套用概率不等式。

## 在选粗格距前保留衰减率

存在固定 $\gamma_*>0$，可以在选择 $d$ **之前**取定，使得
$$
|(U_k)_{i_1\ldots i_k}|\le C_d E_0^{k-2}e^{-\gamma_*\operatorname{diam}\{i_j\}}
\quad(k=2,3,4),\qquad
|(R_2)_{ij}|\le C_d E_0^2 e^{-\gamma_* d(i,j)} .
\tag{3}
$$
这里距离以粗格步为单位。说明其依据，因为仅从最后 `FamT` 的 $1/C_t$ 不能推出所需的先后次序。

沿用 [`TPre` 的参数顺序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132)。在 [`famT` 的证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L199-L270)，`GE` 是用 [`loc_fam`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L52-L111) 取原始的 `gM`，`GW` 用同一引理取 `A.γ`。在最后一步 `to_rate` 之前，将某一站四个标签一起归零，第 $z$ 项的变化是
$$
2C_e E_0^{-2} e^{-g_M(d(z,i)-1)},\qquad
2C_W e^{-\gamma_A(d(z,i)-1)}
$$
以内，分别对应两种输入。两指数 $g_M,\gamma_A$ 已在类及基数据中先于 $d$ 取得。此处只保留指数，不需要全纯球半径的比例常数独立于 $d$。径向对数项是单站的。按[多槽导数的估计 (2)](expansion.md#附加的已有输入)，以最远标签处的归零差作 Cauchy 估计，用一半指数供对 $z$ 求和。可取 $\gamma_*=\min(g_M,\gamma_A)/4$。$C_d$ 也可依赖其它先定数据。

由 $C$ 的一致行和、$t$ 的 $O(E_0)$ 上界及 (3)，对某个仍在 $d$ 前固定的 $\gamma_0>0$ 有
$$
|K_{ij}|+|\bar K_{ij}|\le C_d E_0^2 e^{-\gamma_0 d(i,j)} .
\tag{4}
$$
这里 $C$ 进入 $K$ 的每个收缩都只需大小界或行和，不用其可能随 $d$ 变慢的衰减率。

## 二阶余项的加强

在 (1) 中可将误差改为 $O_*(E_0^4)$。这一步只为[阈下速率](density.md#阈下的速率)所需。具体地，在[内盒矩递推](expansion.md#内盒的分部积分)中再加
$$
W_3(x)=\tfrac16 R_3(x,x,x)+\tfrac1{120}U_5(x,x,x,x,x).
$$
`FamB` 的差是全纯函数，[式 (2) 的证明](expansion.md#附加的已有输入)也给第六阶导数的相同界，故逐坐标 Taylor 余项为 $O_*(E_0^4)$。以 $u^3 W_3$ 加入形式运算并在 $u^4$ 前截断。各带 $W_j$ 的步数合计至多三次，所增新指标的次数至多三，故从二次单项式出发仍能沿用原盒的截断半径与尾界。$W_j(-x)=(-1)^jW_j(x)$，所以偶原矩中 $u^3$ 的系数严格为零。这是形式变量的奇偶性，不要求原参数为 $E_0$ 的幂级数。两个一阶矩乘积的平均已为 $O_*(E_0^4)$，真实主值耦合的 Cauchy–Schwarz 代价也在这一量级内。

## 整个空间平面

为读零空间动量，在某两个确定时间层上对粗面表作全空间平移和，再除以横向面积的格点数。等价地，一枚面固定，另一枚面取所有相对空间位移之和。时间层的固定有限线性组合也适用，只须系数一致有界。这里给出 (1) 在这种求和下的用法。

先只保留 $|z|_\infty\le\ell^2/1000$ 的相对平移，时间差固定，$\ell$ 充分大。和式误差仍为 $O_*(E_0^3)$。右端三个主项可以在有限环面先补回所有相对平移，因 $C$、(3)、(4) 都有对 $M,N,\ell$ 一致的指数尾，衰减率在此允许依赖 $d$，误差 $O_d(e^{-c_d\ell^2})$。左边先按真实矩取层极限再过连续聚点，此后由[共同隙](family.md#共同结论)与 $Y$ 的一致 $L^2$ 界补尾，也只付 $O_d(e^{-c_d\ell^2})$。因此即使有限环面真实配分的空间聚簇常数不一致，平面平均的比较仍成立。对于 $\bar K$ 无需预设其热力学极限，在使用比较时只保留 (4) 的一致上界。
