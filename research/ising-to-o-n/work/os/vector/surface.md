# 任意 Gibbs 态之间的相对熵小于表面积阶

取[平行层比较](bridge.md)的三维模型和 $m_*=0$ 的假设。记 $\mathcal D$ 为该温度的**全部** Gibbs 态，$\pi$ 为唯一平移不变 Gibbs 态。令 $Q_L=[-L,L]^3\cap\mathbb Z^3$。则
$$
 \boxed{\quad
 \lim_{L\to\infty}\frac1{L^2}
       \sup_{\eta,\zeta\in\mathcal D}D(\eta_{Q_L}\Vert\zeta_{Q_L})=0 .
 \quad}                                                               \tag{1}
$$
不要求两态平移不变、内部正交不变或由铁磁有限图逼近。交换两态同样适用。也允许这两个态来自更大的有限图，只要求在 $Q_L$ 以及距离趋于无穷的邻域内有原模型的 DLR 核。不同有限图可以在该邻域以外采用不同边界。平移不变性只在参考态上使用。

## 以平稳层律计费

记 $B=[-l,l]^2\cap\mathbb Z^2$，$A=|B|$，沿某一法向取 $-r,0,r$ 三层，片上自旋为 $X,Y,Z$。沿用[层转移](bridge.md) $T_B$，置
$$
 g_{B,r}(x,y,z)=
 \log\frac{T_B^r(x,y)T_B^r(y,z)}{T_B^{2r}(x,z)} .
