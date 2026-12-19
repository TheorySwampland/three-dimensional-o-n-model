# 从局部磁预测差到半密度得分差

在 [raw](raw.md) 的原始白噪声方案中，足够快的裁剪不必对所有隐藏事件成立。本节证明，只需控制**磁场的一阶条件均值**在中心小格上的均方变化。设 $0<\Delta<3/4$，使用 [fisher](fisher.md) 的预测、同步运动、无碰撞磁矩及区域分隔输入。所有估计先在单位观测尺度 $Y=\Phi+W$ 上作出。

## 结论

取支在单位球内的光滑半密度速度 $u$，约定 $A=u\cdot\nabla+\tfrac12\operatorname{div}u$。$A$ 在数据的 $L^2$ 坐标空间中反对称。标签 $0,1$ 分别表示只给定 $B_R$ 中的真实报告，或再给定 $B_R^c$ 上的真实磁场。记相应的得分和磁场均值为 $S_i^u,m_i$。给定真实外部后，额外加入球外报告只给出独立的外部噪声。令
$$
\eta_R^2=\mathbb E\int_{B_2}|m_1(x)-m_0(x)|^2\,dx,\qquad R\ge10 .
$$
在上述前提下，存在 $c>0$、有限 $m$ 及 $C$，使
$$
\boxed{\qquad
\|S_1^u-S_0^u\|_2\le C\|u\|_{C^m}\,\eta_R^c .
\qquad}
\tag{1}
$$
特别地，若 $\eta_R$ 具有任意多项式幂的衰减，[raw](raw.md) 所需的裁剪 (11) 成立。这里指标 $\eta_R$ 不含速度，也不是起点到终点的最坏相关。它仍需在目标模型证明。

## 中心一格的两个密度

把速度用有限个固定小格分解并归一化，每次在一个格 $C$ 的中心深处支撑。小格宽 $\ell$ 在下文选定后不随 $R$ 变化。只需对每个这样的 $u$ 证明 (1) 的归一化版本。令 $\mathcal E_i$ 为上述两个信息分别删去 $Y_C$ 后的记录。用 $\Gamma$ 表示 $C$ 上的标准白噪声。记 $p_i(y)$ 为给定 $\mathcal E_i$ 后 $Y_C$ 相对于 $\Gamma$ 的密度。若 $\nu$ 是 $\mathcal E_1$ 的真实律，$p_0$ 视为只用较少信息的函数，则
$$
dP(\mathcal E_1,y)=d\nu(\mathcal E_1)\,p_1(y)d\Gamma(y),\qquad
p_0=\mathbb E_\nu[p_1\mid\mathcal E_0].
\tag{2}
$$

写 $D$ 为白噪声方向导数，$H=L^2(C;\mathbb R^N)$。记 $\mathfrak A$ 为在密度上进行半密度数据搬运的生成元，即
$$
(\mathfrak A G)(y)=\left.\partial_t G(e^{-tA}y)\right|_{t=0}.
$$
它在第 $n$ 阶 Wiener 核上为 $\sum_{j=1}^n A_j$，这里 $A_j$ 作用在第 $j$ 个空间坐标。仅在本文获得相应导数界的核上使用。则有
$$
D\log p_i=m_i|_C,\qquad
S_i^u=\mathfrak A p_i/p_i .
\tag{3}
$$
第一式按测试积分，来自对单位高斯平移的分部积分，或由逐坐标生成函数得到。第二式用 $e^{tA}$ 对白噪声是正交作用，且速度不碰 $\mathcal E_i$ 的记录。两式在各自真实律下几乎处处成立，零密度处的比值可取零。

## 统一的导数控制

对固定小 $\sigma>0$，记 $H_\sigma$ 为零延拓到全空间后的 $H^\sigma$ 范数。对任意事先固定的 $q\ge8$，可将 $\ell$ 取充分小，使
$$
\begin{aligned}
M_i={}&1+\|p_i\|_{L^q(\Gamma)}+\|\mathfrak A p_i\|_{L^q(\Gamma)}
+\|D p_i\|_{L^q(\Gamma;H_\sigma)}\\
&+\|D^2p_i\|_{L^q(\Gamma;H_\sigma\otimes H)}
 +\|D\mathfrak A p_i\|_{L^q(\Gamma;H_\sigma)},\\
