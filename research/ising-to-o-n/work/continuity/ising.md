# 双盖回到三维临界 Ising

本页用 XY 的[双盖思路](winding.md)证明三维临界 Ising 周期压强误差的双边阶，以及分离奇扇区的一阶能标。这里采用已公开的 Ising I、II 格点估计，下面给出各输入的具体用途。推导为研究稿，未作形式化验证。

## 定理

取 $\mathbb Z^3$ 上零外场、最近邻、铁磁临界 Ising，自旋 $\sigma_x=\pm1$，参考测度为各点等概率的乘积。记三个周长为 $a,b,c\ge4$ 的离散环面单位体积对数配分函数为 $p_{a,b,c}$，$p_n=p_{n,n,n}$，无限格体压强为 $p_\infty$。记横向周长 $b,c$ 的单步转移为 $K_{b,c}$，层间用完整相互作用，层内两端各取一半指数。$\lambda_0$ 是最大本征值，$\lambda_-$ 是在整体反号奇函数中的最大本征值。写
$$
 H(a;b,c)=\log\operatorname{Tr}(K_{b,c}/\lambda_0)^a .
$$

有如下结论，比较常数均不依赖格点数。
* $p_n-p_\infty\asymp n^{-3}$。
* 对每个固定 $D\ge1$，当 $a\le D\min(b,c)$ 时，$H(a;b,c)\le C_D\,bc/a^2$。特别地，[由热迹到平面量子块](../ising-ii/thermal.md)中的条件对 Ising 成立。
* 在边长 $n$ 的立方环面，$H(n;n,n)\asymp1$，且 $0<\log(\lambda_0/\lambda_-)\le C/n$。第一方向的反周期与周期配分之比一致离开零和一。此处只给奇扇区能隙上界，没有证明对应下界。

## 已用的无限格与有限图输入

令 $g(r)$ 为临界自由态的轴向二点，$X_r$ 为以原点为中心的半径 $r$ 立方体二点和，$A_r=X_r/r^3$，$r\ge1$。所用声明均固定在 [Ising I、II 公开版本](../../input/README.md)中的同一提交。

