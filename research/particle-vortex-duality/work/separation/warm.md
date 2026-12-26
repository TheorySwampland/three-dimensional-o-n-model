# 按真二荷盒方差定标的升温窗

**研究推导，待复核。** 取[临界两种盒和](quadrupole.md) $X_R,Y_R$，写
$$
    a_R=X_R/R^3,\qquad h_R=(Y_R/R^3)^{1/2},\qquad
    \Gamma_R=R^3h_R=(R^3Y_R)^{1/2}.
$$
这里 $h_R$ 与真二荷轴值的平方根 $b_R$ 在[增长纪录](quadrupole.md#先用二荷和选根)上可比，其余尺度不要求可比。本页以 $\sqrt{a_R}, h_R$ 作一荷与真二荷的磁单位，采用 $R^{-3}$ 体积元。所有尺度中的量均由临界自由态确定。

## 全部半径的窗口

在任一整数 $R\ge2$ 取齐次逆温 $\beta_\chi/2\le B\le\beta_\chi$。允许逐边削弱 $0\le J_e\le B$，在 $Q_{MR}$ 内的边上有 $B-J_e\le\tau$，盒外不受此限制。各态都用自由穷竭。固定 $L$，令 $M\ge4L+4$。取 $Q_{LR}$ 中任意有限个一荷与真二荷窗及其共轭，每点窗幅至多一。用 $P$ 记其乘积，$m$ 为真二荷或其共轭的枚数。则令
$$
    D=\min(1,M^{-1}+\tau M\Gamma_R)
$$
有
$$
 \boxed{\qquad
   |\langle P\rangle_B-\langle P\rangle_J|
          \le C_P D(1+\log(1/D))^{C m}.
       \qquad}                                                     \tag{1}
$$
允许对每个原格位置表的角色矩差先取绝对值再求和。同样的界适用于下述**带标记的桥和圈的测度之差的全变差**。只要整格有耦合差上界，(1) 直接取 $D=\min(1,\sqrt{\tau\Gamma_R})$，调整常数。纯一荷时去掉对数。

还有保正结论。取 $B=\beta_\chi$、整格耦合差至多 $\tau\le\beta_\chi/2$，每个窗非负。若 $\langle P\rangle_B\ge c_0>0$，则
$$
          \langle P\rangle_J\ \ge c_1 \exp(-C_1\tau\Gamma_R).         \tag{2}
$$
常数只用固定几何、阶数和 $c_0$。纯一荷的两点也可在原格直接用 (1)、(2)，两式均要求两端在 $Q_{LR}$ 中、相隔 $\ge\eta R$，用 $a_R$ 除原格二点。不要求柱曲率、流窗矩或热算符有极限。没有断言剂量 $\tau\Gamma_R$ 恒定时就发生非平凡形变。

## 一圈只须先抽一处根

在有限图，使用[带二次标记的普通桥和圈](../../../ising-to-o-n/work/xy-cft/winding/mass.md#沿圈的颜色)。一荷腿是普通桥端，二荷腿是桥或圈的时间标记，矩阵为 $(1,\pm\mathrm i)^\mathsf T(1,\pm\mathrm i)$。两枚相邻向量的双线性乘积是零或二，因而所有项非负。每条桥有两枚一荷端及任意数目二荷标记，每枚有标记的圈至少有两枚标记。无标记圈只进入真空配分。保留有标记的圈和全部桥的步列、时间、端点及标记指派，其总测度除以相同耦合下的真空配分。亦允许标记同点。

只要轨迹全部固定，除逐步因素以外，耦合只在
$$
        Z(B\sqrt{q\otimes q})/Z(B),\qquad
        q_x=1-\sum_{\gamma} T^\gamma_x
$$
中出现，$T^\gamma_x$ 是步列在 $x$ 的实际时间。按[多端删减](../thermal/window.md#多端路径上的删减)，逐边削弱使此比增大。令
$$
         l(\gamma)=1-\prod_{e\text{ 在 }\gamma\text{ 上}}(J_e/B),
$$
重访重复计。故测度差的正部受各轨迹 $l$ 之和的积分支配。负部不超过正部，由总角色矩 Ginibre 单调。取其中一条轨迹先读，此后平方半径变小，其余标记和端点放开指派，用恢复全部半径的相应角色矩上界，仍由 Ginibre。这一步就是圈的[不同枚积分](../../../ising-to-o-n/work/xy-cft/winding/mass.md#不同圈的费用)和普通桥的同一配分比相消。所有剩余窗矩都有常数上界，用普通 Wick 和[二荷高矩 (2)](../../../ising-to-o-n/work/large-charge/hardycharge.md#定理)及 Hölder 即可。

写 $S=Q_{LR}$，$\ell=T(S)$。把一条桥的两端按非负窗求和，已含一荷单位及体积元，得测度 $\mu$。用 $\nu$ 表示无根圈的一阶强度。给定这条桥或圈分得 $k$ 个二荷标签，放开它们的次序及正负交替限制，按定位积分，每枚标签给 $\ell/\Gamma_R$，颜色只损失固定常数。因此只须估计
$$
     \int (\ell/\Gamma_R)^k l\,d\mu\quad(k\ge0),\qquad
     \int (\ell/\Gamma_R)^k l\,d\nu\quad(k\ge2).
$$
由[普通桥时间 (4)](../../../ising-to-o-n/work/xy-cft/drift/axial.md#各阶时间的常数)和[单圈时间 (1)](../../../ising-to-o-n/work/xy-cft/winding/mass.md#单圈总时间的末尺度矩与二荷-wick-误差)，在 $\mu$ 和 $\ell\,d\nu/\Gamma_R$ 上，$\ell/\Gamma_R$ 的所有整数 $p\ge1$ 次方的积分至多 $(Cp)^{Cp}$。事实上两处的平滑末端 $\max_{s\le R}(s/R)^\rho b_s$不超过 $C h_R$，只要 $\rho>3/2$，用 $b_s\lesssim\sqrt{Y_s/s^3}$。固定倍扩大亦然。$\ell\,d\nu$ 本身的总质量可很大，以下只用
$$
     \int l\,d\mu\lesssim D,\qquad
     \Gamma_R^{-1}\int\ell l\,d\nu\lesssim D
               \quad\text{在 } M^{-1}+\tau M\Gamma_R\le1\text{ 时}.   \tag{3}
$$
对两个带 $l$ 的积分分别用 Hölder，$p=2+\lceil\log(1/D)\rceil$，将 $l^{p/(p-1)}$ 压成 $l$，即可得 (1)。若 $D=1$，直接取原测度质量上界。

## 六面与步数

先记以下不依赖纪录的远距离估计，$t\ge R$，
$$
  G(te_1)\lesssim a_R R/t,\qquad b_t\lesssim h_R R/t,\qquad
                              Y_t\lesssim(t/R)Y_R .                 \tag{4}
$$
第一项是滑动红外。第二项取 $3/2<\rho<3$ 的[历史包络比](../../../ising-to-o-n/work/xy-cft/drift/ratio.md#任意前两尺度的单向界)，设 $A_t,B_t$ 分别是 $(s/t)^\rho a_s,(s/t)^\rho b_s$ 在过去二进 $s$ 上的最大值。对二进 $t\ge R$，滑动红外给 $A_t\lesssim (R/t) A_R$，故 $B_t\lesssim A_t B_R/A_R\lesssim (R/t)h_R$。轴值单调及盒和的固定倍率比较补齐一般尺度。对壳求和即得第三项。

令 $\mu_{xy}$ 是未涂抹的普通桥，总质量 $G_B(x-y)$。出盒部分按[六面比较](../thermal/window.md#一条迹在远面和内盒的费用)付 $C a_R/M$，$x,y\in S$ 任意。留盒步数的积分被
$$
          C\sum_{w\in Q_{MR}}H_{xy}(w),\qquad
             H_{xy}(w)=\langle z_x z_y\bar z_w^2\rangle_{\beta_\chi}
$$
控制。在 $Q_{(2L+2)R}$ 内，按[一处时间切口](../../../ising-to-o-n/work/xy-cft/drift/axial.md#两个有限图公式)，$H_{xy}(w)=2\int T_w\,d\mu^{\rm crit}_{xy}$。对窗端直接用上一节的普通桥时间估计。逐点时若两端分离，用[普通桥时间 (6)](../../../ising-to-o-n/work/xy-cft/drift/axial.md#各阶时间的常数)的高阶和总质量 $O_\eta(a_R)$ 作 Hölder。远壳 $|w|\asymp t\ge (2L+2)R$ 用[三点反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md)及 (4)，得到 $H_{xy}(w)\lesssim h_R a_R(R/t)^2$。各壳相加，步数在窗端测度上的积分至多 $C M\Gamma_R$。每步损失至多 $2\tau/\beta_\chi$，证得 (3) 第一式。

第二式在[无根圈取时间根](../../../ising-to-o-n/work/xy-cft/winding/soup.md#硬删除和真正的首次触及)后是
$$
          \Gamma_R^{-1}\sum_{x\in S}\int l\,d\mu_{xx}.
$$
出盒根闭迹由[二阶球谐的反射界 (4)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)逐面控制，质量 $\lesssim b_{\lfloor MR\rfloor}\lesssim h_R/M$。这里 $B$ 的二荷二点可直接用增边换成临界。留盒步数积分由[重访 (6)](../../../ising-to-o-n/work/large-charge/twotrail.md#单点次数与访问概率)至多
$$
             C\sum_{w\in Q_{MR}}K(w-x)\lesssim M Y_R
                          =M h_R\Gamma_R .
$$
故每根损失至多 $C h_R(M^{-1}+\tau M\Gamma_R)$，得到 (3)。这解释了为何只对真二荷取两根普通端的独立上界会损失所需单位。上述用到反射的地方按[普通桥与多迹的穷竭](../thermal/window.md#一条迹在远面和内盒的费用)处理。对带标记的轨迹在标记处切开就成有标签的普通开迹，固定位置时出远盒紧性相同，固定步列上用局部配分比极限。有限图的正部估计也可先取上极限，再作六面拆分。

最后，以 $l$ 换成出 $Q_{MR}$ 的指示，按 (3) 及同一 Hölder 估计，固定足够大的 $M$ 后，(2) 左边的临界读数至少 $3c_0/4$ 来自全部轨迹留盒。换成留盒且步数超过 $A\Gamma_R$ 的指示，(3) 中的 $M^{-1}+\tau M\Gamma_R$ 换成 $C M/A$，由刚才的步数估计和 Markov 即得。再固定足够大的 $A$，留下至少 $c_0/2$ 的临界质量，每条轨迹步数不超过 $A\Gamma_R$。轨迹数由标签数控制，逐步保留率至少 $1-\tau/\beta_\chi$，证得 (2)。
