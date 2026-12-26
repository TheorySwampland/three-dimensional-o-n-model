# 真实振幅下的方向曲率与任意边界的大偏差

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定 $N\ge2$ 和 $\beta>0$。用[有限柱](sheet.md)的 $T_{L,W}$，它在实际抽到的半径表上，另算侧面自由、两端角固定的 XY 曲率。取内部二维平面 $P$，$\Pi_P$ 为正交投影，记
$$
      A^P_{L,W}=\frac{L}{W^2}T_{L,W}\big((|\Pi_Ps_x|)_x\big),
                        \qquad 0\le A^P_{L,W}\le\beta.
$$
记 $\rho=\lim_{t\to0}2g(t)/t^2$，$\nu_e$ 为沿内部单位向量 $e$ 取正场趋零得到的平移遍历态。

## 结论

对于 $m_*=0$，任意 $\epsilon>0$ 有 $c>0$，使时间长 $L$ 及横宽 $W$ 都充分大时
$$
 \boxed{\quad
     \sup_{\tau}\mathbb P_{\beta,\mathcal C}^{\tau}
                   (A^P_{L,W}\ge\epsilon)
               \le e^{-c L W^2}.
      \quad}                                                        \tag{1}
$$
$\mathcal C$ 是全过程所用的 $L+1$ 层原球面柱。两端及侧面可以有任意确定外界，也可取普通自由边界或任意 Gibbs 态的边缘。没有长宽比条件。注意 (1) 的自由边界只在第二次计算角图曲率时必用，第一次抽振幅时未作同向角条件。

对任一温度的纯态都有
$$
      \nu_e A^P_{L,W}\ge \rho\,|\Pi_P e|^2-C_\beta L/W,
                               \qquad W\ge L\ge4.                    \tag{2}
$$
对所有 $N\ge2$ 及 $P$，
$$
 \boxed{\quad
      A^P_{L,W}\ \longrightarrow\ \rho\,|\Pi_P e|^2
             \quad\text{在 }\nu_e\text{ 下 }L^1\text{ 收敛},
                   \qquad L\to\infty,\quad W/L\to\infty .
      \quad}                                                        \tag{3}
