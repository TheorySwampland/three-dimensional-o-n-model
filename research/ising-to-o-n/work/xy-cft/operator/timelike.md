# 一张类时平面的磁迹生成镜面对称的局部观测

**伸缩不动场上的推导，待复核。** 取三维临界自由 XY 的任一伸缩不动磁聚点。沿用[物理共形网](../fixed/group.md)的真空空间 $\mathcal K$、磁空间 $\mathcal H$、物理网 $\mathcal F$ 和[紧交换群](../comparison/symmetry.md) $G$。在 Minkowski 坐标 $(t,y,z)$ 取类时平面 $L=\{z=0\}$，$\vartheta$ 为 $z\mapsto-z$ 的空间反射及其物理酉。固定 $1<q<1/\Delta$。

## 结论

在 $L$ 上可以取磁场的实时间限制 $\phi_L^a(f)$，其中 $a=1,2$，$f$ 为实紧支 $q$ 阶 Gevrey 窗。先在 $\mathcal H$ 取自伴算子，再把其谱投影局部提升至 $\mathcal K$。取开区 $I\subset L$，用这些支在 $I$ 中的场的指数酉生成 $\mathcal A_L(I)$。若 $B$ 为水平开盘的发展双锥，盘心在 $L$，则
$$
          \boxed{\quad \mathcal A_L(B\cap L)
                    =\mathcal F(B)^{\langle G,\vartheta\rangle} .
                        \quad}                                      \tag{1}
$$
在右边取真空表示的全体物理局部算子中，同时在 $G$ 和 $\vartheta$ 下不动的部分。限制在磁空间上即为 $\vartheta$ 不动的磁局部代数。

令 $\mathcal D$ 为完整等时磁角乘子的极大交换代数。全局有
$$
 \boxed{\quad
      \mathcal A_L(L)'=\operatorname{vN}(G,\vartheta),\qquad
      \mathcal D\cap\mathcal A_L(L)'=\operatorname{vN}(G).
             \quad}                                                 \tag{2}
$$
若 $L_1,L_2$ 为法向不平行的两张这样的类时平面，则
$$
             (\mathcal A_{L_1}(L_1)\vee\mathcal A_{L_2}(L_2))'
                       =\operatorname{vN}(G).                       \tag{3}
$$
下面给出算子及表示上的说明。这里的类时限制通过正能量和图域收敛构造。

## 实时间限制

