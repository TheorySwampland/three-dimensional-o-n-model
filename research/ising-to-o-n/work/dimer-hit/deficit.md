# 在任一次临界竖耦合测量四阶亏损

比较双层自旋重叠与同协方差高斯重叠的**对数配分函数之差**。即使两个量本身都发散，在温和的二点尺度条件下，这个差仍与单层四阶亏损同时趋于零，且有双向幂次估计。

## 定理

采用[有限窗扣除公式](subtraction.md)的归一化及临界自由态。$N=1,2$ 分别对应 Ising、XY。$K$ 是单分量协方差除以最大特征值，$v$ 是 Perron 单位向量，$Y$ 为相应缩放的自旋，$M=\sum v_i Y_i$，$d=-\kappa_4(M^1)/3$，$W=\sum_i Y_i\cdot Y'_i$ 使用独立副本。写
$$
\mathcal D(q)=-\frac N2\log\det(I-q^2K^2)-\log\mathbb E e^{qW}.
$$
假设三维方窗半径满足 $X_s/X_R\le C_0(s/R)^\eta$，$1\le s\le R$，$3/4<\eta\le 3/2$。更大的指数可取 $3/2$。固定 $q_0<1$。则对所有 $0\le q\le q_0$，
$$
\boxed{
c q^4 d\le\mathcal D(q)\le C q^4 d^\rho,
\qquad \rho=\frac{\eta-3/4}{21/4-\eta}>0 .
}
\tag{1}
$$
$c,C$ 可依赖 $q_0$ 及尺度常数。故任一固定 $0<q<1$ 的严格压力间隙与整盒的归一化四阶亏损下界等价。这里只约束压力差，不要求 $\operatorname{tr} K^2$ 有界。更具体地，当 $d\to0$，
$$
\log\mathbb E e^{qW}
=\frac N2 q^2\operatorname{tr} K^2+
\frac N2\sum_{m\ge2}\frac{q^{2m}}m\operatorname{tr}K^{2m}
+O_{q_0}(q^4 d^\rho).
$$
令 $q\downarrow0$，由 $\mathbb E W^2=N\operatorname{tr}K^2$ 得
$$
c' d \le 6N\operatorname{tr} K^4 - \kappa_4(W)\le C' d^\rho .
\tag{2}
$$
对待证的三维非高斯问题，仍需要独立证明左边所检测的间隙。

## 一层高斯化的双向比较

