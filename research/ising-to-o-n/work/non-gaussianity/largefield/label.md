# 任意固定条数的联合首达与分别指定的解析入口

**研究推导，待复核。** 桥数可超过颜色数。先对一枚终窗作反射估计，另外各桥共用一份非负包络，指定配法由 Cauchy 恢复。对入口位置的各坐标分别得到解析估计。整份平方界用同号复腿，在这一步才取各编号的对称和。

## 联合入口

采用[联合前缀](double.md#联合入口)的三维最近邻零场球面、偶周期磁化率端点 $\beta_*$ 及该温度的周期热力学极限，W 和宽二荷纪录。固定有限 $N\ge3$，固定 $m\ge1$。$H$ 为开正半空间，$f_1,\ldots,f_m$ 为开负侧的非负非零光滑紧支体窗。各桥从 $f_j$ 读到首次达格面入步，未扣该枚停留。$\omega_R$ 为全部前缀在固定紧度量空间 $\Omega$ 的联合可测报告。用 $d\Pi_{\mathbf h}$ 读真桥表，从 $f_j$ 到 $h_j$ 各自指定，同一份实际扣量，未归一，$h_j$ 光滑紧支于 $H$。按热力学、格距取共同子列，记
$$
         M_A(\mathbf h)=\lim_R\int A(\omega_R)d\Pi_{\mathbf h},
            \qquad A\in C(\Omega).
$$
取固定非负非零体窗 $g$ 于 $H$，记 $P(A)=M_A(g,\ldots,g)$。

有唯一正测度 $\Xi$ 在 $\Omega\times\overline H^m$，满足
$$
 \boxed{\quad
        M_A(\mathbf h)=\int A(\omega)\prod_{j=1}^m p_{h_j}(x_j)
                                                  \,d\Xi(\omega,\mathbf x),
        \qquad
         \Xi(\Omega,d\mathbf x)=\bigotimes_{j=1}^m\eta_j(dx_j).
      \quad}                                                        \tag{1}
$$
$\eta_j$ 是从 $f_j$ 发出的[参考过程](../polar/jordan.md#参考段及相互奇异)在死亡前首次进入 $H$ 的位置测度。加各自未动侧的占用势 $v_j$ 时，各 $p_{h_j}=G*h_j$ 改为 $G_{v_j}h_j$。

取光滑内紧支的 $0\le v_n\uparrow\mathbf1_H$，在各内紧集最终等于一。按 $n v_n$ 在各桥独立作首次观测，全部成功记为 $E_n$，定标位置记作 $\mathbf Z$。若各条都给非负非零终窗，则
$$
   \lim_R (\omega_R,\mathbf Z)_*
         \left(\frac{\mathbf1_{E_n}}{\prod_j p_{h_j}(Z_j)}
                                        d\Pi_{\mathbf h}\right)
       =Q_n:=\int_{\mathbf x}d\Xi(\omega,\mathbf x)
                               \prod_{j=1}^m T_n(x_j,dz_j).
                                                                    \tag{2}
$$
$T_n$ 是参考过程的首次观测次概率核。且 $Q_n\Rightarrow\Xi$。

由[保留辅助桥的换端](../overlap/cauchy.md)可对一条桥取势及一次切口时，保持 $A$ 及所有其它桥的完整占用测试和切口。于是可逐条使用[两个预解式 (2)–(3)](joint.md#结论)的求和和[在钟位置终止](double.md#恢复正测度)的计算。具体地，在 $A$ 和各枚位置测试 $F_j$ 下，(2) 左边的极限为
$$
           (\alpha n)^m
                 M_A\big((B_{n v_n}(v_n F_j))_{1\le j\le m}\big),
                \qquad B_v h=h-\alpha vG_v h .
$$
无筛选时位置边缘为独立参考钟的测度，紧且有指定极限。在各条取 $F_j=p_{h_j}$，所有含至少一枚无铃因子的余项都趋零，故任一聚点给出 (1)。单坐标能量唯一性逐个使用即得唯一，位置边缘的乘积支配保证每一步[能量论证](../overlap/sweep.md#从预解式读出联合律)适用。将 (1) 代回钟的测试后便得 (2)。

## 一坐标的反射估计

用 $\mathcal H$ 表正侧磁窗按 $B(h,k)=G(h,\theta k)$ 完备化的空间，$\|\cdot\|_G$ 为全空间磁能量范数。则
$$
 \boxed{\qquad
     |M_A(h,l_2,\ldots,l_m)|
       \le C\|A\|_\infty \|h\|_{\mathcal H}
                                     \prod_{j=2}^m\||l_j|\|_G ,
                           \qquad}                                   \tag{3}
$$
允许任意实终窗及任一坐标作为第一坐标。$C$ 可依赖固定起窗表及条数，与全部终窗无关。

取 $\|A\|_\infty\le1$。先把辅助终窗规范为 $\||l_j|\|_G=1$，取共同非负包络 $l=\sum_{j\ge2}|l_j|$，$\|l\|_G\le m-1$。连续窗可用光滑化和普通磁矩界处理。按 $f_j\to l$ 指定 $m-1$ 条辅助桥。以 $D$ 表各辅助桥实际终点上的 $l_j/l$ 之积，零分母处取零。另取 $G(F,F)=1$ 的光滑非负包络窗，在 $f_1,h$ 支撑上有正底。增加 $K$ 条 $F\to F$ 桥，测度为 $\Gamma_K$。取
$$
       U_i={f_1(a_i)h(b_i)\over F(a_i)F(b_i)}
             A(\text{第 }i\text{ 条主前缀和全部辅助前缀}),
$$
$a_i,b_i$ 为主桥两实际端点，失败时取零。由[撤去未读桥](../schur/particle.md#任意旧桥上的固定配对)，对固定 $K$，
$$
       M_A(h,l_2,\ldots,l_m)
               =\lim_R\int D\,K^{-1}\sum_i U_i\,d\Gamma_K .
$$
$\Gamma_K$ 的总质量极限为 $\prod_{j\ge2}G(f_j,l)$，一致有界。作 Cauchy，先送格距再送 $K$。重复号只付 $O_{F,h}(1/K)$，不同号的两份测试共用原来 $m-1$ 条辅助桥，见[共用前缀](../overlap/cauchy.md#共用一批辅助桥)。因此只须把 $\int U_1U_2\,d\Gamma_2$ 的绝对上极限压到 $C\|h\|_{\mathcal H}^2$。

在左侧共同读两枚主首达前缀和全部辅助首达前缀，乘两份 $A$，主活动腿取同号复腿 $z=(X+\mathrm i Z)/\sqrt2$，辅助活动腿取第三实色 $Y$。左侧反射平方去筛选后至多付固定条数起窗及其镜像的普通磁矩，因为任何辅助活动腿互接都从一条桥两端唯一复原。右侧用
$$
                      \bar z(h)^2\,{:Y(l)^{m-1}:} ,
$$
正规序按 $G(l,l)$ 取。右侧反射平方由 W 趋于
$$
                 2(m-1)!\,\|h\|_{\mathcal H}^4
                                         \|l\|_{\mathcal H}^{2(m-1)}.
$$
交叉项中辅助普通腿彼此相接的项按撤去未读桥给 $G(l,l)$，因此全被正规序消去。剩余项的辅助活动腿也只能各自接普通腿。两枚主活动端同号，不可互接。因而反射内积与 $2(m-1)!\int U_1U_2\,d\Gamma_2$ 之差趋零。反射 Cauchy 给出所需上界，证明 (3)。对 $m=1$ 直接用一枚实腿即可。

## 编号入口的联合解析性

在 $H^m$ 内有
$$
               d\Xi(\omega,\mathbf x)
                     =r(\omega,\mathbf x)dP(\omega)\,d\mathbf x.
$$
可以取 $r$ 为以 $L^1(P)$ 为值的联合实解析函数。在每一内紧集上，其各阶导数按总变差的上界只依赖起窗表和内紧集，对所有报告一致。

为证这一点，写 $\zeta_A(d\mathbf x)=\int A(\omega)d\Xi(\omega,\mathbf x)$，先令 $\|A\|_\infty\le1$。对 $j=2,\ldots,m$ 取全空间实测试 $l_j\in L^1\cap L^\infty$，以 $\prod_{j=2}^m p_{l_j}(x_j)$ 积掉这些变量。所得第一坐标测度受
$$
                     \eta_1\prod_{j=2}^m
                               \|\eta_j\|_G\,\||l_j|\|_G
$$
支配。其势在开正侧的反射范数估计仍是 (3)。确实可逐个将正负部按参考首次进入 $H$ 扫到闭正侧，在 $H$ 内势不变，能量不增，再在正侧用非负光滑紧支窗作能量逼近，见[辅助终窗的延拓](../overlap/twobox.md#分别对一枚终窗反射)。各步与受 $\eta_j$ 支配的测度配对都合法，因为这些测度在开正侧能量闭包内。由[逆核的导数估计](../overlap/inside.md#取回入口)，在第一坐标距离边界至少 $t>0$ 时，所得密度的 $n$ 阶导数上界为
$$
                C_t^{n+1}n!\prod_{j=2}^m \||l_j|\|_G .             \tag{4}
$$
可交换任一坐标到首位。

在各坐标取边长充分小的内紧立方体，放归一到上确界一的乘积 Legendre 多项式 $P_{\beta_j}$，在各自立方体外作零延拓。沿[双变量的正交展开](../overlap/twobox.md#双入口的解析性)，令第一坐标为总次数 $n=|\beta_1|$ 最大的坐标。把其余每个测试以半径 $\epsilon$ 的光滑核卷积，所得 $F_j$ 满足
$$
      \||l_j|\|_G\le C\epsilon^{-2},
        \qquad l_j=\alpha\psi(-\Delta)F_j,\quad G l_j=F_j .
$$
这是该处用逆核、二阶矩及全空间能量给出的界。按 (4) 在第一座立方体用 Taylor 余项及消矩，再撤去卷积，有
$$
      \left|\int\prod_j P_{\beta_j}\,d\zeta_A\right|
           \le C\epsilon^{-2(m-1)} 2^{-n}
                           + C(1+n)^2\epsilon .
$$
末项使用 $|\zeta_A|\le\otimes_j\eta_j$、各边缘在内紧集的有界密度和 Legendre 多项式的梯度界。取 $\epsilon=c2^{-n/(4m)}$，对全部连续 $A$ 取上确界，给总变差范数下关于总次数和的指数衰减。由[Legendre 级数](../overlap/moment.md#终点的测度值解析密度)即得测度值的联合实解析版本，及全部报告上一致的内紧集导数上界。小球平均对 $P$ 绝对连续，故此版本取值于 $L^1(P)$。

若 Yukawa 谱总质量无穷，各 $\eta_j$ [不留面质量](../overlap/sweep.md#去掉面上的部分)。用可数内球 Taylor 级数取对 $P$ 几乎每份报告都联合实解析的非负版本。因 (1) 在共同窗 $g$ 处归一，这些版本几乎处处不恒为零。$H^m$ 连通，故
$$
                 \boxed{\quad
                   \Xi\sim P\otimes d\mathbf x\quad\text{在 }\Omega\times H^m .
                      \quad}                                       \tag{5}
$$

## 从对称和取得平方上界

以 $\Xi^{\rm s}$ 表只将位置的 $m!$ 个排列取平均的测度。写 $M_A^{\rm s}$ 为对应终窗泛函。对任意有限和 $U=\sum_j h_{1j}\otimes\cdots\otimes h_{mj}$ 有
$$
          |M_A^{\rm s}(U)|\le C\|A\|_{L^2(P)}
                                             \|U\|_{\mathcal H^{\otimes m}} .
                                                                    \tag{6}
$$
左边读 $m$ 枚同号 $z$ 的真实首达腿，联合筛选为 $A$。右边用 $\sum_j\prod_b\bar z(h_{bj})$。按[同号磁腿](../schur/particle.md#同号磁腿)的置换和，交叉项的极限为 $m! M_A^{\rm s}(U)$。右范数平方至多 $m!\|U\|^2$ 于极限。左范数平方上极限由两侧测试的平方和控制，至多
$$
                 \sum_{\pi\in S_m}
                         M_{|A|^2}(\theta f_{\pi(1)},\ldots,\theta f_{\pi(m)}).
$$
每一项至多为 $C P(|A|^2)$，因 (1) 及[紧支正窗的势比](clock.md#报告测度和卷积)对每一坐标成立。反射 Cauchy 给出 (6)。

由[双入口的密度向量](double.md#双解析密度)取 $m$ 重张量，(6) 给 $\Xi^{\rm s}$ 的密度 $r^{\rm s}$ 在各内紧集有 $\|r^{\rm s}(\cdot,\mathbf x)\|_{L^2(P)}\le C$。具体地，把 (6) 的 Riesz 向量按坐标依次以密度向量 $d_i(x_i)$ 缩并。每一坐标所得测度均受常数倍 $\sum_j\eta_j$ 支配，单坐标密度向量可对这个和定义。对已恢复的坐标再以连续紧支测试积分，得到下一份 Riesz 向量，迭代即得所需密度。由于每种排列都有正权，
$$
          0\le r(\omega,\mathbf x)\le m! r^{\rm s}(\omega,\mathbf x),
          \qquad
          \sup_{\mathbf x\in K^m}\|r(\cdot,\mathbf x)\|_{L^2(P)}
                               \le C_K,\qquad K\Subset H .         \tag{7}
$$
最初对几乎每点成立，用 $L^1(P)$ 连续性及 Fatou 延到每点。此步只取无导数的上界。指定编号的解析性仍用 (3)–(4)。

## 在联合前缀上选择任意位置表

继续假设谱总质量无穷。取非负非零的各终窗及固定 $K\Subset H$。给 $[0,1]$ 值权表 $a_{n,R}(\omega;\mathbf i)$，$\mathbf i/R\in K^m$ 以外为零，可依赖全部精确前缀。令
$$
 \begin{aligned}
      A_{n,R}&=\int R^{-3m}\sum_{\mathbf i}
                                 a_{n,R}(\omega;\mathbf i)\,d\Pi_{\mathbf h},\\
      B_{n,R}&=\int\mathbf1_{E_n}a_{n,R}(\omega;R\mathbf Z)\,d\Pi_{\mathbf h}.
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
     \liminf_n\liminf_R A_{n,R}\ge\delta>0
            &\quad\Longrightarrow\quad
                      \liminf_n\liminf_R B_{n,R}\ge c_{K,\delta}>0,\\
     \limsup_n\limsup_R B_{n,R}
            &\ \le C_K\left(\limsup_n\limsup_R A_{n,R}\right)^{1/2}.
 \end{aligned}}                                                       \tag{8}
$$
常数还可依赖固定起终窗、条数和极限数据。

为说明任意多坐标时的取限，用[两条桥的弱星报告](clock.md#报告测度和卷积)，将整份延拓成微胞常数的表 $u_R$ 作为报告。固定 $n$，按任意所取的格距子列极限，记 $P_{\mathbf h}$ 为 (1) 下使用 $\prod_j p_{h_j}(x_j)$ 权的报告边缘。则
$$
       \lim_R A_{n,R}=\int\|u\|_1 dP_{\mathbf h}(u),\qquad
       \lim_R B_{n,R}=\int u(\mathbf z)\prod_j p_{h_j}(z_j)
                                                   \,dQ_n(u,\mathbf z).
$$
后式先按 $3m$ 维卷积，将固定尺度的光滑表送入 (2)。原表与卷积之差乘各自的格点速率，按任一趋零尺度的对角列满足[任意固定桥数的居中条件](mesh.md#结论)。故在各次无铃因子的有界变差权下可以撤去卷积。极限上 $Q_n\ll P\otimes d\mathbf z$，故也可撤去。

最后 $Q_n$ 与 $\Xi$ 的总变差趋零，对上述全部报告统一。先用空间边缘和无面质量截到内紧集，取参考首次钟与独立指数时刻耦合，再按各坐标对截断密度用一阶总变差界做小平移，见[两枚钟的放开](clock.md#统一放开钟的速率)。现在用 (7) 与 $P_{\mathbf h}\asymp P$ 即得上界。对下界取外层弱极限，(1)、(3)、(6) 对每个固定测试仍成立。先在 $\Xi$ 的积分里将 $u$ 作固定尺度卷积，代价按密度一阶界一致趋零，故弱极限仍给所需积分。由 (5) 和 $\int\|u\|_1dP_{\mathbf h}\ge\delta$ 得严格正值，证明下界。