取实光滑 Gevrey 近似恒等核 $\rho_\epsilon$，支在 $|z|<\epsilon$，总质量一，非负。令 $f_\epsilon(t,y,z)=f(t,y)\rho_\epsilon(z)$。在磁空间按[正热步的单点能量块 (3)–(5)](../modular/local.md#两端留白)定义极限。具体地，固定有限能量带后 $\phi^a(0,y,z)$ 的左右压缩有界，且按空间平移强连续。在两个单位能量带 $P_i,P_j$ 之间，对时间作分部积分得到
$$
     \|P_i\phi^a(f_\epsilon)P_j\|
                    \le C(1+i+j)^\Delta e^{-c|i-j|^{1/q}},
$$
因为这里只用时间导数的一阶积分范数，常数对 $\epsilon$ 一致。每个带上强极限由单点能量块的强连续性给出。求和得在有限能量向量上的强收敛，在任何固定阶能量图范数下也成立。

对任意固定有限个窗口及任意有限能量向量，沿能量带路径的[联合整向量估计](../modular/local.md#联合整向量)给 $m$ 重词范数至多 $C_\xi C^m(m!)^{q\Delta}$，并能逐槽送 $\epsilon\downarrow0$。故极限实场在共同光滑能量域本质自伴。有限个 $e^{iu\phi_L^a(f)}$ 的乘积是对应厚度 $\epsilon$ 的酉积的强极限，先在有限能量向量上用整级数，再以酉性放开向量。

若 $\operatorname{supp} f\subset B\cap L$，近似算子在磁代数 $M(B)$ 中，所以极限也在其中。由[连通开区上的忠实限制](../fixed/lift.md#连通开区的单次压缩)，可取到 $\mathcal F(B)^G$ 中唯一的局部提升。各大盘相容，可一开始就用偶核 $\rho_\epsilon$，所以在 $\vartheta$ 下不动。在相邻点间加入正热步时，所得核正是原磁欧氏点词在该平面的限制，由带上复原和热间距上的有界收敛即得。

## 循环子空间和盘模群

$\mathcal A_L(B\cap L)\Omega$ 的闭包为 $\mathcal H^\vartheta$。确实任一非空开片内的真空词可以用指数的有限差商取得。正交于它们的向量也正交于整个平面的词。按[局部词的平移延拓](../pairsector/neutral.md#应力词空间)，在两维平面上用逐槽平移的正谱解析性即可，因三维前向谱投影到 $(p_t,p_y)$ 后仍在前锥内，且上述能带估计给出相同的图域控制。

把有序实时间边值推到严格正欧氏时间。按[半空间到球图](../fixed/cayley.md#映射)，这个截面仍过球心，互离且时间互异的点词张成平面磁词的径向闭包，位置重合的时间值用分离核连续性取极限。由[全部法反射偶态 (1)](fold.md#平面磁词张成整个法反射偶的径向空间)，该闭包就是 $\mathcal H^\vartheta$，证明了循环性。

$\mathcal A_L(B\cap L)$ 在 $\mathcal F(B)$ 的模群下不变。由[盘模的几何作用](../fixed/group.md#全部物理荷上的盘模量)及其[磁空间限制](../fixed/inversion.md#磁层与完整模共轭)，只须在磁空间验证，与 $\vartheta$ 对易的盘模变换 $g$ 将上述限制场按标量律搬动。对每个固定模参数，$g$ 在 $B$ 中光滑解析，保持 $B\cap L$，磁场有局部标量变换律。将原场的三维密度 $f_\epsilon$ 作相应推前，所得测试是随 $g$ 的正长度倍率加权的像，极限分布为
$$
                 g_*(\lambda_g^\Delta f\,dt\,dy)
$$
在 $L$ 上的测度，$\lambda_g$ 是局部长度倍率。

说明这种非乘积近似并不改变极限。在变换后支撑附近，逆变换的法坐标写成 $z b(t,y,z)$，$b$ 解析、绝对值远离零。推前的密度为固定 Gevrey 因子乘 $\epsilon^{-1}\rho(z b(t,y,z)/\epsilon)$，只在 $|z|\le C\epsilon$ 处有值。对时间作 $m$ 次微分，积分范数为 $C^{m+1}(m!)^q$ 以内，因复合函数内的 $z/\epsilon$ 一致有界，解析函数的各阶导数除以阶乘后只按固定幂增长。故上段的能带上界仍成立，带间强极限由坐标连续性和测度推前给出。用同一整级数，推前后的指数恰是相应的限制场指数。故模不变性成立。

按[模不变子代数的真空期望](../hitting/separate.md#先在一只盘及其整个外部取期望)，到 $\mathcal A_L(B\cap L)$ 的保真空期望在真空上由 $\mathcal H^\vartheta$ 投影实现。对 $\mathcal F(B)^{\langle G,\vartheta\rangle}$ 的元素，其真空像已经在这里，故由物理盘的真空分离等于其期望像。这证明 (1)。

## 取遍居中的盘

由[反射对紧群的作用](../hitting/collar.md#对称与几何变换)，$\vartheta g\vartheta=g^{-1}$ 对全部 $g\in G$ 成立。生成的群为紧群。中心在 $L$ 的一列扩大水平盘已穷尽所有局域物理代数。按[全网不动元的交换子](../pairsector/internal.md#第一色与应力)，在有界局部元上先作紧群平均，再用全网不可约性和平均正规性，(1) 给出 (2) 第一项。

$G$ 与 $\vartheta$ 都同实时间平移对易，故[保时间的乘子 (1)](../fixed/part.md#哪些乘子能保持物理时间)给出 (2) 的第二项。

在紧群特征标空间 $\mathcal K_\chi$ 上，$\operatorname{vN}(G,\vartheta_i)$ 的任一元只按
$$
                      \alpha_\chi 1+\beta_\chi \vartheta_i
$$
作用到整个 $\mathcal K$，目标分量只在 $\chi$ 和 $\bar\chi$。这由反射取逆及有限维线性包在弱算子拓扑中闭得出。若两张平面法向不平行，$1,\vartheta_1,\vartheta_2$ 在任一非零 $\mathcal K_\chi$ 上线性无关。取空间平移动量支在一只小开球中的非零向量，使该球及其两张反射像两两正离。这样的球存在，因为给定两张反射的动量矩阵，三份像相同两份的例外仅在有限条直线上。$\mathcal K_\chi$ 对保定向物理共形群不变，故其中有非零空间动量时，可旋转其谱支撑至允许方向。若整个空间的空间动量恒零，由推进给时间动量也恒零，依[物理真空唯一性](../modular/reset.md#真空生成的部分)只能在真空线上。非平凡 $\chi$ 不含真空，平凡 $\chi$ 则本来就有非零磁场动量。于是三枚算子在所取向量上给出两两正交的非零向量。两个全局对易子相交后必须在每个 $\mathcal K_\chi$ 上为标量，正是 $\operatorname{vN}(G)$。得 (3)。

(1)–(3) 都允许 $G$ 非平凡。特别是两张相交的类时平面在完整物理空间上的共同对易子是否只有标量，仍取决于磁空间是否为全空间。
