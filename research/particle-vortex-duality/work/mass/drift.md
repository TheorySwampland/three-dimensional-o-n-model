# 有限温度前缀上的二荷严格幂降

**研究推导，待复核。** 这里复用[首越估计](../../../ising-to-o-n/work/non-gaussianity/growth/README.md)和[复返点裂矛盾](../../../ising-to-o-n/work/xy-cft/drift/power.md)，包括其中引用的格点与连续模型推导。要改动的是这些论证在一张临界图上先将一根腿送无穷的步骤。以下只对有限尺度比较，允许每个前缀使用不同的全格温度。没有使用临界全列收敛或热指数。若只需要在柱曲率条件下调用，可跳过[高斯表的长段](#高斯表的长段)，用文末的简化版本。

## 结论

取 $\beta_\chi/2\le\beta\le\beta_\chi$ 的三维自由 XY，全格记
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad
 K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 X_r=\sum_{Q_r} G,\quad
 a_r=X_r/r^3,\quad g_r=G(re_t),\quad b_r=\sqrt{K(re_t)} .
$$
本页 $X_r$ 和 $a_r$ 都在**当前温度**。对 $3/2<\rho<3$，置
$$
 A_j^{(\rho)}=\max_{0\le i\le j}2^{-\rho(j-i)} a_{2^i},
 \quad B_j^{(\rho)}=\max_{0\le i\le j}2^{-\rho(j-i)} b_{2^i},
 \quad Q_j^{(\rho)}=B_j^{(\rho)}/A_j^{(\rho)} .
$$
另写 $B_\rho(r)=\max_{1\le l\le r}(l/r)^\rho b_l$。二进最大值与这个整数版本在同一二进半径仅差固定倍数。

存在 $\kappa>0$ 及 $C<\infty$ 使任一温度、任一 $5/4$ 纪录 $N$ 都有
$$
 \boxed{\qquad
  Q_N^{(17/8)}\le C2^{-\kappa N}\quad\text{若}\quad
  X_{2^i}\le 2^{-5(N-i)/4}X_{2^N}\quad(0\le i\le N).
 \qquad}                                                            \tag{1}
$$
由此对每个固定 $L$，存在 $\epsilon>0$ 及 $\rho_*<3$，使
$$
 \boxed{\qquad b_r\le B_{\rho_*}(r)\lesssim_L r^{-\epsilon}a_r
              \qquad (1\le r\le L/m(\beta)).\qquad}                 \tag{2}
$$
$m=0$ 时不限半径。对热侧整层访问、原子和导数的后果见[指数长度内的两种通道](warm.md)。

## 有限距离需要的估计

以下先说明引用模型的范围。固定同一行的 $\beta$，先取热力学极限。常数只要求在闭温带 $[\beta_\chi/2,\beta_\chi]$ 一致。热侧指数聚簇给混合性，格点镜面、正转移、频率比较都在亚临界点可用。[滑动红外](../../../ising-to-o-n/work/infrared/scale.md)和[逐点预测 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)给
$$
 X_s/X_r\lesssim (s/r)^2,\qquad
 g_s/g_r\lesssim r/s\quad(1\le r\le s).
$$
位置夹逼、固定小尺度的正下界、$b_r\le g_r$ 及 $g_r\lesssim a_r$ 同样成立。对某个 $p<2$ 有 $X_r\lesssim r^p$，由增边至临界及[严格普通幂](../../../ising-to-o-n/work/large-charge/magneticpower.md)。没有假设热图在指数长度以外还有多项式下界。

使用以下有限距离估计，常数可依赖固定的 $\rho$ 和合格常数。称 $r=2^j$ 合格，指 $B_j^{(\rho)}\le C_0 b_r$。

* [辅助偶极 (1)、(6)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md)、[远壳平均](../../../ising-to-o-n/work/non-gaussianity/twoplane/average.md)和[合格半径 (1)–(3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md)仍成立。辅助偶极的停止只用 $g_s/g_r$ 的上述界和有限小半径的倍增，后者由固定正耦合下界统一给出。远壳平均的自洽常数在每个固定内距有限，用 $C(2x-u-v)\le G(x-u)G(x-v)$，不用外距的多项式下界。有限图的有序访问、标记和交换随后只用位置比较与普通、二荷的固定倍数比较。因而合格 $r$ 上有 $g_r\asymp a_r$，$X_l/X_r\lesssim(l/r)^{3-\rho}$ 于 $l\le r$，在固定倍率处两种轴值都上下可比。由此[荷比的单向比较 (2)](../../../ising-to-o-n/work/xy-cft/drift/ratio.md#任意前两尺度的单向界)给
  $$
                  Q_j^{(\rho)}\le C_\rho Q_i^{(\rho)}\quad(i\le j).      \tag{3}
  $$
* 对任意近距 $d$ 和远距 $D$，$d\le D$，下截为一，记 $H_{uv}(x)=C(2x-u-v)$。有
  $$
       H_{uv}(x)\lesssim a_D B_\rho(d),
       \quad d=1\vee\min(|x-u|_\infty,|x-v|_\infty),\quad
       D=1\vee\max(|x-u|_\infty,|x-v|_\infty).                          \tag{4}
  $$
  这里只用[多标记估计 (1) 第一项](../../../ising-to-o-n/work/embedding/association/residence-power.md#奇数个标记)到其[分格闭合](../../../ising-to-o-n/work/embedding/association/residence-power.md#选择阶数后分格)。该证明在一切远端上取上确界时以 $G(v)\lesssim a_{|v|}$ 保证有限，最后的次幂吸收常数与远端无关，未使用随后沿磁纪录送远所得的第二项。亦可由前一条的壳平均配合[三向反射移动](../../../ising-to-o-n/work/large-charge/nearleg.md#用三个独立的反射方向移动远端)得到。
* 当 $r$ 合格，$u,v$ 在 $x$ 的固定倍 $r$ 盒内时，用一个距 $x$ 为 $C r$ 的普通辅助点 $w$，$C$ 固定且充分大。对[三点交换 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)除以 $G(w-x)\asymp g_r$，由 (4) 得
  $$
     H_{uv}(x)\lesssim B_\rho(1\vee|x-u|_\infty) G(x-v)
             + B_\rho(1\vee|x-v|_\infty) G(x-u).                        \tag{5}
  $$
  这是有限距离用来替代无限臂三角式的界。于是[有限普通桥三点 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md)的证明也可用。其分离多点上盖由第一条直接得到，在多枚二荷递推第 2 步对局部两腿用 (5)，含外腿用 (4)，其余均在有限端完成。下界也可用上引合格半径的 (2) 及[一处为零则全部消失](../../../ising-to-o-n/work/embedding/association/harmonic-hidden.md#结论)。平均中的两枚普通端相距过近时，三点上界 $C g_r b_r$ 仍由 (4) 成立，故从平均中可删去这一小部分。

## 没有幂降的前缀

反设 (1) 失败，取温度可变的 $5/4$ 纪录 $N\to\infty$ 使 $\log_2 Q_N^{(17/8)}=o(N)$。固定 $\rho=17/8$，$u=3-\rho=7/8$，未标指数时即用此值。令
$$
 x_j=\log_2 X_{2^j},\quad y_j=x_j-x_{j-1},\quad
 T_j=\log_2(A_j/a_{2^j}),\quad D_j=\log_2(B_j/b_{2^j}).
$$
在终点 $T_N=0$。若 $B_N$ 最大值在 $i$ 处取得，则由纪录假设
$$
            Q_N\lesssim 2^{-(\rho-7/4)(N-i)} ,
$$
所以 $N-i=o(N)$，故 $\log_2 Q_N^{(\rho')}=o(N)$ 对任意固定 $\rho\le\rho'<3$ 仍成立。

对各行在 $1\le j\le N$ 等权取根，取双向表的经验极限 $\nu$。记录 $y,T,D$、磁场律及磁矩、各个 $Q^{(\rho')}$ 的对数单步增量，$\rho'$ 取从 $\rho$ 趋三的可数列。磁窗单位用 $(2^{3j}X_{2^j})^{-1/2}$。按[平移经验极限](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#用磁场律作为表中坐标)和[两个历史最大值](../../../ising-to-o-n/work/xy-cft/drift/ratio.md#平移经验极限)，极限平稳，$\lambda$ 为 $y_0$ 对不变事件族的条件均值，满足
$$
   0\le\lambda\le2,\qquad
   5/4\le\int\lambda\,d\nu=\lim x_N/N\le p<2,\qquad
   \int_I\lambda\,d\nu=u\nu(I),\quad I=\{T_0=\infty\}.              \tag{6}
$$
$I$ 不变。在 $I^c\cap\{\lambda>u\}$ 上几乎处处 $D_0<\infty$。每个 $Q^{(\rho')}$ 在表中任意两个固定指标间的比值由 $C_{\rho'}$ 双向控制。以上证明在每行单独使用 (3)，对 $T$ 的总增量为零，对各个 $\log_2 Q$ 的历史最小值只降 $o(N)$。换行不产生任何一步平移以外的边界项。

说明磁场取列的适用性。按[欧氏场](../../../ising-to-o-n/work/os/field.md)，只用当前图的滑动上界、正转移和一致磁窗二阶矩作选择，反射和紧支 $L^k$ 界给空间旋转。用[质量平方谱 (3)–(4)](../../../ising-to-o-n/work/non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)时，每行直接在可和点取 Stieltjes 表示即可，$X_{2^j}\to\infty$ 由纪录末端及[镜面下界](mirror.md)保证在所需根处成立。具体地，$G(2^Ne_t)\asymp a_{2^N}$，且半距轴值至多 $C a_{2^N}$，故 $m2^N\lesssim1$。根指标趋于无穷且距末端趋于无穷时，任何固定倍率都在镜面下界的范围内。$\lambda>0$ 的典型表无接触，盒质量在两端为 $t^{\lambda+o(1)}$，分离二点为 $t^{\lambda-3+o(1)}$，由[平稳表的双向指数](../../../ising-to-o-n/work/non-gaussianity/spectrum/stationary.md#双向指数)得到。

还要保留一项对**全部过去**的控制。固定每个所取 $\rho'$ 和 $\zeta>0$，把下式左端也作为紧化坐标，
$$
       \max_{0\le i\le j}
        \big[\log_2(Q_i^{(\rho')}/Q_j^{(\rho')})
                 -\zeta(j-i)\big]\le C_{\rho'}+1 .                    \tag{7}
$$
右端可换成 $1+\log_2 C_{\rho'}$。几乎每个根在所有平移处满足该条件。事实上以 $Q_i^{(\rho')}$ 的历史最小值替代自身只付 $\log_2 C_{\rho'}$。历史最小值对数的总下降是 $o(N)$，从右端最大的失败指标向前选不交区间，覆盖全部失败指标，所选总长至多 $o(N)/\zeta$。可同时取可数多个 $\zeta\downarrow0$。在逼近这种表的原格点上，(7) 右端加一即可。

## 非高斯表上的矛盾

考虑
$$
                        I^c\cap\{\lambda>1\}.
$$
其中几乎处处 $T_0,D_0$ 都有限。若有正概率的非高斯表，则其中可令 $1<\lambda<2$，因 $\lambda=2$ 时由[平稳表的端点](../../../ising-to-o-n/work/non-gaussianity/spectrum/stationary.md#双向指数)及[调和性](../../../ising-to-o-n/work/os/vector/infrared.md)为无质量高斯。取一张双向复返并满足所有可数次返回条件的典型表。由 (3)、(6) 后的相对值结论和历史坐标同时返回，有[奇次访问 (1)–(2)](../../../ising-to-o-n/work/xy-cft/drift/visits.md)的输入及同号点裂正下界。该页的远标、近标比较只使用前述合格半径的 (1)–(3) 及标签交换。

现在用[复返点裂](../../../ising-to-o-n/work/xy-cft/drift/recurrence.md)，得有限同号次数 $d\ge2$。由[最高次与两枚重叠 (6)](../../../ising-to-o-n/work/xy-cft/drift/high.md#两枚互离重叠的正项)及[复返半径上的带号比较](../../../ising-to-o-n/work/xy-cft/endpoint/recurrent.md)，同一读数须有正下极限又趋零。这就是[复返场矛盾](../../../ising-to-o-n/work/xy-cft/drift/power.md#要用的复返场矛盾)。有两处温度顺序值得展开。

* 在[近腿与单个远点 (4)](../../../ising-to-o-n/work/xy-cft/endpoint/leg.md#格点上保住两枚靠近的腿)中，不在固定热图上定义无穷远点系数。比较两个归一外点读数时，在[按盒质量选壳 (3)–(8)](../../../ising-to-o-n/work/xy-cft/stress/mass.md)中用两外点有效半径的较小者选同一组壳。两个外点各自用[同一批壳之前的双线性误差 (11)](../../../ising-to-o-n/work/xy-cft/stress/odd.md#两端同时按长度归纳)和该页外点的相对平移估计，二者均与同一 $\sum_i v(1-v)^{i-1}h_{r,i}^j(F)$ 相差 $O(n^{-c})$，$n$ 是壳数。相对平移所需固定倍数上的 $g_l\gtrsim l^{-2}$ 用[镜面估计 (2)](mirror.md#整个指数长度上的推论)。任何两枚固定物理外点先送母格距至零，再在复返场中同时推远。较小的有效半径仍趋无穷，盒质量也趋无穷，故得到相同的 Cauchy 性。若还需比较两个奇词，先把同一组壳同更远的单点比较，再用于两团，按相同次序取极限。未使用固定亚临界模型的无穷臂平移比。
* 内环和最高次所需的多点磁配对先取固定有限几何。真实短边的去碰撞只用 $T_0<\infty$ 的全过去控制 $X_l/X_{2^j}\lesssim(l/2^j)^u$，见[短边分格](../../../ising-to-o-n/work/xy-cft/endpoint/local.md#在三枚近标中分格)。相位、稳定多项式及复荷换源都在有限正图进行。返回倍率和远端物理距离最后才增大。未以连续场的幂次取代原格历史估计。

所以 $I^c\cap\{\lambda>1\}$ 上几乎处处为高斯。

## 高斯表的长段

记 $H=I^c\cap\{\lambda>1\}$。我们要在这批高斯表上使用[长段的经验求和 (1)](../../../ising-to-o-n/work/non-gaussianity/selection/shift.md)。原证明以普通无限臂的三个历史条件准备各项输入。本页用 $T,D$ 及 (7) 直接准备相同输入，不给热图添加无穷臂。

先将根及需要的返回处限制在 $T,D\le C$，逼近格点允许加一。以当前根 $j$ 和 $r=2^j$ 书写，$r$ 合格，$q_r=b_r/g_r\asymp Q_j$，$g_r\asymp a_r$。记 $d=2^i/r\le1$。在 $A_i$ 的定义中取到最大值的 $k\le i$，令 $h=2^k$。则 $A_k=a_h$，因而 $g_h\asymp a_h$。由 (7) 取 $0<\zeta<1$，有
$$
  \boxed{\quad
   h\le dr,\quad \frac{g_r}{g_h}\lesssim d,\quad
   \frac{B_\rho(h)}{g_h}\lesssim Q_k\le Q_i
                     \lesssim q_r d^{-\zeta},\qquad
                 1/q_r\lesssim r^\zeta .
  \quad}                                                            \tag{8}
$$
$Q_k\le Q_i$ 在二进定义下成立，因 $B_i$ 可取第 $k$ 层及其全部过去，而 $A_i=2^{-\rho(i-k)}A_k$。首个比值用逐点尺度比较，末式取 $i=0$。

以下逐项对照[复返长段](../../../ising-to-o-n/work/non-gaussianity/selection/shift.md#一个极限表上的条件)的输入。

1. **弱外端和局部偶极。** 用[全尺度平滑矩](../../../ising-to-o-n/work/non-gaussianity/interiorbox/envelope.md)及[保留完整分母的远端矩](../../../ising-to-o-n/work/non-gaussianity/interiorbox/far.md)。其中远腿上盖只需 (4)，未动盒的内部二点比较用[六面截断](../../../ising-to-o-n/work/non-gaussianity/speed/arm.md#在入盒后作三角)及逐点尺度比较。于是[固定倍率和最大胞时间](../../../ising-to-o-n/work/non-gaussianity/radius/bound.md#固定倍率的准备)保持。该文 (6) 的一枚本地腿可直接取 (8) 中的 $h$。确实令 $M=g_h$、$Q=q_r d^{-\zeta}$，对任意距中心 $x$ 为固定倍数 $r$ 的辅助点 $z$，
   $$
          H_{z,x+h e_1}(x)\lesssim g_r B_\rho(h)
                                     \lesssim g_r M Q .
   $$
   这用 (4) 即可。于是该文以大胞补腿的三角式给 $\sum_{x\in D}U_x(w,x+h e_1)\lesssim h(D) M Q$，$h(D)$ 在此指弱外端 $w$ 到目标胞的**实际**响应和。没有把这项分母放大至全格。

   再在[自选小集](../../../ising-to-o-n/work/non-gaussianity/radius/adaptive.md#相干的多枚小偶极)中取 $l=\lfloor r d^\theta\rfloor$，$A=g_r(r/l)^{2\rho}$，$0<\theta$ 充分小。跨中心的两根腿在 (5) 中各用 $G\lesssim g_r(r/l)^\rho$、$B_\rho\lesssim b_r(r/l)^\rho$，给至多 $C Q A^2$。一根在本地则至多 $C Q M g_r(r/l)^\rho$，用 (8)。由[宽指数六点反射](../../../ising-to-o-n/work/non-gaussianity/ratio/wide.md#变更本地腿)，两中心的两个本地偶极合用至多 $C Q^2 M^2 A$。又 $A/M\lesssim d^{1-2\rho\theta}$，足以逐次消去相干交换的分母。故该小集证明 (5) 的三种末项费用俱全。体积与时间的幂平衡只用 $\zeta<1$，最小体积的无辅助偶极版本用 (8) 末式。可先把 $\zeta$ 增至任何较大的固定数而仍小于一。
2. **固定尺度核及两次向内选列。** 用[有限端的分离解析图](../../../ising-to-o-n/work/embedding/association/harmonic-array.md#解析图)取二荷分离极限。$\lambda>1$ 给出普通极限 $G_*(t)\lesssim t^{-\gamma}$ 于 $0<t<1$，某个 $\gamma<2$。在[宽指数磁链](../../../ising-to-o-n/work/non-gaussianity/branch/range.md#将荷二上界从内侧传回原点)中，若某个固定内倍率 $s$ 的 $sr$ 对 $\rho'>\rho$ 合格，则
   $$
       b_{sr}/g_{sr}\asymp Q_{j+\log_2 s}^{(\rho')}
                       \lesssim Q_j^{(\rho')}\lesssim b_r/g_r
   $$
   对二进 $s$ 在固定倍率的极限上成立，常数独立于 $s$。这只用两处合格性及 (6) 后的固定间隔相对值，不需要先证明所有半径的高斯性。关于任意小 $s$，按该文在极限中对更大平滑指数取纪录，必要的指数可事先放入可数表。有限图的分离二荷上界用 (4)、(5) 及本页的合格半径比较。余下按同文的磁链律使用。它在格点只要 $\rho<3$ 的分格、有限图交换和当前根的 Wick 误差，极限核的奇性指数才须小于二。故在当前根有[任意弱外端时间律](../../../ising-to-o-n/work/non-gaussianity/radius/README.md#完整倍率趋于无穷)的输入。

   第一次向内选列取典型表的负向返回，使根和各返回处 $T,D$ 及 (7) 的固定有限组上界一致。第二次仍在返回后的极限表上取负向返回。每次先固定物理倍率再取格距极限。按[固定倍率的壳补偿](../../../ising-to-o-n/work/non-gaussianity/selection/shift.md#内层补偿改用同一张表的复返)，第一次用大完整倍率时间律，第二次用统一的格点合格性与固定倍数普通二点比较，即可应用[局部实验](../../../ising-to-o-n/work/non-gaussianity/radius/local.md#终点实验及结论)。追溯此前入步的[局部恢复](../../../ising-to-o-n/work/non-gaussianity/growth/stop.md#长段开始时的局部恢复)只在祖先要普通轴值与盒平均的比较，固定几何之内的磁 Wick 误差由该**一列**的磁高斯极限给出。对应的历史比较由当处 $T,D$ 有限保证。
3. **换端时间单位。** 给定任意小 $\epsilon>0$。取 $\rho'$ 接近三，$\theta'=(3-\rho')/(3-\rho)$。任意 $i\le j$ 有
   $$
       A_i^{(\rho')}/a_{2^i}
         \le (A_i/a_{2^i})^{\theta'}
         \lesssim 2^{\rho\theta'(j-i)}.
   $$
   第一步是用 $X_l\le X_{2^i}$ 插值，第二步用 $A_j\lesssim a_r$、$A_i\le 2^{\rho(j-i)}A_j$ 与 $a_r\lesssim a_{2^i}$。由 (7) 对 $\rho'$ 的版本，$Q_i^{(\rho')}\lesssim2^{\zeta(j-i)}Q_j^{(\rho')}$，且 $Q_j^{(\rho')}\lesssim b_r/a_r$。选 $\zeta+\rho\theta'<\epsilon$ 得
   $$
         s^3 B_{\rho'}(s)\lesssim
                (r/s)^\epsilon r^3 b_r\, X_s/X_r
                              \qquad (1\le s\le r).                 \tag{9}
   $$
   先取二进再填整数。这正是[长段 (3)](../../../ising-to-o-n/work/non-gaussianity/growth/long.md#一段中的时间单位)在[小胞整体换端](../../../ising-to-o-n/work/non-gaussianity/returnmark/transfer.md)后需要的单位比较。任意所需小损失都能在选定固定段长以前取得。

因此[锥势及首次入步递推](../../../ising-to-o-n/work/non-gaussianity/growth/long.md#自粗到细)在每张上述高斯典型表上给出同一结论。对任意小 $\tau>0$，段长 $k$ 固定且充分大时，前面已有充分多段的实际质量保留率 $\mathcal R$ 满足
$$
              -\log_2\mathcal R\ge
                      (x_j-x_{j-k})/2-\tau k .                      \tag{10}
$$
这里 (9) 的 $\epsilon$ 在 $\tau$ 之后选择。所有步骤用行内真空与行内热耦合，在每个已固定的段长上，只有根趋近所取表及所需的祖先、返回条件起作用。保留率命题因此也对趋近同一表的**不同行**成立。

将 (10) 和[首越质量下界 (4)](../../../ising-to-o-n/work/non-gaussianity/growth/height.md#一项筛选)相加比较。按[开邻域及取余数类](../../../ising-to-o-n/work/non-gaussianity/selection/shift.md#从极限表回到有限段)，取 $H$ 中漏掉测度任意小、所需历史量一致有界的紧集，以有统一门槛的有限多个邻域覆盖。若不存在这种邻域，可取违反列趋向该表，违反 (10)。邻域里的所有可用根中只选模 $k$ 的总增量最大类。用平移不变性，单位前缀的总代价下极限至少是 $\tfrac12\int_H\lambda$ 减去任意小误差。其上界为 $\lim x_N/N-1$，因为最外 $5/4$ 纪录上固定倍数的普通轴值上下可比。高度波形的总成本除以 $N$ 为 $O(1/k)$。每次先固定误差和段长，令 $N\to\infty$，再放大段长并减小误差。遂有
$$
                  0\ge\int (1-\lambda)\,d\nu+
                                    \tfrac12\int_H\lambda\,d\nu .   \tag{11}
$$

## 最后一个等号情形

(11) 右端等于
$$
       (1-u)\nu(I)+
       \int_{I^c,\lambda\le1}(1-\lambda)\,d\nu+
       \int_H(1-\lambda/2)\,d\nu .
$$
三项均非负。故 $I$ 为零测集，且 $\lambda\in\{1,2\}$ 几乎处处。由 (6) 的严格上界，必有正测度的 $\lambda=1$。在此事件内，$\int y_0$ 的条件平均为一，故存在正测度的 $y_0>1/2$。对其中每个典型根，按[一波同时试验多个内层 (2)–(3)](../../../ising-to-o-n/work/non-gaussianity/recurrence/repeat.md#一段的结论)需要的固定 $l,m$，可向过去选择 $m$ 枚间隔至少 $l$ 的 $y>1/2$。该条件保证 $g_s\ge c a_s$，因外半壳有统一正比例的质量，用位置夹逼及对数凸即可。这里也可直接选 $T,D$ 统一有界的复返根。该短段估计经[半盒换端](../../../ising-to-o-n/work/non-gaussianity/recurrence/displace.md)只用普通盒比较、未动内盒及真实首次入步，不用无限臂。故先固定小波幅，得扣除高度波形成本后的固定短段正代价 $c_0$。再选固定段长 $k_0$ 足够大，使根和这些返回都落在段中且保留正测度的紧子集 $J$。

按[两类段的分开选择](../../../ising-to-o-n/work/non-gaussianity/selection/terminal.md#在等于一的部分还可收取短段代价)，先留定短段。$J$ 和 $H$ 的任何整数平移均不交，因 $\lambda$ 不同。对任意固定的长段长度、预留间距，在 $H$ 中取上述紧子集后，缩小两组开邻域使有限多个禁止的偏移仍互不相交。短段取模 $k_0$ 加固定间距的最多个数类，长段仍取总增量最大类。段间对旧高度梯度的要求，按[长短波的间距选择](../../../ising-to-o-n/work/non-gaussianity/recurrence/strict.md#不用二荷的额外筛选)，短段间间距固定，只让短到长的间距随长段要求改变。于是 (11) 右端还要增加严格正的 $c_0\nu(J)/(k_0+C)$，与等号矛盾。这证明 (1)。

## 取回全部半径

令 $2^j\le L/m$，在 $i\le j$ 中选 $x_i-5i/4$ 的最大点 $N$。由[指数长度以内的镜面下界](mirror.md#整个指数长度上的推论)及滑动红外，
$$
        3N/4+O(1)\ge x_N-5N/4\ge x_j-5j/4\ge j/12-O_L(1).
$$
故 $N\ge j/9-O_L(1)$。对 $17/8<\rho_*<3$，在 $N$ 用 $A_N^{(\rho_*)}=a_{2^N}$、$B_N^{(\rho_*)}\le B_N$，再由 (3)，
$$
    B_j^{(\rho_*)}\lesssim Q_N A_j^{(\rho_*)}
       \lesssim_L 2^{-\kappa j/9} 2^{(3-\rho_*)j}a_{2^j}.
$$
取 $3-\rho_*<\kappa/18$ 并填入一般整数即得 (2)。

## 只用有限比例柱界的简化版本

若不调用高斯表的长短段论证，在满足
$$
     \#\{2\le j\le N:\mathcal T_{2^j}(\beta_\chi)>K_0\}\le N/10
$$
的 $5/4$ 纪录上，(1) 仍有直接证明，常数可依赖 $K_0$。事实上由 (6) 有 $\nu(H)\ge 1/4$，其中 $H=I^c\cap\{\lambda>1\}$，因为其余部分对均值至多按一计算。记录柱曲率的好坏标志，则 $H$ 内有正概率为好步。$T_0<\infty$ 保证非退化的分离二点，热侧柱曲率由增边不超过临界值，故[两源四阶界](source.md#热磁场的非高斯性)迫使这些表非高斯。与非高斯表上的矛盾冲突，已足够。若对每个前缀直至所用最大尺度都有这个比例界，则本页 (2) 也可沿相同温度列使用。仅有[尾部下密度](../current/density.md)的假设时须另核对所取纪录是否保留相应比例。