&\hspace{28mm}\mathbb E_\nu[M_0+M_1]\le C_q .
\end{aligned}
\tag{4}
$$
$\sigma$ 只需依赖 $\Delta$ 的余量，可以在 $q$ 之前固定。这里对外部数据只有一阶矩界。

**局部化。** 先在一个包住中心格、且完全落在 $B_R$ 内的固定大立方体 $Q$ 上给定全部报告，同时给定 $Q^c$ 的真实磁场。考虑给定这些数据中除 $Y_C$ 以外的部分后，$Y_C$ 的条件密度。可以给定更多外侧白噪声，因为它们独立。标签 $0,1$ 的密度是这一密度对相应外侧数据再条件期望的结果，故只需证明这个固定大小的问题。

**带一阶空间正则的根簇。** 用 [fisher](fisher.md) 式 (21) 的连通簇。令格 $C$ 为根，额外将距其中心 $128\ell$ 内的所有格与根相邻。选 $\ell$ 远小于 $C$ 到 $Q^c$ 的距离，确保这一区域中所有格都有边长 $\ell$。故额外邻接度为绝对常数，不影响簇求和。若 $S$ 是含根的活动簇，$\mathcal E_S$ 仍为不在邻壳内的真实外场。各活动格内的点均有本格同阶的空隙，且所有根格点都落在同一大空隙球的深处。

在多重核 $M$ 和它沿半密度流的导数 $\dot M$ 上，若 $x_i$ 是任一根格槽，[同步运动](../../ward/motion.md) 的一、二阶估计给
$$
\|M\|_2+\|\dot M\|_2+
 d_i(\|\nabla_i M\|_2+\|\nabla_i\dot M\|_2)
\le C^n n^P(1+|\log d_*|)^P \prod_j d_j^{-\Delta}.
\tag{5}
$$
范数取 $\mathcal E_S$ 的真实律，$d_i$ 及 $d_*$ 如 [fisher](fisher.md) 式 (20)。为取得单个空间导数，可用支在半径 $c d_i$ 小球内、中心值为 $d_i e_k$ 的速度，Lipschitz 范数统一。其余槽在球外。与 $u$ 的同时运动一起用多项式参数路径及极化即可。求导时 $u(x_i)$ 的导数会产生 $\nabla u$ 乘一阶项，密度因子也需微分，均在 (5) 的界内。将 $u$ 的有限阶范数按根格长度预先归一化可使每阶点因子统一，额外允许整体固定次幂的 $\ell^{-1}$。

下面以 $M$ 为例讨论分数范数。$|x_i-x'_i|<c d_i$ 时沿线积分 (5)，该段各最近距离至少为原来的一半。其余位移用两端的零阶界，并注意此时 $|x_i-x'_i|\ge c' d'_i$。故在 $i$ 槽作 $H^\sigma$ 差商平方积分，只多出 $C d_i^{-2\sigma}$ 的成本。跨根格边缘的零延拓另付
$C\,\operatorname{dist}(x_i,\partial C)^{-2\sigma}$。取
$$
\Delta<\delta_1<\delta_2<3/4,\qquad
0<\sigma<\min\left(\frac{\delta_1-\Delta}{2},
                    \frac{\delta_2-\delta_1}{2\delta_2}\right).
$$
近点幂和对数损失可先吸入 $\delta_1$。用 Hölder 指数 $\delta_2/\delta_1$ 和其共轭处理边缘项。后一积分有限，按归一化格体积只付固定 $\ell^{-2\sigma}$。前一积分应用 [fisher](fisher.md) 式 (24) 的 $\delta_2$ 版本，所得逐格阶乘至多仍为 $\prod n_C!$。对 $\dot M$ 同理。于是多重根格核及速度导数在任选一个根槽有 $H^\sigma$ 正则，所有成本保留了逐格几何可和性。

