# 薄壳分隔与第一轮得分

以下为三维自由 XY 在 $\beta_\chi$ 的条件推导，待复核。M1–42 统一假设[非零全格距极限 W](../normalization.md)和[有限自由环的固定剂量检验 U](../winding/replace.md)。后续的[原格输入](../twoleg/design.md#单步的原格输入)已给出 U。记 $q=2\Delta\in(1,3/2)$。

| 编号 | 结果 | 上游与适用范围 |
|---|---|---|
| M1 | [任意长宽比的真角分隔](shell.md#中面逐片揭露)在厚 $r$、内半径 $L$ 的立方壳给 $I\le C_k(1+L/r)^2r^{-k}$ | X100、X121。中间真面按字典序分片，前缀只占固定个轴向长方体。计划平均，先送格距 |
| M2 | [整块删读的四项差](shell.md#只用实际报告的四项差)在同一份连续报告上任意快降，允许壳内已有空洞 | M1、[实际密度实轴微分](../gradient/cross.md)、[任意测量子表](../paths/motion.md)。两端直径至多为厚度的固定幂 |
| M3 | [薄壁 Fisher 信息](area.md)在 $m$ 张平面的 $w$ 邻域至多 $C_\epsilon m L^2(w+L^{2\epsilon})$，另有通用邻域体积界 | X122 的逐次更换标尺。允许有界算子压缩及独立加噪 |
| M4 | [第一轮的逐级粗化](grid.md)把 $N$ 阶 Ward 配对移到体积分数 $O(N^{-1+\epsilon})$ 的格网，误差为 $o(N)$ | M2、M3、[镜奇界](../separated/spectrum.md)。所有固定光滑磁窗词。剩余有号配对未消去 |
| M5 | [盒维小于二的无噪磁迹](trace.md)有 $L^p$ 有界得分，适用于全部支在该集的有限二点范数分布 | M3、[二点闭包](../locality/smooth.md)、[最小维数测试](../locality/dust.md)。未达[上盒维数二的单点芽](../locality/tip.md) |
| M6 | [单位体积的 Fisher 极限](density.md)把共形降到一枚半空间增读磁根的实际同步导数消失 | M2–4、[真实创新](../gradient/innovation.md)、[固定小盒检测](../packing.md)。未证该导数消失 |
| M7 | [上下两张已读板](slab.md)给夹层内增读的切向裁剪，四个侧面可都不读 | M1–2、[薄层串联](../separated/plate.md)、[硬角旁白表](../separated/raw-touch.md)。切向余量至少为间距乘对数平方 |
| M8 | [只留一族平行板](plane.md)，外框可在整组时删去，保留外框可拆成只含一两张内板的得分 | M3、M7、[接触腿](../mask/contact.md)。尚缺[相邻对的有号和](../mask/current.md#尚缺的有号和) |
| M9 | [每格一枚互离小窗](point.md)即使半径除以间距按负幂趋零，也能保留第一轮真磁词的 Ward 配对 | M3、[镜奇块打包](../packing.md)。窗宽 $m^{-\beta}$、间距 $1/m$，配对要求 $1<\beta<2/q$，非共形的 Fisher 下界允许 $\beta<3/q$ |
| M10 | [每格一位](bit.md)的非共形 Fisher 指数为 $(3-\beta q)/(3-q)$。任意 $1<\beta<3/q$ 仍保留真磁词配对 | M9、X122、[单根全阶位置差](../gradient/regular.md)。每格独立公开选色，先在条件均值中去截断再高阶匹配。尚未得到严格小于该指数的上界 |
| M11 | [稀疏一位与完整白表](walsh.md)在精度 $\lambda\le\log m$ 时 Fisher 之差至多 $m^{-c}\exp(C(1+\lambda)^C)$。精度按足够小的对数幂增加时可取到 M6 的同一常数 | M10、[磁张量阶乘](../arm/moment.md)、[同步复邻域](../../ward/motion.md)。[原格真号](../paths/root.md)另有同常数的次序极限，未得格距速率 |
| M12 | [两板的阶梯分隔](front.md)允许两侧都有大缺口，条件是切向相距至少板间距乘对数平方。任意分块扫描所得单阶梯面增量在正反方向都是得分鞅差 | M2、M7、[相邻对](../mask/current.md)。须有共同外框，仅压去异侧远板，仍余同侧远端与交错一次差 |
| M13 | [端内的两排短竖墙](comb.md)可取代两张水平板，不读中间区域，保留同一真磁词的第一轮主项 | M3、M7、M12、[整面后远框](../mask/far.md)、[有框分解](../mask/frame.md)。墙在切向仍铺至外框 |
| M14 | [外框中的稀疏双板](crown.md)只取孤立小片，全部高度的切向投影彼此相距至少片径乘正幂，仍给第一轮主项 | [普通桥的稀疏真面](../mask/scatter.md)、M1–2、M13 的原格转移、[有框分解](../mask/frame.md)。用外框封住被删位置，只在证明中补全框外真角。未得双板有号和小量 |
| M15 | [薄集的单档得分](germ.md)在同一真场上强收敛，按紧集包含作条件投影。固定 $d<2$ 及覆盖常数时，趋向单一平面的法向得分一致趋零 | [整串白表的磁场芽](../mask/tail.md)、M5、[真端信息](../transmission/cost.md)。无趋零速率，不任意更换跨参数的事件代表 |
| M16 | [薄层内的法向得分](rate.md)对覆盖数 $O(u^{-d})$、厚 $\delta$ 的紧集，给 Fisher 信息上界 $O_\epsilon(\delta^{2-d-\epsilon})$。非共形时 $q<d<2$ 的三维薄层内有同幂下界 | M15、[白塔增量](../mask/tail.md)、反射正性。每档偏移同时平移全部此前档。下界未限于两张精确平面 |
| M17 | [单张板的精确面积上界](normal.md)对半径 $P$、厚 $2w$、自然长度 $\lambda$ 的实际白表，法向 Fisher 信息至多 $C P^2 w/\lambda$，无对数及小幂损失 | M16 的平移平均、[加读体积界](../mask/tail.md)。目标表最后独立追加。未给切向得分或任意历史下增量的同一界 |
| M18 | [任意平面紧片的双线性型](form.md)延拓两张薄集的联合得分配对，界为间距 $s$ 的任意负小幂乘测试的法向二阶平移模量，不付覆盖数 | M2、M3、M15、[整面芽 Markov 性](../mask/cantor.md)。细档增量先裁到本面再用另一面的半群差。可识别两面磁迹变分，尚无 $o(s)$ |
| M19 | [整面预测之间的反对称型](limit.md)有与外框无关的极限。对单侧磁词的整面预测，精确满足 $B_{s+t}(f,g)=B_s(f,P_tg)+B_t(P_s f,g)$ | M14、M18、[整面后的远表](../mask/far.md)。扩框后才撤旧框，在两板内逐步改精度。未给整面二阶算子界 |
| M20 | [整面加法公式的一次项](generator.md)给法向平移光滑向量上的反对称型 $D$。它在切向平移与伸缩下不变，逐缝恢复全阶 Ward 导数。$D=0$ 与磁场共形等价 | M19、M8、[共同变形闭包](../locality/smooth.md)。未证 $D$ 消失，也不假定它是二阶空间上的有界算子 |
| M21 | [等时磁多项式的接触估计](equal.md)给 $B_s=sD_{\rm mag}+O(s^{1+\gamma})$，$\gamma<2-q$。任意重叠切向窗上双交换子为零 | M19、[跨边配对](../../os/cluster.md)。最近对先扣二点，导数不必各自可积。所得导子取值于代数对偶，未知是否有局部二阶代表 |
| M22 | [混合交换子的高阶界](mixed.md)使任意外来磁词的四阶及更高端点差为 $o(s)$。三阶在 $q<4/3$ 时也为 $o(s)$ | M19、[单层磁差](../mask/current.md)。扩框时保留完整乘积在真层中。一般三阶在 $q\ge4/3$ 时只给乘法相容性到 $o(s)$ |
| M23 | [混合二阶交换子](double.md)在外来词离本面有正间距时为 $O_\epsilon(s^{5/2-q-\epsilon})=o(s)$。任意偶数阶比 M22 第一行多 $1/2$ | M1–3、M19、M22、[双白环](../mask/buffer.md)、[截断与读盖](../comparison/cap.md)。先截上板再扩框，对下板单独用真盖。奇数阶仍留共同下端权重 |
| M24 | [对称两层的分胞预测](tile.md)在 $h=s^{2/5}$ 胞上用 $0,\pm h/\log^4(e/s)$ 三层，给任意一组归一磁差的条件均值二阶界 $C_\epsilon(s/h)^{1/2-\epsilon}$。允许切向远真角 | M23、[有盖的双白环](../mask/buffer.md)。近胞用缩小真盖，远胞回到实际二点差。可先加白盖再删去未用胞 |
| M25 | [三枚磁迹的混合交换子](triple.md)为 $O_\epsilon(s^{3-13\Delta/5-\epsilon})=o(s)$。合并 M22、M23 得任意二阶以上均为 $o(s)$ | M24、M7、[单差](../comparison/single.md)、[双白环](../mask/buffer.md)。三组随机互离胞只付一次整组预测。近对均值乘单差，中心化近对用局部相关平方和 |
| M26 | [反射空间的对称型](reflection.md)由正侧几何导数扣去本侧各缝得分得到。其等时乘子交换差精确给出法向速度项，传播交换差再多出 $B_t$ | M19–21、[时间仿射正型](../coboundary/affine.md)。不需等时磁迹稠密。尚未证明正性或消去传播项 |
| M27 | [对称型的真实向量](vector.md)对每个正间距磁词 $f$ 给 $q_f\in L^{1+\beta}(\mathcal J_0)$。单层 $B_t(g,A)$ 的向量范数允许 $t^{-\epsilon}$ | M26、[远端镜奇投影](../mask/remote.md)、[无限中面](../mask/middle.md)。不要求整面迹生成。未得二阶算子界 |
| M28 | [单侧正间距](endpoint.md)时，$B_s(g,f)$ 对完整下端 $g$ 的向量满足 $\|k_s(f)\|_{1+\beta}\le C_\epsilon s^{1/2-\epsilon}$，正时间平移平均后的 $q_f$ 在同类空间具有任意低于半阶的时间正则 | M23、M26–27。扩框时上片始终局部。距单磁迹所需 $\Delta$ 尚差 $\Delta-1/2$ |
| M29 | [正侧得分配单枚磁迹](curvature.md)的时间高阶差为 $O(s^{1+1/20})$，故 $E[r_F P_s A]$ 有一次展开。正时间平移平均的 $f$ 对应 $B_s(f,A)/s$ 有极限 | M27–28、[真外角高阶差](../channel/mesoscopic.md)、[开孔预测](../mask/hole.md)、[读盖二阶](../mask/entry.md)。先减去漏孔预测，再加局部双盖。未消去一次系数 |
| M30 | [单差跨过两个热预测](crossing.md)有 $C_s^{(1)}(f,g;A)=s\ell(fg,A)+O_\epsilon(s^{2-\Delta-\epsilon})$ | M23、[带权截断](../comparison/weighted.md)、[单磁迹及孔外近似](../mask/puncture.md)。两热差与一磁差的乘积在给盖后再分邻孔。三差一起扩框。未证 $\ell=0$ |
| M31 | [旋转与对称型的交换](boost.md)在正时距体窗上给切向特殊共形的等时作用，差项恰为 $-\ell(fg,x_i a)$ | M26–28、M30。将两枚法向差商用同一步长相加，未假设它们各自可微，亦未证明传播项消失 |
| M32 | [孔外一次点值](puncture.md)给 $\Lambda_{x,r}\in L^{2-\eta}(\mathcal O_{x,r})$，范数至多 $C_\eta r^{-\Delta}$，孔缩小时按条件投影相容。与任意热预测乘积配对的极限积分恰为 $\ell$ | [孔外多项式](../mask/puncture.md)、[空球位置差](../gradient/regular.md)、M30。与孔外磁迹正交。尚未取得三维内盒上的表示 |
| M33 | [任意正距真盒的小孔响应](half.md)对一侧有界测试仍有二阶 $O(r^{1+\kappa})$，允许测试读取整个正距盒。由此把 $\ell$ 点值延到正负两侧各自任意高矩读数 | M32、[双白环](../mask/buffer.md)、[穿孔普通桥](../mask/hole.md)。两侧按各自范数计，不预设三维内盒表示 |
| M34 | [任意三维外域的后验总变差](outside.md)在二阶至多 $C(r/R)^{1+\kappa}$，无竖直间隙。一次点值对整个外域有 $L^{8/7}$ 代表，范数至多 $C R^{-\Delta}$，与零面孔外点值相容 | M32、[面角投影](../fixed/footprint.md)、[半壳下的单侧预测](../mask/exterior.md)、[多段条件秩](../twoleg/segment.md)。未证明该代表只读盒表面 |
| M35 | [盒表面与余下的面角](boundary.md)。$G_{x,R}$ 只读盒表面芽及平面方孔外的四份记录。仅由表面读取与整个 $\Gamma$ 为零等价 | M32、M34、[真盒 Markov 性](../aperture/germ.md)、[奇磁首项](../separated/spectrum.md)。仍需去掉平面方孔外的依赖 |
| M36 | [迹势与等时次数](euler.md)。互离等时磁词有 $E[v(1-P_s)A]/s\to c_0 E[NA]$ 及 $E[(v_s-v)(A_s-A)B]/s\to D_{\rm mag}(A,B)+2c_0 E[(NA)B]$ | M21、[迹向量](../pruning/potential.md)、[应力 Ward 式](../separated/sensor-ward.md)。先撤势的截断。未证明 $c_0$ 或 $D_{\rm mag}$ 为零 |
| M37 | [真图和有限白板](graph.md)。任意一致 Lipschitz 图下全部真磁记录的预测平方，由宽 $w$、半径 $R$ 的白板逼近至 $O(R^{-1/10}+w^\rho)$ | [预读真角远端](../fixed/relay.md)、[穿带图形](../aperture/germ.md)、M1。$w$ 和自然单位为预定负幂 |
| M38 | [线性增长光滑图](shape.md)的预测平方有两侧导数，线性依赖位移 | M37、[有限阶的共形坐标](../pruning/jet.md)、[薄板高阶微分](../pruning/order.md)。逐半径保留曲率 $O((1+|x|)^{-1})$ |
| M39 | [折面预测的一阶导数](hinge.md)是能量密度的一侧一次矩，允许任意全局 Lipschitz 法向位移 | M38、[紧支图](../pruning/shape.md)、[二次速度正性](../pruning/positive.md)、[能量三矩](../pruning/density.md)。未认定折面导数为旋转生成元的正谱部 |
| M40 | [真图与外表的信息差](information.md)。四张光滑图下侧同一张正距白表的互信息混合差为 $O_\epsilon(t^{2-\epsilon})$，允许间距按足够小正幂缩小 | M37–38、[条件信息的远端](../guard/translate.md)。先固定 $t$ 再送格距，外表在取图导数时固定 |
| M41 | [互离水平薄层](seam.md)。两块高 $t$ 的上移新增域在给定下侧后的原格条件信息为 $O_\epsilon(t^{2-\epsilon})$，两份真实预测增量的交叉为 $O_\epsilon(t^{3/2-\epsilon})$ | M40、[薄带长走](../mask/hole.md)、[两根的贴边比较](../separated/raw-touch.md)、M39。两块支撑有固定正距 |
| M42 | [相交图与转角](angle.md)。两图预测平方差的一次项由两速度之差的绝对值积分给出，绕直线的真欧氏角频率有精确的 $L^{-1}$ 尾系数 | M39–41、[正能量三矩](../pruning/density.md)。未把角频率与反射空间的旋转生成元相同化 |

## 任意磁聚点

以下不假设 W。各项为三维最近邻零场自由 XY 在 $\beta_\chi$ 的研究推导，待复核。

| 编号 | 结果 | 上游与适用范围 |
|---|---|---|
| M43 | [正距两端竖移](vertical.md)。一端有界，另一端可取整半空间。共同律在全变差中解析，Fisher 及信息导数只付间距倒数的固定幂，一阶余项 $O(s^2\log(e/|s|))$ | [整面半群](../pruning/first.md)、[真实边缘的幂矩](../entropy/nearly.md)。反射分箱的指数常数只在复时间半圆的弧边使用 |
| M44 | [真图和任意远端](external.md)。紧支图的互信息一阶项为正测度，余项 $O_\epsilon(d^{-C_\epsilon}|s|^{2-\epsilon})$。原格四图混合差允许外端任意改变私有处理 | M43、[双网递推](../pruning/tilt.md)、[相邻厚度插值](../pruning/first.md)。真实外端与整图相隔 $d$，先固定几何再送格距 |
| M45 | [真角上盖后撤去](ceiling.md)。无 W 的两处新增域原格条件信息 $O_\epsilon(t^{2-\epsilon})$，允许另给高处私有记录。两份预测增量交叉 $O_\epsilon(t^{3/2-\epsilon})$ | M44、[薄缝普通桥](../separated/plate.md)、[有底表的原格分隔](../twoleg/ramp.md)。给出 M42 的紧支 Lipschitz 图版本，均为经典信息 |
| M46 | [信息导数的局部型](chain.md)。任意远端记录 $Z$ 的导数由 $Q_h(f_i,\log(f_i+\lambda))$ 单调逼近，$f_i$ 为分箱的中面预测。测度绝对连续，无质量逃逸 | M43–44、[单图变分](../pruning/first.md)、[能量总量](../pruning/mass.md)。只得平方根能量下界，未排除跃变项 |

## 物理平面上的条件信息

| 编号 | 结果 | 上游与适用范围 |
|---|---|---|
| M47 | [两根相切曲臂](cone.md)。不动场上圆盘两翼长度 $u\le v$ 时，物理条件信息至多 $C u v\log(e/v)$，也给直臂初斜率误差 | [两次推进的斜翼估计](../pairsector/boost.md)、[物理反演](../fixed/inversion.md)、[平肩框](../secant/rim.md)。反演后的直线版对任一聚点成立 |
| M48 | [完整模生成元的法向变分](graphlog.md)。任一物理聚点上，有界一致连续 $f$ 的完整模对数一阶项为 $2\pi(P_f^v+P_f^q)$。Lipschitz 图在稍高于一次的能量域上有二次余项 | [光面剖面](../pulserow/profile.md)、[楔模矩](../armmotion/moment.md)。两行 Tomita 图投影作 Fourier 配对，交叉的一次乘积逐点相消。不需要 W 或单侧熵导数 |
| M49 | [完整模对数的二次项](second.md)。任意有界 Lipschitz 速度给 $2\pi i[P_f^v,P_f^q]$ 的形式二次系数，在 $\operatorname{Dom}H$ 有 $o(h^2)$，在 $\operatorname{Dom}H^{1+\eta}$ 有 $O_\eta(h^{2+\eta})$，$0<\eta<1$ | M48。闭因果影留横距平方，两次反向的交叉项与常数平移精确配平 |
| M50 | [模群与模共轭](flow.md)。Lipschitz 速度的真实模群相对未动群、两份模共轭的乘积，在 $\operatorname{Dom}H$ 均有强一次和形式二次展开 | M48–49。保留图投影的另一个入口，利用两槽相同的余量上盖。没有使用单侧熵的可微性 |
