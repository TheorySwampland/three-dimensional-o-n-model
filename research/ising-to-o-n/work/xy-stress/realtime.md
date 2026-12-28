# 临界 XY 的实时间角流与内部荷

**研究推导，待独立复核。** 取三维零场最近邻铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的全格自由态。固定[伸缩不动磁聚点](../xy-cft/comparison/fixed.md#从直臂到共形不动场)及其任一实现列 $a\downarrow0$，每实分量二点系数一，维数 $1/2<\Delta<3/4$。记欧氏磁场为 $\Phi$，实时间场为 $\phi$。[X1081](../xy-cft/equator/global.md) 使以下结论适用于每个磁聚点。[W](../xy-cft/uniqueness.md#结论) 把实现列换成所有正实格距，X1462 给 W 的候选证明。

用[磁空间与物理空间](investigation.md#结论和依赖)的记号。$\mathcal H$ 是磁场真空表示，$M$ 为磁网。$\mathcal K$ 是由有界物理区域从真空生成的完整物理空间，$\mathcal F$ 为物理网，$\mathcal H=\mathcal K^G$。$G$ 是保持磁层逐点不动的物理紧交换群，$\widehat G$ 的荷与原 $SO(2)$ 旋转荷分别计数。写 $H$ 为实时间能量，$D$ 为球图的径向能量，$W_H=1+H$，$\mathcal D_H=\bigcap_{k\ge0}\operatorname{Dom}W_H^k$，$\mathcal D_D$ 同理。各处整数 $k\ge0$。这里的 $\mathcal K$ 与[全部低能格点列的超积](../xy-cft/mirror/regular.md)有别。

## 定标与结论

对正向键用[原格角流](noether.md)的互离核定标
$$
   j_\mu(x)=\beta_\chi\sin(\theta_{x+e_\mu}-\theta_x),\qquad
                    a^{-2}j_\mu\longrightarrow J^E_\mu .
$$
令 $Z=(\Phi^1+i\Phi^2)/\sqrt2$，$z=(\phi^1+i\phi^2)/\sqrt2$，取 $\rho(\alpha)=e^{i\alpha N}$ 使 $\rho(\alpha) z\rho(\alpha)^*=e^{i\alpha}z$。空间坐标为 $y\in\mathbb R^2$，时间 $t=i\tau$，度量 $\eta=\operatorname{diag}(-1,1,1)$。用**下指标** $J_\mu$，在欧氏有序核转到实边时乘
$$
            d_0=-i,\qquad d_1=d_2=1 .
$$
电荷取 $J_0$。若用连续性方程 $\partial_t q+\nabla\cdot j=0$，则 $(q,j)=(J_0,-J_1,-J_2)$，与[实时间电荷约定 (2)](../../../particle-vortex-duality/work/insertion/reconstruction.md#公理与-wick-旋转)相同。

| 结论 | 所用输入 |
| --- | --- |
| [球面外通量](#球面上的生成元)为 $-iN$，作用在完整物理空间的每个有限径向带 | X627、X779、X802，正向键的三点式 |
| [局域厄米实时间流](#实时间场与一次能量界)在 $\mathcal D_H$ 守恒，实光滑紧支涂抹本质自伴，指数保持全部 $H$ 图域 | X367、X573、X627、X712、X750–751、原格平面权估计 |
| [局部荷](#截断荷与局部旋转)的酉群在内区实施全部物理荷的原内部转角 | 球面外通量、X779 的分离融合与有序延拓、一次界 |
| [同一时间窗的总荷极限](#固定时间窗下恢复总荷)在一份核心上按全部 $H$ 图范数收敛，且强预解式收敛。直接单尺度放大时真空二阶矩按 $\log R$ 发散 | 局部旋转、$J^E$ 的二点式 |

### 球面上的生成元

用 $m_1,m_2$ 记实磁球心态，$u_\mu$ 为 $J^E_\mu$ 的球心态。在任意有限径向带间取矩阵元，令
$$
  Q_E(r)=\int_{|x|=r}n_\mu Y(u_\mu,x)\,dS(x),\qquad n=x/r .
$$
$dS$ 是通常面积，单位球总面积 $4\pi$。[三点式 (1)、(3)](../ising-iii/internal.md#自旋一的下界与双磁模板)中，$\langle J^E_\mu(w)\Phi^1(x)\Phi^2(y)\rangle$ 的方向取
$(x-w)_\mu/|x-w|^2-(y-w)_\mu/|y-w|^2$，系数 $-1/(4\pi)$。在第一腿外小球的向外通量为 $+|x-y|^{-2\Delta}$，所以 $Q_E m_1=m_2,\ Q_E m_2=-m_1$，$Q_E Z=-iZ$。这里用[磁腿通量](../ising-iii/internal.md#规范流的全阶-ward-等式)与首层单重。按 [X802 的反号说明](../xy-cft/oddgain/internal.md)得

$$
 \boxed{\qquad Q_E(r)=-iN,\qquad
       N=iQ_E(r)\quad\text{在 }\mathscr V=\bigcup_{L<\infty}
                        \mathbf1_{D\le L}\mathcal K .\qquad}         \tag{1}
$$

X802 式 (1) 的 $d\omega$ 在通量积分中须读作单位球的 $dS$，见该页末节两个标量的 $1/(4\pi)$。只有[磁对角平均](../ising-iii/internal.md#自旋一的下界与双磁模板)才取概率测度 $d\omega=dS/(4\pi)$。用概率测度写 (1) 的单位球积分须补因子 $4\pi$。[正时间两词间的欧氏板 (2)](../xy-cft/screen/reconstruction.md#欧氏荷的矩阵元)在移远空间截断后读 $\rho'(0)=iN$，该面法向与包围右侧插入的外法向相反。

具体地，[径向场的伴随与矩阵界 (3)–(5)](../xy-cft/copy/cylinder.md#球面和正半径)及守恒使 $Q_E(r)$ 反厄米、保每个 $D$ 层、与 $r$ 无关。它对每个 $G$ 荷的单重实正底态为零。由[同一荷的磁词稠密性](../xy-cft/pairball/reach.md#结论)和[球内融合 (1)](../xy-cft/copy/fusion.md#结论)，将通量拆到各磁腿就给 (1)，故没有依赖 $G$ 荷的附加相位。$\rho$ 与 $D$ 对易，有限径向带有限维并强增至全空间。用这些带截断 $\operatorname{Dom}N$ 的向量及其 $N$ 像，即知 $\mathscr V$ 是 $N$ 的核心，$iQ_E$ 在此本质自伴。$\rho(2\pi)=1$，$N$ 取整数谱。

## 实时间场与一次能量界

在磁空间使用[逐场定标 X627](../xy-cft/oddgain/fixed.md#真角流)和[热板 (2)、从属 (5)](../xy-cft/pairsector/ope.md#每个能量态的平面板)，取 $J_\mu=\phi_{d_\mu u_\mu}$，此式不求和。$\mathcal K$ 上用[同一标签的物理热板 (6)–(7)](../xy-cft/fixed/board.md#任意有限能级的插入)。单位盘模共轭对欧氏法向极向量给负号，对切向给正号，故它固定 $d_\mu u_\mu$，实涂抹在 $\mathcal D_H$ 对称。物理场中 $G$ 不变的标签可用 $G$ 平均的局域代表。其限制与磁场原插入一致，理由同[真应力的限制](../xy-cft/pairsector/conformal.md#物理真应力及其局部域)。在热步一的原点，两份真空像皆为 $2^{-2}d_\mu u_\mu$。热步单射给全部真空涂抹的一致，再与类空小盒中的光滑有界制备交换，该制备的真空像在 $\mathcal D_H$ 图稠密。

[完整物理标签的场律 (2)](../xy-cft/copy/covariant.md#结论)给维二初级协变，$O(2)$ 内部作用为行列式。由 $\sum P_\mu u_\mu=0$ 和 $\partial_t=-i\partial_\tau$，在共同域有
$$
                \partial_t J_0-\partial_1J_1-\partial_2J_2=0 .
$$
[物理板的逐块界](../xy-cft/fixed/board.md#实时间光滑窗)先给点型在 $H\le L$ 两端的 $CL^2$ 界、实时间涂抹的图连续性和与其余物理点场的共同局域性。下面对**涂抹**改进这个幂次。

### 原格的平方和估计

在[真实整面转移空间](../xy-cft/action/transfer.md#原整层一步无零空间)，用 $A_0$ 记一步正转移，$H_a=-a^{-1}\log A_0$，$E_{a,L}=\mathbf1_{H_a\le L}$。空间键用同层乘子 $D_{i,y}=j_i(0,y)$。时间键用一步核
$$
              D_{0,y}=\beta_\chi
                  (M_{1,y} A_0 M_{2,y}-M_{2,y} A_0 M_{1,y}),
$$
$M_{b,y}$ 为单点第 $b$ 色乘子。左端时间早于右端，故正是给定的正向键。$D_{0,y}^*=-D_{0,y}$，$-iD_{0,y}$ 自伴。记 $p_{0,y}=ay$ 为时间键的空间位置，空间键则取 $p_{i,y}=a(y+e_i/2)$。

由[单键面积界](../xy-cft/mirror/link.md#结论)和[任意平面权 (1)](../xy-cft/mirror/sheet.md#结论)，在 $0<aL\le1$ 下
$$
 \left\|E_{a,L}\sum_{y\in\mathbb Z^2} f(p_{\mu,y})
                         d_\mu D_{\mu,y} E_{a,L}\right\|
 \le C \min\left\{(aL)^2\sum_y |f(p_{\mu,y})|,
             aL\Big(\sum_y |f(p_{\mu,y})|^2\Big)^{1/2}\right\}.    \tag{2}
$$

这里 $a^{-2}$ 与空间格胞面积抵消。所需标准柱曲率 H 由 [X367](../xy-cft/operator/uniform.md#结论)在[二荷增长下界](../xy-cft/endpoint/power.md)下给出。取纪录参数小于增长指数，每个尺度的纪录亏损即一致有界。这部分不用 W。

对实或复紧支光滑向量测试 $F=(F^\mu)$，定义
$$
 \mathsf J_a(F)=\sum_{\mu,y}\int F^\mu(t,p_{\mu,y})\,
                e^{itH_a}d_\mu D_{\mu,y}e^{-itH_a}\,dt .
 \tag{3}
$$

以下先在磁空间比较。按[正时间准备的强收敛](../xy-cft/action/transfer.md#收敛的空间与能量范数)，称 $v_a\to v$ 强，若能用同一有限组正时间磁点词和真空的线性组合同时逼近 $v$ 和其原格代表列，误差在原格取上极限。各阶图强收敛要求 $(1+H_a)^kv_a\to W_H^k v$ 对所有 $k$ 强成立。

对空间位置趋于固定点的键，$e^{-sH_a}a^{-2}d_\mu D_{\mu,y}e^{-sH_a}$ 在每个固定 $s>0$ 强收敛到 $J_\mu$ 的相应点热板。确实，(2) 的单点界在 $aL>1$ 时可用裸范数 $C a^{-2}\le C L^2$ 接续，给所有能带的一致二次上界。对严格正首隙的固定磁准备，所加热板的全部磁配对和范数平方分别由[一流及两流的联合极限](../xy-cft/oddgain/current.md#结论)和 X627 识别，真实时间键的宽度只使有隙距离改变 $O(a)$。先取整热步，再由二次界留半隙吸收取整误差。配对与范数同时收敛，加一致有界即得强收敛，详见[固定厚度板 (6) 后的论证](investigation.md#证明)。此处只借用有隙比较，无须应力定标的假设。

两端各乘 $\chi(H_a)e^{sH_a}$，$\chi$ 连续紧支，即有双端连续截止的强收敛。按格胞积分处理空间和，取 $\chi=1$ 于 $[0,L]$，$0\le\chi\le1$ 且支于 $[0,L+\epsilon]$，由 (2) 再令 $\epsilon\downarrow0$，得磁空间的等时型界
$$
 \boxed{\quad
 \|E_L J_\mu(0,f) E_L\|
      \le C\min\{L^2\|f\|_1,L\|f\|_2\},\qquad E_L=\mathbf1_{H\le L}.
 \quad}                                                            \tag{4}
$$
这是两个有限能量带间的矩阵元，未定义一般等时场作用于真空的 Hilbert 向量。

### 实时间图域

设 $\Pi_j=\mathbf1_{[j,j+1)}(H)$。由 (4) 的第二项，提出时间相位 $e^{it(m-n)}$ 后分部积分 $p$ 次，余酉只含带宽一，故
$$
       \|\Pi_m J(F)\Pi_n\|\le
            C_{p,F}(1+m+n)(1+|m-n|)^{-p}.
$$
常数可用 $\sum_{r=0}^p\|\partial_t^r F\|_{L^1_t L^2_y}$ 控制。于是
$$
 \boxed{\begin{aligned}
   \|W_H^k J(F)\xi\|&\le C_{k,F}\|W_H^{k+1}\xi\|,\\
   |\langle\xi,J(F)\xi\rangle|&\le C_F\langle\xi,W_H\xi\rangle
                       \qquad(\xi\in\mathcal D_H).
 \end{aligned}}                                                     \tag{5}
$$
第一式按块行列求和，第二式在两端各除 $W_H^{1/2}$。局部涂抹闭包从属于支撑所在双锥的物理代数，对 $G$ 不变。用 [X751 的局部图界提升 (4)](../xy-cft/pairsector/internal.md#局域闭算子的图界在所有荷上不增大)把 $k=0$ 的第一式传给 $\mathcal K$，对时间导数也这样做。两端各在单位带时，提出带心差，反复以 $[H,J(F)]$ 换时间微分和带内有界项，恢复任意 $p$ 的块界及 (5)。此论证对固定紧支集上任意实线性组合成立。

实 $F$ 时，$J(F)$ 在 $\mathcal D_H$ 本质自伴，$e^{is\overline{J(F)}}$ 保持各阶 $H$ 图域，代价至多 $e^{C_{k,F}|s|}$。这是[一次界下的预解式及酉群证明](../xy-cft/pairsector/linear.md#物理荷与局部酉)，只用 (5) 和时间导数同界。具体地，$(1+\epsilon H)^{-1}$ 与 $J(F)$ 的交换子一致有界且强趋零，故伴随图中每个向量可由 $\operatorname{Dom}H$ 内向量逼近。对有界能带截断的指数用 $[W_H^k,J(F)]W_H^{-k}$ 的块界积分，再取强极限。对每个 $\mathcal D_H$ 向量，酉群在各图范数中可微，导数为 $iJ(F)$ 乘该群。可在截断的积分方程中多留两阶图范数控制高带尾，见[酉群和强交换](../../../particle-vortex-duality/work/insertion/strong.md#酉群和强交换)。严格类空分离时，在共同域上微分共轭，得与另一涂抹的闭包对易。两个本质自伴的实涂抹因此谱投影对易。

由 (2) 的第一项及高能裸界，(3) 的格点单位带界可对全部能量统一取二次幂。由固定连续截止收敛和多留一阶图范数控制尾项，若 $v_a\to v$ 按各阶图强收敛，则 $\mathsf J_a(F)v_a\to J(F)v$ 也按各阶图强收敛。实 $F$ 时所有有界连续函数演算在强收敛输入上强收敛，证明同[应力的预解式 (5)](investigation.md#固定格点模板的实时间强收敛)。未对任意格点高带主张 (2) 的一次幂。

## 截断荷与局部旋转

令 $g,h$ 为实光滑紧支时间窗和空间窗，$\int g=1$。取有界活动开区 $O$，要求 $h=1$ 于下列集合的邻域
$$
        \bigcup_{(s,y)\in\overline O,\ t\in\operatorname{supp}g}
                  \overline B(y,|t-s|).
$$
若 $B$ 是包含 $\operatorname{supp}g\times\operatorname{supp}h$ 的开双锥，定义
$$
 Q(g,h)=J_0(g\otimes h),\qquad
 V(\alpha)=\exp(i\alpha\overline{Q(g,h)}) .
$$
在 $\mathcal H$ 或 $\mathcal K$ 中都可作此定义。用 $\phi_v(f)$ 表[任一有限径向带标签](../xy-cft/copy/covariant.md)的局部点场，$f$ 支在 $O$。令 $\delta v=\rho'(0)v=iNv$。则

$$
 \boxed{\begin{aligned}
   i[Q(g,h),\phi_v(f)] &=\phi_{\delta v}(f)
                                       &&\text{在 }\mathcal D_H,\\
   V(\alpha)X V(\alpha)^*&=\rho(\alpha)X\rho(\alpha)^*
                                       &&(X\in\mathcal F(O)).
 \end{aligned}}                                                     \tag{6}
$$

第二行在磁表示中取 $X\in M(O)$。一般 $O$ 取内双锥生成的网。$V(\alpha)$ 属于 $B$ 内流的谱酉生成代数。在与其支撑严格类空的区域上共轭为恒等。在内区，$[Q(g,h),z(f)]=z(f)$，$[Q(g,h),\bar z(f)]=-\bar z(f)$，流及应力的交换子都为零。$V(2\pi)$ 在内区代数的对易子中，未要求它是恒等或要求 $V(\alpha)\Omega=\Omega$。

### 由球面通量取得两个排序的差

在任意左右外标签之间将活动点放在欧氏时间零，空间坐标 $y$。左、右各取若干严格分时的有限能标签，分别有负、正欧氏时间，留固定余量。另在相对欧氏时间 $u$ 插入一枚 $J^E$，以 $F_\pm(u)$ 记法向分量按空间 $h$ 积分的两个排序，正负号按 $u$ 的符号。用 $B(u)$ 记切向分量按 $\nabla h$ 缩并积分，$C$ 记将活动标签 $v$ 换成 $\delta v$ 后不含额外流的配对。全部用[完整物理欧氏核 (1)](../xy-cft/copy/euclidean.md#结论)。

两开侧由守恒有 $F_\pm'=B$。$B$ 的空间支撑避开活动点，故在零附近与外位置联合实解析。取两片 $u=\pm r$，在中间挖去活动点的小球。将分离守恒对空间权 $h$ 积分，得
$$
        F_+(r)-F_-(-r)-\int_{-r}^r B(u)\,du=-C .
$$
右侧正是小球**向外**通量，按 (1) 在球心标签上作用为 $-\delta$。具体用[物理球内收敛展开](../xy-cft/copy/fusion.md#结论)在小球外保留正隙，角度一致的绝对尾允许逐能带积分，再用 (1)。此处只在互离位置运算，未将 $J^E$ 与高维标签在重合点的普通乘积当作分布。去掉共同的 $B$ 的局部原函数后，两个排序各为常数。在同一小复盘有
$$
                         F_-(u)-F_+(u)=C .                         \tag{7}
$$

### 实时间边值和有界代数

按[局部荷的实边论证](../../../particle-vortex-duality/work/insertion/charge.md#到任意实时间外词)，在 (7) 取 $u=-ib$，$b$ 为实时间差。只对中间相邻两槽先到实边，外部欧氏间隙仍严格正。两项分别是流在活动场左侧和右侧的配对。乘法向 Wick 因子 $-i$，得到 $-iC$。这里各标签只须有限能量幂的块界。确实给 $b$ 取小区间内光滑测试后，中间能量与相邻外能量的差有任意次幂衰减，所有外能量仍带正热因子。因此两端和中间块可绝对求和，配对在有序外时间域全纯。先以外欧氏时间的开盒作唯一性延拓，再对所有实时间差测试，按[各标签的块界 (7)](../xy-cft/fixed/board.md#实时间光滑窗)取共同边界。任意固定外词都可如此操作。

对 $b$ 微分交换子，实时间守恒将导数移到空间 $\nabla h$ 处，由类空局域性得零。因而该交换子公式对 $|b|<\operatorname{dist}(y,\operatorname{supp}\nabla h)$ 的整段成立。对活动窗作小片分割并恢复共同平移，按 $g$ 积分即得 (6) 第一行的全部外词矩阵元。只用一次局部有限能标签插入的真空像就有[稠密线性包](../xy-cft/copy/covariant.md#共同域和局部代数)，再用时间平均即有图稠密性，故是共同域算子等式。

$\rho$ 保持每个有限径向带并在标签上作用，后者可在[双热板的代表](../xy-cft/fixed/board.md#任意有限能级的插入)上直接共轭，由保真空和盘模群对易即得。在 $\mathcal D_H$ 上微分 $V(-s)\phi_{\rho(s)v}(f)V(s)$，由 (5) 和 (6) 导数为零。取有限个窗的和再取闭包，两个酉都保持共同核心，故闭包的有界变换亦有同样共轭。它们逐双锥生成整个物理代数，见[完整点场的局部生成性](../xy-cft/copy/covariant.md#共同域和局部代数)。这给 (6) 第二行。磁空间可只对两实磁场用同一论证，再取[原磁场的谱酉](../xy-cft/modular/local.md#结论)。这段证明把任一 $G$ 荷的可能相位落实到 (1)，无须认定物理空间与磁空间相等。

## 固定时间窗下恢复总荷

**补充推论。** 固定实 $g\in C_c^\infty(\mathbb R)$，$\int g=1$，实 $h\in C_c^\infty(\mathbb R^2)$ 在原点附近恒一，令 $h_R(y)=h(y/R)$。对 $R\to\infty$，有
$$
   \|W_H^k Q(g,h_R)\Omega\|^2
          =\frac{\pi C_J}{2}\|\nabla h\|_2^2\log R+O_{k,g,h}(1),
                     \qquad C_J=\frac1{16\pi^2 B_J}>0.              \tag{8}
$$
因此直接单尺度放大不在真空上强收敛。改用同一时间窗和空间权
$$
        b_n=\sum_{j=n}^{n^2}\frac1j,\qquad
        h^{(n)}=b_n^{-1}\sum_{j=n}^{n^2}j^{-1}h_{2^j},\qquad
        Q_n=Q(g,h^{(n)})\quad(n\ge2).
$$
在 $\mathcal K$ 取任意紧支光滑涂抹的有限径向带点场词 $P$，在 $\mathcal H$ 可只取磁场词。则
$$
 \boxed{\quad
       \|W_H^k(Q_n-N)P\Omega\|\le C_{P,k,g,h}/\sqrt{\log n}
                       \quad(n\text{ 充分大}).
 \quad}                                                             \tag{9}
$$
这些词向量的线性包是 $N$ 的核心。于是 $\overline Q_n\to N$ 在强预解式意义成立，$e^{i\alpha\overline Q_n}\to\rho(\alpha)$ 强成立，对 $\alpha$ 的紧区间一致。

### 真空计算

用 Fourier 变换 $\widehat h(p)=\int e^{-ip\cdot y}h(y)\,d^2y$，时间同约定。$s>0$ 时，按[流二点式 (3)](../ising-iii/internal.md#自旋一的下界与双磁模板)乘两个法向 Wick 因子，有
$$
    -\langle J^E_0(s,y)J^E_0(0)\rangle
     =C_J\frac{s^2-|y|^2}{(s^2+|y|^2)^3}
     =\frac{C_J}{4}(-\Delta_y)(s^2+|y|^2)^{-1}.
$$
写 $r=\sqrt{s^2+|y|^2}$，用 $r^{-2}=4\pi\int_0^\infty e^{-mr}/(4\pi r)\,dm$。[三维热核的空间 Fourier 公式](../../../particle-vortex-duality/work/radial/cutoff.md#三维共形应力没有质量零原子)给括号内的 Yukawa 核变换为 $e^{-s\omega}/(2\omega)$，$\omega=\sqrt{|p|^2+m^2}$。由正谱 Laplace 唯一性得
$$
 \begin{aligned}
 \|W_H^k Q(g,f)\Omega\|^2
   &=\frac{\pi C_J}{2}\int
        |p|^2|\widehat f(p)|^2 L_k(|p|)\,\frac{d^2p}{(2\pi)^2},\\
 L_k(u)&=\int_u^\infty
       \frac{(1+\omega)^{2k}|\widehat g(\omega)|^2}
                           {\sqrt{\omega^2-u^2}}\,d\omega .
 \end{aligned}                                                      \tag{10}
$$
只用了正热隙二点，没有给欧氏对角添项。$u\downarrow0$ 时 $L_k(u)=\log(1/u)+O(1)$。在 $[u,1]$ 将分子换成一，余项为 $O(\omega)$，其积分一致有界。$u\ge1$ 时用 $\omega=u\cosh t$ 得任意幂快降。代 $f=h_R$ 并换元 $q=Rp$，由 Plancherel 及 $\widehat h$ 快降即得 (8)。

若 $j\le l$，在 (10) 的极化式中换 $q=2^l p$。两 Fourier 因子分别为 $2^{2j}\widehat h(2^{j-l}q)$ 和 $2^{2l}\widehat h(q)$。用 $L_k(2^{-l}|q|)\le C_k(1+l+|\log |q||)$，得交叉项绝对值至多 $C_k 2^{-2(l-j)}(1+l)$。于是
$$
  \|W_H^k Q_n\Omega\|^2
   \le C_k b_n^{-2}
        \sum_{n\le j\le l\le n^2}\frac{(1+l)2^{-2(l-j)}}{jl}
   \le C'_k/b_n .
$$

### 在局部词上取极限

任一固定 $P$ 的全部支撑最终具有 (6) 的因果余量。逐槽用 (6)，并用 $N\Omega=0$ 和 $\rho$ 在标签上的作用，得 $(Q_n-N)P\Omega=P Q_n\Omega$。$P$ 从某个高阶图范数连续到第 $k$ 阶，故得 (9)。每个有限径向带在 $\rho$ 下分成有限个整数荷，故词向量可在同一线性包中逐个投到固定荷。线性包稠密，按荷先作有限截断就得 $N$ 的图核心。稠密集 $(N\pm i)P\Omega$ 上由 (9) 和预解式范数界得强预解式收敛，再以连续紧支函数逼近和谱尾控制得到酉群收敛。也可对定荷词直接用 $|e^{i\alpha x}-e^{i\alpha m}|\le|\alpha||x-m|$，其中 $m$ 为该词的荷。

最后，整体 $N$ 的定义域不含全部 $\mathcal D_H$。磁空间已有任意正整数荷 $m$。取 $m$ 对 $Z,\bar Z$ 互离点，按对分球依次缩短各对并乘相应二点逆，径向真空投影给一，故某个含 $m$ 枚 $Z$ 和 $m$ 枚 $\bar Z$ 的核非零。把同号点各放在镜面一侧，靠镜面同一投影也可办到，取反射点即可。由有序延拓得非零的荷 $m$ 态。各取一份非零有限 $H$ 带投影，利用伸缩与 $\rho$ 对易将它送入 $H\le1$，归一为 $\xi_m$。则 $\sum_{m\ge1}m^{-1}\xi_m$ 属于 $\mathcal D_H$ 且不在 $\operatorname{Dom}N$。这与每个局部荷在 $\mathcal D_H$ 本质自伴相容。