**从核到随机密度。** 对根格 $Y_C$ 作 Wiener 展开，给定其余格数据 $e$。若先只观测其余有限多个格的有限坐标，根格可保留完整白噪声空间。真实外侧分布的密度正好抵消 $p(\cdot\mid e)$ 分母，因而所需的外侧 $L^1$ 范数就是联合密度在其余高斯坐标和真实外磁场上的混合 $L^1$ 范数，内层取 $\Gamma_C$ 的 $L^q$。根格不活动的一项与 $y$ 无关，成本为一。其余项中，外格似然只乘不含根格的数据，按 [fisher](fisher.md) 式 (22) 先积成一。对活动簇，先用 Minkowski 及 Cauchy–Schwarz 将其余坐标留在 $L^2$，再在根格上用高斯超收缩，付 $(q-1)^{n_C/2}$。$D,D^2$ 在 Wiener 核中至多再付固定次幂的 $n_C$。式 (5) 的求积给出这些导数所需的一个自由根槽的 $H^\sigma$ 界。取 $\ell$ 足够小，根簇几何和仍收敛。

最后穷尽非根格的报告。给定 $Q^c$ 真实记录，从有限格有限坐标递增至其余全部报告，对应根格条件密度 $p^{(j)}$ 在真实外侧数据与独立 $\Gamma_C$ 的乘积空间上是非负鞅。其 $L^q(\Gamma_C)$ 范数的外侧一阶矩一致有界，而且逐外记录有 $\int p^{(j)}d\Gamma_C=1$。故该鞅一致可积。具体地，外侧范数超过 $L$ 的部分质量至多 $C/L$，其余部分按 $L^q$ 控制。极限于是给出完整报告下的条件密度。

对几乎每个外记录，完整的五项范数和的下极限有限，且联合空间的 $L^1$ 收敛可先取一个逐外记录 $L^1(\Gamma_C)$ 收敛的子列。在该列上再按每个外记录取范数和的下极限，由 $q>1$ 时相关空间自反、各导数图闭合，弱极限必为同一密度及其导数。用 Fatou 即得 (4)。这里无需断言导数在外记录上具有高于一的矩。$p_i$ 的真磁梯度等式可直接对柱测试按白噪声分部积分，再条件化外记录得到。得分等式由根格半密度流对完整条件律的作用得到。


式 (3) 的磁均值在 $P\times C$ 上确实平方可积。条件于同一外侧数据，把根格精度从一提高至二。缩小 $\ell$ 后 (4) 的密度界仍成立，因为 Hermite 核至多多付 $2^{n_C/2}$。于是精度二的根格条件报告相对熵满足
$$
\mathbb E_\nu D(P_{2\mid e}\Vert\Gamma)\le
 2\mathbb E_\nu\log\|p_{2\mid e}\|_{L^2(\Gamma)}\le C.
$$
用 [information](information.md) 的有限坐标均值平方积分恒等式及单调性，在精度一至二之间积分，再穷尽坐标，就得到所需的磁均值二阶界。它也说明 $\eta_R$ 有意义。

## 数据坐标的平滑及交换子

