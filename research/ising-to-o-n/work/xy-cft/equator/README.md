# 强场整圈的条件信息

在三维最近邻自由 XY 的磁化率端点工作，固定一份伸缩不动的磁聚点 $P$，使用完整物理网。下列均为研究推导，待复核。$m=T^{1/(3-\Delta)}$ 是场强给出的逆长度，$m(P)$ 是该不动场的角势。

| 编号 | 结果 | 依赖与范围 |
|---|---|---|
| E1 | [强源真弧上的半径平均](../selection/hinge.md)。一段真弧外侧厚 $w$ 的短帽对尺度 $l$ 的整份框外的量子条件信息，沿球面半径积分至多 $C_\epsilon m^\epsilon(w/l^2)\log(e l^2/w)$ | [强源开缝](../selection/opening.md)、[共弦](../secant/crescent.md)、[直边薄帽](../selection/patch.md)、[盘外制备](../selection/prepare.md)。$w\le c l^2$，不限制 $l$ 的下界 |
| E2 | [正角表的绝对值和小角质量](coarse.md)。$m(P)+\mathcal F(P)\le0$，相反数的两倍正是 $h\lesssim m^{-\sigma}$ 的强源条件信息尾和极限，任意 $0<\sigma<1/3$ | E1、[缩隙](../hitting/narrow.md)、[真源纬圈](../secant/latitude.md)、[赤道接触项](../secant/crease.md)。尚需排除小角集中 |
| E3 | [两个支点的真弧薄口](pivot.md)。E1 的 $w/l^2$ 可以换成 $w/l$，对大圆另有不经半径平均的 $C_\epsilon m^\epsilon(w/l)\log(e/w)$ | E1、[两支点](../entropy/band.md)、[开缝](../selection/opening.md)。在任意小框内保留完整远端 |
| E4 | [分段换弧与加长](shoulder.md)。大圆上的薄口可以按长度加长，在整份半框条件下保持相对厚度乘对数 | E3、[横截框](../selection/fold.md)。容许局部几次小斜率换弧，非大圆需相应半径平均 |
| E5 | [实源两次推进](boost.md)。以整半球为参考，间隔 $R$ 的两处厚 $h$ 变化，条件信息至多 $C_\epsilon m^\epsilon(1+d/R)(h/R)^2\log(eR/h^2)$ | E4、[有源 de Sitter 作用](../fixed/desitter.md)、[两次反向推进](../pairsector/boost.md)。$d$ 是一侧长度，允许内外同时变化 |
| E6 | [球面格胞的真弧误差](cell.md)。整网 Haar 平均后，任一真弧的一格宽带相对固定整框外的量子条件信息趋零 | E3 的旋转几何、[在横截处变宽](../membrane/pinch.md)、[真实制备](../selection/prepare.md)。在固定强度下，允许框缩至格距的十分之一次方 |
| E7 | [带余量的给定替换和逐胞积分](mark.md)。把两份给定间的正增量在球面上沿运动轨道积分，两端正离时可按 E6 在横截带换回真实给定 | E6、[链式](../fixed/matrix.md)、[精确对偶](../cofinal/exact.md)。上界需保留两端的伸缩余量 |
| E8 | [逐胞估计的尖端分档](fine.md)。沿单调弧穿越，在添加片同另一端共有二次接点时可以先在 $e$ 截短，归一前余量上极限 $C_\epsilon m^\epsilon e\log(C/e)$ | E3–4、E6–7。固定运动后送格胞宽度趋零，只在离端点正距的活动弧上读取逐胞密度 |
| E9 | [球面双弧的整外部](biarc.md)。固定端点与切线，转动内接点，得到接点邻域逐胞密度积分至多 $C_\epsilon m^\epsilon R^{-1}\log(e/R)$，强场时另有 $C_\epsilon m^{-1/4+\epsilon}R^{-2}$ | E3、E4、E7、E8、[开缝](../selection/opening.md)。两半径需联合平均，曲率互离 |
| E10 | [内带的相切](interior.md)。同右弧不同左弧，以整半球补足外面，在右侧第 $q$ 档读出的积分乘 $q^2$ 至多 $C_\epsilon m^\epsilon R^{11/10}\log(e/R)$，强场时另有 $C_\epsilon m^{-1/4+\epsilon}$ | E3、E5、E7、E8、[开缝](../selection/opening.md)。截短后中间换底，保留真实外部半球 |
| E11 | [端弧加权读数](pressure.md)。双弧夹住两份给定后用 $R=q^{24/25}$，按速度加权可对第 $q$ 档求和，总上盖 $O(m^{-1/1000})$ | E7、E9、E10。先限于固定有限档，再由共同上盖求和 |
| E12 | [强源整圈](loop.md)。在每个伸缩不动磁聚点有 $m(P)+\mathcal F(P)=0$ | E2、E9、E11、[真源纬圈](../secant/latitude.md)、[接触项](../secant/crease.md)。最短弧改用纬度与半径的独立平均，先格胞、再开角、最后强场 |
| E13 | [按绝对长度读取真实访问](length.md)。沿每个有界长度的实际极限曲线，不动时刻的磁矩导数几乎处处来自共同有界的三次插入。依次访问的连续不动场曲线只能在同一势水平 | E12、[球面常数的共同逼近](../hitting/infinitesimal.md)、[访问平均](../analytic/average.md)。不需排除非磁荷。连续选点的每个正长水平段迫使实际绝对长度发散 |
| E14 | [原格散度对体源的实际微分](insertion.md)。在有界长度极限段，固定紧支体源的对数配分导数可先逐点插入后求和。第 $p$ 阶的绝对积分至多 $C^{p+1}(p!)^\lambda$，$\lambda<1$ | E13、[原格磁矩速度](../copy/speed.md)、[一荷预测](../pulse/response.md)、[偶预测](../pulse/direction.md) |
| E15 | [有号读数的正场壳](shield.md)。对局部无共同模界的读数，远处换源代价只乘自由壁一阶范数。局部体源微分也保留指数 | E14、[混合压强与逐角删边](../screening/wall.md)。另在删去局部小盒的图上比较同一壳 |
| E16 | [真实长度上的体源估计](density.md)。源尾为 $A(1+\lvert x\rvert)^{-4-\delta}$ 时控制真实曲线 Lipschitz 常数，中心扰动与远处换源的混合差指数小 | E14、E15、[普通体窗矩](../hitting/sphere.md)、[偶预测](../pulse/direction.md)。代价仅为 $A$ 的固定幂，允许任意固定阶参数导数 |
| E17 | [角势在不动集上的 Lipschitz 延拓](extension.md)。用局部点均值的曲率变量定义全体磁聚点上的函数，沿任意真实有限长度段有共同上盖，导数在不动时刻几乎处处为零 | E12、E13、E16、[球面孔扣除](../hitting/marginal.md)、[互离窗逼近](../hitting/infinitesimal.md) |
| E18 | **[有限长度的极限曲线只能沿角势上升](ascent.md)**。等势不动端之间的整段都不动。连续选点及有序 Cantor 反复下降上的每一场都有非磁三次底或至少二维的磁三次层 | E17、[连续角势](../secant/continuity.md)、[轴迹取等](../pairsector/flat.md)、[三类访问](../secant/crossing.md)、[秩一同段长度](../comparison/variation.md)。第一结论无重数假设 |
| E19 | [交换两点的局部伸缩恒等式](dilation.md)。若能把真实磁归一的单迹配对经固定中心的特殊共形变换写成一份双迹配对，角势加端点校正后可读二次速度 | E12、E17、[实际磁权](../mobility/ward.md)。条件推导，原格双迹传递未在此假定成立 |
| E20 | [正源下两枚磁三次标量](pair.md)。存在旋转协变的连通配对，近端扣真空后多于一次幂，正场远端指数小 | [单枚三次接触](../hitting/marginal.md)、[偶层下界](../stress/fusion.md)、[正场壳](../screening/wall.md) |
| E21 | [球面对称化的真空系数](coefficient.md)。在 E19 的极限配对中，第三点交换抵消两份对数，正二次系数为 $\pi^4\|U\|^2/3$ | E19、E20。先对称截断，须在原格接入这种读取 |
| E22 | [一枚真格标量原函数](primitive.md)。用完整物理向量的低层梯度逐步消去原格散度，再由无常值的原函数估计恢复标量的三次壁上盖。总应力在一段伸缩范围内近似守恒 | [闭性](../extended/curl.md)、[全物理低带](../extended/frame.md)、[全空间径向展开](../pairball/radial.md)。不加底能假定，只在真实壁的一阶预测读出 |
| E23 | [任意固定枚有号读数的真格分离](double.md)。两端可同时带只知零场自由壁一阶费用的有号读数，正场分离、远处变源保留指数 | E14、E15、[正场壳](../screening/wall.md)。局部各盒需先移掉场，磁点可单独投影 |
| E24 | [真实单位下的单腿计数](contact.md)。近守恒总应力的局部伸缩系数给删孔时应减的共同磁项。相邻孔差保留一次散度费用 | E22、[平移 Ward](../extended/translation.md)、[一荷预测](../extended/contact.md)、[实际二点单位](../mobility/ward.md) |
| E25 | [有场下的两枚真实标量](transfer.md)。双插入在相碰处扣真空有严格高于一次幂，极矢量档有严格高于二次幂，允许固定有限次源微分 | E22–24、[偶预测](../pulse/direction.md)。只用各自的壁一阶费用，不需要对有场的原始标量绝对值估计 |
| E26 | [逐点移动孔的两条原格 Ward 式](ward.md)。对数配分的真实源变分是扣除后的单迹积分。固定中心的特殊共形移动直接给两枚真迹的连通配对 | E22–25。第二式需避开中心一份指数小孔，利用极矢量增益使内圈通量指数小。两式均可再作固定次光滑参数微分 |
| E27 | [双插入的一次空间矩](tail.md)。源集中中心距标量 $D$ 时，特殊共形响应保留 $D^{-3-\epsilon}$。变分点离中心很远时另有距离的 $-5/2$ 次幂，正场壳下还有指数 | E22、E23、E25。先对相碰的标量作一次有向积分，保留极矢量增益 |
| E28 | [完整物理态的两点系数](physical.md)。E20–21 延至整份三次散度峰，隐藏荷的真空二点也计入 $\pi^4\|U\|^2/3$ | E20、E21、E22–25、[物理点制备](../fixed/board.md) |
