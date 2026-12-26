# 无限平行硬端在中面指定命中后的双侧占据估计

**研究推导，待复核。** 在[全部固定阶](visit.md)的三维最近邻 $\beta_\chi$ XY 和非零全格距磁极限下，取薄层
$$
         \mathcal L_R=\mathbb Z^2\times\{-R,\ldots,R\},\qquad
          P=\mathbb Z^2\times\{0\}.
$$
上下两侧外邻格层固定为角零，等效于 $u=\beta_\chi\mathbf1_{\{i_3=-R\}}$、$v=\beta_\chi\mathbf1_{\{i_3=R\}}$，记 $h=u+v$。普通边强度 $\beta_\chi$，侧向取自由穷竭。$\mu=\mu_{uv,h}$ 表[实色路](../arm/pairing.md)，只计由下端到上端的真正贯穿。以 $T_x$ 及 $I_x$ 表在 $x$ 的实际时间及访问指示。记
$$
          m=\langle X_0\rangle_h,\qquad U=\langle z_0^2\rangle_h,
          \qquad s=\max\{l\ge1:m\le\epsilon_0 a_l\},
$$
其中 $\epsilon_0>0$ 是充分小固定常数，$R$ 充分大。对 $x\in P$，取 $Q_r(x)=P\cap(x+[-r,r]^3)$，令
$$
          D_r(x)=\sum_{i\in Q_r(x)}T_i,\qquad
          N_r(x)=\sum_{i\in Q_r(x)}I_i,\qquad L_r=r^2 b_r.
$$

## 中间点与中间方块

有 $m\asymp W_R$、$m\asymp a_s$、$U\asymp b_s$，且 $s\to\infty$，$s\le R$。取 $0<\alpha<D_2-2\Delta$、$\kappa=\alpha/(2+\alpha)$。对 $1\le r\le s$ 有
$$
 \boxed{\qquad
   \int D_r(0)^p\,d\mu\asymp_p\int N_r(0)^p\,d\mu
                          \asymp_p (b_s/b_r)L_r^p
                     \qquad(1-\kappa<p<\infty).
 \qquad}                                                            \tag{1}
$$
还有固定的 $c,C>0$ 使
$$
    \mu\{cL_r\le D_r(0)\le N_r(0)\le C L_r\}\asymp b_s/b_r .
$$
记 $\mathbb P_0$ 为按 $I_0$ 或按 $T_0$ 取质量后归一的任一概率。两种归一前的质量都与 $b_s$ 可比。于是
$$
 \boxed{\begin{aligned}
        \mathbb P_0(D_r(0)\le t L_r)&\le C t^\kappa
                                             &&(0<t\le1),\\
        \mathbb E_0(N_r(0)/L_r)^p &\le C_p  &&(0<p<\infty).
 \end{aligned}}                                                       \tag{2}
$$
所有比较只读中面一层，不要求中面以外的磁化与中面可比，也不预设柱曲率上界。

## 热力学极限

