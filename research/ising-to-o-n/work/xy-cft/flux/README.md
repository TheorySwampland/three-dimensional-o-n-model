# 从室荷的实通量到有限阶

三维临界自由 XY。以下是待复核的研究推导。用同一组真壁角，保留荷在原格上的空间反射作用。

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl1 | [实局部轴向读数在任意分离正底词中的增益严格超过面积幂](axial.md#结论) | [非磁底](../pairball/charge.md)、[守恒初级总重数](../oddgain/conserved.md)、[厚插入的外点读法](../extended/collision.md) |
| Fl2 | [所有可在大盒上按实数相加的对数截断通量均为零](period.md#面积计数) | Fl1、[真格对称](../extended/alphabet.md)。先按整周期平移平均，再保留法向镜偶、切向镜奇 |
| Fl3 | **[每枚物理荷有限阶，固定能带生成的有限子群有跨聚点共同阶数和底能上界](torsion.md#结论)** | Fl2、[周期整数网](../sixshell/gridphase.md)、[重边簇去环](../sixshell/balance.md)、[跨场商群](../fixed/quotient.md) |

这里使用荷群的全部实同态，最初的面标签甚至无须一阶矩。有限循环群上若直接把剩余类换成整数，室内会出现整倍数的额外源，Fl2 不能用于这个替换。

## 直接对有限群作差

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl4 | [同一份两色开闭给十六张壁角表](reset.md#分类)。整批翻号保留相应反射荷，至少一色的活跃号设成相同时改为真空类 | [无号比较](../risk/uncolored.md)、[点词](../extended/sectorlaw.md)、[室荷](../extended/chamber.md) |
| Fl5 | **[内部反射 $\iota$ 满足 $2(1+\iota)=0$](reflection.md#结论)**。在奇阶部分只能取反 | Fl4、[局部面和](../sixshell/cellular.md)、[两色截断穿越](../risk/bands.md)。直接在有限群中作差 |
| Fl6 | **[一个正点背景中的四个色号交集在同一份实际开闭上均须有跨环连续统](contact.md#结论)** | Fl4–5。若 $(1+\iota)\chi\ne0$ 还须三种色号同时接触。没有要求逐格同路 |
| Fl7 | **[底能至三的长环中每色号恰有一枚穿越簇，失败概率至多为对数长度平方根的负指数](count.md#结论)** | [正点两壁](../pairball/wall.md)、[环同号检验](../clock/three.md)、[截断多簇](../risk/bands.md)、[两壁混合](../pairball/mix.md) |
| Fl8 | **[四个端簇两侧各自的真空配分比](socket.md#两端的独立分类)**。两色分别异号均有正比值，合并成两色同时异号则两侧各自消失 | Fl4、Fl7、[未着色密度](../risk/uncolored.md)。先选固定足够长的环，后取原格极限 |
| Fl9 | **[正点外图每个端簇所碰的荷和为零，两色端簇所碰编号的交也有零荷和](family.md#结论)** | Fl7–8、[远点测量](../pairball/faithful.md)、[非中性点词](../extended/sectorlaw.md)。极小零和点词的每个色号都由同一外簇接到所有点 |
| Fl10 | **[每枚实际贯穿簇在两段分别有固定下界的磁化质量](mass.md#结论)**。缺任一枚都会改动开面上的磁荷判别 | Fl4、Fl7–8、[全网开面辨认](../extended/openmesh.md)、[正点真壁](../pairball/wall.md) |
| Fl11 | **[非磁底能至少为磁四荷与六臂幂之小者](fourth.md)**，若至少一份磁聚点 $L_4>3$ 则 W | Fl10、[真实配对](../risk/jointarms.md)、[磁荷严格凸性](../surface/curvature.md)、[无三次正底的选择](../arrival/select.md)。未证明该磁谱不等式 |
| Fl12 | **[中带任意删弱下，任一单荷质量与两端磁四荷矩之和至少为 $c t^{d_\chi}$](weaken.md#结论)** | Fl7、Fl10–11、[单轴比较](../risk/uncolored.md)、[删边比较](../../ising-ii/annulus/twist.md)。在两端保留完整格盒，不要求中带磁场有极限 |
| Fl13 | **[两环夹层的每对同号端在原振幅上有趋一概率绕开横色可指定的任意固定片](detour.md#结论)**。四个强接触集各自有一份条件开路的整个横穿段 | [Z117](../sixshell/matching.md)、[单调重采](../armmotion/update.md)、[条件路形](../closure/path.md)。不同指定可用不同路 |

## 正底背景中的磁矩

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl14 | [与全正小壁作半和差，给任意中性正底词背景下的逐磁词上盖和同步二次式](polar.md#逐词上盖) | [非负正底点](../fixed/bright.md)、[两角比较](../../ising-ii/annulus/twist.md)、[同步重叠](../oddgain/neutral.md) |
| Fl15 | **[任一非零物理荷同首个磁单态的三点常数严格负](thermal.md#结论)** | Fl14、[首单态正定标](../oddgain/simple.md)、[守恒层](../oddgain/conserved.md)、[完整应力](../pairsector/conformal.md) |
| Fl16 | [正底对严格压低任意非空中性磁荷词的模](strict.md#结论) | Fl14–15、[磁荷底词的正定标](../oddgain/positive.md) |
| Fl17 | **[内部非零权 $k$ 与物理非零荷 $\chi$ 的共同能量严格高于 $d_\chi+L_k$](offset.md#结论)** | Fl14–15、[整荷到达](../pairball/reach.md)、[单腿的局部测试](../oddgain/control.md)、[逐磁荷最低层](../surface/curvature.md)。在空隙两侧重复同步正因子，取等给矩阵恒等式，再用首单态二阶平移项消去 |

## 用局部删弱增大磁传递幂

把[中带比较](weaken.md)里的两项分开处理。局部小洞本身能激活每一枚额外正底，须先在真正的铁磁图内取得只传磁读数的近似。所用热扰动从[首个磁单态](../oddgain/simple.md)取得，无须已知原格键能的定标。

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl18 | [有序删弱的磁单态系数相同当且仅当全部球外磁矩相同](ordered.md#结论) | Fl14、Fl17 的二阶微分、[厚插入](../pairball/radial.md)、[磁单态正性](../oddgain/positive.md) |
| Fl19 | **[有额外荷时自由洞的首单态系数严格负，绝对值与半宽的 $e$ 次方可比](hole.md#结论)** | Fl18、Fl15–16、[自由洞的全部荷](../sixshell/cut.md)、[单镜到壁](../screen/crossbox.md) |
| Fl20 | [合并子盒的费用及线性和的多代界](buffer.md#盒林的线性部分) | [厚插入](../pairball/radial.md)、[真壁传递](../screen/crossbox.md)、[删边上盖](../../ising-ii/annulus/twist.md) |
| Fl21 | **[逐代复制的小洞只由磁点词替代到任意精度，同时有非零的一阶磁效应](dilution.md#结论)** | Fl19–20。要求全部额外荷的底能高于 $e$。替代在根盒真壁，不把点乘积认成概率 |
| Fl22 | [在分离尺度上重复删弱，四荷传递幂严格增加](attenuation.md#两端固定的权四磁窗) | Fl17、Fl20–21、[四荷的单态系数](../oddgain/positive.md) |
| Fl23 | **[任一份磁聚点上 $L_4\ge3$ 即有 W](threshold.md#结论)** | Fl11–12、Fl21–22、[单点选择](../arrival/select.md)。先固定传播步数，送小洞层数消去单端，再增大传播步数 |
