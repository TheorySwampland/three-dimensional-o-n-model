# 小场一步的压力余项

**研究推导，待复核。** 本页用于[质量反项的首项](counterterm.md)。在 GG 的无移除区域递推内，只考察空间常值的细场背景。关键是估计不带对数损失的二阶项。先给出结论和所需的源码输入，随后证明为何原窗口随耦合增大也不损失对数。

## 结论

以 $j=1,\ldots,N$ 表示由细到粗的步数，源码中这一步从高度 $h+1$ 到 $h$，$h=N-j$。写
$$
     L_j=5^j,\qquad s=L_{j-1},\qquad
     g=e_f,\quad g_j=g\sqrt{s},\quad x_0=g\rho_f,\qquad
     V=n^3,\quad m_j=V/s^3 .
$$
$m_j$ 是步前站点数。用 $c$ 表示细标量的缩放后常量，背景 $F_c=(c,c,0)$ 是 GG 中以两个独立复变量表示标量和其共轭时的写法。置 $\zeta=L_j c$。令 $W_{j-1}$ 为[实际反项下的相互作用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L109-L125)，令
$$
 B_j(c)=\sum_q \mathrm{SS}_h(W_{j-1})(q,F_c)
$$
为该步[各站密度的总和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L50-L56)。$H_j(c)$ 为[步指数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L115-L133)中删去 $W$ 后对实涨落标签在零点的 Hessian，保留指数原有的 $g^{-2}$ 和标签定标。

存在与 $j,N,n$ 无关的正小量和常数 $C$，只要 $x_0 L_j$ 与 $g_j$ 足够小，就有
$$
 \boxed{\quad
   \left|[c^2]\Big(B_j(c)-\tfrac12\log\det H_j(c)\Big)\right|
                       \le C m_j L_j^2 g_j^2 .\quad}                \tag{1}
$$
$[c^2]$ 表示取零点的 Taylor 系数。这里只改写积分，不在改变小参数时重选 $W_{j-1}$。

## 统一的一步输入

使用[共同反项](tilt.md#一次缩小气体的参数)构造中的 [Good 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L48-L71)。其中所有高度的 $W$ 都有同一个 [Loc 界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L29-L42)。实标签每站至少两个至多五个，包括一对标量坐标和自由键标签。窗口为逐站标量二维圆盘及各自由键区间的乘积，半径
$$
                         P_j=K_0^2(-\log g_j)^8
$$
取自上述 Good 的 $\mathrm{P1}$。$K_0$ 是该构造的固定大常数。只在本页的辅助积分中允许把这个半径换为任意充分大 $P$。

在 $|\zeta|<r$ 上取一个固定的小复盘。$F_c$ 在高度 $h$ 是给定自己数据的临界构形。事实上常量数据为
$$
 d_j(c)=c+\frac{4\kappa L_j^2}{\mathrm{pin}(j)}(c^2-x_0^2)c ,
 \qquad j\ge1,\qquad d_0(c)=c ,
$$
取 $Q_b A=0$，代入[数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L30-L55)和[临界方程](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L125-L167)即可。$r$ 足够小时有统一的场界。在标签 $y$ 的级数中减去常数，各站能量的一阶项总和为零。按总次数记归一后的系数为 $E_{q,\alpha}(\zeta)$ 与 $U_{q,\alpha}(\zeta)$。真实步指数在零标签值以上的增量为
$$
     \sum_{q,\ |\alpha|\ge2}g_j^{|\alpha|-2}E_{q,\alpha}(\zeta)y^\alpha
        +\sum_{q,\ |\alpha|\ge1}g_j^{|\alpha|}U_{q,\alpha}(\zeta)y^\alpha .
                                                                        \tag{2}
$$
$q$ 在步前格点上取值。第一组含经典能量和这一步的核，第二组来自 $W_{j-1}$。存在统一的 $C,\nu>0$ 使这两组系数各自在相应范围内满足
$$
       |E_{q,\alpha}|,\ |U_{q,\alpha}|
          \le C^{1+|\alpha|}e^{-\nu\,\mathrm{net}(q,\operatorname{supp}\alpha)} .
                                                                        \tag{3}
$$
$\mathrm{net}$ 是连接 $q$ 与标签所在站点的最短网络长。系数对 $\zeta$ 全纯。$H_j(0)$ 实对称，一致正定且有一致的指数矩阵元界。$H_j(c)-H_j(0)$ 的矩阵元在更小盘上至多 $C|\zeta| e^{-\nu' d(u,u')}$，$d$ 为标签站点的周期最大范数距离。

下面给出从 GG 输入到 (2)–(3) 的对应关系。

