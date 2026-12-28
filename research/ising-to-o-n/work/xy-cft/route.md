# 磁场全格距收敛与共形协变的证明路线

固定三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。选择一个非零实测试窗，以其第一分量方差为一确定场的单位。目标 **W** 是这个场有非零的全格距弱极限，目标 **C** 是同一极限的全部分离磁核按同一维数共形协变。[共形不动场](comparison/fixed.md)给出 **W $\Rightarrow$ C**。[真实平方和](equator/global.md)把这一结论推进到所有方差单位聚点都非高斯共形，真空角势取同一值。[真实升温和第二次放大](uniqueness.md)排除额外正底能三，再由[无三次非磁正底的选择](arrival/select.md)给出 W 的候选证明。以下箭头中，实线表示已有推导或引用的推论，虚线表示该支独自仍缺输入。原格研究推导待复核。结论、假设及其它路线见[依赖清单](result.md)。

~~~mermaid
flowchart TD
    A["固定自由态与探针单位"] --> B["磁场紧轨道 K"]
    A --> O["全尺度一荷、二荷增长和四阶亏损"]
    O --> H["单根命中、柱曲率、正场检验和周期压强"]
    H --> S["全部磁聚点的真盒恢复和分隔"]
    S --> ST["无散运动、局部平移和时间片"]
    ST --> T["逐聚点的守恒应力、同区从属与单应力 Ward"]
    H --> D["原格平面熵和每档几何费用"]
    S --> N["多孔标签、物理网和磁压缩"]
    D --> N
    N --> ID["各方向条带率和有限直臂由磁聚点决定"]
    N --> L["物理光面切口与实运动管"]
    ID --> E["四步词与全格距直臂下界"]
    L --> E
    E --> M["内在势与不变概率支集上的取等"]
    E --> Q["圆盘四角模公式和射线等式"]
    M --> Q
    Q --> V["角排序与真实轴窗上界"]
    V --> F["平静轨道的严格单调量和不动场共形性"]
    B --> F0["存在伸缩不变概率"]
    F --> CF["非高斯共形不动场与长窗占比"]
    F0 --> CF
    F --> G["固定势的连通片与跨势值的访问"]
    F --> PS["完整物理共形群与球谱"]
    PS --> H2["最低非真空层为两枚磁态"]
    H2 --> XR["一色重构全部不动磁场"]
    PS --> PN["平面应力与全部偶阶法向磁后裔"]
    PN --> PE["低标量在平面磁词闭包"]
    PE --> JT["整面与球面磁芽由线性磁迹生成"]
    S --> JT
    JT --> JO["每个平面开片的线性磁迹生成，去掉外环"]
    JO --> JA["任意磁聚点的等时迹局部分隔"]
    EE --> JA
    JA --> SL["平面上一个随位置转动的分量可判等"]
    SL -. "全格距标量律收敛" .-> W
    XR --> LY["同体积单色首根的次序判据"]
    CF --> LY
    LY -. "排除两个方向的长段" .-> W
    XR --> RN["同一正窗的磁化名次识别不动场"]
    CF --> RN
    XR --> SN["固定平方可和正场的轴点检验"]
    CF --> SN
    SN -. "交错和比值无反序长段" .-> W
    CF --> AO["无标定静态正场的相邻轴点磁化比"]
    XR --> AO
    AO -. "任意两长段内都有一对相近短段" .-> W
    AO --> CL["一列静态磁化比的聚点可数或含区间"]
    CL -. "排除区间" .-> W
    RN -. "长段平均趋同" .-> W
    PS --> TR["微小非静止整轨上的完整迹方向"]
    TR --> V0["磁投影可由有限名次导数检出"]
    H2 --> V0
    FA --> V0
    S --> U0["单洞反向与双切环共同事件判据"]
    U0 -. "排除共同事件" .-> U1["全部物理荷可见及任意幂报告上界"]
    S --> SU["正交镜面和单盒半侧比较"]
    SU -. "补齐完整跨面测试" .-> HU["全部物理荷可见"]
    HU --> V1
    U1 --> V1["微小整轨的磁投影非零"]
    TR --> V1
    EE --> TM["整轨两端与实际真键的相对幂"]
    H2 --> TM
    TM --> TH["每份磁聚点的内在热方向"]
    TH --> BK["只用零场最近邻键偶数点矩的判据"]
    CF --> BK
    BK -. "排除反复长段" .-> W
    F --> RP["匹配后验与整格势的实谱"]
    RP --> J["驻定势弧的各阶互易"]
    RP -. "实际步的双向矩和非逃逸" .-> AJ["仿射步差和维三漂移投影"]
    AJ -. "去漂移及常项提升" .-> J
    RP --> FA["维三标记的磁矩响应单射"]
    J -. "实际强入口及有限阶横截条件" .-> G
    M --> G
    PS --> EM["完整物理三次层的对称速度方程"]
    T --> EM
    EM --> AC["磁矩和非磁三次槽的有限坐标"]
    N --> AC
    AC --> DA["可达秩一只剩磁解析弧，较高秩须满足方向限制"]
    M --> LP["球面强源的整圈常数"]
    EM --> SP["移动孔与原格两迹的二次增量"]
    LP --> SP
    SP --> SG["不动集共同邻域中的包络平方和"]
    G --> GF["全部归一聚点不动、共形、同势值"]
    SG --> GF
    GF --> DA
    EM --> CD["同一实际表的定量三槽式与四次变分"]
    CD --> PV["二元及三元的变差定理"]
    PV --> DP["从一个聚点出发的三类充分条件"]
    GF --> DP
    DP -. "找出一枚满足条件的聚点" .-> W
    S --> GE["平滑真面和完整报告环"]
    GE --> EL["同外圈试验和三个平移差"]
    EL --> PR["整盒概率比化为局部费用和外圈"]
    DA --> AR["秩一磁弧上的柱配准"]
    PR --> DR["多壳与镜像分别压低稀有事件"]
    AR --> DR
    DR --> GR["一处磁秩至多一且无非磁三次正底即唯一"]
    DR --> TT["增长盒的相对精度和真实柱任意固定阶"]
    TT --> TC["三次带与驻定一步导数交织"]
    TC --> TO["解析磁控制给漂移在每条形式弧的首项"]
    TO --> TS["终点检验、法向补秩和收敛弧"]
    TS --> TZ["约化驻定集合解析，整张表同时收敛"]
    TZ --> TV["整闭包有收敛生成元，解析向量保留形式相对精度"]
    TT --> TW["两次真实访问之间有全阶柱换基"]
    TV -. "与实际速度作相对比较" .-> W
    TW --> TQ["共同延拓及弱原函数的交替求和"]
    TQ --> TG["只剩相对距离极慢且角势亏损大的步"]
    EM --> OW["全物理高峰宽度与长时间窗"]
    OW --> OP["第一色有限组压强有号差"]
    OP -. "在一个聚点附近控制该差与实际穿行" .-> W
    TG -. "排除这一部分及未检测的底态" .-> W
    TT --> TP["同片不动场的强表比较"]
    TZ --> TP
    TP --> TL["每个小连通聚点集落在共同解析图上"]
    TL -. "排除平坦运动及非磁底态的持续作用" .-> W
    GR -. "排除高磁秩与非磁三次正底覆盖全部聚点" .-> W["全格距唯一 W"]
    GF --> Therm["逐聚点的实际热键和热律"]
    O --> Temp["指数长度内增长和全温带长条分隔"]
    Temp --> Tail["变温极限的连续轨道两端共形"]
    Therm --> Resp["局部中性偶极的响应上界"]
    Therm --> Low["红外首单态递推"]
    Tail --> Low
    Low --> PosMass["实际缩放质量严格正"]
    Resp --> PosMass
    Therm --> Ring["中带热环不激活临界单荷"]
    Ring --> NoExtra["无能量三的非磁正底"]
    PosMass --> NoExtra
    GF --> Select["驻定参照、相对漂移和单点选择判据"]
    TL --> Select
    Select --> W
    NoExtra --> W
    W --> C["共形极限 C"]
    F --> C
    W --> P["磁维数与正单位分类"]
    T --> Z["迹二点刻画共形不动场"]
    F --> Z
    V --> EE["整条轨道取等当且仅当共形不动"]
    Z --> EE
    EE --> G
    PS --> GG["整圈实际梯度消去普通高标量"]
    MC --> GG
    PS --> GM["有界总费用的任多磁门可用磁矩逼近"]
    GG -. "恢复实际割线并控制变动精度" .-> G
    GM -. "控制近优门费与支撑余量" .-> G
    M --> MC["全聚点上的连续势与三个固定回路"]
    MC --> G