先说明所用测度。对每个起点终点对，将有限薄层上实际步列及时间取极限。固定 $R$ 后，零场薄层二点在水平方向有指数下降，见[横向切口](../mirror/momentum.md#先撤周期再撤薄层)。确实横向半径 $l$ 的切口有 $O_R(l)$ 条边，接到切口的二点至多 $C l^{-1-\eta}$，可选固定的 $l=l(R)$ 迭代。自由子图受此核控制。实色路径可逐路撤场上估，所以路出任意大盒的质量趋零，由[指定点的两腿 (5)](../arm/pairing.md#一枚访问点)和给定步列时已访问点的时间均值下界，在远处每点至多付两条零场二点之积。固定盒内步数有[统一指数矩](../amplitude/step.md#实际步数指数矩)。每条固定步列的配分比只是原测度下有限支撑权的期望，随自由穷竭收敛，因为局部整数荷矩接到共同场端后由 Ginibre 单调。故步列和时间的联合律收敛，可先对有限步列用支配收敛，后放开长度截断。

以 $u_a v_b$ 对端点加权求和即得 $\mu$。在命中固定有界窗的记录上，前述两条零场二点的乘积对 $a,b$ 可和，故此类积分仍按自由穷竭收敛。$\mu$ 在切向平移下不变。两端同取 $h$ 时亦然。所有内点整数荷矩又可在全格加两道强度趋于无穷的平行场得到。确实有限切向范围内先将上下两道外层硬钉，内外即断开；共同幽灵点的 Ginibre 单调性使场强极限和增盒极限可交换。因此[层内输入](net.md#同一尺度的输入)适用于这里。用[切口及分格](visit.md)时可直接从有限厚度薄层作证，因只在局部整数荷矩的上界和二点下界处需要层内输入，不需要把穿过尚未钉死的两道场的路径取硬极限。

$W_R$ 为立方盒的正固定边界磁化。上下两半空间的磁化不超过六个半空间合成的值，反向至多差六倍，由[正场次可加](../arm/calibrate.md#六个半空间)。故 $m\asymp W_R$，且 $m\to0$。只在一张外层约 $R^2$ 个点加总量 $c/a_R$ 的同向场，分子保留一次项，分母用普通 Wick，得 $m\gtrsim a_R$。由两核正规变化及[层内二荷校准 (2)](../arm/calibrate.md#一张平移不变层)，取 $\epsilon_0$ 充分小，得到 $s,m,U$ 的全部比较。

## 固定标记

由[两端分配 (6)](../arm/pairing.md#两端分配)，对中面每个 $x$，
$$
              U/2\le \int T_x\,d\mu \le U.
$$
所以 $\int D_r(0)d\mu\asymp r^2 b_s=(b_s/b_r)L_r$。另一方面由[层内上矩及分数阶 (1)–(2)](visit.md#同一系数贯穿一次矩两侧)，(1) 的全部上界成立。半径与边长的固定倍数差可用有界多个小方块覆盖，$p<1$ 用次可加；下尾只需在一个包含所求点的小方块内估计。

只写 $D=D_r(0),N=N_r(0)$。由一次以下与一次以上的矩，$D<cL_r$ 或 $N>C L_r$ 的路对 $\int D d\mu$ 合计贡献不足一半，取 $c$ 足够小、$C$ 足够大即可。故两者皆在所述范围的路质量与 $b_s/b_r$ 可比，(1) 的下界随之成立。

对下尾还要保留访问指示。对同层任一整方块 $Q$，以 $D_Q,N_Q$ 记相应总量。给定步列，任一已访问点 $x$ 的 $T_x$ 在零附近有
$$
                \Pr(T_x\le z\mid\text{步列})\le C z .
$$
确实给定其它位置时间后，按[真实命中](../../large-charge/defect.md#三个精确读数)是密度正比于 $t^{j-1}$ 的 $[0,1]$ 变量再按余图配分改权，$j\ge1$ 为该点停留次数，改权比由局部总邻强控制。若 $D_Q\le tL_r$ 且 $N_Q>0$，至少半数已访点的时间至多 $2tL_r/N_Q$。于是
$$
 \begin{aligned}
    \int N_Q\mathbf1_{\{D_Q\le tL_r\}}d\mu
       &\lesssim\int \min(N_Q,tL_r)d\mu\\
       &\lesssim (b_s/b_r)L_r t^\kappa ,
 \end{aligned}
$$
其中 $Q$ 取边长与 $r$ 可比的方块。末步由[小窗下尾 (2)](visit.md#同一系数贯穿一次矩两侧)中 $N_Q$ 项在 $tL_r$ 至 $L_r$ 间分档，余下用一阶矩。常数倍率使分档越过一时，也可直接用一阶矩。

取 $Q\subset P$ 边长与 $r$ 可比，直径至多 $r$。左边支配
$$
     \sum_{x\in Q}\int I_x\mathbf1_{\{D_r(x)\le tL_r\}}d\mu
             = |Q|\int I_0\mathbf1_{\{D_r(0)\le tL_r\}}d\mu .
$$
对上尾，同一求和给
$$
   |Q|\int I_0 N_r(0)^p d\mu
                      \le \int N_{Q'}^{1+p}d\mu
                      \lesssim_p (b_s/b_r)L_r^{1+p},
$$
其中 $Q'$ 是直径 $O(r)$ 且含所有 $Q_r(x)$ 的较大方块。两式分别除以 $|Q|b_s$ 即得 (2)，按时间标记用 $T_0\le I_0$。

## 未作标记的每单位面积曲率

固定左端起点水平坐标为零，对右端终点求和，记这份实色路测度为 $\mu_*^{\rm start}$，保留两端系数 $\beta_\chi^2$。其总质量
$$
       \tau_R=\beta_\chi^2\sum_{z\in\mathbb Z^2}
             K_h((0,-R),(z,R))
$$
正是两端角曲率的单位面积极限，由上面的指数尾及固定端的水平穷竭得到。令 $N_P$ 为整张中面上的不同点数，每条贯穿均有 $N_P\ge1$。按 $I_0$ 归一时，任意切向平移不变的非负路径量 $F$ 满足
$$
         \mathbb E_0 F=
            \frac{\int N_P F\,d\mu_*^{\rm start}}{\int I_0\,d\mu}.
$$
这是在 $\mu$ 中按左端入口求和，再将入口平移到零。取 $F=L_s/N_P$，得到
$$
       \boxed{\quad \tau_R s^2\asymp
                     \mathbb E_0(L_s/N_P),\qquad
          \mathbb E_0 (L_s/N_P)^p\le C_p\quad(0<p<\kappa).\quad}     \tag{3}
$$
第二式由 (2) 即得。因而若 $\tau_R s^2$ 发散，则在不带标记的单位入口律中，$N_P/L_s$ 必须趋于零，然而这些小量对中面的总占据贡献可按幂次压小。尚未控制 (3) 中的一次逆矩。即使取得该矩上界，用 $R$ 作单位还须比较 $R$ 与真实磁化给出的 $s$。