$$
方向系数沿用[全边界接线盒](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/wired.md#原温度的精确系数)，这里转到侧面自由的两端读数。没有由 (1) 得到任意 Gibbs 态相同，也没有将固定温度的收敛用作温度方向的单调性。

## 任意边界

[柱压强 (2)](sheet.md#两个方向的比较)对任意固定 $W\ge 2,L\ge4$ 仍成立。其证明只删去普通键，不用较宽横截面的估计。此处可将 (2) 直接用到一根柱上，得到
$$
    \log \pi \exp(v' L W^2 A^P_{L,W})
                \le L W^2 [g(u)+h],
      \qquad v'=\frac{[u(L-2)-2\log(\beta/h)]_+^2}{2L^2},
                        \qquad 0<h\le\beta .                         \tag{4}
$$
$\pi$ 为零场周期极限。为说明单柱步骤，允许在周期长方体上取时间长 $2^k L$、横宽 $2^k W$，固定 $L,W$ 后让 $k\to\infty$。长方体局部极限仍为 $\pi$，因为全正交群不变的平移不变 Gibbs 态唯一，见[零场分类](../../../ising-to-o-n/work/continuity/sphere.md)。[体压强上界](tile.md#读出体增压)的单步迹误差仍趋零。对原始零场自旋用[棋盘倍增](tile.md#先作条件角比较再作零场棋盘)，横向镜面穿过格键的中点，时间方向镜面经过两柱共用的整层。相对角曲率在两端互换时不变，故每一步镜射后仍出现同一局部函数。整面反射允许函数读取面上自旋。这给单柱指数矩的相应次幂不超过整铺的指数矩，取极限即为 (4)。

固定内柱，两份任意外界条件律的密度比至多 $\exp[C_\beta(W^2+LW)]$，因为只须比较跨界键。由 (4) 得
$$
  \log \mathbb P_{\beta,\mathcal C}^{\tau}(A^P_{L,W}\ge\epsilon)
       \le C_\beta(W^2+LW)
                  -LW^2[v'\epsilon-g(u)-h].
$$
若 $m_*=0$，由[全分量零刚度](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，可先取固定小 $u>0$ 使 $g(u)\le\epsilon u^2/16$，再取固定 $h\le\epsilon u^2/16$。当 $L$ 足够大时 $v'\ge u^2/4$。两边长再增大即可吸收边界代价。

## 沿实际磁化方向的下界

先在偶周期盒加 $h e$ 齐次实场，$h>0$。将 $P$ 的角原点朝向 $\Pi_P e$，投影为零时可任取。给定平面外分量，角图带同向场 $h r_i|\Pi_P e|$。以每条时间正向键的统一实偏移为变量，零处一阶导逐表为零。故原图的负对数二阶导是条件角曲率的平均。

对固定表，在时间为 $L$ 的倍数的各层和每个宽 $W$ 方柱的侧壁最外层加角零标签，强度趋于无穷。取环面边长为 $L,W$ 的共同偶倍数。[实相位 Rayleigh 单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)给上界。全部入射场都接向零角，原来的 $h$ 项保留。各柱已独立，跨柱横向边均无相位代价。对时间键取偏移 $\phi/L$，在各柱逐层换元，端点角速度为 $0,1$，侧壁和原来的实场在时间 $k$ 处角速度都是 $k/L$。固定 $L,W$，先送体积到无穷，再送 $h\downarrow0$，每柱条件曲率是有界连续的局部函数，原场标签消失。按[侧壁代价](sheet.md#锁定柱侧壁的线性代价)，这时每柱至多为 $T_{L,W}+C_\beta W$。换回单位时间键偏移，除以体积，右侧即 $\nu_e A^P_{L,W}+C_\beta L/W$。

左侧的单位体积响应在该次序下至少为 $\rho|\Pi_Pe|^2$。确实将平面生成元写在以 $e$ 为首轴的基中，不同坐标平面的交叉项由横轴反号消失，每个平面自身曲率非负。含 $e$ 的那些平面的平方系数和恰为 $|\Pi_P e|^2$。它们的零频响应由[正场二阶矩](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)给出，在有序点撤场时由[联合低频公式](../../../ising-to-o-n/work/continuity/crossover.md)趋于 $\rho$。零磁化点左侧只用非负性。于是 (2) 成立。

## 补足同一个方向与串联

对 $d$ 张两两正交的内部平面 $P_1,\ldots,P_d$，(4) 中的 $A^P$ 可换成 $\sum_{j=1}^d A^{P_j}$，右端 $h$ 换成 $dh$。这是因为给定全部对应半径与剩余坐标后各角图独立，每平面可加各自的实场。上界中的无场多平面体增压仍恰为 $g(u)$，由[正交荷合并 (2)](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)。故由与 (1) 相同的估计，对任意 $\epsilon>0$，在任意 Gibbs 态下，
$$
       \Pr\left(\sum_{j=1}^d A^{P_j}_{L,W}>\rho+\epsilon\right)
                   \le \exp(-c_\epsilon L W^2)                      \tag{5}
$$
只须 $L,W$ 充分大。在此使用 $2g(u)/u^2\to\rho$，先固定 $u$，再固定比 $u^2$ 足够小的 $h$，最后令 $L$ 大。

若 $e\in P$，则在 (5) 只用一张平面。否则当 $N\ge4$ 时，可取另一张 $P'\subset P^\perp$ 含 $e-\Pi_P e$。由 (5) 的均值上界和 (2) 对 $P'$ 的下界都得
$$
      \lim_{L\to\infty,\ W/L\to\infty}\nu_e A^P_{L,W}
                              =\rho|\Pi_P e|^2 .                    \tag{6}
$$

包括 $N=3$ 在内的统一证明还给出一般平稳环境的比较。记 $C_{\mathcal C}$ 为[全边界接线盒](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/wired.md#定义与结论)中对单位时间偏移的曲率。梯度换元后，恰把全部侧面也接到线性相位。由[逐柱侧壁代价](sheet.md#锁定柱侧壁的线性代价)，
$$
   0\le \frac{C_{\mathcal C}}{L W^2}- A^P_{L,W}
                      \le C_\beta L/W .
$$
原文以 $(L+1)W^2$ 为体积，归一化相差 $O_\beta(1/L)$。所以任一平稳半径律下，宽柱的自由侧期望都趋于该文的接线系数。在 $\nu_e$ 下其[精确值](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/wired.md#原温度的精确系数)即 (6) 右边，零磁化时再用[全分量零刚度](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)。

最后说明为什么均值给出 (3)。固定小柱参数 $w\ge l\ge4$，把大柱先按时间每 $l$ 层切开，最后余 $b<l$ 层。给所有中间切面加速度为其时间除以 $L$ 的标签并锁定。按实相位比较，大柱曲率至多为各短柱曲率乘对应时间比例的平方再求和。每根整短柱横向再按宽 $w$ 分块。按[侧壁估计](sheet.md#锁定柱侧壁的线性代价)，每个整块的曲率只须加 $C_\beta w$。对余条可将其全部点锁到线性相位，直接支付每条竖边 $\beta/l^2$；与整块相邻的水平边在其已锁的侧壁上速度相同。时间余段也用线性测试。因此逐表有
$$
  A^P_{L,W}\le \frac{l w^2}{L W^2}\sum_{\text{完整小柱 }\mathcal B}
                A^P_{l,w}(r|_{\mathcal B})
        + C_\beta\left(\frac lw+\frac lL+\frac wW\right).
$$
在 $\nu_e$ 下，固定 $l,w$，右侧的柱平均依二阶趋于 $\nu_e A^P_{l,w}$，由[纯态的混合性](../../../ising-to-o-n/work/continuity/sphere.md)。再用 (6) 送 $l,w/l$ 到无穷，得到以 $\rho|\Pi_P e|^2$ 为上界的依概率上极限。结合有界性和 (6) 即得 (3)。
