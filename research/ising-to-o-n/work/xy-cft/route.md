# 磁场全格距收敛与共形协变的证明路线

固定三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。选择一个非零实测试窗，以其第一分量方差为一确定场的单位。目标 **W** 是这个场有非零的全格距弱极限，目标 **C** 是同一极限的全部分离磁核按同一维数共形协变。两项均待证明。以下箭头中，实线表示已有推导或引用的推论，虚线表示仍缺输入。原格研究推导待复核。结论、假设及其它路线见[依赖清单](result.md)。

~~~mermaid
flowchart TD
    A["固定自由态与探针单位"] --> B["非高斯子列与紧轨道"]
    A --> D["原格平面角势估计"]
    D -. "完整条带的下界与压强" .-> E["可用于选择的斜率下界"]
    E -. "平静时的轴窗上界" .-> F["严格单调量与不动场的共形性"]
    F -. "同场端点与局部访问" .-> G["全列选择的全部输入"]
    B --> G
    G --> W["W"]
    W --> J["伸缩律、严格维数与正单位分类"]
    W --> L["齐次场磁化的双向尺度界"]
    L --> Y["同一自由环的短路时间检验"]
    Y -. "某个正阈值下质量有界" .-> H["柱曲率界 H"]
    Y -. "阈值下降时质量趋零" .-> U
    H -. "离开端窗后仍有足够时间" .-> M["单根比较"]
    J --> K["两项输入同时成立"]
    M --> K
    H --> K
    K --> U["固定剂量正场检验 U"]
    U --> S["给定 W 的单盒恢复与多段分隔"]
    S -. "第一轮得分的有号配对" .-> C["C"]
    S -. "三扇区上构造原函数" .-> C
    J -. "两种实际前缀的双根衰减" .-> C
    J -. "局部高能检验或弱交换子界" .-> R["消去整锥的模谱偏移"]
    R --> C
    J --> T["格距、单位与共形目标全部满足"]
    C --> T
    G --> C
~~~

图的下半部始终保留 W。上半部要在尚有多个聚点时工作。特别是向上半部借用分隔结论时，须沿同一份候选场的实现列重新给出所需尺度和误差。若证明了每个候选场都共形，还需控制从一个候选场到另一个候选场的访问。

## 从 Ising 取出可共用的步骤

