# 固定孔相位下的真实活动积分

**研究推导，待复核。** 采用[带孔终点密度](../guard/hole.md)、[真实活动积分的局部导数](../gauge/smooth.md)及[折叠强凸性](curvature.md)。先在每个有限环面固定障碍、保留数据的相对相位和终点键。积分良域的复标量，保留每个障碍团一个圆周相位。以下的指数界属于**固定这些相位**的积分。最后再积分共同相位，给出另一份 Hessian 的恒等式。

## 所用变量与输入

在停止高度 $h$ 用实际圆周键 $U$ 和实际复标量 $Z$。角导数 $\partial_b$ 指在键 $b$ 乘 $e^{it}$ 后对 $t$ 求导，$D$ 为不除格距的外差分。记 $g=g_h$，$\ell=-\log g$，$\mu=\sqrt B\,g$，质量和锐窗按[原选数](action.md#任意固定的质量增量与锐窗)，$B$ 充分大后固定。$R=\lfloor r_h/4\rfloor$ 为[折叠半径](curvature.md#结论)，$r_h=\mathrm{rh}(h)$。记 $\sigma$ 为给定的结构，$w$ 为高层保留数据，$\mathcal G_\sigma(w;Z,U)$ 为原 $\mathrm{GG}$。下面按下列条件工作。

* $\Lambda$ 为可变标量的整块并，$\mathcal I$ 为可变键集。其余终点标量冻结。所有变动位置距离 $\mathrm{RR}_h$ 至少 $C_0r_h$，取 $C_0$ 足够大。在变化所用的 $C_0r_h$ 邻域，终点标量模长及面主角除以 $g$ 的绝对值均至多 $C\ell^3$。可先在冻结侧多留一层边长 $\lceil\ell^4\rceil$ 的良块。在 $\Lambda$ 的各块上使用[主值曲率块界 (1)](curvature.md#结论)。孔内深处未读到的标量不受点界约束。
* 设 $s_D=|D|^{-1}\sum_{x\in D}|Z_x|^2$，$P$ 为[块惩罚](action.md#块平均与软惩罚)，阈值 $S_Z$ 固定，斜率常数按[曲率证明](curvature.md#逐站-hessian-的比较)取足。在需要惩罚的每块上，在原正密度中插入 $1=e^{-P_D}+(1-e^{-P_D})$，其中 $P_D=g^2|D|F(s_D)$。固定所选的项，$\Lambda$ 内各块取第一项，第二项所在的块及所需边带冻结。外部附加因子只读模长。这样 $P=\sum_{D\subset\Lambda}P_D$ 在本积分中精确保留。若直接给定带惩罚的条件积分，则只需此最后条件。第二项对应的外部数据仍参加总积分。
* 对给定的终点和保留数据，在[孔密度 (1)](../guard/hole.md#结论)中取外围因子为正的数据。把该页固定种子表、失败面集和整数差额后的 $A_{S,J,n}$ 简记 $A_\sigma$，下文 $S,J$ 另表作用和误差阶数。由[可容许性与内域变化](../guard/hole.md#可容许性与内域变化)得到[活动微分比较](../gauge/smooth.md#结论)中的 $\mathrm{Adm}$ 及 $\mathrm{RefU}$。使用的改变是内区 $|Z_x|\le\ell^3$ 全圆盘积，以及 $\mathcal I$ 中角的局部变化。固定保留数据时，区域因子 $A_\sigma$ 不读这些变量。终点硬圆盘条件在内区正是积分域，纯角守卫乘子单独保留。几何、可变位置和相位分团只读相位旋转下不变的条件，作角导数时固定。

具体地，令 $\mathcal Q$ 包含距 $\Lambda$ 或 $\mathcal I$ 至多 $R+2$ 的所有中心，只取此局部范围即可。按[折叠密度](curvature.md#结论)记 $V^{\rm f}=\sum_{q\in\mathcal Q} V_q^{\rm f}$。只用到以下光滑输入。在上述域上
$$
     S=-\log\mathcal G_\sigma+P
             = V^{\rm f}+P+\mathcal R ,
 \qquad
     |\partial_i\partial_j\mathcal R|
             \le C_{B,J} g^J e^{-c d(i,j)} .                        \tag{1}
$$
指标为 $\Lambda$ 中标量实坐标或 $\mathcal I$ 中角。取任一固定 $J>2$，在选 $K'$ 前预留此精度。由[真实活动积分的局部导数](../gauge/smooth.md#结论)，未折入 $\mathcal Q$ 的中心不直接读到上述变动位置，故可按此范围取和。$\mathcal R$ 的值本身可依赖大体积及全部外部数据。只要求局部二次可微比较，不要求对深区的保留变量求导。共同相位变化不影响局部点界。具体地，凡不碰深区的参考球，终点逐站上限 $\ell^3$ 和逐面主角上限 $2g\ell^3$ 给[径向规范](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L57-L61)中实角至多 $C_{K'}g\ell^4$。按[参考解的构造](../gauge/tower.md#初始条件和记号)把小表延零，解的层单位界 $C_{K'}g\ell^4$ 同时小于 $c_R$ 和 $\mathrm{Usz}$，曲率带相应的 $s^{-2}$，满足[参考场条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L179-L194)。这给整个内圆盘积所需的参考场。保留条件只在保留邻域读取，见下节。

## 同步相位与正测度

把冻结终点站分成若干团 $H_i$，$i\in I$。同团可以包括多个孔。所有高层保留标量按在 $h$ 的祖先归入相应团。取实站表 $\lambda_i$，在第 $i$ 团冻结点取一，其余冻结点取零，在各团保留区的 $4r_h$ 邻域及从该邻域出发的键的端点上也分别取对应常数。要求
$$
                \chi_i=D\lambda_i,\qquad
                          \operatorname{supp}\chi_i\subseteq\mathcal I .
$$
例如在互相分开的团中，可在各自冻结区的一个邻域取一、外面取零，把跳变键放在有余地的良域。也可用渐变截断。若另有冻结边界，可把它作为一团。下文使用整体相位的等式时包括全部冻结标量。

对相位 $\alpha_i\in\mathbb R/(2\pi\mathbb Z)$，作如下旋转 $\mathsf R_\alpha$。

* $x\in H_i$ 上的终点 $Z_x$ 乘 $e^{i\alpha_i}$。
* 源码高度 $j+1$ 上每个保留复标签 $w_j^Z(x)$ 乘 $e^{i\alpha_i}$，其中 $i$ 由 $\mathrm{dnTo}(h,j+1,x)\in H_i$ 决定。保留的相对键角和保留整数均不动。保留点的祖先在 $\mathrm{RR}_h$，由[移除与保留的投影](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L2806-L2826)得到。

旋转保持终点复 Lebesgue 测度及[保留测度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L131-L144)，也保持终点键 Haar 测度。故可在原积分中插入独立归一 Haar 积分 $\prod_i d\alpha_i/(2\pi)$，把相应变量换成 $\mathsf R_\alpha$ 后的值。可以始终在增广空间中保留未旋转的基准变量，某团全部复数为零也适用。固定基准变量后，真正的相位条件密度还含下面的 $e^{-\Psi}$。

说明其余乘数的处理。对任意终点站相位 $\gamma_x=e^{-i\lambda_x}$，记其在细层的块常量提升为 $\gamma^\uparrow$。在全体终点、保留数据同时变化时有精确式
$$
     \mathcal G_\sigma(\gamma^\uparrow w;\gamma Z,Ue^{iD\lambda})
                       =\mathcal G_\sigma(w;Z,U).                  \tag{2}
$$
此处对 $w$ 的作用正是 [GG 的 lamW](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L26-L35)，只作用于复坐标。参见[活动积分的协变等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L2763-L2804)。直接沿步积分看，活动标量标签同乘所属块的相位，圆盘不变，角标签不动。[一步重建的协变](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLawProof.lean#L1036-L1074)使子层实构形作同一提升规范变换。标量核保模，最细协变差、势和主曲率作用不变。逐层用旋转的单位雅可比，即得 (2)。

还需核对[带孔积分](../guard/hole.md)特有的选择条件。对终点和保留变量同时作 (2) 中的变换，沿塔取零活动标签仍给协变。因而每个保留站上 $W_j$、小窗和保留元的判断不变，包含指向活动块的自由键相对角。初始种子只看这些窗口、面失配、终点模长及面角的 Bernoulli 结果。以后按候选种子逐次重放，每轮检查在相同的保留塔上读，故[重放指标](../guard/hole.md#固定最终表以后读回各轮)不变。最细面差额整数 $n$ 不动，主角及由主角加保留整周得到的真实面不变，故[闭性指标与面能量修正](../guard/hole.md#面整数与主值)都不变。若用主支键角重算原面整数，代表仅添一个整数外差分。保留核能量如上保持。这个论证直接用于正分解，不要求原有符号的结构系数为正。

现在取 $\lambda=\sum_i t_i\lambda_i$。$A_\sigma$ 只读保留数据及终点 $\mathrm{RR}_h$ 的 $4r_h$ 邻域，变动键和被积分的标量都在此范围外。因此**只旋转冻结标量和保留复标签、固定终点键**时，$A_\sigma$ 仍不变，保留条件 $\mathrm{OKw}$ 亦然。终点模长指示、额外块乘数及面角守卫均不随 $\alpha$ 改变。由上一节的参考球估计，(1) 对全部相位统一成立。对可变键作普通角平移时，面角守卫可以改变，以下将它排除在 $\Psi$ 外。

## 固定相位的导数

下标 $\alpha$ 表只对冻结数据作上述旋转。定义
$$
      e^{-\Psi(U,\alpha)}
        =\int_{\prod_{x\in\Lambda}\{|Z_x|\le\ell^3\}}
             \mathcal G_\sigma(w_\alpha;Z_\Lambda,
                               Z_{\Lambda^c,\alpha},U)
                           e^{-P(Z_\Lambda)}\,dZ_\Lambda ,
$$
相应的归一概率记 $\pi_\alpha$。对 $b,b'\in\mathcal I$，有
$$
      \boxed{\quad
         |\partial_b\partial_{b'}\Psi(U,\alpha)|
                    \le Cg^{-3}e^{-c\mu d(b,b')}.
                \quad}                                            \tag{3}
$$
此处和下文的常数可独立于团数、体积、深区的标量大小及相位，$h$ 门槛允许依赖固定的 $B,K'$。

**证明。** 取 $M=D^2_{ZZ}S$ 限于 $\Lambda$。由 (1) 每行误差绝对和至多 $C_{B,J}g^J=o(\mu^2)$，有距离平方和 $e^{c_0\mu d}$ 权的行和亦如此。于是[协变强凸与二阶矩](curvature.md#结论)给
$$
     (v,Mv)\ge c\|v\|_\mu^2,\qquad
     \sup_x\sum_{y\ne x}\|M_{xy}\|d(x,y)^2 e^{c_0\mu d(x,y)}
                         \le C,\qquad
     \|v\|_\mu^2=\|D_Uv\|_2^2+\mu^2\|v\|_2^2 .
$$
$M$ 在圆盘积上逐点满足此式，$v$ 外延零，故[协变指数权不等式 (9)](response.md#协变范数与指数权)可用于 $\pi_\alpha$。这里没有要求界面冻结标量有块平方平均。

对 $F_b=\partial_b S$，折叠的[角与标量导数](response.md#带路径的混合导数)及 (1) 给
$$
   |\partial_{b'}F_b|\le Cg^{-2}e^{-c d(b,b')},\qquad
   |\partial_{Z_x}F_b|\le C\ell^3e^{-c d(b,x)} .                   \tag{4}
$$
具体地，纯角 Maxwell 项的两次导数在每个中心是 $g^{-2}L_q^*H_{s,q}L_q$，路径长度按该中心的指数尾支付。角余项、混合项分别用[混合导数的展开 (6)–(7)](response.md#带路径的混合导数)。只读 $\Omega=\bigcup_{q\in\mathcal Q} B_R(q)$ 中 $|Z|\le C\ell^3$ 的表。固定有限环面下对内标量积分求导，积分域不动，(1) 所用的局部光滑性及紧性给
$$
   \partial_b\Psi=\mathbb E_{\pi_\alpha}F_b,\qquad
   \partial_b\partial_{b'}\Psi=
      \mathbb E_{\pi_\alpha}\partial_{b'}F_b
                           -\operatorname{Cov}_{\pi_\alpha}(F_b,F_{b'}).
                                                                  \tag{5}
$$
取 $\omega_x=c_1\mu d(x,b)$，$c_1$ 充分小，$W=e^\omega$。由 $\|l\|_{\mu,*}\le\mu^{-1}\|l\|_2$ 和 (4) 有
$$
 \|W\partial_Z F_b\|_{\mu,*}\le C\mu^{-1}\ell^3,\qquad
 \|W^{-1}\partial_Z F_{b'}\|_{\mu,*}
                   \le C\mu^{-1}\ell^3e^{-c_1\mu d(b,b')}.
$$
故协方差至多 $C\mu^{-2}\ell^6 e^{-c_1\mu d(b,b')}$。因 $B\ge1$、$g\ell^6=o(1)$，得 (3)。若同时用[局部一阶误差](../gauge/smooth.md#结论)，还有 $|\partial_b\Psi|\le Cg^{-2}$。确实每个折叠项的一阶角导数按[径向路径求和](response.md#带路径的混合导数)至多 $Cg^{-2}e^{-c d(b,q)}$，代入 (5) 即可。

## 在角方向保留二次系数

令 $H^{\rm f}$ 为[纯角折叠核](response.md#纯角项的局部面界)，记 $\mathcal K_\alpha=\partial^2\Psi(U,\alpha)-g^{-2}H^{\rm f}$。对任意支在 $\mathcal I$ 的实键方向 $\chi$，在其它键延零，按方向分量作普通站点差分 $\nabla\chi$。给实站表 $f$，置 $\delta=\|Df\|_\infty$，在键的起点读取 $f$。沿用[角响应的指数卷积](response.md#结论)，写
$$
      A_\alpha(\chi)=\mathbb E_{\pi_\alpha}
       \sum_x\big(|\chi_x|^2+\mu^{-2}|\nabla\chi_x|^2\big)
                                  \big(1+[|Z|^2]_x\big),
$$
其中 $Z$ 在折叠读数区 $\Omega$ 外延零。则
$$
  \boxed{\quad
    |\mathcal K_\alpha(f\chi,f\chi)
          -\mathcal K_\alpha(\chi,f^2\chi)|
                   \le C(\delta/\mu)^2 A_\alpha(\chi).
           \quad}                                                 \tag{6}
$$
这里 $\chi$ 不必是梯度。特别当 $\chi=D\lambda$ 且 $\lambda$ 在各团取不同常数时，第二项须保留。

事实上对支在 $\mathcal I$ 的 $\chi,\chi'$，在 $|\zeta|\le c_2\mu/\delta$ 的整张复盘上有
$$
     |\mathcal K_\alpha(\chi e^{\zeta f},\chi' e^{-\zeta f})|
                     \le C\sqrt{A_\alpha(\chi)A_\alpha(\chi')} .    \tag{7}
$$
[折叠响应的带权证明](response.md#协变范数与指数权)按 (5) 计算，纯角项由减去 $g^{-2}H^{\rm f}$ 消去。在 $\pi_\alpha$ 上加权协方差如上已得。余项中的两项来自 (1)，直接的角二次型按指数行和付 $C_{B,J}g^J\|\chi\|_2\|\chi'\|_2$，因为复权留下的模至多 $e^{C c_2\mu d(b,b')}$。对混合导数，取 $W_x=e^{-(\operatorname{Re}\zeta) f(x)}$，有
$$
 \left\|W\partial_Z\partial\mathcal R[\chi e^{\zeta f}]\right\|_{\mu,*}
          \le C_{B,J}g^J\mu^{-1}\|\chi\|_2
          \le A_\alpha(\chi)^{1/2}
$$
由同样的指数和及对偶范数。另一槽同理。故 (7) 保持。取 $\chi'=\chi$，对双线性延拓的函数取零点二次系数，由对称性该系数恰为 (6) 绝对值内的相反数。Cauchy 公式给 (6)。$\delta=0$ 时直接相消。

## 把孔的导数移到良域

对任意 $i$，在 (2) 取 $\gamma=e^{-it\lambda_i}$，给冻结标量和保留标签消去新增的正相位 $e^{it}$，再在 $\Lambda$ 换元，得
$$
       \Psi(U,\alpha+t e_i)=\Psi(U e^{it\chi_i},\alpha).
                                                                  \tag{8}
$$
左侧 $e_i$ 指相位坐标方向。右侧变动键全在 $\mathcal I$，实规范平移不改变任何面主值。对任意相位都能从该点作此局部比较，无须令 $\lambda_i$ 在过渡区取整数。特别是 (8) 通过良域角的光滑性给出了相位的光滑性，不需在大标量坐标上求导。求导时各 $\lambda_i$ 固定，故有
$$
 \boxed{\begin{aligned}
   \partial_{\alpha_i}\Psi&=\partial_{\chi_i}\Psi,\\
   \partial_{\alpha_i}\partial_b\Psi&=\partial_{\chi_i}\partial_b\Psi,\\
   \partial_{\alpha_i}\partial_{\alpha_j}\Psi
              &=\partial_{\chi_i}\partial_{\chi_j}\Psi
                         =\mathcal K_\alpha(\chi_i,\chi_j).
 \end{aligned}}                                                     \tag{9}
$$
因 $L_q D\lambda_i=0$，第二行同样可写成 $\mathcal K_\alpha(\chi_i,\mathbf1_b)$，$\mathbf1_b$ 是单键方向。整体共同旋转取常规范，得 $\sum_i\partial_{\alpha_i}\Psi=0$，其对任意角和相位的一阶导数也为零。若有指定的参考团，先保留它的相位再用共同旋转置零即可。

给出适用于任意团大小的振幅界。记 $S_i=\operatorname{supp}\chi_i$，$L_i=\|\chi_i\|_\infty$，空支撑按贡献零理解。由 (3) 和 (9) 有
$$
 \begin{aligned}
  |\partial_{\alpha_i}\partial_b\Psi|
    &\le C g^{-3}\sum_{u\in S_i}|\chi_i(u)|e^{-c\mu d(u,b)}
      \le C g^{-6} L_i e^{-c'\mu d(S_i,b)},\\
  |\partial_{\alpha_i}\partial_{\alpha_j}\Psi|
    &\le C g^{-3}\sum_{u\in S_i,\ v\in S_j}
             |\chi_i(u)\chi_j(v)|e^{-c\mu d(u,v)}=:\Gamma_{ij}\\
    &\le C g^{-6} L_i L_j\min(|S_i|,|S_j|)
                                     e^{-c'\mu d(S_i,S_j)} .
 \end{aligned}                                                     \tag{10}
$$
最后一步利用 $\sum_v e^{-c\mu d(u,v)/2}\le C\mu^{-3}$。令 $\operatorname{osc}_i$ 是其它角固定时第 $i$ 个相位任意两值的差的绝对值上确界，$\Delta_i$ 为其中一次带符号差。沿圆周短弧积分，$\operatorname{osc}_i\partial_b\Psi$ 至多第一行右端乘 $\pi$。当 $i\ne j$ 时，
$$
       |\Delta_i\Delta_j\Psi|\le\pi^2\Gamma_{ij},\qquad
       \operatorname{osc}_i\Psi\le\pi^2\sum_{k\ne i}\Gamma_{ik}.
$$
后式由相位 Hessian 行和零及 $\partial_{\alpha_i}\Psi$ 在该圆上的积分为零得到。以上只用二阶输入，全部是对其它相位的一致界。

## 共同相位积分后的 Ward 等式

取 $\nu_U(d\alpha)$ 为相位 Haar 乘积上以 $e^{-\Psi}$ 加权的归一律，令
$$
   \Psi_{\rm eff}(U)=-\log\int e^{-\Psi(U,\alpha)}
                                    \prod_i \frac{d\alpha_i}{2\pi}.
$$
有限维紧积分及 (8) 给
$$
 \partial^2\Psi_{\rm eff}=
         \mathbb E_{\nu_U}\partial^2\Psi
              -\operatorname{Cov}_{\nu_U}(\partial\Psi,\partial\Psi).
                                                                  \tag{11}
$$
凡 $\lambda$ 在每团冻结点各取一个常数，在保留数据的祖先取同一团的该常数，且 $\chi=D\lambda$ 支在 $\mathcal I$，都有
$$
        \partial_\chi\Psi_{\rm eff}=0,\qquad
                 \partial^2\Psi_{\rm eff}(\chi,\xi)=0                 \tag{12}
$$
对任意支在 $\mathcal I$ 的键表 $\xi$ 成立。事实上把 (8) 中的单团平移改成按这些常数同时平移各团相位，右端为 $U\mapsto Ue^{it\chi}$。Haar 积分消去相位平移，再对任意另一角求导即得。$\lambda$ 在良域如何延拓不影响该结论。

为保留相位协方差中同样的二次相消，记 $C_{bb'}=\operatorname{Cov}_{\nu_U}(\partial_b\Psi,\partial_{b'}\Psi)$，$\mathcal K_{\rm eff}=\partial^2\Psi_{\rm eff}-g^{-2}H^{\rm f}$。由 (11) 减去 (12) 的 $\xi=f^2\chi$ 项，再用 $C_{bb'}$ 对称，得到
$$
 \begin{aligned}
   \mathcal K_{\rm eff}(f\chi,f\chi)
    &=\mathbb E_{\nu_U}
         \big[\mathcal K_\alpha(f\chi,f\chi)
                         -\mathcal K_\alpha(\chi,f^2\chi)\big]\\
    &\quad+\tfrac12\sum_{b,b'\in\mathcal I}
           (f_{b^-}-f_{b'^-})^2\,\chi_b\chi_{b'}\,C_{bb'} .
 \end{aligned}                                                     \tag{13}
$$
第一行按 (6) 得 $C(\delta/\mu)^2\mathbb E_{\nu_U}A_\alpha(\chi)$ 的绝对值界。第二行保留两次差分，仍需另证相位律的协方差估计。(3) 并不声称相位积分后继续有同一指数率。
