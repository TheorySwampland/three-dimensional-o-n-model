# 整个零磁化集合上的红外消失

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$。对每个固定的 $0<\beta<\infty$ 先取原温度偶周期热力学极限 $\pi_\beta$。记
$$
    z=s^1+\mathrm i s^2,\qquad
    G_\beta(x)=\pi_\beta z_0\bar z_x,\quad
    g_\beta(R)=G_\beta(Re_1),\quad
    X_\beta(R)=\sum_{x\in Q_R}G_\beta(x).
$$
$m_*(\beta)$ 是所有平移不变 Gibbs 态的磁化长度上确界。对任意紧集 $K\subset(0,\infty)$，有
$$
 \boxed{\quad
   \lim_{R\to\infty}
   \sup_{\substack{\beta\in K\\m_*(\beta)=0}}
      \left[ Rg_\beta(R)+R^{-2}X_\beta(R)\right]=0 .
       \quad}                                                     \tag{1}
$$
空集的上确界作零。特别可取无界偶周期磁化率集合 $\mathcal D_N$ 内的任意零磁化点。以下将[普通振幅消失](vanish.md)的证明限制在一个固定温度，给出一条不用角流下界的起步和[常数跨越](../reconnect/backward.md)的收尾。最后的取上确界另做，跨越中的常数都不要求对温度一致。

## 固定温度

