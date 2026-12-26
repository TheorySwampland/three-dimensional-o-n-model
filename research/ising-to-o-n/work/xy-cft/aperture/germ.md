# 逐片向内平移与 Lipschitz 边界的共同记录

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，沿[单盒预测](cube.md)的任一磁场收敛列，极限为 $\Phi$。用 $\mathcal M$、$P_D$、$P_{R,D}$ 如[有隙多盒](local.md)，$K^u$ 为紧集 $K$ 的开 $u$ 邻域。下面不使用伸缩群或投影的形状导数。

设 $D$ 为有界 Lipschitz 开集或其闭包的开外部，$E=\overline D^c$，$K=\partial D$。允许有限多个分支。则
$$
 \boxed{\begin{aligned}
   \bigcap_{u>0}\mathcal M(D\cup K^u)&=\mathcal M(D),\\
   \mathcal J_K:=\bigcap_{u>0}\mathcal M(K^u)
        &=\mathcal M(D)\cap\mathcal M(E),\\
   \mathcal M(D)&\ \perp\!\!\!\perp\ \mathcal M(E)\mid\mathcal J_K .
 \end{aligned}}                                                     \tag{1}
$$
$\mathcal J_K$ 也等于任一侧趋于该边界的开薄层的记录之交。对任一固定有界连续磁柱及其原格实现，
$$
                    P_{R,D}F_R\longrightarrow P_DF
                              \quad\text{强于 }L^2 .               \tag{2}
$$
可允许格点集在 $o(1)$ 物理厚度的边缘内任意增减。特别 (1)–(2) 对所有半径的球和球外成立。这里没有给一般 Lipschitz 边界上[长方体的一阶速率](layer.md)。

## 条件绝对连续性

设 $C$ 有界，由固定有限个 Lipschitz 开集用有限次交、并得到。各基本集合允许取有界 Lipschitz 域的开外部。若 $A,B$ 为有正隙的开集，$A$ 有界，则
$$
           I(\mathcal M(A):\mathcal M(B)\mid\mathcal M(C))<\infty . \tag{3}
