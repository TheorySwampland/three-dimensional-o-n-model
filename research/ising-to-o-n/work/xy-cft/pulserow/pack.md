# 多个正壁截面在同次取样中稀有

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的[任一方差单位磁聚点](../armmotion/subsequence.md)。固定实现它的格距列及自由超滤，各极限及正下界沿该超滤理解。用[两孔条件乘积](../armmotion/product.md)、[非负核实现](../fixed/bright.md)、[锁住细棱](../mask/wire.md)和[正壁的独立热步](double.md)。不要求伸缩不动性、W 或共形性。

## 结论

用 $N$ 表格距的倒数，$x$ 为时间。设 $\mathcal H\ne\mathcal K$。在同一张时间零面内任取 $m=2k$ 个有界开矩形 $Y_i$，各边平行于坐标轴，闭包互离。按格距取整，各片外邻一圈点为 $W_i$。取
$$
        s=\lfloor\epsilon N\rfloor,\qquad
        W=[-s,s]\times\bigcup_{i=1}^m W_i .
$$
$p$ 为只把 $W$ 硬钉在 $(1,0)$ 的原格律；$\Omega_i$ 为 $Y_i$ 矩形直筒的单位首向量，边壁在**全部**时间上钉正，截面用真角 Haar 概率表示。

则可选固定 $\epsilon>0$、指标集 $J\subset\{1,\ldots,m\}$、$|J|=k$，以及各自只读 $\{0\}\times Y_i$ 的事件 $H_i$，使
$$
  \boxed{\qquad
       \int_{H_i}\Omega_i^2\longrightarrow0\quad(i\in J),
        \qquad
             \liminf p\left(\bigcap_{i\in J}H_i\right)>0 .
        \qquad}                                                       \tag{1}
$$
高度和正下界都可以依赖几何及 $k$。这把[内外两片的同时稀有](annulus.md)推广到任意给定的总片数。这里允许只保留其中一半，且不需要在任一端再删弱。

## 同层的严格正荷配对