置 $Q(H)=\sum H_{ij}Y_i\cdot Y_j$，$t=q^2$。对任意对称且逐项 $0\le H\le K$ 的矩阵定义
$$
D(H,t)=-\frac N2\log\det(I-tKH)-
\log\mathbb E e^{t Q(H)/2}.
$$
$\|H\|_{\rm op}\le1$，故 $0\le t\le t_0=q_0^2<1$ 时行列式为正。若 $\Gamma$ 是与 $Y$ 同协方差的独立中心高斯，则
$$
\mathbb E e^{qY\cdot\Gamma}=\mathbb E e^{t Q(K)/2}.
$$
[逐项 Wick 比较](pole.md#一层高斯化)给出真实双层配分函数不超过这一混合配分函数。反向，[指数内积](subtraction.md#指数内积的测试)的 Cauchy–Schwarz 给出混合配分函数的平方不超过真实双层与高斯双层配分函数之积。取对数得
$$
D(K,t)\le\mathcal D(q)\le2D(K,t).
\tag{3}
$$

## 一层缺口的微分

用下标 $t$ 表示以 $e^{tQ(H)/2}$ 改变单层概率，记单分量协方差 $C_t$、同一探针亏损 $d_t=-\kappa_{4,t}(M^1)/3$，以及
$$
A_t=K(I-tHK)^{-1},\quad B_t=A_t-C_t,\quad b_t=v^{\mathsf T}B_t v .
$$
由[协方差比较](edge.md#先加有界的余项)，$K\le C_t\le A_t$ 逐项成立，第一步是铁磁单调性。写
$$
U_{ij;kl}=(C_t)_{ik}(C_t)_{jl}+(C_t)_{il}(C_t)_{jk}
-\operatorname{Cov}_t(Y_i^1Y_j^1,Y_k\cdot Y_l).
$$
$U$ 逐项非负，理由是同分量的 Wick 上界及与垂直分量的负关联，见[分量比较](../os/cluster.md)。旋转对称性给出
$$
\sum v_i v_j v_k v_l U_{ij;kl}=(N+2)d_t ,
$$
因为 $\mathbb E_t[(M^1)^2 |M|^2]=(N+2)\mathbb E_t(M^1)^4/3$。设 $S_t= C_t H C_t-C'_t$，则
$$
(S_t)_{ij}=\tfrac12\sum_{kl}H_{kl}U_{ij;kl},\qquad
B'_t=B_t H A_t+C_t H B_t+S_t,\qquad
\partial_t D(H,t)=\tfrac N2\operatorname{tr}(H B_t).                    \tag{4}
$$
全部矩阵在这里按逐项顺序比较。由 $Hv\le v$ 有 $A_t v\le v/(1-t)$，从而
$$
v^{\mathsf T} S_t v\le b'_t\le 2 b_t/(1-t)+v^{\mathsf T}S_t v .
\tag{5}
$$

## 不依赖泡图的下界

这部分只用 $K\ge\alpha vv^{\mathsf T}$ 逐项成立，$\alpha>0$。取 $H=K$，此时 $A_t v=v/(1-t)$。由[补偿源下界](subtraction.md#上界)在 $B=tK$ 及 $s=1$ 处应用，
$$
\frac{1-t}{2}-\log\mathbb E_t e^{(1-t)M^1}
\ge(1-t)^2\big(\tfrac12-\log\mathbb E e^{M^1}\big)
\ge(1-t)^2 d/12 .
$$
另一方面，Lee–Yang 乘积给同一左侧上界
$$
\frac{(1-t)^2}2 b_t+\frac{(1-t)^4}8 d_t .
$$
所以 $b_t+d_t\ge d/6$。由 (4)、(5) 有 $b'_t\ge\alpha(N+2)d_t/2$，积分因子及 $b_0=0$ 给出 $b_t\ge c_1 t d$。再用 $\partial_t D(K,t)\ge N\alpha b_t/2$ 积分，即得 $D(K,t)\ge c_2 t^2 d$。这不要求三维结构或任何高次迹界。

## 逐项有界的扰动

先假设 $H_{ij}\le L v_i v_j$，$L\sqrt d\le C_1$。则
$$
D(H,t)\le C_{t_0,C_1} t^2 L^2 d .
\tag{6}
$$
确实，取 $g_t=v-tHv\ge(1-t_0)v$，施加额外场 $s g_t$，定义
$$
E_t(s)=\tfrac12 s^2 g_t^{\mathsf T}v-
\log\mathbb E_t\exp(s\textstyle\sum_i g_{t,i}Y_i^1).
$$
由[补偿源方程](transport.md#逐点条件的证明)的 (10)，$\partial_t E_t(s)\le C L E_t(s)/s^2$。在 $s=d^{-1/4}$ 处，$E_0(s)\le1/8$，故 $E_t(s)\le C$。这里用 $L\sqrt d$ 有界就够，不需要它趋零。按同页 (8)，每个 $x_j=p_{j,t}s^2/2$ 有界，且 $\sum_j x_j^2\le C$，$p_{j,t}$ 为调整后探针 $g_t$ 的谱权。得 $-\kappa_{4,t}(\sum g_{t,i}Y_i^1)/3\le C d$，由逐项四阶符号及 $g_t\ge(1-t_0)v$ 得 $d_t\le C'd$。代入 (4)、(5) 有 $b'_t\le 2b_t/(1-t)+C L d$，从而 $b_t\le C t L d$。最后 $\partial_t D(H,t)\le N L b_t/2$，积分得 (6)。

## 对角带

在所给方窗取 $0<\delta\le1$，令 $E$ 只保留 $K$ 在 $|i-j|_\infty\le\delta R$ 的项，$H=K-E$。若 $\delta R<1$ 则改取 $E=0$。由[矩阵条件](subtraction.md#矩阵条件)，
$$
H_{ij}\le C\delta^{-(3-\eta)} v_i v_j,\qquad
\|E\|_{S_4}\le C\delta^{\eta-3/4},\qquad
\|K\|_{S_4}\le C.
$$
$S_4$ 是 Schatten 四范数，第二式沿相同证明将卷积核截断到半径 $\delta R$ 即得。在插值 $H_a=H+aE$ 中，相应 $A_{t,a},C_{t,a}$ 满足
$$
0\le A_{t,a}-C_{t,a}\le A_{t,a}-K
\le t K^3(I-tK^2)^{-1}
$$
逐项成立，末式逐项比较非负矩阵的 Neumann 级数。因此
$$
0\le\partial_a D(H_a,t)=\tfrac{Nt}2\operatorname{tr}(E(A_{t,a}-C_{t,a}))
\le C t^2 \|E\|_{S_4}\|K\|_{S_4}^3/(1-t_0).
$$
最后一步使用迹的 Hölder 不等式。令 $\delta=d^{1/(21/4-\eta)}$，则 $d^{1/2}\delta^{-(3-\eta)}$ 一致有界。积分并加回 (6) 得
$$
D(K,t)\le C t^2(d\,\delta^{-2(3-\eta)}+\delta^{\eta-3/4})\le C' t^2 d^\rho .
$$
合并 (3) 完成证明。该幂次来自一次截断，未作最优化。

## 对角竖边轮廓及同时读出磁化

取任意对角矩阵 $T$，$0\le T_{ii}\le q_0<1$。两层竖边指数改成 $\sum_i T_{ii}Y_i\cdot Y_i'$。对两层分别给定有限组线性自旋测试，每个分量的系数逐项绝对值至多 $L v_i$。在此竖边权下，两层联合律的任一固定阶混合矩与对应高斯双层的差均为 $O_L(d^\rho)$，隐常数亦依赖阶数、$q_0$ 及尺度常数。该结论特别适用于平方和发散但单层 $d\to0$ 的尺度。

先记
$$
\mathfrak D(B)=
-\tfrac N2\log\det(I-KB)-\log\mathbb E e^{Q(B)/2}
$$
对称且逐项 $0\le B\le q_*^2 K$，固定 $q_0<q_*<1$。沿任意逐项增加的对称插值，导数为增量矩阵与 $K(I-BK)^{-1}-C_B$ 的迹配对乘 $N/2$。后一矩阵逐项非负，所以
$$
0\le\mathfrak D(B)\le\mathfrak D(q_*^2K)\le C d^\rho .
\tag{8}
$$
取 $B=TKT$，则 $B_{ij}=T_{ii}K_{ij}T_{jj}\le q_0^2 K_{ij}$。这只是逐项不等式，**不使用 Loewner 序**。还有固定 $\delta>0$ 使 $B+\delta vv^{\mathsf T}\le q_*^2 K$ 逐项成立，因为 $K\ge\alpha vv^{\mathsf T}$ 逐项。高斯行列式在加入该秩一项后的配分比有一致上界，因 $\|K\|_{\rm op}=1$ 且矩阵谱始终与一隔开。

令 $a,b$ 为两组外源，分量的模至多 $L v_i$。将含竖边和外源的未归一矩母函数展开，逐项用 $0\le m_I\le m_I^{\rm G}$。全高斯减全自旋的系数差受两项之和控制，每一项只在一个副本取高斯矩减自旋矩，另一副本取高斯矩。这只用 $xy-x'y'\le(x-x')y+x(y-y')$ 对 $x\ge x'\ge0$、$y\ge y'\ge0$ 成立。允许复外源时先对外源取绝对值。

考虑第一项并积分掉第二个高斯。得到公共因子 $\exp(b^{\mathsf T} K b/2)$ 乘上第一层对
$$
\exp\left(Q(B)/2+(a+TKb)\cdot Y\right)
$$
取高斯与自旋期望的差，这里对 $a,b$ 已取绝对值并在分量上求和。逐项放大 $a+TKb$ 到每个分量都是 $2L v$，再整体旋转成 $s v$ 沿第一分量，$s=2\sqrt N L$。因为奇次矩消失，$\cosh(s x)$ 的偶幂系数逐项受 $e^{2s^2/\delta} e^{\delta x^2/2}$ 的系数控制，因为 $(2k)!\ge (k!)^2$。于是可用 $B+\delta vv^{\mathsf T}$ 的无源高斯与自旋差作上界，付一个固定因子，在其它分量补上正的二次项只增大该差。由 (8)，第一项是无源全高斯双层配分函数的 $O_L(d^\rho)$ 倍。第二项交换副本相同。

在零源处真实分母与高斯分母之比除有上述误差外，亦有统一正下界。这由 (3) 的同一正核证明得到，把 $\sqrt q Y$ 换为 $\sqrt T Y$ 即可。故归一化后的联合矩母函数在上述复源范围内相差 $O_L(d^\rho)$，使用 Cauchy 估计即得混合矩结论。均匀 $T=qI$ 时，高斯双层的单分量协方差，同层与跨层分别是
$$
K(I-q^2 K^2)^{-1},\qquad qK^2(I-q^2 K^2)^{-1}.
$$