先固定 $\beta$ 且 $m_*(\beta)=0$，略去温度下标。[同温选态](../../continuity/sphere.md#定理)给出唯一平移不变态，它是遍历纯态，偶周期沿全列收敛。故有平移混合、内部和立方对称、坐标及面对角反射正，且能按固定有限格点表使用周期铁磁逼近。由[整层比较 (1)](../../continuity/prediction.md#结论)及[谱锥](../../ward/flux/cone.md#联合谱的下界)，
$$
        0\le G(x)\le g(|x|_\infty),\qquad
         Dg(D)\le C l g(l) \quad(1\le l\le D).                    \tag{2}
$$
第二式先在偶数上用单点读数，奇数用轴向单调及相邻偶数，$D<2l+2$ 直接用单调。$C$ 可统一。

反设 $\limsup Rg(R)>0$。于是 $g(R)\asymp R^{-1}$。二点不可和、$X(R)\asymp R^2$ 及普通盒和的滑动比较均随之成立。下界可在轴向正比例距离用[跨空带的差分](../../continuity/prediction.md#跨空带的微分)，一阶差分 $O(R^{-2})$ 保住一个体积可比于 $R^3$ 的小盒。由[遍历分量的红外极限](../../continuity/ergodic.md#结论)，在 $R^{-5/2}$ 单位下磁场有牛顿高斯极限，由上述小盒下界该极限非退化。对分离位置先作小窗平均再用差分撤回，故 $Rg(R)\to a>0$，各固定倍率下有牛顿核，且满足磁场 Wick 条件 W。

置 $b_R^2=\pi z_0^2\bar z_{Re_1}^2$。在有限周期上给定平面外自旋，保留该平面的实际半径。条件圆周的[两角和差](../slow/angle.md#有限图)给两点二次谐波至少为一次谐波的四次幂。因半径至多一，乘回半径后仍成立，Jensen 后取极限得到 $b_R\ge g(R)^2$。故 $R^\rho b_R$ 对 $2<\rho<3$ 有无穷多个二进上纪录。照[全部充分大半径的递推](../plateau/drift.md#全部充分大的半径可用)，在每份纪录上用[分离张量链 (3)](../tensor/apply.md#结论)，对固定二进倍率 $L$ 有
$$
                 \liminf b_{LR}/b_R\ge 1/(\sqrt2 L).
$$
先固定 $L$ 大使纪录间距有界，故每个充分大的二进半径均满足有固定常数的宽纪录。再在全部这些半径上用同一式，对任意 $1<\rho'<3/2$ 取 $L$ 使 $b_{LR}\ge L^{-\rho'}b_R$，迭代并用轴向单调即得全部充分大半径的可积纪录。

## 只在这一张图的尺度间跨越

令 $R_j=2^j,\ u_j=b_{R_j}/(\sqrt2 g(R_j))$。以下所用的[尺度链条](tower.md#所用-wick-条件的范围)只取同一温度的各张有限格点表和上述普通核、二荷纪录。真面投影、正转移和解析插值只用 (2) 之前列出的性质。具体地，单尺度用[牛顿核上的二荷余项消失](../plateau/selector.md#牛顿平台上的二荷余核消失)，双尺度用[二荷比](../arrival/ratio.md#结论)，得
$$
          u_{j+1}/u_j\longrightarrow1,\qquad
          \sup_{l\ge j}u_l/u_j\le 1+o(1).
$$
第二式对有界间隔直接用第一式，否则抽取相距趋于无穷的两端。下述通量估计只用[绝对可和的普通四点](window.md)、[格点 Laplace 能量](laplacian.md)及同温有限图上的带号四阶型。沿用[两端的读出](loss.md#在一段上读出二荷比)，对任意固定 $\eta>0$，$u_l/u_j\le1-\eta$ 的充分晚的段在[通量差 (1)](triangle.md)左端都有只依赖 $\eta$ 及本态的正下界。这里将折半改为固定降幅，用的是同一个反三角不等式，亦见[相对量的版本](../arrival/relative.md#对二荷轴值的用途)。按该通量差的求和证明，对不交的这些段有
$$
                    \sum_{[j,l)} 1/\log(2+l-j)<\infty .           \tag{3}
$$
无须先知 $u_j\to0$。

取[四荷最小响应](../reconnect/backward.md#单步比较) $P_j=m_4(R_j)$，即在固定厚壳上取 $G(0,h)=1$、$0\le h\le C_*/(R_j^3 g(R_j))$ 时 $\pi[z_0^4\bar z_h^4]/24$ 的最小值。各固定大 $j$ 均有 $P_j>0$。从充分大的固定 $j_0$ 起，每当 $u$ 首次降到段首的 $1-\eta$ 倍时开新段。取 $\eta$ 小于反向跨越容差的十分之一。每段内含右端，$u$ 的相对变化至多 $\eta+o(1)$，故[常数跨越 (2)](../reconnect/backward.md#单步比较)给 $P_l\ge cP_j$，$j$ 是段首，$l$ 是段内任意位置。该比较的其它条件是两端可积纪录、核的牛顿近似及 $R g(R)$ 比值趋一，都已成立。包括最后可能永远不结束的段。

至 $J$ 完成的段数为 $o(\log J)$，因为在 (3) 中去掉任何固定个初段后，剩下的每段到 $J$ 为止至少付 $1/\log(2+J)$。故 $\min_{j_0\le j\le J}P_j\ge J^{-o(1)}$。然而[四荷接触 (1)](third.md)给
$$
                       \sum_j P_j^2/\sqrt j<\infty .
$$
确实取大盒上高度 $C R_j^{-5/2}$ 的窗，在固定小比例内盒的每点均可支配一枚平移壳窗乘 $c R_j^{-1/2}$，因此该处的 $A/R_j\gtrsim P_j$。又 $H_{R_j}\lesssim j$ 只需三荷由普通腿三次积上控及 (2)。这已与 $J/2\le j\le J$ 的下界冲突。

## 让温度变化

已经对每个 $m_*=0$ 的温度得 $Rg(R)\to0$。若不能在 (1) 中对第一项取上确界，则有 $\beta_i\to\beta\in K,\ R_i\to\infty$，$R_i g_{\beta_i}(R_i)\ge c>0$。按[磁化连续性及同温唯一性](../../continuity/sphere.md#定理)，$m_*(\beta)=0$，$g_{\beta_i}(l)\to g_\beta(l)$ 对每个固定 $l$ 成立。由 (2) 得 $l g_\beta(l)\ge c/C$ 对所有 $l$ 成立，矛盾。对 (2) 的第一项按最大模分壳求和就得盒和式。

这一推论只在无限体积态上把温度与测试尺度一起改变。它没有估计与周期边长同阶的测试，也未假定 $\mathcal D_N$ 是区间。按自身方差重新定标的非高斯性仍须另证。END
wc -l summable/uniform.md; grep -nE '^#|undefined' summable/uniform.md