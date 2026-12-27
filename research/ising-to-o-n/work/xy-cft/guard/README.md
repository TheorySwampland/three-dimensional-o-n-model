# 真角保护切分

取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。各项均为研究推导，待复核。不假定全格距极限 W。

| 编号 | 推导与依赖 | 结论 |
|---|---|---|
| G1 | [上半壳振幅](amplitude.md)，用[上半图分支](../../ising-ii/screen.md)和对数 Fourier 截断 | 余面两端的平均纯态熵不超过常数乘 $1+I(X:Y\mid M)+I(XY:T\mid M)$。$T$ 只读上半图 |
| G2 | [矩形与圆盘](square.md)，用 G1、[X411](../twoleg/ramp.md) 和[两圈测量](../entropy/collar.md) | 预读任意一张平面真角子表后，两侧未测块的平均量子互信息至多 $C(1+R/w)$。位置任意，读数按实际律平均 |
| G3 | [有限尖端](cone.md)，用 G1、G2 的经典分离 | 到远端距离至少为 $c$ 倍的最近尖端距离加最小间隙时，费用至多 $C_{c,k}[1+\log(L/d)]$ |
| G4 | [固定方向的完整条带](strip.md)，用 G2–3、[Ising II 四项切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Sum.lean#L59)、[条带率有限](../modular/mean.md) | $i_\nu(w)\le C/w$，$\lvert R i_\nu(zR)-D^{-2}J_\nu(DR,D^2R,zR)\rvert\le C_z/D$。在[物理空间](../armmotion/physical.md)识别轴向率，仍未等同于磁空间的率 |
| G5 | [方环闭口](ring.md)，用 G2、[开缝恒等式](../entropy/slit.md) | $N(a)\le C(1+a/s)+4G(a/16,2s)$。若用[直边薄口](../armmotion/window.md)的费用 $L$，则 $N(a)\lesssim\sqrt{1+L(\log(a/16))}$。G4 不依赖这项 |
| G6 | [信息密度矩](tail.md)，用 G1、[X411](../twoleg/ramp.md) | 任意平面预读后，固定正隙真角的信息密度有一致高于一阶矩。测出其余真角后 $S_M(X)\lesssim I(X:Y\mid M)^{1-1/p}$ |
| G7 | [任意位置的细缝](translate.md)，用 G2、[X411](../twoleg/ramp.md)、[稀疏漏面](../separated/aperture.md)，接续[稀疏双孔](../cofinal/slit.md) | 任意平面预读时小点费用有幂次。给定域内余面，固定有限多线段的细缝同正距域外的经典信息趋零，允许相交 |
| G8 | [测过一片面角后的折线细管](line.md)，用 G6–7、[X418](../aperture/germ.md)、[线段芽](../../ising-ii/tube.md)、[匹配白报告](../pressure/matched.md) | 当预读区边界和线段只有有限交点，测出区内除细缝外的真角后，缝同任意正距远端的平均量子互信息趋零 |
| G9 | [旋转矩形与固定网格](slit.md)，用 G8、[开缝恒等式](../entropy/slit.md)、[逐尺度直边费用](../selection/bootstrap.md) | 全角和格胞平移平均后，给定矩形内余部的量子条件互信息 $\langle I(W:G\mid F\setminus W)\rangle\to0$。固定端点的混合熵差在同一平均下可开缝，不用格距平均 |
| G10 | [Lipschitz 图与圆弧](arc.md)，用[小片循环](../cofinal/open.md)、[格形生成](../cofinal/exterior.md)、[平移局域](../cofinal/speed.md)和 G8 的白表段 | 沿一根横向平移积分虚部，正谱给出图上有界物理算子为标量。G7–8 的细缝结论延至圆弧，给出[物理去缝](../armmotion/seam.md)的两项真角输入 |
| G11 | [固定方向的开缝](fixed.md)，用 G2、G8–10、[斜矩形传递](../comparison/tilted.md)和[物理去缝](../armmotion/seam.md) | 正离有界远端下，整张 Lipschitz 图的边带费用 $O(h+1/R)$。矩形另有尺度平均证明。接[曲边传递](../cofinal/arc.md)后，任一正离远端的固定尺寸逐姿态去缝，无需平均 |

## 真实有限字母的局部更新

| 编号 | 推导与依赖 | 结论 |
|---|---|---|
| G12 | [重叠参考的共同编码](recode.md)，有限概率 | 同一严格正通道对每个实际输出给小损失及小解码误差。各参考允许不同解码。有限染色时不改变已固定的外部父报告 |
| G13 | [逐个本地菜单值](menu.md)，用 G12、[R6](../relative/step.md)、[R28](../relative/matched.md)、[X411](../twoleg/ramp.md)、[X418](../aperture/germ.md)及 G8 的白表段 | 保留标记更新、用固定有限半径额外私参。本地参考的后验分隔误差对每个菜单值都小，可预定任意大固定范围内的补读。尚未把本地参考换成给定无界报告后的真实律 |
| G14 | [实际可见的窗口](share.md)，用 G12–13、[R6](../relative/step.md)及[匹配报告](../relative/matched.md) | 预定任意有限半径 $d$ 后，所有 $D_4(v)\subset S\subset D_d(v)$ 的实际公开字母每个值都给小平均后验误差，无需冻结外值。给定任意公开柱后真角似然仍按格相乘。未统一无界 $d$ |
| G15 | [逐值分隔所需的字母代价](size.md)，用 G12–14、[R28](../relative/matched.md) 的小格真实探测 | 任意固定范围 $d$，G13 所需单字母数与概率倒数的对数均为 $O_d(\log^3(e/\epsilon))$。G14 在旧槽之间的空隙内探测，也只须 $\log(e/\epsilon)$ 的固定幂 |
| G16 | [每份菜单的远端加权](weight.md)，用 G12–15、[S40 的混合范数](../surplus/row.md)及[外壁预测 (3)](../aperture/kernel.md) | 对所有本地值同时保留远端 $L^q$ 加权的整盒变差，$q>1$ 可任取。可额外指定概率仅为距离任意负幂的事件。本地值无概率阈值，仍未覆盖稠密历史 |
| G17 | [无限多份指定字母](infinite.md)，用 G16、[R23 最近邻求和](../rayleigh/sparse.md)及[两荷真盒预测](../aperture/kernel.md) | 第 $j$ 个二进环内按间距均匀散布至多小常数乘 $N_j^h$ 个完整窗口，可逐份指定无限多层。内端密度有连续版本，$L^{4/3}$ 截断尾 $O(2^{-cj})$。一般 $h>1/2$，对称成对时 $h>1$ |
| G18 | [固定间距支集上的全阶展开](polymer.md)，用[单端预测单位](../channel/character.md)、[中心化树](../channel/tree.md)及多盒删边 | 一致覆盖维数 $d<\alpha$，足够大固定间距，真实似然乘积的对数有逐位置绝对收敛展开，带任意 $\nu<2\alpha-d$ 次距离矩。一般 $\alpha>1/2$，整体反号偶 $\alpha>1$ |
| G19 | [一张固定稀疏表的强规格和不动场辨认](cantor.md)，用 G18、[R6](../relative/step.md)、[不动表](../modulus/label.md)及[真球有限带矩](../oddgain/fixed.md) | 稀疏字母根规格有共同正的距离幂、强预紧且确定整份稀疏律。一张覆盖维数任意小的离散 Cantor 表已足以辨认共形端点。未得封闭的一步映射 |
| G20 | [整盒测度与逐值后验](packet.md)，用 G18、G14 和 R6 | 全阶累积量在整个张量变差中带权可和，常数不计每盒读数的字母数。稀疏末端任意指定，细表可读任意深度。整体反号偶的外部允许固定间隔整条直线，根可为任意输出及整份真角 |
| G21 | [正稀疏律与准确倍率步](pin.md)，用 G18、全正一臂、[分离磁核](../../ward/flux/chart.md) | 一张变形 Cantor 表给所有格距严格正的四字母律，单射表示全部磁聚点，倍率步准确且在两种强度间解析。单点原因子和步矩阵有号；在同一固定直径权下，高次项甚至能造成正律之间的不连续 |
| G22 | [正通道的自相似位置表](shift.md)，用 G18、G21 | 一步只复制一枚细字母，真实初始壁上取正核，全部磁聚点单射。按层号有共同解析指数尾。传感壁非统一、位置不平移一致，按原空间无同类尾，移位不紧 |
| G23 | [稀疏真盒与整外部](probe.md)，用 G18、G20、[单镜传递](../screen/crossbox.md)及[字符预测](../channel/character.md) | $D$ 份稀疏整盒与相距 $N$ 的全部外部联合变差至多 $C D a_{NR}/a_R$。给遍强字母后再改单处只付单份。真实相关输入也有 $D\gtrsim N^\Delta$ 的必要条件 |
| G24 | [真实相关输入的平方根读位数](root.md)，用 G23、[R23 最近邻求和](../rayleigh/sparse.md)及单侧删边 | 全部指定值可共用同一远端参考。真实联合变差为 $O(\sqrt D\,a_{NR}/a_R)$。三维均匀分散读位也成立，不限覆盖维数，维持非零标记配对须 $D\gtrsim N^{2\Delta}$ |
| G25 | [固定次数的真实正更新](draw.md)，用 R6、R28、[稀疏位置族](../rayleigh/draw.md) | $m=\lceil A b^{2h_0}\rceil$ 次预抽位，每次只取一色。达到 G24 有放回方案的必要幂，保留真实收缩、匹配分隔、计划平均核的对数交错差和稀疏边缘封闭。未对指定计划给后验保证 |
| G26 | [对称多仿射读数](polar.md)，用 G25、[已有低次数方案](../pruning/degree.md)的逐树合并 | 真实正通道的计划读位数与总次数分别为 $O(b^{2h_0})$ 和 $O(b^{h_0})$，逐计划正。平均后保留稠密灵敏度及 R28，未转移原低次数方案的相邻档补读 |
| G27 | [临界读位数的确定子格与逐档补读](ladder.md)，用 G26、[I43](../interior/sparse.md)、[逐树低次展开](../pruning/degree.md) | 正向更新在确定的 $O(b^{2h})$ 个细位置读取，概率总次数 $O(b^h)$，有中心留空与不交移位，保留相邻两档任意预定混合下的真实分隔 |
| G28 | [六份有限表上的五维体积](volume.md)，用 [Wf69](../weakform/six.md)、[凸输运](../exit/monge.md) | 逆凸输运的五次体积加小正则后投到六份真实字母。若投影对真实六字有略高于对偶阶的次指数弱矩，则维三读数为零。未证该矩 |
| G29 | [固定精度高斯表上的准确六字补全](wick.md)，用 G28、[R44](../relative/difference.md) 与 Wf69 | 一份线性磁窗表加固定强度噪声。逐格对至多六份报告作正的联合读出，真实交错密度完全恢复。只须补全这张噪声表上的一枚共闭四向量，可用更精细白表。未得五向量的次指数矩 |
| G30 | [圆周私有数与后验速度](circle.md)，用 [I45](../interior/switch.md)、[Wf64](../weakform/tetrahedron.md) 与[有限极点](../modulus/finitepole.md) | 圆周连续表精确解码真实字母，保持分隔。有限点后验与远端标量配对给漂移。允许任意正定保测扩散，只需检验对数邻域内的解梯度。未得此局部量的小量 |
| G31 | [维三点态在整球上的真磁微分](contact.md)，用[小帽](../screening/boost.md)、[单腿减项](../isolation/insertion.md)、[四面体](../weakform/tetrahedron.md) | 以一枚局部磁振幅微分校正接触，得从真窗外形式到整球光滑三密度余链的链映射。近闭四形式在窗内任一点仍读出同一漂移。尚未消去该数 |
| G32 | [整球三密度的两个转动体积](transgression.md)，用 G31 及[紧群分解 S57](../screening/lie.md) | 漂移等于固定四链上的密度积分减去两倍一次球谐系数之差。全程只用紧转动及有限次微分，尚未消掉该差 |
| G33 | [整球原函数的一枚定点磁导数](orbit.md)，用[近闭一形式 S55](../screening/orbit.md)、[整球原函数 S56](../screening/sweep.md)与[有孔表](../comparison/star.md) | 取有限远球平均作为原函数，单点加法导数及任意固定次导数在其余位置的绝对积分均由局部表一形式给出。两远点混导数指数小。仍未给原函数的局部表分解 |
| G34 | [两个正离区域的原函数混差](patch.md)，用 G33 及[整球运动 S56](../screening/sweep.md) | 一端半径至多间距的 $c N^{-2/3}$ 倍、间距至少 $C Ns$ 时，真场四角混差指数小。在半径 $c sN^{1/3}$ 的单球内，普通差可直接用局部直线积分 |
| G35 | [互离真球网的条件分隔](mesh.md)，用[双真盖 A50](../armmotion/lid.md)、[原格普通桥](../twoleg/ramp.md)和[强投影](../aperture/germ.md) | 存在半径 $w$、中心距至少 $6w$ 的真球网，给定网后相距 $a$ 的两端条件信息至多 $C w^{-C}e^{-ca/w}$，允许撤去固定数目球及加入任意格前缀 |
| G36 | [逐格给定后只剩互离球上的读数](reveal.md)，用 G34–35 及[单球差](../operator/cap.md) | 整球原函数减去整网预测后是局部读数之和，误差伸缩指数小。整网预测的任意两远球删位混差仍小，单次删球和各局部项不付全局球面分辨率费用 |
