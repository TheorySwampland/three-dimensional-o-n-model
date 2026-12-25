# 两荷源沿热流的逐级比较

**研究推导，待复核。** 取三维零场最近邻铁磁 XY，在自由磁化率端点 $\beta_\chi$ 固定自由态。下面的格点估计对任意温度的平移不变自由态也成立。只改变**测试的形状**，不改变边耦合。[任意正边增强的首根单调性](../../non-gaussianity/zeroedge/README.md)不作为前提。

## 两种独立称重

记 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\mathbb E z_x\bar z_0$。此处先不作格距归一，取非负绝对可和的 $f,g$，
$$
 H(w;f,g)=\mathbb E\exp\left(t\sum_x(f(x)z_x+g(x)\bar z_x)\right),
 \qquad w=t^2,\qquad V(f,g)=\sum_{x,y}f(x)g(y)G(x-y).
$$
按[两荷源的乘积式](../source.md#格点量)把负实根的负倒数降序记为 $\lambda_j(f,g)$，计重数，不足补零。记
$$
 U_m(f,g)=\sum_{j=1}^m\lambda_j(f,g),\qquad
 B_m(f,g)= V(f,g)-U_m(f,g).
$$
这里 $U_1$ 是首个参数。未缩放的绝对可和测试上，$\sum_j\lambda_j=V$，因为 $|H(w)|\le\exp((\|f\|_1+\|g\|_1)\sqrt{|w|})$ 排除了指数一次项。取连续场极限时仍用上述 $B_m$ 的定义，以保留可能的指数项。

固定 $g$ 时 $U_m$ 关于 $f$ 凸，$B_m$ 关于 $f$ 凹。两者都逐坐标不减，且一次齐次。交换两窗仍成立。特别地，
$$
 \sum_j|\lambda_j(f,g)-\lambda_j(f',g')|
 \le V(|f-f'|,g)+V(f',|g-g'|).                                       \tag{1}
$$

**证明。** 在有限图取[非负系数两荷源稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用) $P$，在零点归一，各项正负荷总次数相同。固定 $g$，取 $d$ 不小于正荷总次数及 $m$。实齐次多项式
$$
                   Q(s,u)=s^d P(u,g/s)
$$
在 $s$ 和 $u$ 的各坐标虚部均正时无零点。的确可以将 $u,g/s$ 分别乘 $-\mathrm i,\mathrm i$ 而不改变 $P$，所得各坐标实部为正。$g$ 有零坐标时用 Hurwitz 定理逼近，$Q(s,0)=s^d$ 排除恒零。特别对任意实 $u$，作为 $s$ 的首一多项式所有根均实，故 $Q$ 沿 $e=(1,0)$ 双曲。对 $u\ge0$，$Q(s,u)=\prod_j(s+\lambda_j(u,g))$，这里 $\lambda_j$ 暂指多项式的参数，含补零。

由 [Gårding 定理](https://people.orie.cornell.edu/aslewis/publications/01-hyperbolic.pdf#page=4)，沿固定方向的最大特征根是次线性的。对 $m$ 项和也适用。确实记 $\alpha_j(y)$ 为 $Q(te-y)$ 的根，把
$$
     \prod_{|I|=m}\left(\sum_{j\in I}\alpha_j(y)\right)
$$
写成基本对称式的多项式，得到齐次多项式。因 $\alpha_j(te-y)$ 为 $t-\alpha_j(y)$ 的一个排列，它仍沿 $e$ 双曲，最大特征根是前 $m$ 项均值。在 $y=(0,u)$ 时即得所需凸性。增大 $u$ 一个非负方向时，$Q(s,u+zh)$ 对 $s,z$ 是稳定的。作为实 $z$ 的有序函数，每个 $s$ 根不增。在根互异处，其 $z$ 导数若为正，代入稍带正虚部的 $z$ 即违背稳定性。一般先在实多项式环扣除重复不可约因子，各剩余分支只有有限多个例外 $z$，用连续性跨过。故每个 $\lambda_j$ 逐坐标不减。

有限逼近的 $\sum_j\lambda_j$ 等于一次系数。经多项式逼近、体积耗尽及绝对可和测试的截断，每个前缀按局部零点计数收敛，一次系数也收敛，故 $U_m,B_m$ 的结论保持。(1) 先把两窗分别换成逐点最大值，再用单调性和一次系数上界。此证明也适用于任意固定的同单位极限，只要有关矩和两荷源函数在紧集上一致收敛。

## 热位移和正余项

取 $\tau_y g(x)=g(x-y)$，$P_t=\exp(t\mathcal L)$，其中 $\mathcal L$ 为标准格点 Laplace 算子，每个邻点率一。写
$$
 U_m(t,y)=U_m(P_t f,\tau_y P_t g),\quad
 V(t,y)=V(P_t f,\tau_y P_t g),\quad B_m(t,y)=V(t,y)-U_m(t,y).
$$
则对每个 $s,t\ge0$，
$$
 \boxed{
 \begin{aligned}
 V(t+s,\cdot)&=P_{2s}V(t,\cdot),\\
 U_m(t+s,\cdot)&\le P_{2s}U_m(t,\cdot),\\
 B_m(t+s,\cdot)&\ge P_{2s}B_m(t,\cdot).
 \end{aligned}}                                                     \tag{2}
$$
的确两组测试分别是独立随机平移的平均。逐组取 Jensen，再将第一组的平移挪至第二组，相对位移恰服从 $P_{2s}$。更一般地，两组可以分别任取平移的混合，此时右侧使用两独立混合的相对位移。这里不假定 $U_m$ 在两组变量上联合凸。

对 $\beta_\chi$ 的非零窗，$V(t,y)>0$。定义反向转移
$$
 K_{t,t-s}(y,x)=\frac{P_{2s}(y,x)V(t-s,x)}{V(t,y)},\qquad 0\le s\le t.
$$
它们给出从任意末时间倒行至零的 Markov 链。令 $A_m=U_m/V$，沿该链从大至小的时间，$A_m$ 是 $[0,1]$ 值次鞅。若 $t_0>t_1>\cdots>t_n\ge0$，相应读数为 $A^{(j)}$，则有
$$
 \sum_{j<n}\mathbb E\left[
    (A^{(j+1)}-A^{(j)})^2
   +2 A^{(j)}\big(\mathbb E[A^{(j+1)}\mid Y_{t_j}]-A^{(j)}\big)\right]
   =\mathbb E[(A^{(n)})^2-(A^{(0)})^2]\le1 .                        \tag{3}
$$
这对所有末时间和初始位置一致。将 $A_m$ 换为各参数除以 $V$ 所组成的 $\ell^2$ 向量，也有
$$
              \sum_{j<n}\mathbb E\|a^{(j+1)}-a^{(j)}\|_2^2\le1.        \tag{4}
$$
因为 $a^{(j)}$ 各项递减，(2) 对每个 $m$ 成立，分部求和给
$\langle a^{(j)},\mathbb E[a^{(j+1)}\mid Y_{t_j}]-a^{(j)}\rangle\ge0$。式 (3)、(4) 是**移动的两窗**上的结论。固定 $y=0$ 而改变 $t$ 不是这条次鞅。

## 格点漂移的精确分解

由 (1) 及 $P_t$ 在 $\ell^1$ 的可微性，$U_m(t,y)$ 一致局部 Lipschitz。取几乎处处的密度
$$
   D_m(t,y)=2\mathcal L U_m(t,y)-\partial_t U_m(t,y)\ge0 .
$$
由 (2)，有
$$
 B_m(t,\cdot)=P_{2t}B_m(0,\cdot)+
                    \int_0^t P_{2(t-u)}D_m(u,\cdot)\,du .             \tag{5}
$$
在原格上对每个分量可直接积分 $P_{2(t-u)}U_m(u,\cdot)$ 的导数，因为核与导数 $\ell^1$ 范数有界。式 (5) 把未闭合的差额写成非负量，且 $D_m$ 是首 $m$ 参数在邻点平移之间的两次 Jensen 损失率。令 $f=g=\mathbf1_{\{0\}}$ 时，时间 $t$ 展宽为 $\sqrt t$ 的同心磁窗。为控制中心的归一化首根，仍需处理正源项在 $u\asymp t$ 的部分；(3) 不会自动给中心漂移可和。
