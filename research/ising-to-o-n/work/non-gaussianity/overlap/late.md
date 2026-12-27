# 普通桥的过去对后段时间及终点留下任意次线性空隙

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，取偶周期磁化率端点原温度的[周期极限态](../../continuity/sphere.md)。假定 W，取 $3/2<\rho<2$ 的宽二荷纪录 $s$ 及[分离子列](../tensor/apply.md)。用真实步列判断已经过的点，用 $m_s=s^3 b_s$ 为时间单位，$I_t=x_t/s$，寿命 $\zeta$，真实格点终点 $B$。所有空间距离均可取最大范数。热力学极限先于格距极限。

## 结论

读原图的普通桥 $w\to f$，两窗非负非零、光滑紧支，磁单位用 $s^{-3}/\sqrt{g_s}$，$g_s=\langle z_0\bar z_{se_1}\rangle$。允许预先在共表上另读固定条数同样类型的普通桥，将其**全部**微观资料交给主桥。用 $\mathbb M$ 表相应未归一的共表测度，$\mathcal P_t$ 表旧桥的整条步列与主桥在 $t$ 以前步列的并，取格点坐标，也可加入主桥的当前点。无旧桥时起窗还可取位于有界定标区域内的一枚格点除以 $\sqrt{g_s}$。

对任意固定紧盒 $K,E$、$0<\delta<1/2$，记 $D_t=\{z:\operatorname{dist}(sz,\mathcal P_t)\le \delta s\}$，$\theta=1-\rho/3$。有
$$
 \boxed{\begin{aligned}
 &\limsup_s\int d\mathbb M\int_0^\zeta
       \mathbf1_K(I_t)\mathbf1_{E\cap D_t}(B/s)\,dt
                              \lesssim_{K,E} \delta^\theta,\\
 &\limsup_s\int d\mathbb M\int_{0<t<u<\zeta}
       \mathbf1_K(I_t)\mathbf1_{E\cap D_t}(I_u)\,dt\,du
                              \lesssim_{K,E} \delta^\theta .
 \end{aligned}}                                                     \tag{1}
$$
若 $K$ 与 $E$ 有固定正间隔，指数可换成任意 $0<\theta'<1$。因此对 $M=o(s)$ 任取，[未动盒 (1)](vacant.md#结论)的两项都趋零，无须 $M^2g_s\to0$。这里的幂作用于**先固定**的空间比例，未给随格距的幂速度。

用 $L_{>\sigma}$ 表从时刻 $\sigma$ 以后计的定标时间。还有
$$
 \boxed{\begin{aligned}
 &\limsup_s\int\sup_{\sigma\le\zeta}
      \mathbf1_{E\cap D_\sigma}(B/s)\, L_{>\sigma}(K)\,d\mathbb M
                                   \lesssim_{K,E}\delta^\theta,\\
 &\limsup_s\int\sup_{\sigma\le\zeta}
                         L_{>\sigma}(E\cap D_\sigma)\,d\mathbb M
                                   \lesssim_E \delta^{\theta/2}.
 \end{aligned}}                                                     \tag{2}
$$
这两个上确界可以在已给整条步列后逐样本取。特别是先到达 $B+Q_{\delta s}$、随后远行再返回 $B$ 时，第一行控制这次到达以后还有固定正量宏观时间的部分。