取[物理群](../comparison/symmetry.md) $G$ 的任意出现荷 $\alpha$，用 $P_\alpha$ 表相应空间投影。在任一正则小方片 $X$ 及紧邻外控制圈上，取[本圈正投影](../cofinal/rotate.md#同一枚正投影的两种坐标) $T_X$。在该孔与另一只远方孔给出的条件积
$$
                 q=p(dc)\,p_c^A(da)\,p_c^B(db)
$$
上，$P_\alpha$ 是指标 $1_{D_\alpha}$ 的乘法，$T_X$ 是逐 $(b,c)$ 投到严格正单位向量 $r_X(a,c)$ 的投影。此段 $p$ 用在条件积的记号中只指未钉壁的极限面律。对几乎处处 $(b,c)$ 有
$$
                        p_c^A(D_\alpha(\cdot,b,c))>0.               \tag{2}
$$
确实，取左侧为零处的指标乘子 $C$。由[两侧作用 (4)](../armmotion/product.md#两侧算子的作用)，$C$ 与 $\mathcal R(X)$ 对易。若 $V\in\mathcal R(X)_\alpha$，则
$$
                 VC\Omega=CV\Omega=CP_\alpha V\Omega=0 .
$$
$\bar\alpha$ 也出现。这是因为可在小片取非零 $\alpha$ 荷算子，它的伴随对分离真空作用非零。用[开片支撑 (5)](../armmotion/boost.md#用一只重叠开盒补入各荷)于 $\bar\alpha$，知这些 $V$ 的核之交为零。故 $C\Omega=0$；真空平方与 $q$ 有相同的 $(b,c)$ 边缘，遂有 (2)。

称非负物理向量 $\xi$ 在一荷上严格正，若其在角乘子代数的支撑恰为该荷投影。这一定义与选哪两只孔无关，因正锥为[同一个真实角正锥](../cofinal/polar.md#实正锥与乘法)，且乘子代数在两孔表示中为全部乘子。由 (2)，$T_X$ 把在任一出现荷上严格正的向量送到整个物理空间上的严格正向量。于是对任意两出现荷 $\alpha,\beta$，
$$
          T_X[\beta\bar\alpha]
                =\sum_\delta P_{\beta\bar\alpha\delta}T_X P_\delta
$$
把在 $\alpha$ 上严格正的向量送到在 $\beta$ 上严格正的向量。这里用[保正的 Fourier 分量](../fixed/fusion.md#可选保正的制备)，仍是同一控制片内的保正收缩。

选非平凡出现荷 $\chi$，各 $Y_i$ 内取小方片和对应 $T_i$，依次置
$$
                 A_{2j-1}=T_{2j-1}[\chi],\qquad
                 A_{2j}=T_{2j}[\bar\chi].
$$
真空在平凡荷上严格正。由上段轮流作用，
$$
     \langle\Omega,A_i\Omega\rangle=0,\qquad
     \boxed{\quad \langle\Omega,A_m\cdots A_1\Omega\rangle>0 .\quad}  \tag{3}
$$
各小片任选，控制圈留在各自矩形内即可。相同证明给任何闭合的出现荷序列。此处没有沿时间在不同切口之间留热间隙。

## 以公角平均保留正下界

每片中心另留一只三维小盒，$n_i=64h_i$ 与 $N$ 成固定比例，
$$
                 S_i=\partial Q_{n_i/2},\qquad I_i=Q_{n_i/8}
$$
相对于该中心取整，$S_i$ 在 $Y_i$ 的投影有严格内余量。将 (3) 中各算子的控制片取得更小。用[逐核非负实现 (1)](../fixed/bright.md#结论)在半宽 $h_i$ 内取连续有限秩非负核收缩 $\widetilde A_i$，在真空及 (3) 的各前缀向量上强实现 $A_i$。记[整数插入](../twoleg/slit.md#结论)为 $Z_i$。各切口支撑及其一格余量互离，故其同层乘积的插入即为相应 $Z_i$ 的乘积。对原全格律 $P$，
$$
                 P(Z_i)\to0,\qquad
                             \liminf P\left(\prod_i Z_i\right)>0 .
$$
取 $\ell_i=E_P[Z_i\mid S_i]$。记 $b_i$ 为单独删掉 $I_i$ 出边时相对 $P$ 的均值一密度，$\alpha_i=1/E_P[b_i\mid S_i]$。对任意指标子集 $L$ 置
$$
       w_L=\int_0^{2\pi}\prod_{i\in L}\ell_i(R_\theta S_i)
                                     \,\frac{d\theta}{2\pi},\qquad
       f_L=w_L\prod_{i\in L}\alpha_i .
$$
$R_\theta$ 同时转动全部自旋，各 $\alpha_i$ 旋转不变。按[单壁上盖 (2)](../twoleg/space.md#有界的壁读数)逐个使用，
$0\le f_L\le C_m$，与格距无关。

对 $M=\varnothing,W$，以 $P_M$ 表只钉 $M$ 时的律，$P_{I_L,M}$ 表再删去 $i\in L$ 的各 $I_i$ 出边后的律。由各 $S_i$ 的内侧给定边界值后条件独立，有
$$
       P_M(w_L)=P_M\left(\prod_{i\in L} b_i\right)P_{I_L,M}(f_L).
$$
第一因子有一致正上下界，按[分离费用 (2)](../twoleg/pillar.md#分离改动的费用)逐个插入。$M=\varnothing$ 时，$P(w_L)=P(\prod_{i\in L}Z_i)$，因为只用了一个公角。在删去 $I_L$ 出边的图上对 $f_L/C_m$ 用[细棱 (3)](../mask/wire.md#锁一批细棱)，取直线段为各矩形的边，读数为全部 $S_i$。各段的细邻域到这些表和内洞均有固定正余量，故其局部删弱版适用。$f_L$ 对公转不变，锁到一个自由角等于固定该角为正。对全体指标选一次充分小的固定 $\epsilon>0$，并对各单指标用上盖，换回未删内洞的图，即得
$$
     p(w_{\{i\}})\to0,\qquad
                    \liminf p(w_{\{1,\ldots,m\}})>0 .
$$

将 $\widetilde A_i$ 的输入输出一起旋转 $\theta$，其插入记作 $Z_i^\theta$。给定各壁仍是同一份旋转过的条件预测。对固定 $\theta$，
$0\le p(\prod_{i\in L}Z_i^\theta)\le1$，因 $W$ 关于时间对称，故这是单位向量与收缩的配对。

以上界一及单指标均值趋零，逐格可选同一个角使所有单指标配对趋零，全部同时插入仍有固定正下界。下记相应收缩为 $K_i$，$K=\bigotimes_i K_i$，未作用的所有角自动张量恒等。

## 一次读数的两端

按[双筒 (3)–(8)](double.md#墙的长度)截在足够大的自由侧壁横盒内，逐格使上述配对及中面全部 $Y_i$ 的边缘变差误差至多 $1/N$。记中面非负单位向量为 $B$，则
$$
            \langle B,K_i B\rangle\to0,\qquad
                 \liminf\langle B,K B\rangle>0 .                     \tag{4}
$$
$B^2$ 是有限封框后的中面角律。墙的横截面是固定有限条边的并，时间传递为 $\bigotimes_i T_i^{\rm cyl}\otimes T_{\rm out}$，各因子首值归一为一。固定一个 $i$，把其余因子全并入外部，即可直接使用双筒的推导。具体地，分离改动只用新增两批墙的直径与间隙比，(3)–(5) 的常数依赖这些矩形和 $\epsilon$。各矩形的[热回返及谱隙](../mask/pillar.md#在正侧壁下取热对角)同方片，去场后补到包住该片的方片给同一上界。故用独立热步把单片伸至首投影后有
$$
                      \langle\Omega_i,K_i\Omega_i\rangle\to0 .      \tag{5}
$$
这里并未要求将 (4) 的正下界保持到无限时间。

置 $a=\lfloor s/2\rfloor$。对每个 $i$ 在 $B$ 中保留 $a$ 步第 $i$ 筒热步，余下向量范数有界。用 $y_i$ 记该片真角，$\widehat y_i$ 记其它全部角。按[单片的 Cauchy 上盖](annulus.md#从条件亲和度取出环上事件)，可取
$$
       B(y_i,\widehat y_i)\le d_i(y_i)b_i'(\widehat y_i),
       \quad d_i(y_i)^2=(T_i^{\rm cyl})^{2a}(y_i,y_i),
       \quad \|d_i\|_2+\|b_i'\|_2\le C .
$$
取 $M_N\uparrow\infty$ 充分慢，使 (5) 乘 $M_N^2$ 后还趋零。取 $H_i=\{d_i>M_N\Omega_i\}$，则 $\int_{H_i}\Omega_i^2\le C^2/M_N^2$。

将 $\langle B,K B\rangle$ 看作两端角变量上的正测度，恒等因子只用一次角积分。对任何一个 $i$，该片两端都在 $H_i^c$ 上的质量至多为
$$
       M_N^2\langle\Omega_i,K_i\Omega_i\rangle
          \left\langle b_i',\Big(\bigotimes_{j\ne i}K_j\Big)b_i'
          \right\rangle\to0 .
$$
故舍去趋零质量后，每片至少有一端落入 $H_i$。总有一端至少 $k$ 片同时落入各自 $H_i$。只有有限多个选择，沿超滤固定一端及 $k$ 个指标 $J$ 后，这一部分质量仍有正下界。由 $\|K\|\le1$，它至多为
$\|\mathbf1_{\cap_{i\in J}H_i} B\|_2$。传回原格即得 (1)。
