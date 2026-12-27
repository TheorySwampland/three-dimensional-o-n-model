# 开区、光面切口与抛物线

研究推导，待复核。取[物理局域网](../flat/rotation.md) $\mathcal F$，$\mathcal R$ 为同一网在水平面上的赋值，$p$ 为活动磁空间投影，$c$ 表向磁空间的单次压缩。另用一项原格熵输入

* **L**。在[真实整面](layer.md)取格胞平移、方向平均的量子读数，具有原单元[几何费用 (11)](../../../ising-to-o-n/work/xy-cft/selection/bootstrap.md#闭口与局部求和)及紧接该式的推论。特别 $V_j=O(1)$，$B_0(r)\lesssim r^{-2}$ 于 $r\ge1$，固定角、固定比例的局部费用有界。

以下追踪这一输入在两种光面论证中的使用。坐标约定随各原文，切口相反两侧同时改坐标。前半的物理开口只需连续次二次增长剖面。为从圆盘四角读出轴上界，后半另要正二次首项的切口。

## 开区里的有限矩阵

真空为纯向量。每个有限格距上单点熵有共同上界。确实给定余面 $z$，单点平方根波函数是归一化的
$$
        e^{B(x,z)/2}\int e^{x^{\mathsf T}D_0 v}\,d\lambda_z(v).
$$
$B$ 只留本点水平边，$\lambda_z$ 可取一份概率。由[两侧导数公式](plate.md#插入和横向板)固定参考 $x_0$，在一侧条件律上用 $e^{-x_0^{\mathsf T}D_0 v}$ 加权归一即得。归一因子上下有界。截到次数 $k$ 的球面多项式，余项一致为 $O(C^k/k!)$，秩 $O((1+k)^N)$。混合所有 $z$ 后约化密度对这一投影的漏质量仍有相同的平方界，按次数分块去相干即给熵上界。故有限表上的熵链式、纯化、强次可加性和[单根增量](../../../ising-to-o-n/work/xy-cft/modular/column.md#量和界)都可用。连续格胞移动时根的进出顺序仍只读格点位置。

物理空间上，[开区中的共同有限输出](../../../ising-to-o-n/work/xy-cft/pulserow/physical.md#开区中的共同有限输出)成立。所需能带映射 $A\mapsto1_{[0,M]}(H)A\Omega$ 的核范数上盖为 $C\exp(C(1+M^{2/3}))$。用[正距共同核分解](rank.md#有限能量和信息)在稍大的有界矩形作，令远端算子为一，再在有限能量空间用[单次压缩到单位球](../../../ising-to-o-n/work/xy-cft/modular/transport.md#从单次压缩到单位球)，限制到真空生成部分。时空紧内区可由一个更大矩形的发展覆盖，时间平移有正余量，局域性由[实际整圆盘传播](../flat/rotation.md#整个圆盘外部与水平开集)。故在任意开集可用原文的共同有限矩阵逼近，包含其有限联合测试。由此[条件信息的矩阵读法](../../../ising-to-o-n/work/xy-cft/fixed/matrix.md)、[补部不等式](../../../ising-to-o-n/work/xy-cft/pulserow/complement.md)及[开口的严格性](../../../ising-to-o-n/work/xy-cft/pulserow/strict.md)适用。以上未用 L。

## 直边开口

在原单元[薄口 (1)](../../../ising-to-o-n/work/xy-cft/armmotion/window.md#一次给定任意远区)的矩形 $Q$ 取下半 $D$、上半 $K$ 和贴中线的 $2r\times d$ 薄片 $E$，$d\le r/4$。纯化为全部余面 $Z$。把 $E$ 扩到三角形，正反序各扫一次，所得条件熵差在每个活动根用[局部截角式](../../../ising-to-o-n/work/xy-cft/secant/corner.md#局部式)。三角形入边为分段仿射，端部及有共同顶点的两次反读按同一格胞平移取样，故根上的角平均就是 L 所用的旋转平均。得到
$$
           \langle I(E:Z\mid D)\rangle\le C d/r .
$$
在每个格距选一次放置，允许随尺度变，取超滤极限的转角。按[物理薄口 (1)](../../../ising-to-o-n/work/xy-cft/pulserow/physical.md)，正项用严格内区的酉及其伴随强实现，负项用全部单次压缩的外上盖。由同一物理网的正旋转作用可转回原朝向。因此以 $R^+(B)=\mathcal R((\bar B)^c)'$ 记
$$
           c_{\rm inc}(R^+(D),R^+(K)';\mathcal R(E))\le C d/r.        \tag{1}
$$
这里 $c_{\rm inc}$ 表固定外侧有限输出对包含两端的互信息增量上确界。有限输出共同实现及大外部纯化均由上节与[真面支撑](../flat/germ.md#完整补部和任意边界)保证。

结合直缝删除、楔模群和对偶，(1) 给[平面开口及其光面极限](../../../ising-to-o-n/work/xy-cft/pulserow/notch.md)。应用时把固定开口放入越来越长薄片，$d$ 固定，$r$ 增大，(1) 的右端趋零，再由补部严格性判等。由[一次正抛物线搬动](../../../ising-to-o-n/work/xy-cft/pulserow/profile.md)先在有界剖面上相加，再由二次夹逼对任意连续 $f=o(1+x^2)$ 得
$$
             \mathcal F(\Gamma_+(f))'=\mathcal F(\Gamma_-(f)).
                                                                    \tag{2}
$$
此处只用有序光切口上的半侧模包含和实际 Lorentz 协变，不能把共形磁网的圆盘模作用用作输入。[有界片之间的分裂和厚环](../../../ising-to-o-n/work/xy-cft/pulserow/annular.md)同样成立，因为真空生成空间的[零能唯一性](../flat/label.md#两种压缩)、有余量的对偶、上述核性与直缝删除已齐。

## 连通开区的磁压缩

在磁空间记 $M$ 为原磁网，$\widehat M(C)$ 为包含紧凸底 $C$ 的诸楔磁代数之交。用[连通开集](../../../ising-to-o-n/work/xy-cft/pulserow/join.md#连通开集)取由紧内双锥外楔交生成的磁外网 $\mathcal N$。则
$$
    M(O)\subset \mathcal N(O)=c(\mathcal F(O))
                    \quad(O\text{ 连通开，非空}).                    \tag{3}
$$
在楔上三者相同。这里用[有限孔紧群](../flat/label.md#两孔至四孔)和[真正的推进](../flat/rotation.md#紧群与真正的推进)。在任一共同小开盒 $L$ 上，群实现酉与 $L$ 生成的代数含 $p$，群平均给压缩乘法。对包含 $L$ 的区域，先取不动部分再限制到磁空间。相应地[紧凸片提升](../../../ising-to-o-n/work/xy-cft/pulserow/convex.md#每个方向的同一提升)用补区压缩及 Gram 矩阵构造算子，紧集对偶只需稍增厚的版本。反方向用[共同小盒插入](../../../ising-to-o-n/work/xy-cft/fixed/lift.md#连通开区的单次压缩)，在开交处逐次插入 $p$，路径连通允许把有限个双锥补成逐次有开交的有限族。此法不把两个相离区域的乘积压缩拆开。特别 (3) 给实闭空间的包含，在连通开集上可把自伴元素的提升再取自伴部。

## 正二次首项

这一步先在磁外网上做。磁网强局域、楔模群几何，原单元[凸切口](../../../ising-to-o-n/work/xy-cft/action/convex.md)、[分片线性剖面的可加性](../../../ising-to-o-n/work/xy-cft/action/horizon.md)及[共同谱的二阶矩](../../../ising-to-o-n/work/xy-cft/action/moment.md)由此取得。其有序切口只从仿射剖面的楔开始，磁准备所用的能带、实空间和谱锥见[磁重构](orbit.md#对角反射至全部空间旋转)及[整层](layer.md#谱和连续场)。按原文记 $U_f(s)=e^{-is\widehat P_f}$，$\widehat P_f=\int f(y)\,d\mu(y)$，共同谱上 $\int(1+y^2)d\mu<\infty$。这时已知的是**所有相切楔的交**的生成元。

从交到真实截锥，用原单元[近光切分](../../../ising-to-o-n/work/xy-cft/selection/chart.md)、[有界剖面](../../../ising-to-o-n/work/xy-cft/fixed/fold.md)及[切圆盘比较](../../../ising-to-o-n/work/xy-cft/aperture/quadratic.md)。列出格点依赖。

1. 对固定有限折线试验和共同格胞放置，在同时改动的前沿以宽 $c_i/N$ 的框分片。两次扫掠从同一根删点，用包含关系、根的强次可加性和 L，框内未乘速度的积分至多常数除以框的格宽。纵速度为 $m f(Ny)/N^2$，其中整图倍率 $m=N r_j$，费用 $O_f(1/N)$。共同方向的另外两种试验分别在倾斜前沿和矩形，按该文 (2)、(3) 作，所用的单点上界、固定比例角和阶梯费用仍是 L。折点数在这次极限固定。故对可数试验可在同一磁实现列的两层极限中取同一方向。$N$ 固定先送 $j$，磁律成为 $S_{\log N}P$，以同一磁场改格距的自然酉作近光推进。
2. 对每个方向，磁双锥强实现及反楔的测试由[整圆盘速度](../flat/rotation.md#整个圆盘外部与水平开集)提供。在[切圆盘的前缘改动](../../../ising-to-o-n/work/xy-cft/aperture/cap.md)和[有界外框的约化](../../../ising-to-o-n/work/xy-cft/fixed/reduction.md)所需的内外夹逼用 (3)，左、右准备可选在固定紧内小双锥及反楔。真空循环，故无端点谱质量。由[四模压缩](../../../ising-to-o-n/work/xy-cft/equality/compression.md)传递四份真实切分的模酉关系，先保留有限框两酉乘积的磁矩阵元，在送框至无穷后才用约化。有限格距的纯化与有界测试均按完整球面。
3. 在 $u=x+t,v=x-t$ 的正侧写 $W_h$ 如[原定义](../../../ising-to-o-n/work/xy-cft/aperture/quadratic.md#结论)，$V_h(s)=\Delta_{\mathcal N(W_h)}^{-is/(2\pi)}$。前两步给有界剖面公式及
$$
                 V_{h+g}(s)V_h(-s)=U_g(1-e^{-s})
$$
   对远处等于 $q(y)=y^2/d$ 的非负 $h$ 和紧支非负改动 $g$ 成立。对 $q$ 取 $g_m=\chi_m q,\ h_m=q-g_m$，支撑送至无穷。用同一磁网光带的生成、模群强收敛和二阶矩，得到
$$
             \mathcal N(W_q)=\bigcap_{\ell\le q,\ \ell\ \mathrm{仿射}}
                                           M(W_\ell).
$$
   这个极限和再推广到所有连续二次增长剖面的步骤只使用上述共同谱和光面群。

最后在**物理网**上用[光面对偶提升](../../../ising-to-o-n/work/xy-cft/fixed/lift.md#光面的物理对偶)。共同小盒提供真空循环，反侧有共同小盒提供分离，故不动部分限制忠实，包含及交能够从磁外网提升。于是纯正二次剖面也有物理对偶，实际物理截锥可用于[常剖面的一阶矩](../../../ising-to-o-n/work/xy-cft/armmotion/moment.md#真实局部向量)和[两次换盘](../../../ising-to-o-n/work/xy-cft/fixed/height.md)。所用两批结论中，(2) 已够构造严格速度运动管，本节才为后续的角上界使用。