~~~

单根命中、相对增长、柱曲率、正场检验及白报告分隔均有原格证明。对一条给定的磁场收敛列，可在没有 W 时传递单盒预测、真角联合密度及局部 Markov 分隔。在[旋转和平移的二阶恒等式](pairsector/rigid.md)中使用[双网分隔](pulse/rigid.md)及[原格镜奇增益](oddgain/mirror.md)，可用无散运动构造[局部平移与有限双锥时间片](pairsector/motion.md)。[五点外链](pairsector/chain.md)及[迹的实时间原函数](pulse/trace.md)给每一磁聚点的守恒应力，含跨聚点的伸缩关系。[球面代表](pairsector/primitive.md)给[同区从属](pulse/domain.md)，[单应力 Ward](pulse/contact.md)允许任意磁碰撞。[中面法向变分](pruning/edge.md)与[平面完整模对数的形变](membrane/graphlog.md)也已传至每份聚点。精确伸缩则只在不动场上使用。

## 从实际柱到约化驻定集合

1. [增长盒的相对精度](precision/ratio.md)和[同一片的一步检测](precision/speed.md)给[有限维中心方程的任意固定阶](taylor/center.md)。在无非磁三次正底的开片上，若 W 失败，则[稠密多点的驻定方向集必须连通一对对径方向](taylor/direction.md)。
2. [驻定弧上的交织](taylor/metric.md)、[磁表的严格响应](leaf/formal.md)及[字母辨认](leaf/return.md)给[沿弧的漂移首项](transport/order.md)。用高幂代入接一段[终点控制](transport/terminal.md)，孤立弧就有[满秩法向方程](transport/rank.md)。[带有阶数移位的隐函数](transport/inverse.md)给收敛弧。复形式分支上的[满秩解析族](transport/wedge.md)使[约化理想](transport/reduced.md)及[全部磁表读数](transport/graph.md)同时解析。
3. [真实场的整表比较](analytic/proximity.md)在邻近不动场间达到任意预定阶，即使有非磁三次正底也可在共同片上使用。把[消元得到的对易场](leaf/commute.md)用于[各个连通聚点集](transport/restrict.md)，沿任何一次短邻域访问，极限聚点均在同一张光滑解析图上。对实际运动还要控制整表误差相对于速度的大小。
4. [横向终点试验](transport/probe.md)及[赋值比较](transport/valuation.md)把约化集合加强到漂移理想的整闭包，得到[解析向量与相对配对](transport/force.md)。[两次真实访问](analytic/uniform.md)可用[任意固定阶的柱系数](analytic/whitney.md)相互换基。处理低于所有柱距幂的步长时，[分批补读](adaptive/README.md)另从实际律和解析参照的差出发，尚缺跨层归一上盖和分支之和的估计。
5. [完整物理速度的峰宽](rigidity/width.md)和[同一片的弱原函数](rigidity/primitive.md)分别使用前面两条路线的余量。前者无需检测非磁三次底态，可直接问[第一色压强差](rigidity/pressure.md)。后者在全磁中心上使用，[与角势的共同限制](rigidity/dissipation.md)只留下关于到真实聚点片距离极慢的步。