取非负、光滑、紧支、质量一的偶卷积核，且其傅里叶变换非负，例如用一个光滑概率窗的自相关。令 $P_\delta$ 为零延拓、以宽度 $\delta$ 卷积后限制回 $C$ 的算子。它是 $H$ 上的正自伴收缩。令 $Q_\delta=\Gamma(P_\delta)$ 是高斯空间上的二次量化，即在第 $n$ 阶核上作用 $P_\delta^{\otimes n}$。若 $Y,Y'$ 独立服从根格参照律，则
$$
\widetilde Y=P_\delta Y+(1-P_\delta^2)^{1/2}Y',\qquad
Q_\delta G(Y)=\mathbb E_{Y'}G(\widetilde Y).
$$
在这一节 $Y$ 用作参照白噪声坐标，不是物理报告的联合律。以下常数可依赖固定根格与归一化速度上界。

首先，对 $2\le l<\infty$，
$$
\|G(Y)-G(\widetilde Y)\|_{L^l(\Gamma\otimes\Gamma)}
 \le C_l\delta^\sigma\|D G\|_{L^l(\Gamma;H_\sigma)} .
\tag{6}
$$
取 $\Omega=\arccos P_\delta$，在 $0\le t\le1$ 上作
$Y_t=\cos(t\Omega)Y+\sin(t\Omega)Y'$。导数是 $\Omega$ 作用于一份与 $Y_t$ 独立的白噪声。条件高斯矩及 $t$ 积分给以 $\|\Omega D G\|$ 为成本的界。由 $(\arccos z)^2\le C(1-z)$ 及卷积的傅里叶表示，
$\|\Omega f\|_H^2\le C\delta^{2\sigma}\|f\|_{H_\sigma}^2$，即得 (6)。先对有限坐标多项式作此计算，再在相应图范数下通过极限。

其次，$A$ 与平滑的交换子满足
$$
\|[A,P_\delta] f\|_H\le C\delta^\sigma\|f\|_{H_\sigma},
\qquad
\|P_\delta A\|_{\rm HS}\le C\delta^{-5/2}.
\tag{7}
$$
为核对第一式，写卷积核为 $\rho_\delta$，交换子核是
$$
(u(x)-u(z))\cdot\nabla\rho_\delta(x-z)
 +\tfrac12(\operatorname{div}u(x)+\operatorname{div}u(z))\rho_\delta(x-z).
$$
其绝对值至多为 $C\delta^{-3}$ 乘 $|x-z|\le C\delta$ 的指标。对常数的作用为 $O(\delta)$，因为速度紧支于格内。先减去 $f(x)$ 再用分数平移界即得第一式。第二式将导数移给卷积核，在三维每次导数增加 $\delta^{-1}$。

在 Wiener 核上逐槽展开交换子并用平方和，得
$$
\|[\mathfrak A,Q_\delta]G\|_2
\le C\delta^\sigma
\left(\|DG\|_{L^2(H_\sigma)}
       +\|D^2G\|_{L^2(H_\sigma\otimes H)}\right).
\tag{8}
$$
确实，第 $n$ 阶有 $n$ 项，每项只需一槽使用 (7)，其余槽收缩。三角不等式后平方至多付 $n^2=n+n(n-1)$，正由两种导数支付。交换子恒等式也可对 $e^{tA}$ 的有限位移写出，再在分布意义下求导，因此不要求每个槽都有完整一阶空间导数。由 (6)、(8)，
$$
\|\mathfrak A G-\mathfrak A Q_\delta G\|_2\le C\delta^\sigma
\left(\|D\mathfrak A G\|_{L^2(H_\sigma)}
      +\|DG\|_{L^2(H_\sigma)}
      +\|D^2G\|_{L^2(H_\sigma\otimes H)}\right).
\tag{9}
$$
平滑后的作用还满足逐参照坐标的界
$$
|\mathfrak A Q_\delta G(Y)|
\le \|P_\delta A Y\|_H\ \mathbb E_{Y'}\|D G(\widetilde Y)\|_H .
\tag{10}
$$
这是对 $Q_\delta G(e^{-tA}Y)$ 求导，$P_\delta A$ 为 Hilbert–Schmidt 所以右侧第一项确实定义。由高斯矩与 (7)，该项在任意固定 $L^l$ 中至多为 $C_l\delta^{-5/2}$。

## 两种对数的差

令 $a=\sigma/20$，$\lambda=\delta^a$，并选固定 $q$ 充分大，使 $q(\sigma-2a)/4>4$。取光滑 $\ell_\lambda$，在 $p\ge\lambda$ 时为 $\log p$，低于 $\lambda/2$ 时为常数，前两阶导数绝对值至多 $C_j\lambda^{-j}$。对固定外记录置
$$
G=\ell_\lambda(p_1)-\ell_\lambda(p_0),\qquad
\mathcal B=\{M_0+M_1\le\delta^{-a}\},\qquad
\mathcal V=\{p_0(Y),p_1(Y)\ge 2\lambda\}.
$$
$\mathcal B$ 只看外记录，$\mathcal V$ 的写法表示两个密度都大于等于 $2\lambda$。在联合真实律下
$$
P((\mathcal B\cap\mathcal V)^c)\le C\delta^a.
$$
第一项由 (4)，第二项分别在各自的边际上积小密度。由 [filter](filter.md) 式 (1)，得分差在 $L^{7/3}$ 中有统一界，于是坏集上的一阶绝对矩至多为 $C\delta^{4a/7}$。

在好集上 $S_1^u-S_0^u=\mathfrak A G$。在 $\mathcal B$ 上，由链式法则及 (4)，(9) 的括号至多 $C\delta^{-4a}$。例如
$D\mathfrak A\ell_\lambda(p)=\ell_\lambda''(p) Dp\,\mathfrak A p+\ell_\lambda'(p)D\mathfrak A p$，各项用 Hölder 即得。乘数据密度 $p_1$ 时至多再付 $\delta^{-a}$，故换成 $\mathfrak A Q_\delta G$ 的真实一阶成本至多 $C\delta^{\sigma-5a}$。

在 (10) 中对 $p_1(Y)\|P_\delta A Y\|$ 用 Cauchy–Schwarz 和两项的四阶矩，得到
$$
\mathbb E_P[\mathbf1_{\mathcal B\cap\mathcal V}|\mathfrak A Q_\delta G|]
\le C\delta^{-5/2-a}
 \left(\mathbb E_{\nu,\Gamma,\Gamma}
 [\mathbf1_{\mathcal B\cap\mathcal V}\|DG(\widetilde Y)\|_H^2]\right)^{1/2}.
\tag{11}
$$
若 $\widetilde Y$ 上两密度仍至少为 $\lambda$，则由 (3)
$\|DG(\widetilde Y)\|_H=\|(m_1-m_0)(\widetilde Y)\|_H$。在 $\widetilde Y$ 的参照律中用 $p_1(\widetilde Y)\ge\lambda$ 换回真实律，这一部分在 (11) 的括号开方后至多付 $\lambda^{-1/2}\eta_R$。

若在 $\mathcal V$ 上有一密度从 $2\lambda$ 以上降到 $\lambda$ 以下，至少一个 $p_i$ 的变化量大于 $\lambda$。在 $\mathcal B$ 上用 (6) 和 (4)，条件于外记录，该事件在双参照律中的概率至多 $C_q\delta^{q(\sigma-2a)}$。同时 $\|DG(\widetilde Y)\|_{L^4(H)}\le C\delta^{-2a}$，故此部分在 (11) 的括号开方后至多为
$C_q\delta^{-2a+q(\sigma-2a)/4}$。

综合各项，减小 $\delta$ 并取 $q$ 如上，得到
$$
\|S_1^u-S_0^u\|_1
\le C\left(\delta^{4a/7}+\delta^{-3}\eta_R\right).
$$
取 $\delta=\eta_R^{1/4}$，在 $\eta_R$ 大时用平凡界，在 $\eta_R=0$ 时令 $\delta\downarrow0$。最后以 $L^1,L^{7/3}$ 插值得 $L^2$，其中 $L^1$ 的权为 $1/8$。这给出 (1)，可取 $c=a/56$。

## 适用范围

这里把完整真实外部对一阶变分的影响降为其对中心磁均值的影响。没有将后者降为无条件二点函数，也未以两个弱附加报告的互信息代替它。关键量是
$$
\mathbb E\|\mathbb E[\Phi|_{B_2}\mid Y_{B_R},\Phi_{B_R^c}]
-\mathbb E[\Phi|_{B_2}\mid Y_{B_R}]\|_{L^2(B_2)}^2 .
$$
这是真实外部对一个局部后验预测的额外解释方差。由正交投影关系，它也等于两项磁预测平方范数之差。