* [轴向与密度比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Axial.lean#L27)给 $g(r)\asymp A_r$。[滑动红外](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Sliding/Actual.lean#L25)给 $g(R)\le C(r/R)g(r)$，$1\le r\le R$。同侧反射比较给 $g(|x|_1)\le G(x)\le g(|x|_\infty)$。
* [Ising I 的平方泡图界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Comparator/StatisticalMechanics.lean#L17)是 $B_R\asymp X_R^2/R^3$，这里 $B_R=\sum_{Q_R}G(x)^2$。由 $B_r\le B_R$ 得 $A_r\le C(R/r)^{3/2}A_R$。
* [正边界的一臂上界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Arm.lean#L92)为 $m_r^+\le C\sqrt{A_r}$。[两端分别接线](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Bound.lean#L72)允许任意有限诱导子图，若 $1\le r$ 且 $R\ge b_0r$，一端在 $Q_r$，另一端在 $Q_{R-1}$ 之外，则接线后的两符号相关至多 $C\sqrt{A_R/A_r}$。两端各自接线，**不把两端接在一起**。其等于对应的 [FK 连通概率](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Connection.lean#L103)。
* [混号外场的协方差上界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Deletion/DSSInfluence.lean#L272)用于同一有限图。边铁磁，外场可以任意实值，未对该外场先取绝对值。

## 环面反周期与双盖

沿时间接缝反转所有耦合符号，记配分之比为 $\Phi_\pi$。对每边展开
$$
 e^{J\epsilon\sigma_i\sigma_j}
 =e^J[(1-p)+p\mathbf1_{\{\sigma_i=\epsilon\sigma_j\}}],\qquad p=1-e^{-2J}.
$$
给定开边，可以同时满足全部约束当且仅当所有开路圈的符号积为正。此时每个连通分量恰有两个赋值。因此 $\Phi_\pi$ 是周期 FK-Ising 系统中不存在时间奇绕开圈的概率。

在最短边为 $n$、最长边至多 $2n$ 的矩形环面上，取 $R=\lfloor n/8\rfloor$，$r=\lfloor R/K\rfloor$，固定 $K$ 充分大。以至多 $C_K$ 个 $r$ 盒覆盖环面。在每个中心，希望没有开路从 $Q_r$ 到 $\partial Q_R=\{x:|x|_\infty=R\}$。给定 $Q_R$ 内边以外的全部边，所诱导的边界接线至多把外端全部接线。再把内盒全部接线，只会提高穿越概率。两端接线界及滑动红外给出每次穿越概率至多 $C/\sqrt K\le1/2$。此处 $Q_R$ 是无自重叠的普通格盒。由 FK 正关联，全部不穿越的概率至少 $2^{-C_K}$。它排除了任何非零绕数的开圈，因为一个这样的圈必能离开包含其起点的对应 $R$ 盒。故 $\Phi_\pi\ge c>0$，有限种小尺寸由严格正性补齐。

现在把两份自旋写成 $u=(\sigma+\tau)/2$ 与 $v=(\sigma-\tau)/2$。逐点只有一种变量非零，非零者为符号。给定支撑，两个符号系统独立，分别在诱导图上取双倍耦合。两份都取反周期时，两种符号各自有反周期代价。若只在时间接缝交换两个副本，则 $u$ 不变，$v$ 反号，并且所得图是时间加倍的环面。因此用无扭转双份下的支撑律平均，有
$$
 \Phi_\pi^2=\mathbb E[\Phi_\pi^u\Phi_\pi^v]\le
 \mathbb E[\Phi_\pi^v]=
 \frac{Z_{2a,b,c}}{Z_{a,b,c}^2}\le1.
\tag{1}
$$
这里用到了固定支撑下 $0<\Phi_\pi^u,\Phi_\pi^v\le1$，空图也成立。

从 $(n,n,n)$ 依次加倍三条边，每步压强损失至多 $C/n^3$。二进求和给 $0\le p_n-p_\infty\le C'/n^3$。单步转移正定，因为每条跨层边的 $2\times2$ 核严格正定。故每点压强随任一周长不增，从
$$
 H(a;b,c)/(abc)=p_{a,b,c}-p_{\infty,b,c}\le p_{\min(a,b,c)}-p_\infty
$$
得到全部热迹上界。

## 从两个截面得到下界

记 $\Lambda$ 是能等距放入环面的普通格盒，$x,y$ 离其外部至少 $L+1$。给定外部自旋后，内部为混号外场模型。用上述混号协方差界及全正边界对单点条件均值模长的支配，得到
$$
 G_\Lambda^{\rm free}(x,y)\le G_{\rm per}(x,y)
 \le G_\Lambda^{\rm free}(x,y)+(m_L^+)^2 .
\tag{2}
$$
下界由增边单调性。对无限格自由态也有同一夹逼，故环面与无限格的局部二点差至多 $C A_L$。这一步没有把外部边界看成统一常场。

取 $r=\lfloor n/K_0\rfloor$，其中固定 $K_0$ 足够大。取时间零和 $r$ 截面上中心对齐的两个边长 $2r+1$ 正方形，记各自磁化平均为 $M_0,M_r$。在周期长度为 $n$ 的三个方向上可取 $L=\lfloor n/5\rfloor$ 的公共缓冲。无限格上跨两窗的每一对二点至少 $g(5r)\ge c A_r$，最后用 $X_{5r}\ge X_r$ 及轴向比较。选 $K_0$ 使 $C A_L\le c A_r/2$，得
$$
 \mathbb E_{n,n,n} M_0 M_r\ge c' A_r.
\tag{3}
$$
在时间长度缩短到 $n-2r$ 的环面上，仍有相同缓冲。按正方形壳计数，(2) 给
$$
 \mathbb E_{n-2r,n,n} M_0^2\le C A_L+\frac{C}{r^2}
 \left(1+\sum_{j=1}^{2r}j g(j)\right)\le C' A_r .
\tag{4}
$$
最后用 $g(j)\le C A_r(r/j)^{3/2}$ 对 $j\le r$，其余用单调性。对角项由 $A_r\gtrsim r^{-3/2}$ 吸收。

将 $K_{n,n}$ 按 $\lambda_0$ 归一，写特征值为 $e^{-E_i}$。各特征向量可取整体反号的偶、奇向量。记 $E_-=\log(\lambda_0/\lambda_-)$，只要磁化矩阵元 $M_{ij}$ 非零，$E_i+E_j\ge E_-$。故
$$
 \begin{aligned}
 \mathbb E_{n,n,n} M_0 M_r
 &=\frac{\sum_{ij}e^{-(n-r)E_i-r E_j}|M_{ij}|^2}{\sum_i e^{-n E_i}}\\
 &\le e^{-r E_-+H(n-2r;n,n)}\,\mathbb E_{n-2r,n,n}M_0^2 .
 \end{aligned}
$$
合用热迹上界和 (3)–(4) 即得 $n E_-\le C$。严格正性来自有限图转移核的严格正性与偶基态的单纯性。因此 $H(n;n,n)\ge \log(1+e^{-nE_-})\ge c$。由 $n^3(p_n-p_\infty)\ge H(n;n,n)$ 得压强下界。又 $\Phi_\pi$ 是偶奇迹之差除以总迹，奇扇区的迹在归一化后至少 $e^{-nE_-}$，总迹有界，故 $\Phi_\pi\le1-c'$。

XY 的[纵向反例](longitudinal.md)说明 (2) 不可直接用到任意格点子图。反过来，(1) 对 Ising 避开了连续旋转，给出从标准环带接线界到周期压强以及[量子信息估计](../ising-ii/thermal.md)的短路径。