在 $N=3,4$ 且使用[弱端桥后另开桥](../frame/fresh.md#真实时间的切口)的尺度前提时，另允许先从**原图**读一条归一任意弱桥，再读普通主桥。此时 (1)–(2) 中的 $\mathcal P_t$ 只计主桥本身，$w,f$ 用体窗。若另外已知弱桥整条步列的 $\delta s$ 邻域在每个定标紧盒的期望体积为 $O(\delta)$，则也可加入旧弱桥步列。

## 只在原图估计完整步列的体积

先读一条原图普通桥 $\gamma$。令 $U_\delta$ 为其真实步列的 $\delta$ 邻域在固定定标紧盒中所占的体积。则
$$
                \limsup_s\int U_\delta\,d\mu_{w,f}\lesssim\delta .   \tag{3}
$$
给出格点端 $a,b$，暂用未除磁单位的单格点桥。以 $z$ 为中心的 $\delta$ 邻域离两端较近者的距离按中心计为 $d=\min(|sz-a|,|sz-b|)$。$d\ge16(\delta s+1)$ 时用[小盒预测](../transport/box.md)的论证，得
$$
  \limsup_{\rm vol}\mu_{a,b}\{\operatorname{dist}(sz,\gamma)\le\delta s\}
               \lesssim \frac{1+\delta s}d\,g_{\lfloor d/4\rfloor}.
$$
说明该论证在本模型的输入。[给出观测自旋后的协方差界](../../continuity/predict-ward.md#一任意共同的观测集)在所有球面维数适用，给出两端各自在小盒自旋上的磁预测二阶范数的乘积。固定格距后小盒有限，条件预测的二阶矩传到周期极限，因固定有限组的自旋边缘由局部更新得到一致连续、上下有正界的密度。用两端分别与小盒间的整面作反射 Cauchy。单点的镜像二点至多为上式中的 $g_{\lfloor d/4\rfloor}$ 乘固定常数，小盒内任一中心化二阶单位读数的镜像二点至多为 $C(1+\delta s)/d$，由[反射范数 (1)](../../continuity/prediction.md#结论)或[块最大相关](../../continuity/maximal.md)。所需混合及反射正由[端点纯态](../../continuity/sphere.md)和周期极限给出。这就还原了所列上界，不涉及未给定的剩余图。

由[普通增长](../twoplane/regular.md#结论)，此项至多为 $C g_s\delta(d/s)^{-1-\rho}$，这里先固定 $\delta$ 且 $s$ 充分大。对 $z$ 积分用 $1+\rho<3$，两端权的总积和至多为 $C/g_s$。$d<16(\delta s+1)$ 的区域按总体积 $O(\delta^3)$ 乘总桥质量即可，故得 (3)。

固定批普通桥的每条边缘都是原图相应普通桥乘一常数加总变差趋零的误差，见[共表边缘](../onset/guest.md#结论)或[同窗余图估计](../arrival/linear.md)。弱桥后另开桥的那一版，对主桥改用[任意弱端的总变差 (2)](reopen.md#有限图的弱端)，弱端至共同大窗的响应由[换胞](../frame/adjacent.md#结论)控制。故允许把 (3) 的 $U_\delta$ 换成结论中全部可计步列的全程并集所给的体积，测度换成 $\mathbb M$。这里的体积始终有固定上界。

## 时间抽样以后只读过去

令 $p_a=G*a$，$G$ 为本列的磁核极限。对固定有界的光滑紧支位置窗 $\phi,\psi$，并对一切模至多一的当前报告 $J_t$，有
$$
 \begin{aligned}
   &\int d\mathbb M\int\phi(I_t)J_t\psi(B/s)\,dt
       =\int d\mathbb M\int\phi(I_t)J_t\frac{p_{f\psi}(I_t)}{p_f(I_t)}\,dt+o(1),\\
   &\int d\mathbb M\int_{t<u}\phi(I_t)J_t\psi(I_u)\,dt\,du
       =\alpha\int d\mathbb M\int\phi(I_t)J_t
                         \frac{p_{\psi p_f}(I_t)}{p_f(I_t)}\,dt+o(1).
 \end{aligned}                                                       \tag{4}
$$
$J_t$ 可看已有各桥和主桥截至 $t$ 的全部实际资料，不能预读终点和剩余停留。

第一行照[时间处的终窗替换 (2)–(3)](../frame/column.md#在末图的一次时间位置)用 $I_t$ 以后的定标壳平均。所需输入只有带 $J_t$ 的两刀换终窗式和不带 $J_t$ 的前三阶有序时间极限。对普通桥批使用[共表换端](../onset/guest.md#结论)及其任意阶推论，只有一条主桥时也可直接用[带场角图](../duplicate/angle.md#结论)。一枚格点起端用该共表换端的共同平移推论，壳平均的首位置密度改用 $G(x-\cdot)$，局部可积即可。对于旧弱桥的版本，输入正是[另开桥 (1)、(6)](../frame/fresh.md)。若 $\phi$ 的支撑未被 $f$ 的正底覆盖，先以更大窗作分母，用同一公式各算 $f\psi,f$ 两项，因 $p_f$ 在紧区有正底可相除。第二行再用同一两刀换终窗式和第一行，将终窗 $\psi p_f$ 换成所列系数即可。各式的时间积分均只在寿命内进行。

用光滑非负 $\phi$ 支配 $\mathbf1_K$，把 $E$ 用边长 $\delta$ 的固定网格盖住。每个相关格胞 $C$ 上取非负光滑窗 $\psi_C$，在胞上为一，以二倍胞为支撑，上界一。将
$$
                      J_t^C=\mathbf1_{\{C\cap D_t\ne\varnothing\}}
$$
逐胞代入 (4)。网格数可依赖 $\delta$，在格距极限中固定。已选的二倍胞的并记为 $A_t$。各支撑重叠有界，且 $A_t$ 的体积至多为全程步列在稍大固定盒的 $U_{4\delta}$。因此两式右边的核因子求和后至多
$$
      C\int_{A_t}G(I_t-z)\,dz\le C|A_t|^{1-\rho/3}.
$$
末步用 $G(z)\lesssim |z|^{-\rho}$ 于所需有界范围，按半径 $|A_t|^{1/3}$ 内外分开。若 $K$ 与 $E$ 分离，可让 $\phi$ 支撑仍留固定正距，故可直接用 $C|A_t|$。以任意 $0<\theta'\le1-\rho/3$ 或分离时任意 $\theta'<1$ 计，积分上界为
$$
     C\left(\int L(\phi)^{1/(1-\theta')}\,d\mathbb M\right)^{1-\theta'}
                        \left(\int U_{4\delta}\,d\mathbb M\right)^{\theta'} .
$$
由所引换终窗各页使用的紧区时间高矩和 (3)，即得 (1)。

最后，对每个 $\sigma$，若 $B/s\in E\cap D_\sigma$，则所有 $t>\sigma$ 均有同样关系，得 (2) 第一行。置 $A=L_{>\sigma}(E\cap D_\sigma)$，在给出整条桥后取其中任两枚有序时间。后一位置到较早时间以前的步列仍在 $\delta$ 内，故
$$
      A^2/2\le \int_{t<u}\mathbf1_E(I_t)\mathbf1_{E\cap D_t}(I_u)\,dt\,du .
$$
右边与 $\sigma$ 无关，得 (2) 第二行。

## 接到首入

在原图普通桥上 $N=3,4$，令 $M=o(s)$ 满足[内尺度条件 (1)](door.md#结论)。把 (2) 第一行用于 $B+Q_M$ 的首入，先固定 $\delta$ 再送零。在 $B/s\in E$ 上，首入以后任一定标紧盒内的总时间趋零于一次平均。故[反向占时 (2)](door.md#结论)允许在给出首入前全部资料和 $B$ 后，再乘整条桥的任一固定阶宏观有序时间积分或其有界 Lipschitz 函数，按[截断终段](tower.md#由时间切口转到停法)处理。联合结论对格盒内未动的资料作条件化，不把剩余时间趋零加强为剩余步列的直径趋零。