## 先在原格取得的统一界

* [普通回看](column/ordinary.md)将[三尺度的实际时间](twoleg/time.md)和磁矩损失放在不同档。按[此前的最大值](twoleg/complete.md)选起点后，首越区间不等式给 $A_L$ 在所有半径一致有界。也可从[四阶亏损修正纪录](aperture/drift.md)直接出发。
* [近纪录后缀](aperture/record.md)和[两端首次入口](aperture/interval.md)给普通盒和的相对增长幂严格超过三半，二荷盒和有相对正下幂。由[一步上盖](screening/step.md)，普通盒和的相对上幂严格小于二。于是[单个二荷纪录的全部推论](operator/uniform.md)可以用于任意半径，包含 H、U 和[同列正场重构](operator/field.md)。
* [单剂量](cofinal/prefix.md)经化学势及整数流下界给[全部周期压强](cofinal/bound.md)。另一条[随机加场](twoleg/annulus.md)证明给出自由环的指数屏蔽。W 下借齐次场幂律的旧证保留在下文。

## 先后极限与共同部分

设 $R_i\to\infty$ 时磁场收敛到某份场律。用[实测尺度比](twoleg/design.md)及[原格分段分隔](twoleg/ramp.md)后，从[逐层信息增量](aperture/layer.md)传到[任意长方体的单盒投影](aperture/cube.md)。因此正距两盒的互信息、磁窗预测平方可随聚点律连续改变，[开区分隔](aperture/local.md)也在同一实现列成立。这里只把 $D$ 和 $rD$ 当作同一极限场内的两个区域，没有认定两份缩放后的场律相同。

另一方向从[周期模板](multiplication/template.md)及[真实二阶预测的秩界](multiplication/uniform.md)得到共形聚点的径向有限带。经[球面模板](multiplication/sphere.md)后，用四到五奇值及三点检测可把此类场限到可数。两项检验未得。若能证明共形不动场至多可数，[分层选择](selection/level.md)已足以推出 W。

## 从 Ising 取出可共用的步骤

[整张选择图的配平](rigidity/README.md)单列各段要传递的结论、第一次出现差额的地方和各个定量放宽。物理聚点已全不动这一事实使最后一项只须在一个有效小片排除非退化访问。