$$
允许 $C$ 伸入任一端。先说明原格真角界。用到[有已知真角的原格界 (5)](../twoleg/ramp.md#辅助报告与一次分隔)，只取空白底表。它允许把已知的真长方体并换成**边界包含于固定有限张有界 Lipschitz 图片**的区域，图的方向任意。常数只依赖图数及 Lipschitz 常数和固定几何。以下列出需要改变的两处。格点按中心是否落入该区域选取。

* 在[真角近区的普通桥](mesh.md#穿过中段的时间)中，离已读集合至多 $12w$ 又避开它的点，离某片图至多 $12w+2$。在任一半径 $l\ge w$ 的盒内，这些点可用 $C(l/w)^2$ 座半径 $w$ 盒覆盖。确实对每片图投到其参数平面，用步长为 $w$ 的小固定倍的网格，遇到盒的图片投影直径为 $O(l)$。取整只放大常数。于是[薄片漏斗 (8)](../separated/plate.md#一段漏斗)仍按维数二使用，[回避 (1)](mesh.md#几何与结论)保持。
* 在[贴边估计 (3)](../twoleg/ramp.md#两个不含指数极限的局部界)中，同一覆盖给半径 $O(R)$ 内已知区域的外 $l$ 层至多 $CR^2l$ 点，$1\le l\le R$。若再给 $N^c$ 个真盒，常数至多多付 $O(N^c)$。这给[贴边距离矩](../separated/raw-touch.md#记录与结论)中每个固定 $s<1$ 所需上界。

分隔证明中其它位置只把已知真角当成任意区域上的预置资料。挖去上述邻域后候选盒与它有正隙，局部信息密度矩不计该资料的点数。最细回推层给定分隔面上的真角后只在两侧各给局部资料，仍然分隔。因此[分隔 (4) 及真端界 (5)](../twoleg/ramp.md#辅助报告与一次分隔)照旧。对 $A$ 作固定数目的小盒覆盖并逐个用链式法则，前面已给的盒各加六片即可，得到给定上述 $C$ 原格真角后两端的统一信息界。此处先对有限位置的端点及预置表证明，允许截断远端。

## 先在合格的内逼近上传递

对每个基本开集 $G$，把它替换成 $G_q=\{x:\operatorname{dist}(x,G^c)>q\}$，$q>0$ 小。在同样的交、并位置使用这些内缩域，所得记为 $C_q$。则 $C_q\uparrow C$ 当 $q\downarrow0$，且 $C_q$ 到 $C_{q_0}^c$ 的距离至少为 $q-q_0$ 于 $q>q_0$。后一项由各基本距离函数及其有限次最大、最小仍为 $1$-Lipschitz 得到。$C_q$ 的边界仍可用一致有界张数和常数的 Lipschitz 图片覆盖。确实在基本开集的一个局部坐标中，若 $G$ 为 $x_3>f(x')$，内缩边界是
$$
        x_3=\sup_{|h|\le q}\big[f(x'+h)+\sqrt{q^2-|h|^2}\big].
$$
先缩小坐标邻域，则所有充分小 $q$ 均可用此式，右侧的 Lipschitz 常数至多为原常数。按紧性选有限片。交、并的边界仍在原各片之并中。

沿任意给定列再取一条公共子列。除可数个 $q$ 外，在此子列上对所有固定有界连续磁柱有
$$
           P_{R,C_q} F_R\longrightarrow P_{C_q}F
                                       \quad\text{强于 }L^2.        \tag{4}
$$
这是[单调宽度的传递 (7)–(10)](../twoleg/stationary.md#真角离报告有正距时)取空外白表。写清其量词。对每个有理 $q_0>0$，$q>q_0$ 时令 $A_R(q)$ 读 $C_q$，$B_R(q_0)$ 读 $C_{q_0}^c$ 的全部真角。关于 $q$ 的互信息非增，在正距的紧子区间有统一上界，按有理点取公共子列。由单调性，在全部相应极限连续点同时有
$$
      \lim_{q'\downarrow q}\limsup_R
        I(A_R(q):B_R(q_0)\mid A_R(q'))=0 .
$$
取 $q'>q$ 固定，有限座小立方体可盖住 $C_{q'}$ 且四倍放大仍在 $C_q$ 内。在它们上用[分段分隔](../twoleg/ramp.md#结论)，逐次给的已知真角只需此前的真立方体。由[私有白表替换](cube.md#把完整真角的信息放在本侧的白报告上)及固定精度报告紧性，给定 $A_R(q)$ 后远端磁柱的预测可用内部固定磁分箱逼近。每个固定外窗可选到足够靠近 $q$ 的有理 $q_0$，因为这些内缩集合由同一连续函数的严格上水平集给出。若存在函数值恰为 $q$ 的点在 $\overline C_q$ 之外，须另去掉这类 $q$。它们是局部极大值，仅有可数个不同数值，因为可在一个有理小球上取该函数的上确界实现每个这样的数值。由此及切窗得到 (4)，切窗只用边界的零体积。

对上述 $C_q$ 的原格条件互信息，先只取两端固定有限磁分箱，分点避开原子。由 (4) 传递分箱指示和乘积的条件平均，有限表熵连续有界，得到连续磁记录条件下的同一信息上界。常数对小 $q$ 一致。再沿合格的 $q\downarrow0$ 用递增事件域的鞅收敛，最后放开两端分箱，得到 (3)。存在一条公共子列已经足够证明 (3)，因为其结论只涉及固定的极限律。

## 给定重叠区后交换一次交与并

在一般标准 Borel 记录上，设 $\mathcal A,\mathcal B,\mathcal C$ 满足 $I(\mathcal A:\mathcal B\mid\mathcal C)<\infty$。若
$$
   \mathcal C\subseteq\mathcal U_n\subseteq\mathcal A\vee\mathcal C,
     \quad\mathcal U_n\downarrow,\qquad \mathcal V=\mathcal B\vee\mathcal C ,
$$
则模零集有
$$
       \bigcap_n(\mathcal U_n\vee\mathcal V)
                = \left(\bigcap_n\mathcal U_n\right)\vee\mathcal V .\tag{5}
$$
同样适用于两端先取子记录。取参考律 $Q$ 为原 $\mathcal C$ 边缘乘两端各自的条件律，即在给定 $\mathcal C$ 后独立。原律 $P$ 对 $Q$ 绝对连续，两端各同 $\mathcal C$ 的联合边缘没有改变。故 $\mathcal U_n$ 的完备化和这些事件域的交可在同一侧边缘上计算。在 $Q$ 下对 $f(\mathcal A,\mathcal C)g(\mathcal B,\mathcal C)$ 投影到 $\mathcal U_n\vee\mathcal V$，得到 $E_Q[f\mid\mathcal U_n]g$。由逆向鞅和有界乘积的稠密性，(5) 在参考律下成立。在原律中，左边事件逐层取未完备化的代表，再取上极限。它在每一层仍有未完备化代表且与原事件 $P$ 几乎处处一致。应用 $Q$ 下的结论及 $P\ll Q$ 即得 (5)。等价地可对 $dP/dQ$ 和带测试的密度用两次条件平均取比。

## 每次去掉一片

对任一紧集 $K_0\subseteq\partial D$，写
$$
                \mathcal G(K_0)=\bigcap_{u>0}\mathcal M(D\cup K_0^u),
                      \qquad \mathcal G(\varnothing)=\mathcal M(D).
$$
固定一个 Lipschitz 图坐标邻域，$D$ 在其中为图的上方。取中心 $p$ 和半径 $r>0$ 使 $B_{4r}(p)$ 留在此坐标邻域。令 $P=B_r(p)$，$K_1=K_0\setminus P$。要证
$$
                              \mathcal G(K_0)\subseteq\mathcal G(K_1).
                                                                    \tag{6}
$$
给定任意小 $t>0$，选有限个开球之并 $O$，$K_1\subset O\subset K_1^t$，$K_1$ 为空时取 $O$ 为空。写
$$
 \begin{aligned}
     W&=D\cup O,\qquad U=B_{3r}(p),\qquad V=\overline B_{2r}(p)^c,\\
     C&=W\cap U\cap V,\qquad V_*=W\cap V,\\
     U_n&=\big((D\cup K_0^{1/n})\cap U\big)\cup C .
 \end{aligned}
$$
对充分大的 $n$，$K_0^{1/n}\cap V\subset O$，故 $U_n\cap V_*=C$，$U_n\cup V_*\supset D\cup K_0^{1/n}$。特别有
$$
 \mathcal M(C)\subset\mathcal M(U_n)
       \subset\mathcal M(B_{9r/4}(p))\vee\mathcal M(C),
 \qquad
 \mathcal M(V_*)\subset
       \mathcal M(\overline B_{11r/4}(p)^c)\vee\mathcal M(C).
$$
后一端取 $\mathcal B=\mathcal M(V_*\cap\overline B_{11r/4}(p)^c)$ 即有 $\mathcal M(V_*)=\mathcal B\vee\mathcal M(C)$。这些包含用开覆盖上的单位分解。两端有固定正隙，$C$ 是 (3) 允许的集合，故用 (5) 得
$$
     \mathcal G(K_0)\subset
          \left(\bigcap_n\mathcal M(U_n)\right)\vee\mathcal M(V_*).
$$

将 $U_n$ 沿图坐标的竖直正方向平移 $a/n$，$a>2+\operatorname{Lip}(f)$。来自 $D\cap U$ 的点仍在 $D$，来自 $K_0^{1/n}\cap U$ 的点已经进入 $D$，$C$ 中其余点则落在 $K_1^{2t}$。故对 $\bigcap_n\mathcal M(U_n)$ 的任一二阶变量，其上述平移均属于 $\mathcal M(D\cup K_1^{2t})$。极限场有平移不变性，且平移在二阶强连续，由光滑磁窗的二阶连续及柱函数稠密即可。因此原变量亦属于此事件域。$V_*$ 已在该域内，令 $t\downarrow0$ 即证 (6)。这一步没有把相接的图片直接当作独立记录。

用有限个这样的 $P$ 盖住整张紧边界，反复用 (6) 得 (1) 首式。对 $E$ 同样处理。结合[开区分隔 (4)](local.md#开集分隔)，两端测试在足够薄的双侧开层条件下独立。逆向鞅、首式及共同事件的条件方差给 (1) 其余部分，单侧开层同[长方体的边界](local.md#两侧磁记录之交)处理。

## 强投影

在 (4) 的合格几何中，用内缩 $D_q$ 及外张 $D^q=\{x:\operatorname{dist}(x,\overline D)<q\}$。两族均嵌套、边界零体积，任意两个不同参数有正隙，故同一单调证明给出两族的 (4)。开外部时，远端是有界的，覆盖本侧时只覆盖一条完整分隔层即可，如[单盒证明](cube.md#把完整真角的信息放在本侧的白报告上)。这里实际只需两族各一列合格的 $q\downarrow0$。内缩投影在连续律下强收敛至 $P_D$，外张投影由 (1) 首式也强收敛至 $P_D$。带舍入误差的原格投影夹在两者的原格投影之间。由嵌套投影的勾股式先送 $R$ 再送 $q$，即得 (2)。上述论证可从任意子列开始，故最终不需再取子列。

证法只对存在有限张局部单侧图覆盖的真实边界作剥离。未得任意相触开集并的同一结论，也没有把边界记录认成线性磁迹。
