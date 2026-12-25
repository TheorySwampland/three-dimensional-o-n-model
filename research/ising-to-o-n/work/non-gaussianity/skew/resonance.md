# 增长的净一荷筛选与许多横向壳

**研究推导，待复核。** 在[净一荷的定性混合](mixing.md)中，若把筛选放大一小幂，只有同时满足下面的必要条件才可能留下独立于普通磁腿的分量。条件只用未筛选单桥和实际横向坐标。这里没有证明所用的幂次下尾。

## 结论

三维最近邻、固定有限整数 $N\ge3$，取[周期磁化率端点](../../continuity/endpoint.md)、W 及[递减磁振幅](../arrival/radial.md)的 $M_j,c_\rho$。先取偶周期图热力学极限。设 $a,b\to\infty$，
$$
           n=b-a\to\infty,\qquad M_b/M_a\to1 .
$$
要求 $2^a,2^b$ 是同常数的可积二荷牛顿纪录。由[两个端点](../radiallaw/bound.md#两个端点已足以保证中间尺度的条件)，中间任一档都有[纯牛顿结论](../plateau/selector.md)。写 $G(x)=1/|x|$，$\alpha=1/\sqrt2$，$g_R=\langle z_0\bar z_{R e_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$。令
$$
         Z=\frac{z}{\sqrt{c_\rho M_a}},\qquad U=Z_P,\qquad A=L_h U
$$
用[增长筛选](weighted.md#结论)的格点概率 $P$ 和净一荷盒缝，$|h|\le1$。要求 $A,U$ 关于中心有立方对称，$h$ 实。局部支撑均在 $Q_{2^a/100}$。给定 $\delta\in(0,1/400)$，假设
$$
       d_b:=\inf_{u\in\mathbb R}
                   \sqrt{2^b}\,\|A-uU\|_{\Theta_{2^b}}\ge n^{-\delta}.
                                                                    \tag{1}
$$
$\Theta_l$ 表距中心 $l$ 的第一坐标整面反射加共轭。

取立方对称光滑非负 $\psi$，支在 $1<|x|<2$ 且各坐标绝对值有正下界的区域，$\int\psi G=1$。对 $R=2^j$ 记
$$
       Q_{j,\epsilon}=P_\epsilon(\psi)+D(\psi)/\alpha
$$
为[只读平面外坐标的读数 (5)](mixing.md#纯平面平方可以在两端同侧换成横向真实读数)，按 $R$ 的磁、二荷单位。平滑母窗取立方对称，$\epsilon$ 为充分小的固定正数。读数按八个正负卦限相加。

则有整数区间 $I\subset [a,b]$，长度 $L\ge n^{2/3}$，选 $J$ 在其最后四分之一中，取 $D_*=2^J$。在未筛选的 $U\,\Theta_{D_*}U$ 正测度上只读平面外坐标，按总质量归一，记所得概率为 $\nu$。令 $I_0$ 是 $I$ 从四分之一到二分之一的一段。对任意充分小的固定 $\epsilon$，有
$$
 \boxed{\qquad
         \operatorname{Var}_{\nu}
             \left(\frac1{|I_0|}\sum_{j\in I_0}Q_{j,\epsilon}\right)
                             \ \gtrsim\ n^{-4\delta}.
              \qquad}                                              \tag{2}
$$
还可将 (2) 换为存在固定 $c_0>0$ 使
$$
     \nu\left\{\left|\frac1{|I_0|}\sum_{j\in I_0}
        (Q_{j,\epsilon}-\mathbb E_\nu Q_{j,\epsilon})\right|
                                   \ge c_0 n^{-2\delta}\right\}
                               \gtrsim n^{-4\delta}.                 \tag{3}
$$
常数可依赖 $\epsilon$。这里的滤子允许正负两号，所以 (3) 检验两侧偏差。后面给出一项只检验固定单侧下尾的变式。

## 归一到许多中间档上

以 $k$ 换 $b$ 定义 $d_k$。对 $a+n/8\le k\le l\le b$，有
$$
        d_l\lesssim d_k\lesssim1,\qquad
                         2^k\|U\|_{\Theta_{2^k}}^2\longrightarrow1/2
$$
一致。第一条的传递用[六个近镜面](../../continuity/prediction.md#结论)及立方对称。其余由放开筛选和普通核收敛。又 $2^k\|A\|_{\Theta_{2^k}}^2\lesssim1$，所以取到下确界的实系数有界。

将末尾上确界 $\sup_{k\le l\le b} d_l$ 按二倍分档。由 (1) 只需 $O(\log n)$ 档。取一段长度至少 $c n/\log n$ 的指标，其上各 $d_k$ 彼此可比。在段首减去最优 $uU$，除以段首 $d_k$，所得读数记作 $B$。于全段有
$$
      B=L_{\widetilde h}U,\qquad |\widetilde h|\lesssim n^\delta,\qquad
      c\le \inf_u \sqrt{2^k}\|B-uU\|_{\Theta_{2^k}}
                 \le\sqrt{2^k}\|B\|_{\Theta_{2^k}}\lesssim1.          \tag{4}
$$
在同一缝的正确净荷上，减去常数筛选即给该表示。严格地说，恒一筛选不在其它扇区截断时才给逐样本相等，截断到正确扇区对本文所有不交表的配对不变。

用[横向零动量的差分](../arrival/flux.md#横向零动量的差分)定义 $B,U$ 的二阶通量矩阵
$$
  \mathcal F_{V,W}(t)=t^{-1}\sum_{y\in\mathbb Z^2}
  \big(\langle V\,\tau_{(t,y)}\overline W\rangle
                 -\langle V\,\tau_{(2t,y)}\overline W\rangle\big).
$$
在去掉段首十档以后，此矩阵半正定递减且范数有界。可对共同的第一轴反射偶读数使用，因为同平面转移为非负谱，横向尾由另外两向的二次差分控制。内积实数性可由角展开，或逐份实部、虚部作同一计算后相加。再把该段等分为 $\lfloor n^{1/5}\rfloor$ 份，选取通量迹的下降量趋零的一段 $I$。它满足所称长度。整段内 $\mathcal F_{U,U}(2^k)\to2\pi$，用牛顿核及一致横尾即可。给 $B$ 再减一份有界倍数的 $U$，仍记为 $B$，使段首 $\mathcal F_{B,U}$ 恰为零。于是
$$
          \sup_{k\in I}|\mathcal F_{B,U}(2^k)|=o(1),
       \qquad \mathop{\mathrm{osc}}_{k\in I}
                            \mathcal F_{B,B}(2^k)=o(1).
                                                                    \tag{5}
$$
(4) 仍成立。

## 好档上的两点和四点

对 $B,U,Z_0$ 应用[增长筛选 (1)](weighted.md#结论)，段取 $I$，磁单位只差有界倍数，$O(n^\delta)\le L^{1/100}$。取这一引理证明中的好档，也可从其证明看出，可用 $I$ 内任意离端点有正比例距离的子段。对所选的四点上界及任一固定数目的相邻档可同时成立，例外档数为 $o(L)$。这些档的每一枚标签的格点 Laplace 在固定比例镜距的反射平方乘 $2^{5j}$ 后也趋零，见所引证明的删档条件。对 $Z_0$ 和 $U$ 也可直接用普通二点。

在任意好档 $j$ 令 $R=2^j$。对互离紧区位置，在这些档规范 $\sqrt R$ 以后，二点有下列极限，必要时取子列，
$$
 \begin{aligned}
       R\langle B\,\tau_{[Rx]}\bar B\rangle&\to \kappa G(x),
         & R\langle B\,\bar Z_{[Rx]}\rangle&\to0,\\
       R\langle U\,\bar Z_{[Rx]}\rangle&\to G(x),
         & R\langle U\,\tau_{[Rx]}\bar U\rangle&\to G(x),
 \end{aligned}                                                       \tag{6}
$$
其中 $\kappa$ 有固定正上下界。事实上由 (4) 和[空带差分](../../continuity/prediction.md#跨空带的微分)各核在穿孔空间局部一致紧，模至多 $C/|x|$。任一固定倍数的镜距都仍处在原有段内，故常数与 $x$ 无关。用带 Laplace 一侧的反射给出穿孔调和性，极限只可能是常数倍的 $G$。第二项把 $Z$ 换成 $U$ 仅有 $o(1)$，因为 $P$ 的支撑为 $o(R)$，用普通腿的空带差分。横向尾在半径 $K R$ 以外至多 $C/K$，故第二项的系数由 (5) 为零。第一项下界用 (4)。

选择一个这样的 $J$，位于 $I$ 自左端算 $3/4$ 与 $7/8$ 之间。以下让 $j$ 取 $I_0$ 中任一好档，$R=2^j$，$D_*=2^J$。选择好档时可用对角法让 (6) 和四点绝对误差在每个固定分离紧区同时一致，所有固定倍率的估计均指连续极限以后。

## 带一枚同侧壳的读数

令 $V$ 取 $B$ 或 $U$，设 $H=VQ_{j,\epsilon}$。在距原点 $8R$ 的六个镜面，
$$
       R\|H\|_\Theta^2\lesssim1 .
                                                                    \tag{7}
$$
同时令 $Q^0_{j,\epsilon}$ 为[同一替代](mixing.md#纯平面平方可以在两端同侧换成横向真实读数)中的 $Q_\epsilon(\psi)$，即普通平面磁窗点分裂并扣中心。则
$$
       \lim_{\epsilon\downarrow0}\limsup_n
             R\|V(Q_{j,\epsilon}-Q^0_{j,\epsilon})\|_\Theta^2=0 .
                                                                    \tag{8}
$$

确实可对八份壳分别使用三角不等式。设 $E$ 表其中一份壳读数或相应替代差，$\Theta$ 按第一坐标作反射，其余情形只需改轴名。按第二坐标取另一镜面 $\Theta'$，使 $V,\Theta V$ 的支撑在一边，$E,\Theta E$ 的支撑在另一边，均有固定比例 $R$ 间隙。此处用了壳上三个坐标的绝对值都有正下界。于是
$$
        R\|VE\|_\Theta^2
           \le R\|V\Theta V\|_{\Theta'}\,\|E\,\Theta E\|_{\Theta'}
           \le C\|E\|_{L^4}^2 .
$$
第一份反射平方只须在四个互离点用 (6) 和四点绝对误差。第二份用普通 Cauchy。固定 $\epsilon$ 先取格距极限，真二荷与磁窗的联合矩及 (5) 所引页的平滑替代给出 (7)、(8)。上界在 $\epsilon$ 充分小时一致，(7) 指极限上界。

在 $R$ 的固定外环带 $|x|_\infty\ge32$，由 (6)、四点绝对误差及 (8)，先送 $n$ 再送 $\epsilon$，有
$$
  R\langle H\,\tau_{[Rx]}\overline V\rangle
      \longrightarrow
       \begin{cases}
         0 & V=B,\\[2mm]
         \displaystyle\int\psi(y)G(y)G(x-y)\,dy & V=U .
       \end{cases}                                                  \tag{9}
$$
为证，对真实壳与点分裂壳的差在一张与远端分开的坐标面作反射，费用趋零。用点分裂壳时，壳内两枚普通位置彼此接近的部分可以先略去。固定平滑度，按上段垂直镜面将普通位置全部放在一侧，所付为这一部分的真实二阶范数乘有界的 $R\|V\,\tau_{[Rx]}\bar V\|_{\Theta'}$。普通位置的二阶范数按四腿配对界及牛顿核局部可积性消失，格点小对角先用[格球总量](../arrival/relative.md#从一段的起点改用同一份单位)或可积纪录的二点近项。其余部分四点公式可直接积分。中心化消去两枚壳位置的自配对，另两根磁线在 $V=B$ 时均趋零，在 $V=U$ 时送平滑度到零给出第二行。

## 把远端换成同一枚终点

$H$ 保持第一轴反射偶，因为已把八个卦限加回。在 $s\ge32R$，(7)、(4) 和[六面传递](../../continuity/prediction.md#结论)给出关于 $H,V$ 的二阶通量矩阵一致有界，且
$$
     |\mathcal F_{H,V}(s)-\mathcal F_{H,V}(s')|^2
       \le \mathcal F_{H,H}(s)
               [\mathcal F_{V,V}(s)-\mathcal F_{V,V}(s')]
                         \qquad(s'\ge s).
$$
因此按 (5)，取 $s=32R$，$s'=D_*$，混合通量的差为 $o(1)$。由 (9) 及同一份横尾上界，在 $s=32R$ 的通量趋于零或 $2\pi$。确实对 $|y|_\infty\le2$，
$$
 \int_{\mathbb R^2}
          [G((32,z)-y)-G((64,z)-y)]\,dz=2\pi\cdot32 ,
$$
而 $\int\psi G=1$。横尾上界仅需 $s\ge32R$，常数与 $D_*/R$ 无关，见[两尺度通量的尾部](../arrival/flux.md#横向零动量的差分)。

在 $D_*$ 规范下，任一固定 $\epsilon$ 时
$D_*\,\langle H\,\tau_{[D_* x]}\bar V\rangle$
的局部一致极限仍是常数倍 $G(x)$。这是因为 $H$ 支在 $o(D_*)$ 内，有 (7) 的六面界，而远端 $V$ 在所选好档 $J$ 上有趋零的定标 Laplace 反射范数。按 (6) 的证明，系数乘 $2\pi$ 即 $s'$ 处的通量极限。故先送 $n$ 再送 $\epsilon$，
$$
 \boxed{\qquad
       2D_*\,\langle V\,Q_{j,\epsilon}\,\Theta_{D_*} V\rangle
        \longrightarrow
          \begin{cases}
              0 & V=B ,\\
              1 & V=U .
           \end{cases}
           \qquad}                                                  \tag{10}
$$
各结论也可对 $I_0$ 中的全体 $j$ 平均。确实不在好档的数目可以在[删档](weighted.md#选择一段反射代价很低的邻域)中取 $O(L^{2/3}\log^2 L)$。在这些档统一用 $O_\epsilon(n^{2\delta})$ 上界。说明这一界，在角展开中以 $|\widetilde h|\lesssim n^\delta$ 放开两侧筛选，因 $Q_{j,\epsilon}$ 只读横向真实坐标，得到
$$
       D_*|\langle B\,Q_{j,\epsilon}\,\Theta_{D_*} B\rangle|
          \lesssim n^{2\delta}\mathbb E_\nu |Q_{j,\epsilon}| .
$$
在任何中间档，$\mathbb E_\nu Q_{j,\epsilon}^2\lesssim_\epsilon1$。用 $H=UQ_{j,\epsilon}^2$ 重复 (7) 即可，此处四枚 $U$ 只用普通配对，另一端用壳读数八阶矩。再把 $H$ 用六面传递到 $D_*$，分母由 (6) 下控。

## 必要的偏差

在 $U\,\Theta_{D_*}U$ 两端同时保留盒缝记录。由正展开得到一份正概率，其在横向真实坐标上的投影为 $\nu$。把归一后 $B$ 的筛选乘它的镜像，记为 $W$，则
$$
        |W|\lesssim n^{2\delta},\qquad
        c\le\mathbb E_\nu W
          =\frac{\|B\|_{\Theta_{D_*}}^2}{\|U\|_{\Theta_{D_*}}^2}
                       \le C .
$$
此处仍用 $\nu$ 表这份含两缝的扩张。记 $\bar Q$ 为 (2) 中的平均。由 (10)，取充分小的固定 $\epsilon$ 后有
$$
             \mathbb E_\nu \bar Q\ge 3/4,\qquad
             |\mathbb E_\nu W\bar Q|\le c/4 .
$$
故 $\mathbb E_\nu|\bar Q-\mathbb E_\nu\bar Q|\gtrsim n^{-2\delta}$，给出 (2)。去掉绝对偏差在 $c_0 n^{-2\delta}$ 以下的部分，再用二次界及 Cauchy 得 (3)。

有一项**单侧**版本。若 (4)、(5) 及 (6) 对一份非负滤子 $B$ 已成立，不需要在构造中减去 $U$，且 $|\widetilde h|\lesssim n^\delta$，则
$$
            \nu\{\bar Q\le1/2\}\gtrsim n^{-4\delta}.               \tag{11}
$$
事实上 $W\ge0$，故 $\mathbb E_\nu W(1/2-\bar Q)_+\ge c/4$，再用同一二次界。一般的带号情况仍需 (2) 或 (3) 那样的双侧估计。此页尚未在磁振幅比允许任意慢变时得到所需的未筛选壳浓缩速率。