$$
它是侧壁自由的中层条件对数密度。对 $\pi$ 的这三片读数，按 $X,Y,Z$ 的顺序在联合律下取平均，另令 $Y'$ 为独立的同分布中层。记
$$
 J_{B,r}=A^{-1}\mathbb E_\pi
    [g_{B,r}(X,Y,Z)-g_{B,r}(X,Y',Z)] .
$$
则
$$
 \lim_{r\to\infty}\limsup_{l\to\infty}J_{B,r}=0 .                        \tag{2}
$$

先看第二项。正转移的 Cauchy 给
$T_B^{2r}(x,z)\le\sqrt{T_B^{2r}(x,x)T_B^{2r}(z,z)}$。
两端同律且 $Y'$ 独立，故
$$
 \mathbb E g_{B,r}(X,Y',Z)\ge\mathbb E g_{B,r}(X,Y',X)
 =-\mathcal H(\pi_B)-A R_r(B)
$$
其中 $\mathcal H$ 是相对球面乘积概率的微分熵，$R_r(B)$ 是[反向相对熵 (1)](bridge.md#结论)中送极限前的量。第一项用对数密度的交叉熵界
$$
 \mathbb E g_{B,r}(X,Y,Z)\le-\mathcal H(\pi_B)+I(Y:X,Z).
$$
由[分离层的密度 (2)](bridge.md#分离层的密度)上界，互信息至多为 $C A\log^2(2r)/r$，因为三层联合律相对任意三份乘积参考的熵均支配该互信息。由是得 (2) 的上界。非负极限也由以下证明取两份原态均为 $\pi$ 得出，或用侧壁的 $O(rl)$ 个边因子直接比较真实条件密度。

## 面上的均匀平均

固定厚度 $r$，任取趋大的水平正方形以及以其为中心的一片厚度 $2r$ 的柱。对任何远离给定边界的此类面片，$\eta\in\mathcal D$ 的平移平均在局部弱意义下趋向 $\pi$，一致于 $\eta$ 和位置。否则沿相应序列取极限。两切向平移保持极限不变，局部核连续故极限为 Gibbs 态，与[两轴平移不变态的唯一性](bridge.md#结论)矛盾。对两个独立样本的共同平移平均，上述结论给出极限为 $\pi\otimes\pi$。事实上任一聚点满足两份无相互作用自旋的联合 DLR，两个边缘都是 $\pi$。给定第二份的整格数据后，第一份仍是 Gibbs 态，$\pi$ 的尾平凡性即其 Gibbs 极端性使该条件律几乎必为 $\pi$。

因此对 $\eta,\zeta$ 的独立样本，三层分别写作 $(X,Y,Z)$ 和 $(\widetilde X,\widetilde Y,\widetilde Z)$，有
$$
 \frac1A\mathbb E
 [g_{B,r}(X,Y,Z)-g_{B,r}(\widetilde X,Y,\widetilde Z)]
 =J_{B,r}+o(1)                                                        \tag{3}
$$
在固定 $r$、$l\to\infty$ 下成立。这里对数密度不是固定窗函数，但将 $B$ 切成边长 $b$ 的小方片并删去它们之间的横向边，按面积归一化误差至多 $C_{\beta,r}(1/b+b/l)$，边带可逐点处理。对划分的 $b^2$ 种平移取平均。每个保留小片的对数读数为固定有限窗连续函数，故上述局部平均收敛适用。先增大 $l$，再增大 $b$ 即得 (3)。这也证明同样结论对各坐标方向均成立。

## 六个面

给定 $\partial Q_L$，盒内的两份条件律相同，故 (1) 中的熵恰等于边界熵。固定 $r$，每个面保留两坐标绝对值至多 $L-2r$ 的方片，去掉的棱角带共 $O(rL)$ 个点。各点给定其它任意一批坐标的条件密度相对球面概率介于 $e^{\pm12\beta}$ 之间，故由熵链式法则这一步损失至多 $O_\beta(rL)$。

每个保留方片为一条沿法向、两侧各长 $r$ 的柱的中央层。六柱内部互相分离。给定各柱内部以外的数据，六个条件律独立。在每柱中删除侧壁边，保留两端面，改变所有中央片的联合条件对数密度至多 $C_\beta rL$。删边后的对数密度就是六项 $g_{B,r}$ 之和。对 $\eta$ 的外部数据和 $\zeta$ 的外部数据用独立耦合。相对熵的联合凸性给六片相对熵的上界为此耦合下两个条件律之间相对熵的平均。加回侧壁并把对数密度比在真实 $\eta$ 中取期望，至多为
$$
 C_\beta rL+
 \sum_{\rm face}\mathbb E
 [g_{B,r}(X,Y,Z)-g_{B,r}(\widetilde X,Y,\widetilde Z)] .
$$
特别地，第二项中的中层仍是第一份真实样本，故可用 (3)。除以 $L^2$ 先送 $L\to\infty$，再送 $r\to\infty$，由 (2) 得 (1)。

## 局部偏差的计数

对任一有界局部连续测试 $F$、任一 $\epsilon>0$ 和任一 $\eta\in\mathcal D$，
$$
 \#\{x\in Q_L:|\eta(F\circ\tau_x)-\pi(F)|\ge\epsilon\}
      =o_\epsilon(L^2) .                                                \tag{4}
$$
上界仍一致于 $\eta$。对[反对称两层插入](../../ising-ii/lateral.md#局部平方和) $D$ 还有
$$
 \sup_{\eta\in\mathcal D}\sum_{x\in Q_L}
                  |\eta(D\circ\tau_x)|^2=o_D(L^2).                      \tag{5}
$$
事实上在 $\pi$ 下，取同一法向的插入，并将切向位置按有限张间隔充分大的网格分开。每张网格内的足够小实系数 $t_x$ 满足
$$
 \log\pi\left(\prod_x(1+t_xD\circ\tau_x)\right)
 \le C_D\sum_x t_x^2 .
$$
先在固定侧面自由横截面、竖向无限的柱首态中使用一步算子范数控制，见[半整面扰动](../../continuity/plane.md#半整面的两种扰动)。为避免假设截面增长时指定中心收敛，在远离侧壁的根点作切向平移平均。任一极限为轴向及切向平移不变的 Gibbs 态，故就是 $\pi$，而乘积上界对每个根点一致。对固定有限组插入先取此极限。再由相对熵的变分下界及 $\log(1+tD)\ge tD-C_D t^2$ 得
$$
 \sum_x t_x\eta(D\circ\tau_x)
 \le C'_D\sum_x t_x^2 + D(\eta_{Q_{L+c_D}}\Vert\pi_{Q_{L+c_D}}).
$$
取 $t_x$ 为相应期望的固定小正倍数，再合并各网格即得 (5)。若一个 Gibbs 态消去所有方向、平移和测试的这些反对称期望，则由[相邻两层到全反射](../../continuity/plane.md#把一般半空间测试移到邻层)及[有限指标周期消失](../../continuity/glue.md)得全平移不变，因而是 $\pi$。对偏差至少为 $\epsilon$ 的 Gibbs 态紧集用有限个这样的测试覆盖，再用 (5) 即得 (4)。特别是若还在一条坐标轴平移下不变，则在正交截面内该计数为 $o(L)$。这里没有把 $o(L^2)$ 改进为任意固定点的偏差必为零。

由 (4) 还有
$$
 \boxed{\quad
 \text{若 }\eta\text{ 在任意两个线性无关的格平移下不变，则 }\eta=\pi .
 \quad}                                                               \tag{6}
$$
否则某个有界局部连续测试在一个点有固定偏差，它在该点的平移轨道与 $Q_L$ 的交上有同样偏差，点数至少为常数乘 $L^2$。

## 远处条件数据与梯度

取 $w=w_L\to\infty$，没有给定增长率。在任一 Gibbs 态 $\eta$ 中，令 $\mathcal O$ 为 $Q_{L+w}^c$ 上的全体数据，或其任一子记录。则
$$
             \sup_{\eta\in\mathcal D} I_\eta(s_{Q_L}:\mathcal O)
                      =o(L^2) .                                        \tag{7}
$$
给定外部，$Q_L$ 边缘是有至少 $w$ 厚缓冲的有限核边缘。按 (1) 及联合凸性，相对于 $\pi_{Q_L}$ 的条件相对熵一致为 $o(L^2)$。平均该熵得到互信息加边缘相对熵，故 (7) 成立。同样可由 (1) 直接给两个任意外部条件核的反向熵上界。这一步只对固定的 $\beta$ 适用。

给定单点实多项式 $F$，置 $m_x^\mathcal O=\mathbb E_\eta[F(s_x)\mid\mathcal O]$。还有一致的
$$
 \boxed{\qquad
 \sum_{\{x,y\}\subset Q_L:\ x\sim y}|m_x^\mathcal O-m_y^\mathcal O|^2
            =o_F(L^2) \quad\text{几乎处处。}
 \qquad}                                                              \tag{8}
$$
这里上界是确定的，不依赖记录的实现。用有向差分算子 $d$，令 $f$ 为仅支在盒内边的任意确定实权。由[单点多项式支配](../../embedding/polynomial.md)对参考态 $\pi$，有
$$
 \log \pi\exp\Big(\sum_e f_e\,d_e F\Big)
 \le C_F\langle d^*f,L_{\rm lat}^{-1} d^* f\rangle
 \le C_F\sum_e f_e^2.
$$
$L_{\rm lat}=d^*d$，末式由梯度正交投影或 Fourier 表示。对每个条件核使用相对熵变分下界，得到 (8) 左端至多为 $4C_F$ 倍相对于 $\pi_{Q_L}$ 的条件相对熵。也可取 $\mathcal O$ 为空。若 $\eta$ 沿一条坐标轴平稳，对空记录的 (8) 除以相应轴长，给出二维截面上 $o_F(L)$ 的梯度平方和。以上结果都不把允许的偏差点数直接降至零。