| 要传递的结论 | Ising 的证明 | XY 中可用的部分与限制 |
|---|---|---|
| 从一份伸缩场到共形核 | [条件共形](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)使用伸缩子列和分离矩表示。[局部替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundReduction.lean#L26)后，移心消去相似运动，再对镜奇余项求和 | [分区单色](gradient/color.md)可只用 W 给出求和端。逐个有号背景的二点比较有[反例](../ising-ii/background.md)。[真角分隔](transmission/ramp.md)只给已读完整保护带下的平均估计 |
| 从平面取等到固定场 | [平面端点](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEndpoint.lean#L28)同时传递固定性和物理试验的端点比较。[取等识别](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularFixed.lean#L62)还传递平面网上的饱和 | [有限割线与零角](secant/limit.md)及[局部压强选角](selection/transport.md)可在原格上做。斜率小、磁场伸缩不变和同场的角势值相同是三个不同的结论 |
| 从等式族到一份场律 | [全列选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)在实际尺度步上控制每个子族 | [紧轨道选择](isolation/passage.md)只需每个完美子族有一处开片，任何一次晚期访问的极限与该子族相交至多可数。[局部配对](relative/README.md)给一种实现，仍缺真实尺度步及其配对 |

## 平面路线上的取等

[快速缩角](selection/disk.md)允许沿格距选择开角，弧长趋于无穷而弧高小于一格。在原格上须证明固定臂长的割线下极限及圆盘余项的共终上界。后者只需在[无界多只周期立方体](cofinal/README.md)上给出一个方向的零绕数概率下界。从[两条八段路径](fixed/pulse.md)到[固定横宽的长词](armmotion/growth.md)，目标是把平静时的熵预算换成同一轴窗的两种上界。

* 对整段平静集中的每个非白场，验[一次空间角读数](fixed/axis.md#只读时间轴的试验)的单侧下极限。由此得到沿伸缩严格增加的量，例外只有纯白和无接触的幂二点。
* 对无接触幂二点的场，在 $1<2\Delta<3$ 时还验[同一向量的全词上界](fixed/word.md#结论)。这给出场律伸缩和分离矩共形。下端 $2\Delta=1$ 已由调和性处理。

两项检验尚缺。[全列选择](fixed/order.md)允许平静段内存在单向过渡。另两项输入只在伸缩不动场上检验，即[同场端点差](selection/endpoint.md)和[局部访问](isolation/passage.md)。其中端点差要用实际随动角，直接改用固定开角还需证明两者的联系。

两项可以合为[一枚固定的复热准备](fixed/quarter.md)。记 $H'$ 为时间能量，取 $x=(1+e^{i\pi/4}H')^{-3/2}\phi^1(0)\Omega$。在每一整段平静场上，用开过去锥内的自伴磁词真空向量作实图试验。若其分数次积分 $B_{E_-}(x)\ge\|x\|^2$，即得同一个严格单调量和高阶取等。该页给出原格热隙及有限 Gram 表的极限次序。尚缺从平静的角费用推出这一个实数的下界。

[相反折点](selection/straight.md)与[转动远翼](selection/shift.md)已给每段原格前缀的[小角正幂上界](selection/power.md)，按实际周期压强费用计。在压强前缀均值下极限有限的分支，平均条带率与有限割线极限之差还剩[方环闭口条件信息的增长率](secant/sector.md)。[周期面精确纯化](secant/transfer.md)已控制占满整面的四条带，还不能去掉内孔和外区。由平均到全部时间窗另须排除局部起伏。

## 两个无需再建的终点

* 一旦 W 成立，[全列推论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Result.lean#L23)给所有确定性正标量单位下的非零子列分类、伸缩律及非高斯重构。[碰撞定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Collision/Result.lean#L18)又给 $1/2<\Delta<3/4$。纯幂单位的绝对振幅仍可受慢变因子影响。
* 若能直接跨格距比较，[局部首零点](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Result.lean#L19)已给 W 的充要条件。[单球反演检验](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Ball/Result.lean#L50)可同时给出两个目标。两格距须能独立送到零。

## 只用极限场的另一条路线

在 W 下，[外楔交的正半径](modular/pencil.md)给出与质量有关的闭二次形式。以半径对数的 Fourier 频率 $\tau$ 表示，它是
$$
        A_\tau[w]=\tau^2\|w\|^2+\tau B[w]+C[w]\ge0 .
$$
本节的 $C$ 只是常数项。[两个充分条件](modulus/criterion.md)分别能推出全阶磁矩共形。其一是 $\lvert B[w]\rvert\le K\|w\|^2$，其二是 $B,C$ 有符合[共同域约定](modulus/gamma.md)的强交换自伴实现。目前只有 $\lvert B[w]\rvert\le 2\|w\|\sqrt{C[w]}$ 和[保持形状的形式交换](modular/shape.md)。这条路线不经过正场比较。

[光向复制](copy/README.md)允许把第一条换成一片光面形状上的高能检验。只在一组有内点的形状读数附近，限 $\|w\|=1$、$C[w]\le T^2$，证明 $\sup\lvert B[w]\rvert=o(T)$ 沿一列 $T\to\infty$ 成立即可。

第二条可以显著放宽。取 $b=B/2$，只须在 $C$ 的有界谱段上有统一的 $K_1<\infty$ 使
$$
     \lvert i\{b(w,Cw)-b(Cw,w)\}\rvert
                  \le (3-2\Delta)C[w]+K_1\|w\|^2 .
$$
[弱交换子](weakform/operator.md)给自伴实现。[向外传播](copy/bottom.md)将正振子 $K_*=\mathsf M^2/4+R^2$ 的低谱压到局部零能解。这里 $\mathsf M$ 是物理质量，$R$ 是外楔交半径。由[一枚磁点上读不到低于 $\Delta-1/2$ 的谱](copy/oscillator.md)即可得共形。此链只用 W 和上式，尚缺上式。

还可只验[一个方向的光面二阶差](copy/curvature.md)。以 $H'=P_u$ 为另一光向平移，$Q=P_{y^2}$ 是外楔交给出的二次矩。在[任一非空光面小盒](weakform/curvature.md)中取单位测试向量 $\xi\in\operatorname{Dom}(H')^2$，令
$$
    r(E)=\inf_{E<H'[\xi]<2E}
       \frac{Q[H'\xi]-\Re\langle(H')^2\xi,Q\xi\rangle}{H'[\xi]}.
$$
若 $\limsup_{E\to\infty}r(E)\ge\Delta-1/2$，则[局部零能方程](copy/harmonic.md)也给同一无低谱结论。光面精确速度给的是交换 $Q,H'$ 后的二阶差。反向下界还没有。

## 正场比较的同一困难

设 W 成立。取 $a_s^2=G_\infty(0,se_1)$，$b_s^2$ 为同距的真二荷点积，$h_s=1/(s^3a_s)$。[两类接合的方差](surplus/response.md)与[横向二荷的行和](pulse/bound.md)给出了[齐次磁化](surplus/selection.md)的双向估计
$$
           E_{h_s}\cos\theta_0\asymp a_s,\qquad
           E_{h_s}\cos 2\theta_0\asymp b_s .
$$
这里尚未取得硬端的柱曲率界 H。已能用这一步控制[整层磁窗](column/plane.md)及[体窗与面窗的强场压强](comparison/source.md)。

在 W 下，U 是[有限自由环](winding/replace.md)的中间纵场在固定剂量上能把两硬端混合压强压到任意小。U 已蕴含 H。用[同一自由环上的未归一贯穿路](column/clock.md)，令 $E(t)$ 为中环实际时间不超过 $t s^3 b_s$ 的质量，先取两端硬化的上极限，再取半径的上极限。则
$$
     \mathrm H\iff (\exists t>0)\ E(t)<\infty,\qquad
     \mathrm U\iff E(0+)=0 .
$$
这是由于无界柱曲率纪录 $T$ 迫使总质量至少为 $c T$，而以 $s^3 b_s$ 为单位的时间一阶矩仅为 $O_\epsilon(T^{D_2/3+\epsilon})$。另可直接控制[一枚带场根](column/annulus.md)，用到内硬端的横向核与到中间体窗的横向核作比较。这里没有先假设 H。

若已有 H，下列检验也都与 U 等价，任选其一即可。

* [单根](screening/single.md)要求完整 $Q_{4s}$ 外任意删弱，对 $x\notin Q_{3s}$，
  $$
      m_{Q_s}(x)\le C\,G(x,F_s)/a_s,\qquad
      F_s=\operatorname{unif}(Q_{3s}),\qquad a_s^2=G_\infty(0,se_1).
  $$
  左边只把内盒钉正，右边用**同一张图**的无场二点。
* [双根](screening/layer.md)要求普通桥的命中质量由十倍盒内的时间积分除以 $\Gamma_s=s^3\sqrt{K(se_1)}$ 控制。$K$ 是全格真二荷二点。
* [一端完整的普通桥](pruning/window.md)只需在带 $Q_{2s}\setminus Q_{\lfloor3s/2\rfloor}$ 上检验。其一端为 $Q_{\lfloor s/10\rfloor}$ 的均匀窗，另一端可任意弱。按实际桥总量归一，时间除以 $\Gamma_s$，须在一个固定 Laplace 参数上小于递推门槛。
* [齐次场的横向指数质量](operator/mass.md)只问 $\liminf_s s\,m_T(h_s)>0$。$m_T$ 取全格横色二点的指数衰减率。上面的磁化估计决定横向磁化率的阶，仍允许低能尾延伸到远小于 $1/s$ 的频率。
* [半盒](screening/half.md)只在自由盒的负半部删弱。若缺点数为 $o(\Gamma_r)$、覆盖指数严格低于二，须排除中心到体窗的无场响应除以硬壳磁化趋零。[首入面](screening/face.md)给一段二进尺度的体窗平均亏损之和趋零，仍须控制入口所在的这一行。

[Laplace 递推](pruning/window.md#检验)为 $M_1(s)\le C(1+t)+CP_s(t)M_1(\lfloor\eta s\rfloor)$。$M_1$ 为单根比较最小常数与一的最大值。这里 $CP_s(t)$ 小于一就够了。只要命中后有某个正概率出现自然时间，或者只知道按时间加权后有下尾，仍可能有其余路径以很小的时间贯穿。若只在端点附近给定下尾，也还没有控制与端点隔开的整带。

另一条路线比较[同号磁团与硬接线](comparison/lag.md)。同号磁团的指数 $p_j$ 先固定倍率取极限，硬端谐波的指数 $\lambda_j$ 对原格所有倍率一致。两者均已定义，且 $\lambda_j\le p_j$。令 $d_j=p_j-p_{j-1}$，则 $d_j\to\infty$，$0\le d_{j+1}-d_j\le1$。有二择一。

* U 成立时，每一荷都满足 $\lambda_j=p_j$。
* 若 U 失效，硬端下凸包除全部 $d_j$ 外会[多出无限多个斜率](comparison/extra.md)，且 $\liminf_j(p_j-\lambda_j)/d_j^2\ge 1/[4(2-\Delta)]$。关键是[实际路的三半覆盖](screening/translate.md)和[一次命中升任意多荷](aperture/cover.md)。

[多枚弱根的阵列](multiplication/cone.md)进一步使 U 失效时 $\lambda_{j+k}\le p_j+C k^{3/2}$。结合[两种主幂的三半增长](multiplication/power.md)，这迫使 $\limsup_j\lambda_j/p_j<1$。故要证 U，只须对任意高荷的一列消去相对差额。另一项检验只看[一整段半径](aperture/mass.md)。U 失效时，在任意充分大的命中纪录之前，有逐点横向质量过小的长窗，且[任意给定位置的非均匀场](aperture/average.md)在该文的剂量预算内也不能压低环响应。

另一必要现象是存在[稀疏诱导环](pruning/dilute.md)。两道等比例硬壳之间，每处保留概率都趋零，每份诱导图的两端响应却都大于固定正数。[分数打包](pruning/packing.md)能在给定两色振幅后控制这种情形，尚缺两种振幅律的比较。[整数高斯流](screening/theta.md)和[复高斯边观测](comparison/phase.md)分别能直接打包相位信息及端点预测，缺子图二点到相应读数的下界。

令 $N_j(h,t)$ 为宽度 $t$ 的均匀磁窗的 $j$ 次幂到距离 $h$ 的反射面范数。也可只找[一个高荷](twoleg/profile.md)，使 $N_j^2/(N_{j-1}N_{j+1})$ 在原格联合大尺度上比 $\log(h/t)$ 增长得快。固定倍率先取磁场仍不足以控制此项。

## 分隔以后的共同目标

已读有正宽度的保护带时，X100、X120–122 控制的是增读一块造成的响应。以 $N$ 为宏观长度与观测长度之比，$S$ 为特殊共形得分，$F_N$ 为宏观磁词。[配对式](gradient/latent.md#结论)的主项为 $N$ 乘待证的 Ward 导数。整盒 $\|S\|_2=O(N^{3/2})$，单用 Cauchy 还差 $N^{1/2}$。若改用[三扇区](isolation/sector.md)，只须用多项式代价消去特定三形式与准确形式之间的差。对任意指定的外微分小量，原函数的多项式次数须能先取定。

下列做法分别保留不同的报告和条件。

* [薄壳拼接](membrane/grid.md)将第一轮配对移到体积分数 $O(N^{-1+\epsilon})$ 的格网，还可只留[一组平行板](membrane/plane.md)。[公共外框平移](mask/frame.md)后，单板已消去。剩下原格上每对相邻真面 $X,Y$ 的同一个反对称核与 $f(X)g(Y)-f(Y)g(X)$ 的配对之和，$f,g$ 各预测一侧的磁词。还须对两侧都有磁腿的缝给出 $o(N)$。
* [单位体积 Fisher 信息](membrane/density.md)给另一种检验。只需在一列大盒上证明 $E S^2=o(N^3)$，或证明半空间加读下一个局部磁根的预测导数为零。两者均等价于 C。还可测[每格一位的稀疏表](membrane/bit.md)。
* [连续时钟](isolation/sector.md)求原函数时，单时刻的分隔强度与改变时钟所需的大盒矩相互制约。[多时刻比较](clock/handoff.md)和[联合抽源](operator/collective.md)把问题分成删边外似然与同一根的成团相关。要区分同一真样本在相离局部核上的乘积，与各时刻分别给定整表后独立补样的乘积。[有限自由盒](transmission/finite.md#一份真场上的多盒)只对前者直接给出所需小量。
* [离散同伦](sampling/README.md)改动整胞而保留公共面，只在一个真实顶点附近估计误差。逐层消去最粗白表时已能固定活跃的边数。[一条边的移动](sampling/edge.md)有任意幂远距衰减，还须控制整条路径的总权。
