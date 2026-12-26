# 有界面片上的磁乘子在物理空间中生成极大交换代数

**条件定理，研究推导待复核。** 用[对角投影](pinching.md)的三维最近邻自由 XY、$\beta_\chi$、W、U、格距序列和自由超滤。$\mathcal K_{\rm loc}$ 为[局域激发的闭空间](../modular/reset.md#真空生成的部分)，$j\mathcal H$ 是其中的磁空间。以下结论允许这两个空间不同。

## 结论

用 $\mathcal M$ 表[磁事件域](label.md#方片和半面)。取在某个固定物理有界方窗中有一致有界原格角代表的每个 $h\in L^\infty(\mathcal M)$。其真实乘子在 $\mathcal K_{\rm loc}$ 上仍为乘子，真空向量等于 $h$，不随有界窗内的代表而变。令 $\mathcal D$ 为它们在 $\mathcal K_{\rm loc}$ 上生成的冯诺依曼代数，$\mathcal V_\infty$ 为[全局磁代数](pinching.md#磁投影在全局磁代数的中心)。则
$$
     \boxed{\qquad
       \mathcal D\subset\mathcal V_\infty,\qquad
       \mathcal D'=\mathcal D,\qquad
       \mathcal V_\infty'=Z(\mathcal V_\infty)\subset\mathcal D .
         \qquad}                                                    \tag{1}
$$
所有对易子都在 $\mathcal K_{\rm loc}$ 内。这给出了整个提升后磁网的对易代数交换性。特别是它没有非交换的重数代数。尚未证明这个中心只有标量。

证明第一项只须在一只开坐标半面内放下方窗。真实乘子在 $j\mathcal H$ 上为磁函数的乘法，与反侧标准磁楔对易，故属于本侧磁楔。用[反侧真空制备](pinching.md#保留同一编号)，在 $\mathcal K_{\rm loc}$ 上它也与磁提升相同，且任意两个有界窗内的同一函数的代表在此相同。全体乘子彼此对易。

## 三种角函数

取[正则分区](label.md#方片和半面)，以 $F$ 为开半面，$G$ 为充分远的有界小方片，余面为 $Z$。原格三份变量分别写成 $x,y,z$。保留该处的磁事件域 $\mathcal A,\mathcal B,\mathcal C$，分别可读 $x,z$ 和 $y,z$ 及只读 $z$。其坐标写成 $a,b,c$，$p$ 为联合律，$q=p(dc)p_c^A(da)p_c^B(db)$。具体的原格联合律和条件边缘积分别为 $p_n,q_n$。令 $p_{\rm loc}$ 为从整个 Hilbert 超积到 $\mathcal K_{\rm loc}$ 的投影。下列三种作用要分开。

* 对 $v\in L^\infty(\mathcal B)$，取 $y,z$ 上的有界代表。由半面真空制备，真实作用在 $\mathcal K_{\rm loc}$ 上是本侧的磁提升，记为 $M_v$，它属于 $\mathcal D$。为看最后一点，先在磁空间上依[半面截断 (7)](../hitting/support.md#半面及其内孔)用本侧有界矩形上的条件期望逼近。可作有界矩形的磁投影，按[投影局域性 (1)](../hitting/support.md#主结论)只将支撑略放大。要使放大后仍在半面中，可先把原函数向内平移任意小的固定量，再截断，最后以磁平移强连续性送该量到零。逼近均保上确界。在磁空间上真空二阶收敛给出乘子的有界强星收敛。由本侧正规提升，物理空间上也强星收敛。
* 对 $u\in L^\infty(\mathcal A)$，取 $x,z$ 上的有界代表。存在 $M_u\in\mathcal D\cap\mathcal R(G)'$ 使它在 $j\mathcal H$ 上为 $u$ 的乘法。事实上由[有界框截断 (5)](../hitting/support.md#无界外区与磁投影)，先用大方框去掉 $G$ 内孔后的条件期望逼近 $u$。再作磁投影，仍只需将外框略扩大、内孔略缩小。所付余量送到零，各次保持上确界。每份逼近给一枚 $\mathcal D$ 中的乘子，并且对 $G$ 内每个固定紧内窗，最终与全部该窗上的真实压缩对易。取弱算子聚点，得到所需 $M_u$，且 $M_u,M_u^*$ 约化磁空间。这里不要求这样的提升在整个物理空间上唯一。
* 对任意只读 $z$ 的一致有界函数列 $w_n$，记 $w$ 为相应超积向量，$\widehat w=P_{\rm mag} w$ 为其磁投影。由[半面去孔](../hitting/support.md#半面及其内孔)的正则性，$\widehat w$ 是 $\mathcal C$ 上的有界函数。则在 $\mathcal K_{\rm loc}$ 上
  $$
                      p_{\rm loc}[w_n]|_{\mathcal K_{\rm loc}}
                                                =M_{\widehat w}.       \tag{2}
  $$
  右侧按第一种作用读取。左侧作用在真空上是 $\widehat w$，因有界列与[稀有子空间](../hitting/margin.md#正交余量只能落在整面稀有事件上)正交。两侧都与 $\mathcal R(F)$ 对易，左侧用[正距同层交换](../modular/duality.md#全部有限能量)及 $\mathcal K_{\rm loc}$ 对局域压缩的约化。故由该半面的循环性得到 (2)。这一步只读一次压缩，未主张原 $w_n$ 保持物理空间。

若 $Y_n$ 是 $G$ 内的真实酉列，在指定磁输入和真空上强实现一枚局域物理酉 $Y$，则
$$
          M_u Y\Omega=Y u=[u_n][Y_n]\Omega .                          \tag{3}
$$
这里 $u$ 表该磁输入，首个等号用 $M_u$ 的对易性，第二个用原格的对易性。同样的式子成立于有限个 $M_u$ 及其伴随的乘积，只在右端将 $u_n$ 换为相应乘积，要求在该磁输入上强实现。因磁空间可分，可以对整个磁空间同时要求强实现，见[有余量的物理实现](../modular/duality.md#收缩和放大)。对提升的 $\mathcal R(G)$ 内紧支酉先用中央支撑上的提升在 $\mathcal K_{\rm f}$ 上实现，仍可保持酉性。以下允许 $Y$ 及其代表为这种酉的有限线性组合。

## 两种乘积逼近

固定 $\mathcal R(G)$ 严格内部的有限表 $\xi_i=Y_i\Omega$，均采用 (3) 的有界实现。用 $k_n=dp_n/dq_n$，将其真实波函数在 $L^2(q_n)$ 中写为
$$
                        g_{i,n}=\sqrt{k_n}\,(Y_{i,n}\Omega).
$$
在 $L^2(q_n)$ 的超积中，每个 $g_i=[g_{i,n}]$ 都可任意精确地逼近为下列有限和
$$
             \boxed{\qquad
                     \sum_l u_l(a,c)v_l(b,c) w_l(z).
               \qquad}                                              \tag{4}
$$
其中 $u_l,v_l$ 是有界磁函数，实际使用其各自单侧的有界原格代表。$w_l$ 允许是任意一致有界的微观 $z$ 读数列。因两侧边缘不变，(4) 的含义不随 $u_l,v_l$ 的单侧代表而变。

为证 (4)，先容许 $w_l$ 只有二阶有界。记 $\mathscr L_A,\mathscr L_B,\mathscr L_Z$ 为两侧边缘及中间边缘的整个二阶超积。记 $K_1$ 为所有 $uV$ 的闭线性包，$u\in L^\infty(\mathcal A), V\in\mathscr L_B$，另记 $K_2$ 为所有 $Uv$ 的闭线性包，$U\in\mathscr L_A, v\in L^\infty(\mathcal B)$。两者都包含在 $q_n$ 的二阶超积。各乘积有界的一侧要指定单侧代表，但当另一侧不一致可积时，不同代表可能产生不同的乘积。因此这里将 $u,v$ 的**全部**一致有界单侧代表一并纳入，以下有二阶槽的闭包也作同一约定。

由[平方根强收敛 (3)](label.md#条件乘积上的磁空间)，$\sqrt{k_n}$ 可由两侧的磁函数乘积任意精确地逼近。换图后 $Y_{i,n}$ 只作用 $y$ 并允许依赖 $z$，故 $g_i\in K_1$。另一方面，$\mathcal R(F)\Omega$ 在整个 $\mathcal K_{\rm loc}$ 稠密。每份 $\xi_i$ 都能用 $F$ 内有界窗上的物理制备逼近，再用相应真实实现。在同一份 $q_n$ 换图中，这些制备只作用 $x$ 并允许依赖 $z$，故 $g_i\in K_2$。第二份逼近的算子范数可以依赖精度，先定其上界再逼近 $\sqrt{k_n}$ 即可。

下面算 $K_1\cap K_2$。对 $Uv$ 的一项，在 $\mathscr L_A$ 中将 $U$ 投到 $u w$ 的闭线性包，其中 $w\in\mathscr L_Z$，余项记为 $U^\perp$。则 $U^\perp v$ 与 $K_1$ 正交。事实上同 $u'V'$ 配对只须先按 $y$ 给定 $z$ 作条件积分，所得 $v,V'$ 的乘积平均在 $\mathscr L_Z$ 内，故内积为零。投影部分乘 $v$ 则在 $K_1$ 内，且属于 (4) 允许二阶 $w_l$ 时的闭线性包。由连续性得所需交的包含。

现在消除二阶槽可能的稀有尾。对于任意 $z$ 上的事件 $T_n$，
$$
       \int_{T_n}|g_{i,n}|^2\,dq_n
                 \le \sup_n\|Y_{i,n}\|^2\,p_n(T_n).
$$
这直接由原格 $Y_{i,n}$ 与该事件的乘子交换。先取一份有二阶槽的有限和逼近，然后将整个和同时截在 $\max_l |w_{l,n}|\le M$ 上。被截去的 $z$ 事件概率至多 $C/M^2$，在该事件上只付原 $g_{i,n}$ 的范数。让 $M$ 足够大即得 (4)，此后不再需要区分同一有界磁函数的不同单侧代表。
## 联合谱上的秩一

取 (4) 对这份有限表所需的可数多次逼近，由其中的所有 $w_l(z)$ 和 $c$ 共同生成一份标准概率记录 $\zeta$，包括 $c$ 本身。在
$$
                      \widetilde q=p(d\zeta)\,
                              p_c^A(da)\,p_c^B(db)
$$
上有 (4) 的全部二阶内积。确实对每个有限乘积，先按 $z$ 给定后分别对 $x,y$ 积分。由正则性，其单侧条件平均收敛为相应的 $c$ 条件平均。于是每个 $g_i$ 都对应一份 $g_i(a,b,\zeta)\in L^2(\widetilde q)$，连同有界乘积测试的配对也都保持。

任取有界 $u(a,c),v(b,c)$ 及可数生成记录 $\zeta$ 上的有界函数 $w$。它有一致有界的微观 $z$ 代表，先对有限柱函数再在二阶取对角即可。其磁投影 $\widehat w$ 即 $\widetilde q$ 中给定 $c$ 的条件平均，因为它属于 $\mathcal C$，而同 $\mathcal C$ 中的配对保持。由 (2)、(3)，
$$
 \begin{aligned}
        \int \overline{g_i}g_j\,u v w\,d\widetilde q
             &=\langle \xi_i,[w_n]M_v M_u\xi_j\rangle\\
             &=\langle \xi_i,M_{\widehat w} M_v M_u\xi_j\rangle\\
             &=\int \overline{g_i}g_j\,u v\widehat w\,d\widetilde q .
 \end{aligned}                                                      \tag{5}
$$
用于第一行的三份算子中先作用 $M_u$，其作用由 (3) 确认。然后 $M_v$ 直接是物理空间上的真实乘子。最后才读一次 $[w_n]$。因此并未将未知的微观乘法在压缩后拆开。

用 $uv$ 及 $w$ 的生成集测试即知，每个交叉积 $\overline{g_i}g_j$ 都只依赖 $a,b,c$。故有 $q$ 上的可积半正定矩阵 $L$ 满足
$$
       \langle\xi_i,M_v M_u\xi_j\rangle
                  =\int L_{ij}(a,b,c)\,u(a,c)v(b,c)\,dq,\qquad
          \operatorname{rank} L(a,b,c)\le1\quad(q\text{ 几乎处处}).
                                                                    \tag{6}
$$
这里秩一来自 $\widetilde q$ 上的**同一组标量** $g_i$，没有只对各行分别选取极限。所用有限表可包含任意有限个额外的紧内制备。这一结论覆盖 $k=0$ 的矩形，在那里磁真空向量本身是零。

## 有限向量表的一份公共循环子空间

固定这组 $\xi_i$，取复常数 $\lambda_i$ 使 $e=\sum_i\lambda_i\xi_i$ 的相应函数 $g_e=\sum_i\lambda_i g_i$ 在至少一个 $g_i\ne0$ 处几乎处处非零。可对复系数作独立连续抽样再用 Fubini。于是
$$
              g_i=r_i(a,b,c)\,g_e,\qquad
              r_i=\frac{\overline{g_e}g_i}{|g_e|^2},
$$
在零分母处取零。比值只依赖 $a,b,c$，且在 $|g_e|^2dq$ 上二阶可积。以有界乘积 $u(a,c)v(b,c)$ 的有限和在此二阶范数逼近 $r_i$ 即可。由 (3) 也适用于有限个 $M_u$ 及其伴随的乘积，(6) 保持这份逼近的平方范数。故
$$
                        \xi_i\in\overline{\mathcal D e}
                               \quad\text{对表中全部 }i .             \tag{7}
$$
这里 $\mathcal D$ 与表无关。任一有限组有界窗的局域制备均可选一只更大的 $G$，再在远处选 $F$ 和正则参数。由[单次压缩的稠密性](../modular/reset.md#真空生成的部分)，可满足 (7) 的有限向量表逐分量稠密。

最后取任意自伴 $S,T\in\mathcal D'$ 和 $\xi\in\mathcal K_{\rm loc}$。把 $\xi,S\xi,T\xi$ 同时任意精确地逼近到一份 $\overline{\mathcal D e}$ 中，记其投影为 $Q$。该空间约化 $\mathcal D$。其上 $\mathcal D$ 有循环向量，故对易子交换，具体在循环表示的二阶空间中，与全部指标乘子对易的算子必是乘法。于是 $QSQ,QTQ$ 在此空间对易，有
$$
                       \operatorname{Im}\langle QSQ\xi,QTQ\xi\rangle=0.
$$
送逼近误差到零得 $\operatorname{Im}\langle S\xi,T\xi\rangle=0$。由极化 $ST=TS$。因此 $\mathcal D'$ 交换，包含于 $(\mathcal D')'=\mathcal D$，证得 (1)。

结合[真空磁投影的中心性](pinching.md#磁投影在全局磁代数的中心)，这里也得到 $p_{\rm m}\in\mathcal D$。一般的中心投影可能仅是有界面片乘子的强极限，尚未得到在某一固定有界面片中的支撑。