| 要传递的结论 | Ising 的证明 | XY 中可用的部分与限制 |
|---|---|---|
| 从一份伸缩场到共形核 | [条件共形](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)使用伸缩子列和分离矩表示。[局部替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundReduction.lean#L26)后，移心消去相似运动，再对镜奇余项求和 | [分区单色](gradient/color.md)可只用 W 给出求和端。逐个有号背景的二点比较有[反例](../ising-ii/background.md)。[真角分隔](transmission/ramp.md)只给已读完整保护带下的平均估计 |
| 从平面取等到固定场 | [平面端点](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEndpoint.lean#L28)同时传递固定性和物理试验的端点比较。[取等识别](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularFixed.lean#L62)还传递平面网上的饱和 | [有限割线与零角](secant/limit.md)及[局部压强选角](selection/transport.md)可在原格上做。斜率小、磁场伸缩不变和同场的角势值相同是三个不同的结论 |
| 从等式族到一份场律 | [全列选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)在实际尺度步上控制每个子族 | [紧轨道选择](isolation/passage.md)只需每个完美子族有一处开片，任何一次晚期访问的极限与该子族相交至多可数。[局部配对](relative/README.md)给一种实现，仍缺真实尺度步及其配对 |

## 平面路线上的取等

[上半壳的振幅](guard/amplitude.md)把真角预读后的纯态熵交给条件互信息。由此得到[矩形和圆盘的分离](guard/square.md)。[固定方向的完整条带](guard/strip.md)使用 Ising 的带保护切分，恢复固定矩形比较。另由[方环开缝](guard/ring.md)及[每档局部费用](selection/bootstrap.md)，有 $N(a)=O(1)$。[扣周长圆盘熵](secant/exponential.md)满足对数时间的指数矩和逐点对数下界。[异侧长斜翼](selection/band.md)另证所需薄带小量。

在轴向，完整条带已经读到[物理空间的率](armmotion/physical.md)。物理与磁率的差是[单侧压缩的相对熵率](armmotion/residual.md)。在任意聚点上，[小开盒真空循环](cofinal/open.md)及[共同漏片](screening/third.md)使[两孔条件积](armmotion/product.md)表示整个物理空间。磁投影为两份标签相同的指标。[四孔的可数阿贝尔群](armmotion/four.md)给框内特征标。[取定远处读数](comparison/symmetry.md)得到保持每个局部代数的紧交换群，[重复读数](comparison/orbit.md)只须共同选择一个编号，从而消去两率之差。再用[旋转矩形的轴网开缝](guard/slit.md)和[切开一侧的传递](comparison/tilted.md)，可在任意磁聚点实现列上将原格所有方向的条带缺额换成这份磁场的率。

[圆盘和直臂](selection/contact.md)给每个磁聚点 $P$ 的直臂读数 $e_P(v)$。令 $z(P)=Z_P(2)$。用[运动管与水平字](armmotion/tube.md)、[任意等末端的局部替换](pulserow/replace.md)、[横向费用](screening/rail.md)及[平带下界](screening/strip.md)，[两种四步词](selection/pulse.md)在实际物理网上给
$$
    e_P(v)/v\ge z(P)-C v^{\log_2(7/6)},\qquad
    \delta(P)=e_P'(0+)-z(P)\ge0 .
$$
同样的误差用于原格任一充分晚的时间窗，起点可依赖 $v$，允许把臂[任意缩短](screening/gap.md)。[整轨道增量](secant/flow.md)与[有隙回路](secant/potential.md)及[沿弦压平](secant/chord.md)给有界连续内在势 $m$，满足
$$
        m(S_tP)-m(P)=\pi\int_0^t\delta(S_sP)\,ds .
$$

在整轨道 $\delta=0$ 的场上，[临界速度的两翼](armmotion/end.md)给圆盘四角式，[单点标记](surplus/trial.md)给[任意高度管与截锥取等](surplus/ray.md)。由[有界逆剖面](fixed/ceiling.md)和[两次换盘](fixed/height.md)得光锥上的角排序。将[物理模形式的上界](surplus/rigid.md)传至原磁实图，得[一枚轴窗的严格单调量](fixed/axis.md)。纯幂二点时同一窗还给[全部词共形性](fixed/word.md)。这条推导允许物理空间比原磁空间大。

还可将同一角上界用于[轴上的应力迹](pairsector/flat.md)，借正频谱上盖 $C\omega^5\,d\omega$ 与三次权的试窗，将其归一二点范数定成常数。每条轨道的经验概率有共形不动场聚点，故常数为零。因此整轨道的直臂取等与共形不动等价。这里要使用全部半径的圆盘四角式。

每个伸缩不变概率都集中在共形不动场集 $F$ 上。特别是 W 已足以推出 C。[移动长窗和增长指数](comparison/fixed.md)给出实际格距上的含义。

## 全格距选择的剩余问题

本节为各支在汇合以前的记录。主证明使用[变温轨道的取等](reheat/orbit.md)和[热单位正质量](uniqueness.md#真质量不能在热单位下消失)，先消去非磁三次正底，随后用[任意磁重数的选择定理](arrival/select.md)。不再要求一般三次层的配对、四荷底能至少三或平面核的独立解析延拓。

[连续角势](secant/continuity.md)在全部磁聚点 $K$ 上有[三个固定回路的共同近似](secant/readout.md)，物理臂长 $w$ 时误差为 $O(w^{1/32})$。还有[沿时间的模量](secant/modulus.md)。这两个估计都没有给出所需原格格距起点。$m(F)=m(K)$ 是闭区间。由整轨取等判据，[分层选择](selection/level.md#轴迹判据后的简化)现在只须两项。

* 在固定 $m$ 的不动场中排除非退化连通紧集作为一列晚期访问的极限。
* 对每个局部势值像都含区间的候选紧集，找出一处邻域，使一次晚期访问的极限与此集的交不覆盖一段势值。

若已知 $m(F)$ 没有内点，就只须第一项。若 $F$ 全不连通而 W 失败，[上升轨道判据](secant/rise.md)还会给出同一水平附近任意小的严格上升轨道。对这类趋于单点的微小非静止整轨，[每个时刻都是相对迹峰](pairball/peak.md)。按应力迹二点的平方根归一后，在完整物理空间不损失范数。若磁投影不消失，即可用[保留两个端点的维三速度曲线](pairball/passage.md)。若只落在非磁部分，则须有能量恰好为三的额外荷。

也可以直接用[同次访问的有序有限样本](secant/visit.md)。若不唯一，必有共形不动场的 Cantor 集，在任意小的邻域中可选择更小的片，使其中每个有限有序词都在同一次实际访问上实现为极限。同一片可选一个臂读数标记顺序。因此一种充分条件是在每个这样的候选集中找到一个局部不能实现的有限词。

### 从原格角势到整条尾部

[整圈取值](equator/loop.md)在每份不动场上给 $m=-\mathcal F$。[原格梯度消元](equator/primitive.md)及[移动孔的两条 Ward 式](equator/ward.md)把相邻时间的[校正势差](equator/step.md)化为同格双插入。取不动场极限后，二次系数为完整三次态的范数平方乘 $\pi^4/3$，允许所有非磁荷。由[分摊到一整段峰区](equator/peak.md)可在不动集的固定邻域内先固定一个小正指数，再估计任意长度的访问。由此任何两个不动端之间都不能下降。

若角势在全部磁聚点上变化，在足够窄的中间水平带中，用最后一次进入上侧、第一次到达下侧的实际时段，删去两头平静窗。所余部分全部在上述邻域，仍能在其内选出有固定正势差的两个下降端，矛盾。故[角势恒定及轴迹取等](equator/global.md)给 $K=F$，所有聚点都共形，任意 $\nu>0$ 的 $H_\nu$ 在整个原格尾部平方可积。下文的局部选择只需处理等势连通片，较早的跨势值判据保留其局部性质。

### 从原格速度到局部选择

[无迹应力的实际格长散度](copy/stress.md)和[固定磁腿的动窗](copy/speed.md)把原格磁矩导数写成同一散度的有号配对，格距误差按对数时间可积。在单个物理空间等于磁空间的不动场附近，[真实梯度峰](copy/peak.md)及[逐层消元](copy/actual.md)给[有限维速度方程](copy/history.md)。对称维三层可有任意有限重数，不必先从真实报告中构造解析坐标。

若该层至多一维，[两端误差下的标量速度](comparison/stop.md)把整段总变差控制在一枚[磁坐标的端差](comparison/variation.md)内。以此积分[真实格长的三点变分](copy/correct.md)，得[无额外割线的选择定理](comparison/choose.md)。若 W 失败，上述三类访问中的整份不动场集都落在例外内。完整依赖见 [X990–994](result.md#原格散度与同一次访问的选择)。

[实际振幅的中位数](extended/median.md)与[高度截断](extended/truncate.md)把物理例外限于底能恰为三的非磁荷。用两个球心间的[相反伸缩](mobility/metric.md)，全部磁三次方向上的真实速度方程可取实对称根矩阵，误差仍为二次。在二维时，若 $B$ 是基点对称三点张量且 $x\mapsto B(x,\cdot,\cdot)$ 单射，[慢轴](mobility/axis.md)与[定比区间的长度](mobility/double.md)使两个根端同为零的访问必须退化。因此可以在三类访问中选取[共同谱窗内的非平凡子集](mobility/cube.md)，其中若有无三次非磁底荷的二维点，必须是三次式为立方的情形。

另一条路线在[同一份全纯表](extended/flow.md)上保留全部三次槽。用[共同远壁](extended/terminal.md)及[定量三槽式](extended/codazzi.md)，在小谱子空间中对称化三点系数时不付大谱。若[最低违反尺度](packing/young.md)存在，位移缩放后得到多项式梯度，极限曲线的难点在临界线。三元三次式复光滑时，消去一个快方向会在完全平坦的临界线上留下[非零四次项](packing/fourth.md)，可再缩放分解成[两条慢分支](packing/branch.md)。二元式是立方或零时，[实际四点有限部](extended/quartic.md)也能给出下一阶。最后用[穿行次数](packing/count.md)控制小于二阶的变差，代回真实方程给[从一枚聚点出发的位移矛盾](packing/depart.md)。三个条件都只读出发点，目前未证明其中必有一项出现。

### 从完整物理速度到可达秩

[完整对称速度方程](extended/matrix.md)用两枚实际物理三次表定标，在任一不动聚点旁有
$$
     v'=-D_*v+O(a^2),\qquad D_*'=-4\pi\mathcal C_P(v)+o(a).
$$
矩阵包含所有实对称三次态，速度只沿磁层和非磁三次正底层。即使两端都有非磁荷，也能在[一个完整谱窗](extended/endpoint.md)中同时取得两处零端。按绝对速度取样，极限方向只能在[三点零锥](occupation/physical.md)上。

用[真角上逼近非磁荷的投影](witness/pair.md)，两枚同轨道正底场夹住的磁测试可在真空中同时趋零。[混合积分模掉所有磁三次反项后仍单射](witness/injective.md)，由此有限个[实际磁矩和混合商](extended/coordinate.md)给出全部可达速度的坐标。可达秩一时，即使整张矩阵秩可变，[固定直线的两端估计](occupation/sign.md)也使整段长度有界。若唯一方向非磁，混合坐标在同一磁秩片两端同为零。若唯一方向是磁方向，只留下[解析不动弧](analytic/selection.md)。在[可达二维的长度估计](occupation/plane.md)中，对整张矩阵的环境维数作归纳，只须可达平面上限制的三次式不为立方。完整判据见 [X1060](witness/choice.md) 和 [X1077](occupation/active.md)。

[强源整圈](equator/loop.md)把不动场上的内在角势认同于球面常数项的相反数。[有限长度的极限段](equator/ascent.md)上角势不减，两端同势不动则中间也不动。[双向复返路径](passage/complete.md)及[共同平均的检验](analytic/current.md)约束了秩一解析弧的反复移动。现已可排除只有一条磁线且无非磁三次正底时的实际穿越。

[平滑真面](analytic/absolute.md)和[相邻步传递](analytic/commute.md)在晚期实际链上提供具有共同矩的势。固定弧内一份不动报告律，通过实际穿越选取一枚定向柱作配准。[整盒割线](equator/reverse.md)使一次项消失，若实际速度非零，[对数半宽的稀有测试](rarity/peak.md)必须保留一份相对偏差。由[同外圈的补角试验](trial/bound.md)和[截断平移差](trial/flux.md)，祖先整盒的全部高比值只能来自[局部费用及远圈](trial/weight.md)。以[同心壳的迭代](renewal/step.md)或[镜像两处的归纳](extended/reflection.md)处理局部稀有费用，这份偏差不可能保留。由此有[单点秩一判据](renewal/rank.md)。还须处理高磁秩和非磁三次正底。

### 从实际概率差到固定点的局部选择

[实际弧的两次谱筛选](comparison/arc.md)和[真实微小整轨的三臂展开](copy/fourpoint.md)现在给出一份[共用的条件选择定理](comparison/select.md)。在不动连通分支内只用定性磁割线。进入一维实际弧时，一份移动根滤波器消去低端读数，再用同一滤波器消去一阶响应中的低根。进入局部完全不连通的集合时，用[真实根的次序](copy/exit.md)从一次访问中的四个不同不动点提取两端都恰在三的整轨。两个分支在对称三层秩一时都要求自三点和四点有限部分同时为零。

Ising 的 [actual_relative](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean#L28) 由后验唯一取得真实中心图的相对形式，[weak_control](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/ChartFinal.lean#L18) 再用解析性得到控制。上述条件定理绕开构造解析图这一步，代价是另须限制三层的重数和实数值。下文保留直接从原格形成相对估计的路线。

[实际重块](relative/step.md)给固定有限字母的更新。在[真实分隔](relative/matched.md)和[逐格补读](interior/ladder.md)下，若按步长归一的盒得分有某个 $p>1$ 的多项式矩并控制相应祖先层，则[四配置](armmotion/rectangle.md)使根差分指数局部。[一次补读的分解](comparison/step.md)再给
$$
             h=\partial(D/b^3)+T h^+ .
$$
$h,h^+$ 是相邻两步的根对数条件比方向，$\partial$ 把一枚势在全格平移后取同一处改字差并求和，$T$ 是对下一步的单块改动取平均后传回。$D$ 有指数局部尾。两份错位的传回项之差有势，单侧传回项尚未分别提升。直接将另一份整表钉死没有可用的似然上界。

若每个时刻取得单矩及 $3+\eta$ 次层权的势，并有双向缓增控制，[实谱](modulus/moment.md)使割线恒定，只剩维三响应。由[半空间的两种面积极限](modulus/detect.md)知每个非零维三标记都能由某一磁矩检出。另须保证某一固定读数能检出真实步长。原格还有[伸缩和特殊共形得分合测](aperture/axial.md)及[正场全段的读数](column/table.md)两种候选，分别要控制大表及无限读数的余量。

对具有上述矩和双向缓增控制的实际方向，也可绕过预先提升整枚根。将[同外配置的总差](weakform/path.md)做[光滑换表](rayleigh/switch.md)，由[共形 Casimir 方程](modulus/casimir.md)与[旋转分解](modulus/angularshift.md)得 $\nu_j=\nu_0+jD_z$。若双向一致有界则恒定。一般情形的[斜率](modulus/driftindex.md)只涉及一枚物理密度的三次投影。[四面体闭形式](weakform/tetrahedron.md)与[各阶 Appell 配对](relative/appell.md)给消去它的两个条件，分别欠有限支撑的闭合逼近和有号总和的控制。常项也还须识别。

一旦取得驻定势弧，[高阶标记](relative/lift.md)、[局部插入](weakform/insertion.md)及[轴配对](weakform/reciprocity.md)给每阶互易。为接回一次实际访问，可用[有限阶横截判据](relative/barrier.md)，仍需在峰附近证明相对 Taylor 余量及横截约束。[辅助模型](rayleigh/obstruction.md)说明平均分隔本身不足以保证共同解析半径。

### 不动场之间的比较

在任何一个不动场中，[原磁网等于磁外网](fixed/equal.md)，[完整物理空间的球谱](copy/physical.md)逐重数连续。对磁空间，[严格低于三的能带](oddgain/band.md)已控制。本征值等于三时须留意跨场的[额外特征标](copy/subgroup.md)。[原格量子首荷](twoleg/matrix.md)与[盘反演](screening/low.md)使完整物理首层恰为两枚磁态。由[双盘远移](hitting/separate.md)及[第一色局部平移](pairsector/translate.md)，[两份模型之间的远移](screening/rebuild.md)说明一只球中第一色的场律已决定该不动场。这里没有证明只观测第一色即可屏蔽一切隐藏变量，[有限枚横号的障碍](hitting/blind.md)说明两类问题必须分开。

### 同体积的首根次序

[第一色的判据](comparison/order.md)只用原格上一张参照图和同体积的比较图。若 W 失败，必有两份不同的不动场。比较图只读二进格中一半数量的子胞。若两个场从未在同一张图上给出严格相反的次序，保总量的微小伸缩就能在一开片上把两份首根联系成幂函数。再由根簇重心、缩窗和四点的短距余量，恢复单色场律，矛盾。由任意长窗可跟踪每份不动场，反向次序必在原格上有固定余量，且各自维持任意长的连续段。

[实正场判据](hitting/bias.md)在原格上一层只需一份施场集合。所选位置无须逼近任何特定不动场。它以一个固定密度窗内的不同频率恢复[磁化的相对次序](hitting/ranking.md)。若所有固定探针的名次在等长移动段上的平均差一致趋零，两份不动场必相同。对某一给定不动场的磁维三方向，[首根重心](comparison/centroid.md)或[有限名次导数](screening/ranking.md)即可检测。微小整轨的[二进速度](screening/dyadic.md)只给逼近这条轨道的晚期段，尚不能替代同一次访问中各个实际步的相对估计。

### 同时影响两条路线的双切环

在一条趋向不动场的列上，[向外的单洞比较](armmotion/outer.md)及[向内的外盒比较](entropy/iterate.md)分别成立。在同一自由环上若两处配分比都退化，会出现[内外两层同时读到的非平凡事件](armmotion/annulus.md)。排除它就能取得实际访问中的任意幂跨层估计，并用[真角壁上的量子切口](copy/slit.md)证明该不动场的完整物理空间等于磁空间。[两组偏心臂](mask/twin.md)已把一种充分检验限制在同一半空间的六片小缝上。要比较的是已挖内洞的两张图。

## 两个无需再建的终点

* 一旦 W 成立，[全列推论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Result.lean#L23)给所有确定性正标量单位下的非零子列分类、伸缩律及非高斯重构。[碰撞定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Collision/Result.lean#L18)又给 $1/2<\Delta<3/4$。纯幂单位的绝对振幅仍可受慢变因子影响。
* 若能直接跨格距比较，[局部首零点](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Result.lean#L19)已给 W 的充要条件。[单球反演检验](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Ball/Result.lean#L50)可同时给出两个目标。两格距须能独立送到零。

## 只用极限场的另一条路线

以下记录可独立使用的充分条件。上面的 W 推 C 证明不依赖这些附加检验。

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

## 由 W 推出柱曲率、正场检验和分隔

设 W 成立。取 $a_s^2=G_\infty(0,se_1)$，$b_s^2$ 为同距的真二荷点积，$h_s=1/(s^3a_s)$。[两类接合的方差](surplus/response.md)与[横向二荷的行和](pulse/bound.md)给出了[齐次磁化](surplus/selection.md)的双向估计
$$
           E_{h_s}\cos\theta_0\asymp a_s,\qquad
           E_{h_s}\cos 2\theta_0\asymp b_s .
$$
用一荷上界控制硬端影响，还需[所有小盒的首次接近](twoleg/grid.md)。取 $F_s$ 为 $Q_{3s}$ 上的均匀窗。根 $x$ 及非负纵场 $h$ 均在完整的 $Q_{Ls}$ 外，$L$ 充分大且固定。若 $Q_{3s}$ 上的磁化至多 $f\le a_s$，则
$$
    \mu_{xh,h}\{\pi\cap Q_s\ne\varnothing\}
                  \le C f\,G(x,F_s)/a_s^2 .
$$
左边计到全部场端的真实横路，右边用同图的零场点积。此式只用 W。关键是向所有小盒首次接近时累计权重，到 $K$ 阶即停。若常数有无界纪录，Gram 不等式与双窗损失在同一普通桥上迫使小窗损失总和至少为 $cK$ 倍的桥重。用磁矩损失控制停时，停后各窗已知且总权为 $O(K)$，三维加权行和只付 $O(K^{1-2\Delta/3})$，与下界矛盾。

[从柱纪录到一枚弱根](comparison/entry.md)把这两步合起来。若标准柱曲率有无界纪录 $T=J^3$，相应半径为 $R$，则固定比例硬环中间的磁化至多 $C a_{\lfloor R/J\rfloor}$。用 $s=\lfloor R/J^{1+\varepsilon}\rfloor$ 的网格，$0<\varepsilon<1/2$，有 $f/a_s\to0$。计入回到原端的路，在每座扩大盒首次进入后撤场，横向项由 Ward 求和，磁化项由扩大盒重数支付。全部小盒的总命中量 $Y$ 满足
$$
    c(R/s)T\le Y\le C(f/a_s)^2[(R/s)^3+Y].
$$
由于 $(R/s)^2/T\to0$，这样的纪录不存在。这给出 H，且没有在命中估计中预设 H。

### 从 H 推 U

有 H 后，全正一臂在半径 $s$ 的上界为 $C a_s$。用充分小固定比例的盒覆盖一张中间分隔面，[刚才的命中界](twoleg/grid.md#加柱曲率后返回硬端)直接给出硬端单根比较，进而有[有限自由环的固定剂量压强检验 U](screening/single.md)。

另有一条独立的单根证明。在 W、H 下，[首次磁矩损失](twoleg/clock.md)给出了从单根到 U 的完整推导，待复核。设单根最小常数在半径 $s$ 取无界纪录 $A$。在一条实际到场路上取约 $K$ 层首入前缀，$K$ 先固定充分大，后送 $s$。各层都改接到厚带中的**同一份**体窗 $F$。若改接后每次只算一座新小窗损失的磁矩，定向数 Gram 及双窗估计给出总下界 $cK^{1-3\xi}m a_s/A$，其中 $m$ 是原路总重，$\xi<1/3$ 用到 $\Delta<3/4$ 和小接线指数大于 $1/2$。

上界在一条到 $F$ 的无场普通桥上求。用原场中的 $F$ 二点磁矩损失作时钟，初次达到门槛时停下。此前所有已选窗的损失总和按 $K^{1-2\Delta}$ 支付。此后不再选新窗，双副本开迹的一访和二访可同时用于整列旧窗，沿一维的二点行和因 $2\Delta>1$ 而可和。得到总上界 $C m a_s/A$，与下界矛盾。反向 U 推 H 由[标准柱分片](surface/warm.md)给出。

因而 W、H 下可直接使用下列结论。

* [单根](screening/single.md)要求完整 $Q_{4s}$ 外任意删弱，对 $x\notin Q_{3s}$，
  $$
      m_{Q_s}(x)\le C\,G(x,F_s)/a_s,\qquad
      F_s=\operatorname{unif}(Q_{3s}),\qquad a_s^2=G_\infty(0,se_1).
  $$
  左边只把内盒钉正，右边用**同一张图**的无场二点。
* [双根](screening/layer.md)要求普通桥的命中质量由十倍盒内的时间积分除以 $\Gamma_s=s^3\sqrt{K(se_1)}$ 控制。$K$ 是全格真二荷二点。
* [一端完整的普通桥](pruning/window.md)只需在带 $Q_{2s}\setminus Q_{\lfloor3s/2\rfloor}$ 上检验。其一端为 $Q_{\lfloor s/10\rfloor}$ 的均匀窗，另一端可任意弱。按实际桥总量归一，时间除以 $\Gamma_s$，须在一个固定 Laplace 参数上小于递推门槛。
* [齐次场的横向指数质量](operator/mass.md)满足 $\liminf_s s\,m_T(h_s)>0$。这一步使用 H 经 U 的转移，仅有齐次磁化估计还不够。
* [半盒](screening/half.md)只在自由盒的负半部删弱。若缺点数为 $o(\Gamma_r)$、覆盖指数严格低于二，中心到体窗的无场响应除以硬壳磁化有正下界。
* [两种高荷主幂](multiplication/power.md)相同，$\lambda_j=p_j\asymp j^{3/2}$。这里 $\lambda_j$ 对原格倍率一致，$p_j$ 来自先固定倍率取得的磁场极限。二者的[实倾斜](multiplication/bias.md)因而也有相同主项。

### 还可复用的比较

[同一自由环](column/clock.md)的未归一短路判据、[中面平均贯穿时间](column/middle.md)、[带场一枚根](column/annulus.md)都可由 W 经 H 和 U 直接获得。较早在 H 或 U 失效的假设下得到的[小损伤余图](column/blemish.md)、[长窗质量亏损](aperture/mass.md)、[额外斜率](multiplication/cone.md)和[稀疏诱导环](pruning/dilute.md)仍保留作方法记录。[复高斯边观测](comparison/phase.md)与[共边流比较](interior/current.md)本身是有限图结论。

## 分隔以后的共同目标

已读有正宽度的保护带时，X100、X120–122 控制的是增读一块造成的响应。以 $N$ 为宏观长度与观测长度之比，$S$ 为特殊共形得分，$F_N$ 为宏观磁词。[配对式](gradient/latent.md#结论)的主项为 $N$ 乘待证的 Ward 导数。整盒 $\|S\|_2=O(N^{3/2})$，单用 Cauchy 还差 $N^{1/2}$。若改用[三扇区](isolation/sector.md)，只须用多项式代价消去特定三形式与准确形式之间的差。对任意指定的外微分小量，原函数的多项式次数须能先取定。

下列做法分别保留不同的报告和条件。

* [薄壳拼接](membrane/grid.md)将第一轮配对移到体积分数 $O(N^{-1+\epsilon})$ 的格网，还可只留[一组平行板](membrane/plane.md)。[公共外框平移](mask/frame.md)后，单板已消去。剩下原格上每对相邻真面 $X,Y$ 的同一个反对称核与 $f(X)g(Y)-f(Y)g(X)$ 的配对之和，$f,g$ 各预测一侧的磁词。还须对两侧都有磁腿的缝给出 $o(N)$。
* [单位体积 Fisher 信息](membrane/density.md)给另一种检验。只需在一列大盒上证明 $E S^2=o(N^3)$，或证明半空间加读下一个局部磁根的预测导数为零。两者均等价于 C。还可测[每格一位的稀疏表](membrane/bit.md)。
* [连续时钟](isolation/sector.md)求原函数时，单时刻的分隔强度与改变时钟所需的大盒矩相互制约。[多时刻比较](clock/handoff.md)和[联合抽源](operator/collective.md)把问题分成删边外似然与同一根的成团相关。要区分同一真样本在相离局部核上的乘积，与各时刻分别给定整表后独立补样的乘积。[有限自由盒](transmission/finite.md#一份真场上的多盒)只对前者直接给出所需小量。
* [离散同伦](sampling/README.md)改动整胞而保留公共面，只在一个真实顶点附近估计误差。逐层消去最粗白表时已能固定活跃的边数。[一条边的移动](sampling/edge.md)有任意幂远距衰减，还须控制整条路径的总权。

## 整面生成元上的余项

[逐缝公式](membrane/generator.md)将 W 下的 C 化为一个反对称型 $D$ 在平移光滑外来预测上为零。写 $A$ 为等时线性磁迹，$B_s$ 为间距 $s$ 的两面法向型，令
$$
     C_s^{(1)}(f,g;A)=B_s(f,Ag)-B_s(Af,g)
$$
并对磁迹反复作同一差分。[邻面真片的投影](comparison/cap.md)控制实际外框。[共用一张中面](membrane/double.md)后偶阶有额外 $\sqrt s$ 的增益，允许任意小幂损失。[同胞的反号与异胞的随机二分](comparison/single.md)给单差的 $s^{1-3\Delta/5-\epsilon}$，足以处理[三阶的邻近对](membrane/triple.md)。所有二阶及更高阶差除以 $s$ 均消失。对单差，[有孔测试](mask/puncture.md)给单侧预测的一次展开。[带权邻面截断](comparison/weighted.md)保留了两份热增量的乘积，故[一般单差](membrane/crossing.md)也有
$$
          C_s^{(1)}(f,g;A)=s\ell(fg,A)+O_\epsilon(s^{2-\Delta-\epsilon}) .
$$
这里 $f,g$ 是两侧正时距外来磁词在整面上的预测。$\ell$ 依赖它们在真实中面上的乘积。待证明 $\ell=0$ 以及从磁乘子的交换差回到整个 $D$ 的步骤。[等时线性迹已生成磁芽](surplus/trace.md)。仍需辨别非对角的物理局部算子能否只由磁代数生成。

## 反向曲率的两个方向

给定 W，令 $H'=P_u$，$Q=P_{y^2}$，$\mathcal R(\xi)=Q[H'\xi]-\Re\langle (H')^2\xi,Q\xi\rangle$。在[单侧等价](weakform/return.md)的域上有两个独立充分条件。

* $\mathcal R\ge(\Delta-1/2)H'$ 可用[一枚磁点的振子谱底](copy/oscillator.md)。
* $\mathcal R\le H'$ 则[由归纳极限恢复满射](weakform/onto.md)，将真实平移[分成两份](copy/remainder.md)，从[余项的 Beta 混合](weakform/beta.md)抽出[横向逐窗的信息费用](copy/row.md)，违反由[压强前缀](cofinal/bound.md)给出的线性上界，故余项消失并有 C。

两项都要求对所有测试向量使用同一方向的界。只逐向量选一边没有这一推论。

## 把候选场化到可比较的读数

* [窄频带压力](column/band.md)及[两枚二值报告的互信息](column/bit.md)各自能分开所有磁聚点。前者靠正场截断矩的频率解析性，后者可在同一张平面上读出。[单位强度的有向点表](operator/cloud.md)还把伸缩化为实际增减场端。
* [连续标量](fixed/continuous.md)提供另一项非负性检验，平面路线已有[真实轴窗上界](surplus/rigid.md)。只要检验稠密子集即可。只证一份经验律的平均非负，则得到该律支撑上的结论。
* [一次伸缩的亲和度](operator/equality.md)和[两次伸缩之间的几何平均压强](operator/midpoint.md)给另外两种选择固定场的充分条件。尚未从原格证明取等或所需的压强符号。
* [固定角的全部实现](selection/critical.md)已给不动场端点的统一识别。尚缺[局部访问](selection/level.md)的排除。
