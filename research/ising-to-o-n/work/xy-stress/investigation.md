# 临界 XY 的实时间应力、守恒初级与内部单态

**研究推导，待独立复核。** 取 $\mathbb Z^3$ 上零外场最近邻铁磁 XY 模型在磁化率端点 $\beta_\chi$ 的全格自由态。先取自由盒热力学极限。以下编号见[研究结果清单](../xy-cft/result.md)。[原格强收敛](#固定格点模板的实时间强收敛)、[欧氏不紧性](#同一模板的普通欧氏涂抹不紧)和[单个标量的局部代数](#单个标量的局部代数)在本页补证。

## 结论和依赖

令 $P$ 为[方差归一](../xy-cft/normalization.md)下的一个伸缩不动磁聚点，取每实分量二点系数一。由 [X610](../xy-cft/comparison/fixed.md#从直臂到共形不动场)，场非高斯，磁矩共形，$1/2<\Delta<3/4$。[X1081](../xy-cft/equator/global.md) 给全部磁聚点不动，因而下面三条逐场结论都可在全格距选择之前使用。也可直接假设 [W](../xy-cft/uniqueness.md#结论)，即固定方差单位下磁场有非零全格距弱极限，再用 X610。W 本身有 X1462 的候选证明，仍待复核。

| 结论 | 直接依据 |
| --- | --- |
| 磁 Wightman 空间 $\mathcal H$ 上有与磁场共同局域的非零应力 $T$。它是对称、无迹、守恒的维三初级。实紧支光滑涂抹本质自伴，截断荷局部实现十个共形方向 | X575–577、X599–601、X627、X712、X750、X865–866 |
| 在完整物理空间 $\mathcal K$ 的所有物理荷上合计，整数自旋 $\ell\ge1$、维数 $\ell+1$ 的初级只有一份自旋一角流 $J$ 和一份自旋二应力 $T$ | 磁空间用 X627–628，扩张用 X750、X793。非守恒的高自旋例见 X786 |
| 任一开双锥中的纯应力有限词真空向量的闭线性包是 $\mathcal H^{O(2)}$。同一双锥内实涂抹的指数酉生成磁代数的 $O(2)$ 不动子代数。任一正维实磁单态标量初级也可用，局部代数取涂抹闭包的有界变换 | X728、X750–751、X866 及下文的模群论证 |

这里 $\mathcal H$ 由两色磁场生成，$M$ 为其局部网。$\mathcal K$、$\mathcal F$ 为[完整物理表示](../xy-cft/fixed/group.md)及其局部网。由 [X751 的内部群分解 (1)](../xy-cft/pairsector/internal.md#内部群)，固定真空并逐盘保持物理代数的酉群为 $\mathcal I=G\rtimes\rho(O(2))$，$G$ 为紧交换群，$\mathcal H=\mathcal K^G$。所以

$$
                 \mathcal L:=\mathcal H^{O(2)}=\mathcal K^{\mathcal I}.
$$

这要求原内部转角和反射同时不变。角流在内部反射下变号。完整物理空间还须对 $G$ 不变，未假设 $G$ 平凡。实时间能量记为 $H$，径向能量记为 $D$，分别写 $\mathcal D_H=\bigcap_{k\ge0}\operatorname{Dom}(1+H)^k$ 和 $\mathcal D_D=\bigcap_{k\ge0}\operatorname{Dom}(1+D)^k$。

## 实时间应力

### 从欧氏插入到算子值分布

* [对称无迹部分 (1)–(4)](../xy-cft/pairsector/shear.md#结论)先处理无散速度，给 $T^0$ 两侧各留热时间 $s>0$ 后的算子范数上界 $Cs^{-3}$。[类空射线积分 (2)–(3)](../xy-cft/pulse/trace.md#输入和结论)恢复 $T_{\mu\nu}=T^0_{\mu\nu}-\eta_{\mu\nu}\Theta$，使 $\partial^\mu T_{\mu\nu}=0$。此时迹为 $-3\Theta$。两步对任一磁聚点成立。每个开区 $O$ 及支在其中的光滑紧支测试，涂抹在 $\mathcal D_H$ 上的[闭包从属于 $M(O)$](../xy-cft/pulse/domain.md#所需的局部代表)。
* 到伸缩不动场，[迹判据 (7)](../xy-cft/pairsector/orbit.md#迹的单个正数)和[逐场定标 (1)](../xy-cft/oddgain/fixed.md#真应力)给 $\Theta=0$，$T$ 为内部单态自旋二初级。平移 Ward 固定其非零倍数。[六对磁点的径向极限](../xy-cft/stress/diagonal.md#模板和四磁腿量)给同一应力，二点系数 $C_T=9\Delta^2/(64\pi^2 B)>0$，其中 $B$ 为单位无迹极化的四磁腿反射平方极限。
* [逐场热板 (2)、(5)](../xy-cft/pairsector/ope.md#每个能量态的平面板)将任意固定数目的严格分时欧氏插入读成有正热隙的算子乘积。这给[有序管与实边](../xy-cft/pairsector/wightman.md#有序管与实边)的输入，无须沿用该早期页面的额外格点假设。取 $t=i\tau$，$\eta=\operatorname{diag}(-1,1,1)$，每个时间指标乘 $-i$。在共同域 $\mathcal D_H$ 上 $T$ 与磁场 $\phi$ 是温和算子值分布，有限有序乘积的真空矩是相应管域函数的分布边值。谱条件、真空及循环性沿用[磁场重构](../os/field.md)。局域性见[相邻两槽换序](../xy-cft/pairsector/wightman.md#类空交换)。在 $\mathcal K$ 上由[物理热板 (6)–(7)](../xy-cft/fixed/board.md#任意有限能级的插入)得到同一个 $T$ 的[物理提升](../xy-cft/pairsector/conformal.md#物理真应力及其局部域)，守恒与无迹保持。没有要求 $\phi,T$ 的词在 $\mathcal K$ 中循环。

欧氏单应力另有分布 Ward 式。用[任意磁碰撞的接触式 (1)–(3)](../xy-cft/pulse/contact.md#结论)，在不动场取磁权重 $\Delta$，即[标准无迹定标 (8)](../xy-cft/stress/diagonal.md#非零性与-ward)。对任意有限个可重叠光滑紧支磁窗 $f_j$ 和任意光滑紧支速度 $v$，

$$
 \int \partial_i v_j(y)
    \left\langle T^E_{ij}(y)\prod_k\Phi^{a_k}(f_k)\right\rangle d^3y
   =\sum_k\left\langle
       \Phi^{a_k}\!\left(-\operatorname{div}(vf_k)
                    +\tfrac\Delta3(\operatorname{div}v)f_k\right)
                 \prod_{r\ne k}\Phi^{a_r}(f_r)\right\rangle .
$$

这里用指定的单插入延拓。多个应力与磁点的互离核、实时间有序分布和含多个重合应力的欧氏延拓是三个问题。

### 能量界与局部运动

[X865 的类空图交换子](../xy-cft/pairsector/flux.md)、[球柱荷估计](../xy-cft/pairsector/weight.md)及[平直低频还原](../xy-cft/pairsector/transfer.md)给 [X866 的一次界 (1)、(11)](../xy-cft/pairsector/linear.md)。在 $\mathcal H$ 和 $\mathcal K$ 上，对每一固定紧集有有限阶测试半范数 $p$，使支在其中的光滑测试张量 $F$ 满足

$$
 \|T(F)\xi\|\le C p(F)\|(1+H)\xi\|,\qquad
 |\langle\xi,T(F)\xi\rangle|\le C p(F)\langle\xi,(1+H)\xi\rangle
                \qquad(\xi\in\mathcal D_H).
 \tag{1}
$$

实对称 $F$ 给 $\mathcal D_H$ 上本质自伴的涂抹，指数酉保持各阶 $H$ 图域。[局部共形律 (3)](../xy-cft/pairsector/conformal.md#点场的实时间共形作用)在共同正则图内按闭算子或在 $\mathcal D_D$ 上使用。

具体取任一实共形 Killing 场 $v$，$Q(v)=\int g(t)\lambda(y) T_{0\nu}(t,y)v^\nu(t,y)\,dt\,d^2y$。实光滑紧支 $g$ 积分一，实光滑紧支 $\lambda$ 在活动窗支撑的各 $(t,y)$ 与各 $s\in\operatorname{supp}g$ 给出的闭盘 $\overline B(y,|t-s|)$ 上连同正余量恒一。[十方向 Ward (1)](../xy-cft/pairsector/conformal.md#结论)对任意物理荷的维 $d$ 标量初级 $A$ 给 $i[Q(v),A]=(v\cdot\partial+d\,\operatorname{div}v/3)A$，按活动窗涂抹理解。张量初级另有指标作用。[局部酉](../xy-cft/pairsector/linear.md#物理荷与局部酉)在活动区整段保有因果余量时实施相应的一参数共形运动。截断区外的作用未由此指定。

## 固定格点模板的实时间强收敛

**补充推论，取 W。** [单盒定理](../xy-cft/stress/singlebox.md)、[固定基准](../xy-cft/stress/ratio.md)与[常数定标 (1)](unit.md)给出两种立方极化 $\tau=D,F$ 的固定充分大六对模板 $U_\tau$ 和 $l_\tau>0$。用每型的 $-U_\tau/l_\tau$ 及其立方像线性组成一个实对称欧氏无迹张量 $Z_{\mu\nu}$，即对无迹极化 $A$ 分别在对角与非对角部分读这两个模板。各分量满足

$$
           m_n(Z_{\mu\nu})\le C n^{-3},\qquad
           a^{-3}Z_{\mu\nu}\longrightarrow T^E_{\mu\nu}
               \quad\text{在全部互离磁点和应力的联合核中}.
 \tag{2}
$$

第一式用[基准倍增](../xy-cft/stress/ratio.md#倍增)的 $n^3m_n(U)\le Cw(n)$ 及 $w(n)\to l_\tau$，$m_n$ 为自由盒壁的一阶预测。第二式也有固定阶位置差商和上节的单应力磁窗接触。任一同型固定有界内部单态 $X$ 给 $-L_X T^E(A)$，$L_X=l_\tau\lambda_X$ 可为零。下文无须[指定一圈](../xy-cft/stress/fixed.md#两个测试)的两个系数为正。基准的格步半径固定，物理半径随 $a$ 趋零。

### 原格算子和收敛方式

选格轴 $0$ 为时间，取[整面正转移](../xy-cft/action/transfer.md#原整层一步无零空间) $A_0$，$H_a=-a^{-1}\log A_0$。固定整数 $b$ 使模板支在 $Q_{b-1}$。用[整板插入](../xy-cft/stress/sandwich.md) $B_b(Z)$，即两端分别在原格时间 $-b,b$，中间按原 Gibbs 律插入 $Z$。置 $d_0=-i,\ d_1=d_2=1$，$y\in\mathbb Z^2$ 为横向平移，定义

$$
 \begin{aligned}
   X_{a,\mu\nu}(y)&=a^{-3}d_\mu d_\nu B_b(Z_{\mu\nu}(y)),\\
   T_a(F)&=a^2\sum_{y,\mu,\nu}\int_{\mathbb R}
           F^{\mu\nu}(t,ay)e^{itH_a}X_{a,\mu\nu}(y)e^{-itH_a}\,dt .
 \end{aligned}                                                       \tag{3}
$$

第一行不求和。反射共轭给板的伴随，$Z_{\mu\nu}$ 的时间反射号为 $(-1)^{\delta_{\mu0}+\delta_{\nu0}}$，故 $X_{a,\mu\nu}$ 自伴。每个 $a$ 下实测试给有界自伴的 $T_a(F)$。磁场 $\phi_a(f)$ 按[单层乘子 (4)](../xy-cft/action/transfer.md#收敛的空间与能量范数)及同一磁单位取值。

用该文的变动 Hilbert 空间强收敛。由正欧氏时间严格分开的磁点词和真空作稠密准备，原格用最近格点与整步转移。$v_a\to v$ 强指对每个 $\epsilon>0$ 有一份固定准备的有限线性组合 $u$ 及其原格代表 $u_a$，使 $\|u-v\|,\ \limsup_{a\downarrow0}\|u_a-v_a\|<\epsilon$。若 $(1+H_a)^k v_a\to(1+H)^k v$ 对每个整数 $k\ge0$ 都强成立，则任意固定长度、任意次序、每槽取紧支光滑时空测试的 $T_a,\phi_a$ 混合词 $P_a$ 满足

$$
      (1+H_a)^k P_a v_a \longrightarrow (1+H)^k P v
          \quad\text{强},\qquad k=0,1,\ldots .                     \tag{4}
$$

$P$ 为同序的 $T,\phi$ 词。可取真空及有正首隙的准备为输入。对实对称 $F$ 及任意有界连续函数 $g$，只要求 $v_a\to v$ 强，即有

$$
               g(T_a(F))v_a\longrightarrow
                            g(\overline{T(F)})v\quad\text{强}.       \tag{5}
$$

特别包括实参数的指数酉和任意固定个此类酉的乘积。这里用 $\mathcal H$ 与整面格点空间比较，不要求任意低能格点态都是磁准备的极限。

### 证明

按[整板估计 (1)](../xy-cft/stress/sandwich.md#重复相乘)，对 $j$ 充分大，在 $B_{b+j}(Z)$ 中取 $n=\lfloor (b+j)/8\rfloor$。较小 $j$ 用 $\|Z\|_\infty$。由 $A_0^j B_b(Z)A_0^j=B_{b+j}(Z)$ 得

$$
   \|A_0^j X_a(y) A_0^j\|\le C a^{-3}(1+j)^{-3},
       \qquad
   \|E_{a,L} X_a(y) E_{a,L}\|\le C L^3,\qquad
   E_{a,L}=\mathbf1_{[0,L]}(H_a).                                  \tag{6}
$$

这里省略分量，第二式取 $j=\lfloor (aL)^{-1}\rfloor$，$L>0$，撤去两端热因子的代价至多 $e^2$。因此在固定正热隙 $s$，$e^{-sH_a}X_a(y)e^{-sH_a}$ 一致有界，热时间微分也有界，保留半隙用谱演算即可。

先令 $ay\to x$。上述热板对每一固定磁准备的作用与所有磁准备的配对、以及其范数平方，都由 (2) 收敛到同一实时间点型的热板读数。确实把两侧热步取整，原格各板真实中心之间的距离只须补入每侧的 $b$ 步，偏移 $O_b(a)$。范数平方中的两枚应力之间有正热隙，反射相位与 (3) 相合。连续值由[逐场板乘积](../xy-cft/pairsector/ope.md#每个能量态的平面板)识别。热步取整误差由半隙估计趋零。配对与范数同时收敛给强收敛，再以一致界推广至任意强收敛输入。

按[连续能量截止](../xy-cft/action/transfer.md#收敛的空间与能量范数)，两端各乘 $\chi(H_a)e^{sH_a}$，$\chi$ 连续紧支，即得 $\chi(H_a)X_a(y)\chi(H_a)$ 强收敛。固定截止后，可逐点取实时间平移极限，格点横向和用格胞积分。对 $\Pi_{a,m}=\mathbf1_{[m,m+1)}(H_a)$，由 (6) 及时间分部积分，

$$
   \|\Pi_{a,m} T_a(F)\Pi_{a,n}\|
       \le C_{F,N}(1+m+n)^3(1+|m-n|)^{-N}.
$$

提出 $e^{it(m-n)}$ 后只微分带宽为一的剩余酉。取 $N>k+5$ 按块求和，从 $k+3$ 阶到 $k$ 阶图范数一致有界。输入、输出的高能尾各多用一阶图界即可撤截止。磁场用[格点磁能带 (3)–(5)](../xy-cft/action/transfer.md)，W 保证所需的双端幂界。逐槽应用即得 (4)，亦见[其他固定厚度插入的同一论证](../xy-cft/pole/bond.md#真实时间及格点强逼近)。

最后，正首隙准备的线性包在 $\mathcal D_H$ 图稠密。先用小正热步平滑，每个固定热步把 Hilbert 逼近变成任意固定阶的图逼近，并保持准备的形式。由 (1) 和本质自伴性它是 $T(F)$ 的核心。故在稠密集 $(T(F)\pm i)u$ 上取原格代表 $(T_a(F)\pm i)u_a$，由 (4) 及预解式范数至多一得到预解式强收敛。再由[有界连续函数的逼近 (4)](../xy-cft/stress/unitary.md#自伴闭包与局部磁代数)，先取紧支连续函数，再用连续谱截止控制每份输入的高谱尾，得 (5)。这里原格的统一界是 (6)，连续极限的涂抹才用到 (1)。

## 同一模板的普通欧氏涂抹不紧

**补充推论，无须 W。** 固定一份非零的[六对模板](../xy-cft/stress/diagonal.md#模板和四磁腿量)，记作 $Z(x)=\sum_u c_u s_{x+u}\cdot s_{x-u}$。每个非零格向量只取 $\pm u$ 的一个代表，合并重复项后至少一个 $c_u\ne0$。对每个非零实 $f\in C_c^\infty(\mathbb R^3)$，直接取原欧氏自旋的随机变量

$$
          Y_a=a^3\sum_{x\in\mathbb Z^3}f(ax)a^{-3}Z(x)
$$

有 $\operatorname{Var}Y_a\ge c_f a^{-3}$，而且任意确定性平移后均无依律收敛子列。

固定 $c_u\ne0$，在 $|f|\ge c_0>0$ 的开球内选至少 $c a^{-3}$ 个中心 $ax$，格点中心取固定大步距的子格，使不同中心留下的点对 $\{x+u,x-u\}$ 之间既无最近邻键也无任一模板平移中的配对。条件于这些点对以外的全部自旋，各对独立。每对至多涉及十二条键，故条件密度相对二重 Haar 概率至少为 $e^{-24\beta_\chi}$。条件下 $Y_a$ 是常数加独立和，每一项具有形式

$$
                V_x=c_u f(ax)s_+\cdot s_-+p_x\cdot s_++q_x\cdot s_- .
$$

两点的中点唯一，故双线性系数如式。$p_x,q_x$ 一致有界。对常数取最佳平方误差并用条件密度下界，条件方差至少为 Haar 方差的固定正倍数。Haar 下双线性项与两线性项正交，其方差为 $c_u^2 f(ax)^2/2$。这给总方差的下界。

取每项的条件独立同分布副本 $V'_x$。因 $|V_x|$ 一致有界，对某个固定 $t_0>0$ 和 $|t|\le t_0$，有 $|\mathbb E_{\rm cond}e^{itV_x}|^2=\mathbb E_{\rm cond}\cos(t(V_x-V'_x))\le1-c t^2$。相乘再取期望得

$$
               |\mathbb E e^{itY_a}|\le e^{-c' t^2 a^{-3}} .
 \tag{7}
$$

任一确定性平移保持左侧的模，弱极限的特征函数须在零连续，故不可能。

同一论证还涵盖任何固定有限磁对和 $X(x)=\sum_{d,r} c_{d,r} s_{x+r}\cdot s_{x+r+d}$，其中非零位移 $d$ 每对正负只留一个代表，且至少一项 $\sum_r c_{d,r}\ne0$。对这样的 $d$ 选点对 $\{x,x+d\}$。其双线性系数为 $\sum_r c_{d,r} f(a(x-r))=f(ax)\sum_r c_{d,r}+O(a)$，其余步骤不变。特别是[一圈的 $J,F_{12}$](../xy-cft/stress/fixed.md#两个测试)也各自满足 (7)，无须预先知道它们的有号应力系数是否为零。

式 (7) 针对普通欧氏随机变量。式 (3) 在整面转移空间取实时间酉共轭，式 (4) 依赖时间分部积分。两种涂抹的二阶矩不相同。此处未排除另选接触项的欧氏分布延拓。

## 守恒初级的精确排除范围

对 $\mathcal K$ 中任意内部类型、任意空间反演号、任意物理荷，令 $\mathcal J_\ell$ 为自旋 $\ell$、能量 $\ell+1$、被全部径向降算子消去的初级态空间。由[径向酉界及散度范数](../xy-cft/stress/radial.md#截能生成元)，对整数 $\ell\ge1$ 这正是守恒初级条件。[完整空间分类 (1)](../xy-cft/oddgain/physical.md)给

$$
      \mathcal J_\ell=
        \begin{cases}
          \operatorname{span}\{J_i\},&\ell=1,\\
          \operatorname{span}\{T_{ij}\},&\ell=2,\\
          \{0\},&\ell\ge3 .
        \end{cases}                                                 \tag{8}
$$

前两行各一份不可约自旋多重态，维数分别为三、五。证明分三层。

1. [两枚磁腿可见的守恒流](../xy-cft/surface/spin.md)由通量对磁点的作用限制为原转角荷零、自旋一或二。此处所需二荷谱底取到来自[有界径向带有限维](../xy-cft/stress/volume.md)。[X627](../xy-cft/oddgain/fixed.md)给真角流和真应力的定标。
2. [X628 的全磁分类](../xy-cft/oddgain/conserved.md)减去这两份的投影，余项对两磁腿不可见。其常值通量及适用的一次旋转通量在每枚磁腿上消失。$\ell\ge2$ 时比较该流绕 $T$ 与 $T$ 绕该流的旋转通量，两个散度的点支一阶项相容会迫使自旋作用为零。自旋一另用内部 Ward、镜奇幂和旋转筛选。
3. [X793](../xy-cft/oddgain/physical.md)处理 $\mathcal K\ominus\mathcal H$。自旋一用[非磁荷底能大于二](../xy-cft/fixed/cone.md#结论)。其余用[初级选择](../xy-cft/oddgain/selector.md)、[非磁通量](../xy-cft/oddgain/charge.md)和[完整物理 Ward](../xy-cft/pairsector/conformal.md)，将 $T$ 与候选初级的交换子截到未来半锥，比较两散度的一阶接触。该步无需 W 或非磁场的欧氏概率实现。

对每个固定整数 $\ell\ge1$，[物理能带连续性与 (8)](../xy-cft/oddgain/physical.md#对固定自旋的全场一致结论)给 $\eta_\ell>0$，使所有不动场的其余该自旋初级均满足 $D\ge\ell+1+\eta_\ell$。未得全物理初级上 $\inf_{\ell\ge1}\eta_\ell>0$。[X792 的全自旋统一扭度隙](../xy-cft/oddgain/common.md)限于所列磁双点和维三双标记可见谱，去掉真空和守恒塔的极端后裔。[X802](../xy-cft/oddgain/scalar.md#双点上的统一扭度隙)还处理文中等维、共同半周符号的物理标量双点。

式 (8) 不排除后裔或非守恒高自旋初级。[X786 的磁双点公式 (1)](../xy-cft/oddgain/magnet.md)给正面例子。存在 $c,\gamma'>0$，使每个充分大偶自旋在内部单态、每个充分大奇自旋在内部行列式型都至少有一份磁初级满足

$$
                     2\Delta-\ell^{-\gamma'}<D-\ell<2\Delta-c/\ell .
$$

因为 $2\Delta>1$，这些初级在充分大自旋时均不守恒。公式中的带内加权重心不指定单条谱线。

## 内部单态的生成

### Hilbert 空间和图拓扑

令 $B_0$ 为任一非空开双锥。由 [X728 的应力词空间](../xy-cft/pairsector/neutral.md#应力词空间)和[双盘重构 (1)](../xy-cft/pairsector/double.md#结论)，

$$
  \overline{\operatorname{span}}^{\,\|\cdot\|}
       \{T(F_1)\cdots T(F_n)\Omega:\ n\ge0,\
                          F_i\in C_c^\infty(B_0)\}=\mathcal L .     \tag{9}
$$

$F_i$ 可取实对称张量测试，线性包取复数，空词给真空。相同空间也由严格分开的正欧氏时间应力点词，或球图中单位球内互离应力点词闭线性生成。

证明关键在[最低层的对角和](../xy-cft/pairsector/double.md#最低层的对角和)。[真实局部搬运](../xy-cft/pairsector/sector.md)使两盘远移得到的投影在充分大距离不变。[物理首层](../xy-cft/screening/low.md)恰为两枚磁态，真空差首项使该投影固定 $\sum_{a=1}^2 m_a\otimes m_a$。以[第三盘移远](../xy-cft/pairsector/double.md#真应力生成全部单态)把 $\sum_a\phi^a(f)\phi^a(g)\Omega$ 放入纯应力词闭包，再用分球替换和互离核解析性取得任意配对词。实 $O(2)$ 不变张量由两两缩并张成，给出 (9)。这段用的是完整物理空间的首层和局部搬运，未从应力在单个能级上的唯一性直接推出稠密性。

式 (9) 的线性包在 $\mathcal L\cap\mathcal D_H$ 和 $\mathcal L\cap\mathcal D_D$ 中也分别按各自所有幂的图半范数稠密。取稍小双锥，先做 Hilbert 逼近，再固定窄窗作时间平移平均或共形群平均。平均从 Hilbert 空间连续到相应光滑域，支撑仍在 $B_0$，由局部共形律可用同类词的有限和作图逼近。最后撤平均，见[时间图](../xy-cft/pairsector/neutral.md#一只盘中的有界代数)与[共形群图](../xy-cft/pairsector/compact.md#共同图域)。每个固定有限径向带投影后已线性张满该带单态，因为带有限维。未给一个对所有能带通用的词长上界。

### 局部代数

在 $\mathcal H$ 上有

$$
       \operatorname{vN}\{e^{it\overline{T(F)}}:
                 t\in\mathbb R,\ F=F^{\mathsf T}\ \text{实},
                 \ F\in C_c^\infty(B_0)\}
                       =M(B_0)^{O(2)} .                            \tag{10}
$$

$\operatorname{vN}$ 指在有界算子中取含单位的星代数并作强算子闭包，等价于取双对易子。用物理提升时右侧为 $\mathcal F(B_0)^{\mathcal I}$，且在 $\mathcal K$ 上所有双锥的这些代数生成的全局代数之对易子为 $\operatorname{vN}(\mathcal I)$，见[内部群与应力 (2)](../xy-cft/pairsector/internal.md#第一色与应力)。

[X728 的有界代数](../xy-cft/pairsector/neutral.md#一只盘中的有界代数)先取涂抹闭包的有界变换与盘模群像。[本质自伴性](../xy-cft/pairsector/linear.md#物理荷与局部酉)给实涂抹的谱演算，盘模群按[局部共形律](../xy-cft/pairsector/conformal.md#点场的实时间共形作用)仍给盘内的涂抹，故可用 (10)。也可用下节同一模群证明，直接从 (9) 到 (10)。这是逐双锥的等式，在不连通区域须区分各块单态代数的并与[共同内部群的不动代数](../xy-cft/pairsector/internal.md#连通外部及不连通的内部)。

### 单个标量的局部代数

任取磁空间中正维、实、空间标量、内部 $O(2)$ 单态的非零初级 $A$，例如[首单态标量 $\varepsilon$](../xy-cft/oddgain/simple.md)。[平移 Ward 与两枚标量](../xy-cft/pairsector/neutral.md#一枚非恒定单态标量读出真应力)先给非零的应力投影，由 (8) 及[球内逐槽替换](../xy-cft/pairsector/double.md#真应力生成全部单态)，纯 $A$ 球内点词的 Hilbert 闭线性包也是 $\mathcal L$。

**补充推论。** 式 (9) 及其两种图稠密性对纯 $A$ 词成立。记 $A_f=\overline{A(f)|_{\mathcal D_H}}$，$b(A_f)=A_f(1+A_f^*A_f)^{-1/2}$。有

$$
            \operatorname{vN}\{b(A_f): f\in C_c^\infty(B_0;\mathbb R)\}
                           = M(B_0)^{O(2)} .                        \tag{11}
$$

证明如下。

* [有限能态的有序乘积和图界](../xy-cft/pairsector/ope.md#每个能量态的平面板)适用于 $A$ 的维数 $d>0$。每槽在两侧正热隙 $s$ 后有 $C_A s^{-d}$ 算子界，是真实欧氏点词的插入。球图换到正欧氏半空间，用共同的标量初级律即可。与任意外向量配对，由有序时间差和首热隙的管域唯一性，严格分时的欧氏词与实时间涂抹词有相同的正交补。具体用[应力词的开集唯一性](../xy-cft/pairsector/neutral.md#应力词空间)，其中三次幂换成 $d$，时间测试仍可分部积分任意次。正谱又将任一开双锥中全部词的正交性传到全部实平移，故得到 (9) 的 $A$ 版本。上述光滑群平均的证明原样给两种图稠密性。
* 记 (11) 左边为 $N$，右边为 $M_0$。由[从属 (5)](../xy-cft/pairsector/ope.md#从板到闭算子)，$N\subset M_0$。有界变换经极分解和谱演算给 $A_f\mathbf1_{[0,R]}(|A_f|)\in N$。它在 $\operatorname{Dom}A_f$ 上逐向量趋于 $A_f$。从最右一槽起归纳，$\overline{N\Omega}$ 在每个有界截断下不变，故包含所有有限 $A$ 词真空向量。于是 $\overline{N\Omega}=\mathcal L$。
* 在 $\mathcal L$ 上限制 $M_0,N$，两份限制皆忠实，因为局部磁真空分离。$M_0$ 的模群为磁盘模群的限制，由内部群平均和[模图核心论证](../xy-cft/pairsector/ope.md#这些局部闭算子生成整个不动代数)可知。盘模运动保持 $N$，因为[标量共形律 (3)](../xy-cft/pairsector/conformal.md#点场的实时间共形作用)按闭算子成立，推前保持实紧支，盘内固定紧集的有限段模运动可分段处理。由同一模图核心论证，$N\Omega$ 稠密且模群不变，两个限制代数有同一模共轭。将包含式以模共轭转为对易代数的包含即得反向包含，忠实性给 (11)。

这里没有对一般维数 $d$ 的实标量涂抹断言本质自伴。另有一个跨场结论，在每色磁二点系数取一时，平移 Ward 定标的纯 $T$ 全部欧氏互离点矩，或两场各选一个上述单位二点的纯 $A$ 全部欧氏互离点矩，分别足以[判定两磁场同律](../xy-cft/pairsector/double.md#结论)。这条判等不提供有限阶重构公式或跨场定量逆。