* [能量的局部界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L44-L46)为 $C/s$，按指数乘 $g^{-2}$ 得 $C/g_j^2$。步核可按其所属的 $5^3$ 块分配给步前站点，见[能量系数的构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L1383-L1399)。对 $W$ 则已有固定的逐站界。由[标签的 Taylor 估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTay.lean#L26-L40)及其[证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTayProof.lean#L701)，每多一阶付 $C g_j$，并有 (3) 的网络因子。具体取单点参数系统，给标签留固定正速率，标签支撑大小至多总次数。$E,U$ 按 (2) 除掉 $g_j$ 对应的幂。标签在 $|g_j y_u|<r'$ 的统一多盘内，取 $r'$ 足够小。[小数据解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L60-L77)、[全纯性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L20-L28)与 Loc 的全纯条件使展开前的函数对 $\zeta,y$ 联合全纯，故系数也全纯。这里背景和数据都取小盘，解的界可小于能量与 $W$ 两个局部类的域。
* [一阶消失与零背景二次型](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVaci.lean#L38-L50)给上面的零点 Hessian 和消去一阶的依据。特别这里的基点是 $c=0$，$x_0$ 仍为模型参数。二阶系数用 (3) 对 $q$ 求和并在背景盘上用 Cauchy，即给所述差界。亦可对照[从二阶系数到步数据的步骤](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L1418-L1492)。

以后取 $r$ 更小，从而 $H_j(c)$ 在实背景上一致正定，复盘内实部也有正下界。

## 复参数与统一无零盘

将 (2) 中**显式**出现的 $g_j$ 改成复数 $w$，称所得函数为 $A(\zeta,w,y)$，不改 $x_0$、$E,U$ 及其内部数据。写
$$
  A=\tfrac12 y^\mathsf T H_j(c)y+R(\zeta,w,y),\qquad
  b_P(\zeta,w)=-m_j^{-1}\log
        \left[(2\pi)^{-D/2}\int_{\mathcal D_P}e^{-A}\,dy\right].
$$
$\mathcal D_P$ 为上述半径 $P$ 的积窗，$D$ 为实标签总数。取正实轴上的实对数起始。原值满足 $B_j(c)=m_j b_{P_j}(\zeta,g_j)$，可直接在实背景上将[密度公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L131-L141)按站点求和，对额外的高斯质量求对数导数验证。在质量趋于无穷时，积分的首项为该质量倒数的 $D/2$ 次幂乘 $(2\pi)^{D/2}$，因零点有 $A=0$。也可用下述一般步积分定理。

存在 $P_*>1,r_0,r_1>0$，使对所有 $P\ge P_*$，
$$
    b_P \text{ 在 } |\zeta|<r_0,\quad |w|<r_1 P^{-3}
                   \text{ 上全纯且 } |b_P|\le C .                 \tag{4}
$$
这里采用 [SeriesStep](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSer.lean#L20-L37) 与 [StepIntegralW](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepW.lean#L81-L102) 的[级数证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSerProof.lean#L586)和[积分证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepWProof.lean#L3229)。为明确其适用方式，取单点系统，基准二次型为 $H_j(0)$，$w\ne0$ 时级数估计的小耦合量用 $|w|$。把 $w$ 的相位全部留在复系数内。由 (3)，能量的系数界可取 $C_1/|w|^2$ 与每阶 $C_1|w|$，相互作用界取固定 $B$ 与每阶 $C_1|w|$。网络速率先取固定正数，再把定理所需的小速率 $\gamma$ 取到至多其 $1/16$ 且满足协方差的速率条件。二次型扰动的小量由 $C|\zeta|$ 给出。每站窗在所有分量不超过 $P/\sqrt2$ 时为一，在任一分量超过 $P$ 时为零。代入定理所需的小量至多
$$
               C'\big(|\zeta|+(P^3+B P)|w|\big) .
$$
先选两半径足够小，再取 $P_*$ 足够大。定理给积分非零、归一积分为逐站密度和的负指数且每站密度有固定界。$w=0$ 时只余二次型，同样用任意足够小的正耦合上界。由标签级数，有限窗积分对两参数全纯。上面的界首先给 $|\operatorname{Re} b_P|\le C$。在双盘中选全纯对数，由原点值为实数，沿过原点的复线用圆盘实部估计，缩小双盘一半即得 (4)。变换 $y\mapsto-y$ 给 $b_P(\zeta,w)=b_P(\zeta,-w)$。

## 变动窗口的实参数代价

在 $P\le P'\le2P$ 上取实背景和实 $|w|\le r_1(2P)^{-3}$。有
$$
                    |b_P-b_{P'}|\le C e^{-c_1P^2}.                  \tag{5}
$$
以下证明这个估计对标签总数一致。

由 (3)，对任意指定标签 $u$ 和总次数 $d\ge1$，
$$
      \sum_{q,\ |\alpha|=d}\alpha_u |U_{q,\alpha}|\le C_2^d ,
$$
能量系数也有同式。沿一棵最短连接树从 $u$ 出发来回走，按第一次到达的顺序列出支撑标签及 $q$。相邻项距离和至多两倍树长。用这一顺序编码，放宽成所有序列，在每一步按 $e^{-\nu d(\cdot,\cdot)/2}$ 求和只付固定常数，因为每站至多五个标签。$q$ 的位置、支撑大小及总次数到正重数的分配只付指数个选择，已包含 $\alpha_u\le d$。因此在 $|y_u|\le3P$ 的立方体上有
$$
               \|\nabla_y R\|_\infty
                    \le C |w|(1+P^2)\le C'/P .
$$
逐坐标用光滑截断把 $R$ 延到全实空间，截断在 $[-2P,2P]$ 不动，值在 $[-3P,3P]$，导数一致有界。仍有同阶梯度界。

**高斯输运。** 令 $\gamma$ 是协方差 $C_H=H_j(c)^{-1}$ 的实高斯概率律。$C_H$ 和 $C_H^{1/2}$ 各行绝对和一致有界。事实上 $H_j(c)$ 的谱在固定正区间内，矩阵元有指数衰减。把逆和逆平方根写成 $I-\eta H_j(c)$ 的幂级数，$\eta$ 取小使这个矩阵的算子范数严格小于一。其 $k$ 次幂的矩阵元可同时用 $q^k$ 和 $K^k e^{-\nu'' d}$ 控制，$q<1$。按距离的充分小固定比例分割 $k$，即给两级数的指数衰减。

对延拓后的 $R$，归一密度 $u_0=e^{-R}/\int e^{-R}d\gamma$ 满足 $\|\nabla\log u_0\|_\infty\le C/P$。定义
$$
 u_s(y)=\int u_0(e^{-s}y+\sqrt{1-e^{-2s}}\,z)\,d\gamma(z),
        \qquad v_s=-C_H\nabla\log u_s .
$$
微分及高斯分部积分给连续性方程
$\partial_s(u_s\gamma)+\operatorname{div}(u_s\gamma v_s)=0$。显式积分给 $\|\nabla\log u_s\|_\infty\le C e^{-s}/P$，故 $\|v_s\|_\infty\le C'e^{-s}/P$。在每个固定有限维度，截断后的 $u_0$ 光滑、有界且有正下界，速度场在有限时间 Lipschitz。沿常微分方程输运 $u_0\gamma$ 得 $u_s\gamma$，令 $s\to\infty$ 得与 $\gamma$ 的耦合，最大坐标位移至多 $C'/P$。

若高斯向量各坐标在 $[-P/3,P/3]$ 内，则输运前的向量在 $\mathcal D_P$ 内，$P_*$ 可再增大。把高斯写成 $C_H^{1/2}$ 乘独立标准正态，利用行和界，该事件概率至少 $(1-Ce^{-c_2 P^2})^D$。故全实倾斜积分中 $\mathcal D_P$ 的质量分数至少如此。$\mathcal D_{P'}$ 的分数则至多为一，两个被积函数在各自窗内正是原值。取对数并用 $D\le5m_j$ 得 (5)。

## 消掉窗口的对数幂

先记录一个初等解析事实。双复单位盘内有界的全纯函数若在实半边长 $1/4$ 的中心方块上至多 $C e^{-cP^2}$，则在固定更小的同心复双盘也至多 $C'e^{-c'P^2}$。单变量时取 $m$ 次 Taylor 多项式，实区间余项 $O(4^{-m})$。把该多项式从实区间延拓到极小同心复盘，代价至多 $C(m+1)2^m$，由 Chebyshev 基展开立即得到。在 $m$ 为 $P^2$ 的充分小固定比例时仍是指数小。先对第一个变量、再对第二个变量应用即可。

将 $w$ 的盘按 $(2P)^{-3}$ 缩放，(4)–(5) 给出在固定更小的 $\zeta$ 盘内
$$
 \big|[w^2]\big(b_{P'}-b_P\big)\big|\le C P^6e^{-c_3P^2}.
$$
从 $P_*$ 倍增至目标 $P$，最后一步允许非整倍，故 $[w^2]b_P$ 在该 $\zeta$ 盘上有与 $P$ 无关的上界。常数项 $b_P(\zeta,0)$ 则与 $b_{\rm G}=(2m_j)^{-1}\log\det H_j(c)$ 相差至多 $Ce^{-c_4P^2}$。在实轴是上面的高斯窗口估计，在复盘内用同一解析事实，$b_{\rm G}$ 在小复盘内一致有界由零背景谱界和扰动范数直接得到。

最后取 $P=P_j$，$w=g_j$。由偶性与 (4)，高于二次的余项至多 $C g_j^4 P_j^{12}$。因 $P_j=K_0^2(-\log g_j)^8$，故
$$
          |b_{P_j}(\zeta,g_j)- b_{\rm G}(\zeta)|
              \le C(e^{-c_4P_j^2}+g_j^2+g_j^4P_j^{12})
              \le C' g_j^2 .
$$
在上述固定复 $\zeta$ 盘上用 Cauchy，最后按 $\zeta=L_j c$ 换算并乘 $m_j$，即得 (1)。迭代改变的是辅助积分的窗口，$W_{j-1}$ 在所有比较中均为同一份原数据。
