# 圆盘选择中的共终上界

三维零场自由 XY 在 $\beta_\chi$ 的原格推导，均待复核。目标是[快速缩角 (3)](../selection/disk.md#只需一列受控半径)的第二项。这里不以磁场全格距收敛为前提。**[C21 已得到全尺度压强及圆盘上界](bound.md)**，依赖任意区间的真二荷增长。[C18](disk.md) 只用正下密度半径取得该项。两条路线均不依赖 C5–17，故 C7、C9、C11、C17 所讨论的无界压强分支已被排除。

| 编号 | 结论 | 主要依赖与范围 |
|---|---|---|
| C1 | [交替凸凹条带](strip.md)的熵率不超过直条带的极限率乘每单位投影长的图长 | [半圆盘和角积分](../modular/trapezoid.md)、条件熵单调性及弱单调性 |
| C2 | [相切盘](board.md)的扣周长熵由一只圆盘对一行分离圆盘的互信息上盖 | C1、[两张稀疏网格](../../ising-ii/area.md#两张稀疏网格)、平均方形的次面积熵 |
| C3 | [一次加倍](trace.md)在同一边长给完整的立方压强余项及单个绕数原子判据 | [横向双盖](../../ising-ii/winding.md)、[曲率和绕数](../charge/mean.md)。一次加倍式只需逐轴正转移 |
| C4 | [单一尺度的共终上界](scale.md)只付一只立方体的压强余项 | C2、C3、[热隙坐标](../action/direct.md)。所需压强输入见 C18 |
| C5 | [扣去交叉行的三方上界](credit.md) $D_*(R)\le2J(R)-\mathcal T(R)\le I_3(B:L:U)$，其中 $L,U$ 是两条正交盘射线 | C1、C2、[整个外部的次一次幂代价](../modular/mean.md)。未控有号冗余的正部 |
| C6 | [横向反射缝](field.md)将共终压强改成齐次正场 $Q=n^3h M(h)$ 下三只周期盒的无奇绕 FK 概率，保留撤场费用 $Q$ | C3、[振幅格条件](../../switch/observation.md#振幅的偏序)、[有场反射缝](../../walsh/finite/route/torus.md) |
| C7 | [发散剂量和小片](patch.md)在 $Q=\Pi_n/2\to\infty$ 时，三只周期盒磁化均可比全格，其中一只任意投影在自然片至对面有失败概率 $\le\exp(-cQ^{1/3})$ | C6、[Ward 求和和纵横比较](../../lee/partner.md)。仍需排除这种小片远臂 |
| C8 | [两段间磁二点的平方和](square.md)由 $C\chi_h^2 A_{n/4}$ 支付，使用同一周期盒的横向磁化率 $\chi_h$，允许任意齐次纵场 | C6、[纵横比较](../../lee/partner.md)、实转移幂的迹及相对熵 |
| C9 | [短的奇绕圈段](fast.md)在无界压强纪录上以固定正概率同时出现至少 $c A_n$ 条，时间宽度 $n/4$ 内原始访问次数各至多 $C\chi_h$ | C7、C8、[有场稀释](../../walsh/finite/route/thinning.md)、[两片访问](../../walsh/finite/mass.md)。未能排除这样的线族 |
| C10 | [整块联合位移](shift.md)和[加边检验](gain.md)将 C8 中的压强损失降至 $O(A^{1-\delta})$，其中 $A=1+\Pi_{n/1024}$，$Vhm\lesssim A$。零场同样成立 | C6、C8、[面对角热迹](../../uniform-phase-diagram/cylinder/heat.md#四面对角周期)、[横核边导数](../../large-charge/derivative.md) |
| C11 | [严格短的奇绕闭圈段](light.md)将 C9 的原始访问数上界降至 $C\chi_h A_n^{-\epsilon}$，仍有至少 $cA_n$ 条。零场也可取 $C\chi_0 A_n^{-\epsilon}$ | C9、C10、[指定两条腿](../arm/pairing.md#一次有号的横场检验)。只用闭圈才能去掉开路背景 |
| C12 | [横向桥的小窗访问](bridge.md)用任意充分小的半径幂选增长纪录，给保留横向桥质量的一访幂降 | [每个前缀中的纪录](../drift/record.md)、[二荷窗矩](../amplitude/cycle.md)、[真实场中的标签](../amplitude/source.md)、[单路换色](../../large-charge/orderhit.md)。周期盒、$0\le h\le n^{-1}$ |
| C13 | [远隔的真实二荷](remote.md)满足 $D_{BC}\lesssim n^{-\delta}\chi_h^2(A+q)$，故 C9 门槛可改为 $C\chi_h n^{-\delta/2}$，允许压强任意慢发散 | C8、C10 的联合位移、C12、[指定直配的半正定核](../arm/pairing.md)。$A\ge1+A_{n/1024}$、$q=Vhm\lesssim A\lesssim n^\gamma$、$\gamma<1$ |
| C14 | [逐轴镜像](image.md)以 $V\mathcal B_n+A\chi_h^2$ 控制整个周期横向核的平方和，可在一个小的半径幂内取局部最大值。$\mathcal B_n$ 为全格自由普通泡图 | C8、C10、C13 的一次微移、[实场协方差](../../continuity/real-wick.md)、[混合触面量](../../embedding/association/probe-mirror.md) |
| C15 | [全体二荷](total.md)同一平方和单位再省半径幂，且 $B_0(\mathbf1,\mathbf1)\lesssim n^{-\delta}\chi_h^2$。有共同二进列使零场全体二荷总量 $\lesssim n^{-\delta'}(1+A_n)\chi_0^2$ | C12–14、[普通增长纪录](../drift/record.md)。第二条不需压强条件 |
| C16 | [易轴计时](axial.md)对一般铁磁 XY 的非负二荷场给反射缝 $\tanh$ 乘积、带时间的独立稀释与原奇圈时间的 Laplace 上界 | [按颜色保留时间](../pulse/tilt.md)、[稀释](../../walsh/finite/route/thinning.md)、[删除公式](../../lee/circuit.md)。允许实非负纵场 |
| C17 | [整条奇绕闭圈](whole.md)在 C15 的共同列上以趋一概率有至少 $c A_n$ 条整圈各至多 $\chi_0 n^{-\eta}$ 步。易轴强至 $n^\eta/\chi_0$ 时仍保留反射缝的相对成本与此结论 | C6、C9、C15、C16、[交替圈行列式](../amplitude/cycle.md)。假定该列 $A_n\to\infty$，否则 C4 已给共终上界 |
| C18 | **[圆盘的共终上界](disk.md)** $\liminf M^0(t)<+\infty$，同一组正下密度指标上全部固定倍率的压强余项及圆盘上界成立 | C1–4、[纪录半径的柱曲率](../operator/cylinder.md)、[空盒吸收](../operator/absorb.md)、[齐次压强](../operator/pressure.md)、[单根命中](../twoleg/density.md)。未用 W，未处理固定臂割线下界 |
| C19 | [未来压强尾](tail.md)在 C18 好指标集只去掉任意小上密度后，未来柱曲率和压强余项增长指数严格小于一。使用更快的过去权后双侧费用一致有界，保留固定平移和原前缀预算 | C18、[相位串联](../../large-charge/partition.md)。未得原对称权的同阶上界 |
| C20 | [真压强前缀](prefix.md)按齐次磁化受控档之间的空档计价，每档只损线性倍率。有界间距即给全部柱曲率与周期压强 | [全尺度单根命中](../twoleg/complete.md)、[吸收路](../operator/absorb.md)、[长短柱比较](../operator/cylinder.md)、[电流四阶正性](../../continuity/cumulant.md) |
| C21 | **[全尺度压强上界](bound.md)** $\sup_n\Pi_n<\infty$、真压强前缀线性、每个双侧几何权有界及 $\limsup M^0(t)<\infty$ | [命中纪录的修正](../aperture/drift.md)、[两头首入](../aperture/interval.md)、[齐次场](../aperture/history.md)、C20、C1–4。亦可用[只检验真二荷磁化率](../column/history.md#只检验真二荷磁化率)或[全体近纪录](../operator/uniform.md)。均不要求 W |
| C22 | [全体整数荷及单原子](charge.md)有 $nE_n(q)\asymp-\log\Pr(W=q)\asymp q^{3/2}$ 至 $q=n^2$，更大荷进入 $nq(1+\log(q/n^2))$ 量级。特别 $H(n;n,n)\asymp\Pi_n\asymp1$ | C21、[周期分段](../../continuity/charge-frequency.md)、[标准柱一荷](../../lee/series.md)、[截面平铺](../../large-charge/packing.md)。允许自由或周期侧壁 |
| C23 | [同一张热双面的四根法线](diagonal.md)同时实现全部轴向和面对角磁楔及平移的强酉与模谱乘积。空间取对角菱形自由边，时间周期 | C21、[任意聚点的局部酉](../fixed/entire.md)、[横向 Gram 与半面](../action/half.md)。尚无一般倾角 |
| C24 | [给定余面后的细缝](slit.md)相对固定正距空缺 $G$，任一族两两正离细缝的条件总变差极限平方可和，故除可数位置外 $G^c$ 磁读数可再去缝 | [穿带挖孔](../transmission/notch.md)、[两片条件振幅](../hitting/product.md)、[稀疏漏面](../separated/aperture.md)。要求 W、U，只测经典面角 |
| C25 | [分离面片与无穷缝](piece.md)将任意联合角函数的物理压缩以分片磁乘子有限和在同一范数球强星逼近。C24 对单个磁向量可延伸至无穷缝 | C21、C23、C24、[投影局域性](../hitting/support.md)、[直接核分解](../action/direct.md)。要求 W、U，缝与缺口保持正距 |
| C26 | **[磁角乘子的任意小网格](grid.md)** 在正余量内，任意有界有限矩形并上的磁乘子可由互离小片的磁乘子积有限和在同一范数球内于 $\mathcal K_0$ 强星逼近 | C24、C25、[补缝端点](../hitting/end.md)、[小盒对远端](../hitting/support.md)。要求 W、U，暂未涵盖一般量子算子 |
| C27 | **[大方片的平方根秩一投影](reset.md)** 给定缓冲面角后的联合重抽，在物理空间的压缩属于外框略扩大内任意小片的量子代数 | C26、[两片条件振幅](../hitting/product.md)、[网格端点](../screening/tile.md)、[投影局域性](../hitting/support.md)。要求 W、U 及几乎处处半径 |
| C28 | **[任一方片的全部量子压缩](generate.md)** 可在任意正余量内由任意小片的量子代数生成。故真空在每个小开盒中对 $\mathcal K_0$ 循环 | C26、C27、[小片单独平移](../screening/tile.md)。要求 W、U，不要求 $\mathcal K_0$ 已等于磁空间 |
| C29 | **[任一聚点上的小开盒循环](open.md)** 使 C24–28 全部去 W、U。只漏任一固定开盒的有界磁角函数有唯一物理提升，同一漏片下二阶有界逼近可提升为物理强星逼近 | C21、C24–28、[每个聚点的面角版本](../armmotion/subsequence.md)。未比较两份无共同开漏片的表示 |
| C30 | [有限格形的面角投影](shape.md)保持任意有限轴向剖分的支撑至任意正余量，适用于无界和有孔区。固定漏片下 C26 同样成立 | C26–29、[有孔投影](../hitting/support.md)、[细管](../action/line.md)。不要求 W 或 U |
| C31 | [有限格形的条件振幅](collar.md)允许有界端为任意有限坐标矩形并，外端只需正距。原格桥及辅助报告改沿到内端的最大范数距离分层 | [原格回避](../aperture/mesh.md)、[辅助报告](../twoleg/ramp.md)、[有限混合](../hitting/product.md)、C30。任一磁聚点 |
| C32 | **[有界与整补格形的量子生成](exterior.md)** 略扩大后可由任意小片代数生成，整补时另留任意远的一份方窗全补因子。仅经典角两端的乘法先由固定剂量报告和分隔取得 | C26–31、[固定精度报告](../pressure/report.md)、[同时分段](../twoleg/ramp.md)。每个聚点及同一超滤，不要求 W、U |
| C33 | **[整圆盘欧氏单位速度](speed.md)** 在 $\mathcal K_0$ 对任一完整圆盘外部成立。任一磁聚点、同一实现上，每个欧氏双锥及所有倾角的磁楔有强酉与对应楔模谱。固定推进数后可取角 $\arctan(b/N)$ | C29–32、[平方插值](../action/wave.md)、[方窗速度](../action/unit.md)、[任意聚点局部酉](../fixed/entire.md)。没有声称格点全带指数误差或弯曲剖面识别 |
| C34 | [物理轴楔对偶](mirror.md)且模共轭等于真实反射。时间反射迫使 $J\Theta$ 是自伴的角乘子，横向正性排除负谱 | [磁乘子极大交换](../armmotion/masa.md)、[轴楔反射正性](../modular/axisboost.md)、C29 |
| C35 | [同层正距乘法](multiply.md)对任意正距两端成立，一端有界，另一端可为整外部 | C27–32 的原格夹持及[矩形同层乘法](../modular/duality.md)。不要求 W、U |
| C36 | [全物理空间的正旋转](polar.md)共轭平移和所有正则磁角乘子，保持真空与原格非负锥 | C29、C33、[轴楔模群](../modular/axisboost.md)、[两孔坐标](../armmotion/product.md)、[平面芽的投影](../fixed/footprint.md)。不要求磁投影已满 |
| C37 | **[真实物理旋转协变](rotate.md)** 对任意开区域的物理量子网成立，倾斜条件根投影随同旋转。故全方向物理楔对偶 | C26–36、[两孔的严格正向量](../armmotion/product.md)、[条件振幅的旋转](../fixed/turn.md)、[已读真角后的折线带](../guard/line.md)。每个磁聚点 |
| C38 | **[物理网的内在识别](intrinsic.md)** 同一磁聚点的任两列、任两超滤由磁角芽给规范保序酉，交织整个物理空间的局部量子网、时空平移和空间旋转。因此全部固定有限矩形物理互信息相同 | C29–37、[两孔坐标](../armmotion/product.md)、[角芽投影](../fixed/footprint.md)、[轴推进](../modular/axisboost.md) |
| C39 | **[任意一对正离有限矩形](rectangle.md)** 的原格联合量子互信息恰收敛到同一磁聚点给出的物理互信息，位置、形状、转角无需选择连续点。对磁聚点联合连续，对几何局部一致 Lipschitz | C37、C38、[固定网格的斜矩形](../comparison/tilted.md)、[均角去缝](../guard/slit.md)、[共同预算](../selection/bootstrap.md) |
| C40 | **[两块正离曲边区域](arc.md)** 的精确原格量子互信息极限与联合连续性，允许分段 $C^{1,1}$、有限角，一端也可为有界孔的完整外部 | C37–39、[曲边薄带](../secant/rim.md)、[旋转开缝](../guard/slit.md)、[正距分片](../comparison/tilted.md)。角参数只在证明中平均 |
| C41 | **[同一平面的两处变化](cut.md)** 在有界共同内部上允许曲边横截，正离两处的量子条件信息及混合熵差在共转角、格胞相位一阶中收敛到磁聚点连续函数，给普通物理互信息的差公式 | C40、[端部测量](../entropy/slit.md)、[曲边薄带](../secant/rim.md)、[已读真角后的折线带](../guard/line.md)。未去共同平均 |
| C42 | [磁轨道上的物理伸缩](dilate.md)保正、交织局部网、时空平移与旋转，伸缩不动场上为强连续群 | C36–38、[磁换元](../fixed/envelope.md)。一般聚点只作跨场识别 |
| C43 | **[互信息取等后的联合传递](transfer.md)** 上层相对熵取等且有有限表强实现时，独立压缩传递全部有界联合读数，任意内层子代数获互信息夹逼，允许弱上界的双边变阶矩阵输出 | [相对熵二次式](../action/information.md)。模型无关，不需上层乘积态上盖 |
| C44 | **[物理精确对偶](exact.md)** 任意有界分段 $C^{1,1}$、有限角、可带孔的区域满足开外部 Haag 对偶，原格边界无例外。任意开区删有限条直线不改物理代数，折线区为因子 | C40、[整外部的截断](../pulserow/far.md)、[二元严格性](../pulserow/strict.md)、[固定端点开缝](../guard/slit.md)。时间零部分不需先得物理 Lorentz 协变 |
| C45 | [跨聚点的物理向量及模群](family.md)有共同的真空等距和任意开区域的强下界。曲边片、楔在正反两侧都有精确弱上界，模群、模共轭及 Poincaré 运动收敛 | C38、C44、[局部压缩的稠密性](../modular/reset.md)、[物理 Lorentz 协变](../armmotion/boost.md)。未声称极限等距满射 |
| C46 | **[各自倾斜的有限组物理试验](experiment.md)** 两两严格类空分离的有限组有界曲边片可各在自己的类空仿射平面上。联合矩阵态集、完整分组互信息随几何和磁聚点连续，紧族内有共同的输出阶数逼近，联合单次压缩保持跨片乘积 | C40、C43–45、[开发展等式和物理 Lorentz 协变](../armmotion/boost.md)、[内层有限矩阵逼近](../comparison/tilted.md) |
| C47 | **[物理条件信息的识别](conditional.md)** 两处正离增量的角平均真格点条件信息极限等于完整物理网的 $\delta$，两根直臂的相切端亦成立，故运动管的水平比较取等。曲边片为因子 | C40、C41、C44、[弧管](../guard/arc.md)、[对易测量端的增加](../armmotion/balance.md)、[相切端](../selection/contact.md) |
| C48 | **[临界速度整管的跨场模极限](critical.md)** 左右长度固定或随直径同比时，任意趋近目标磁场的列在除可数个直径外有整管模群与模共轭的强极限。伸缩不动场无例外。切口费用趋零即得四角模等号 | C45、[有限运动臂](../armmotion/finite.md)、[中段相对闭性](../pulserow/segment.md)、[四模比较](../fixed/matrix.md)。只对整管取极限 |
| C49 | **[中点一阶熵律](midpoint.md)** 两份实际矩阵态的熵差减去中点线性项，绝对值至多为常数乘 Bures 距离平方，输出阶数与最小本征值任意。条件互信息亦然 | 有限矩阵预解积分及高低两块的奇次相消。模型无关 |
| C50 | **[共同分槽的势差](loop.md)** 取 $2\pi/h$ 为 $16$ 的倍数，势的弧管近似只用两盘与一圈长 $h,2h$ 的短帽。两场可取至多三对实际有限纯态，容许任意局部纯态附加与分槽等距，差分为中点一阶项及无维数损失的二次余项 | C49、[势的幂逼近](../selection/accuracy.md)、[原回路](../secant/loop.md)。尚未消去中点一阶项，未给出小距离实现 |
| C51 | **[正距互信息的端点一阶律](first.md)** 在一场自己的互信息梯度处展开，误差 $O(d^2(1+\log(K/d)))$，$d$ 可为 Bures 距离。任一侧在固定时空框、实时间留白 $r$ 时 $\log K\lesssim_\epsilon r^{-2-\epsilon}$ | [能带秩逼近](../modular/transport.md)、[空档公式](../equality/phase.md)、C21。端点与中点版本互补 |
| C52 | **[物理互信息的一阶向量](score.md)** 正距两端的任一近最优有限矩阵试验在整个等距像上恢复唯一梯度，平方误差 $\lesssim\delta[1+\log K+\log_+(1/\delta)]$，$\delta$ 为信息损失。梯度跨磁场强连续，给真实补部一阶响应；固定共同向量在线性项中作空间平均后为零 | C43、C45–46、C51、[相对熵二次式](../action/information.md)。未将不同共形场的变化认成固定共同向量 |
| C53 | **[共同补片的真实一阶响应](effect.md)** 有限物理 CMI 对补片二值效应有精确的四角相对熵分解。伸缩不动场上四片夹于宽 $h$ 同心盘，范数伸缩光滑的外试验只付 $O(s^2h)$ 余项，真空 CMI 为 $o(h)$ 时一阶也为 $o(h)$ | [有限矩阵逼近](../fixed/matrix.md)、[开区共同输出](../pulserow/physical.md)、C42。未假设一次模生成元可逐项相减 |
| C54 | **[任意阶数两场匹配](match.md)** 所有正距片的有限输出联合态集同时在 Bures 距离收敛，阶数可无界。给整份物理 MI 的单向一阶界，多份子试验可取同一物理位移向量 | C46、C51–52、[Fawzi–Renner](https://arxiv.org/pdf/1410.0664#page=15)。未得到两向位移相反或缩小间隙的统一速率 |
| C55 | **[规范分裂酉的连续性](split.md)** 用独立真空的预解读数识别联合态的自然正锥向量。逐个分出有限片，整个纯态在独立分槽酉下给连续的两场伪距离 | C40、C43、C45、[分裂同构](../pulserow/annular.md) |
| C56 | **[同一位移下的有号一阶式](average.md)** 任意固定有限正距 MI 表有同一实际分槽位移的一阶比较，平移平均消去首次项。势差至多 $C\tau+C\Lambda_\tau d_\tau^2(1+\log_+(1/d_\tau))$ | C40–41、C44–46、C50–52、C55、[共同幂逼近](../selection/accuracy.md)。分槽及 $\Lambda_\tau$ 随精度改变，尚无小球覆盖上界 |
| C57 | [有号表的局部乘积测试](atom.md)将同一实际位移对全部正距 MI 梯度的配对化为按所有几何原子分组的自伴酉乘积，项数、系数及紧内余量在固定精度下跨场统一 | C45、C47、C52、C56。未给几何变细时的系数上界 |
| C58 | **[固定回路与精确二进差](short.md)** 在伸缩不动聚点上，任一固定半径比的回路有 $0\le j_\kappa-B_{\kappa,h}-2m\le Ch\log(e/h)$，相邻档差对应的两次正离开口对共同外试验只付 $O(\sqrt{h\log(e/h)})$ | C47、C50、C53、[双厚度估计](../membrane/cone.md)、[支集的势逼近](../selection/accuracy.md) |
| C59 | **[两场共同读数的方差](replicate.md)** 固定正距表在 $N$ 份实位置上匹配全部有限输出，信息差至多 $C(1+\log K)d_N/\sqrt N$。中点版二次项系数无需 $K$，给势的统一有限精度比较 | C49、C51–52、C54、C58、[原格最大相关](../../ising-ii/maximal.md)。副本距离可随 $N$ 扩张 |
| C60 | **[低球谱的补片测试](filter.md)** 由对称四分之一次幂控制补片效应的相对熵，向外放大一份有界低带读数。若真空开缝费用为 $O(s^\beta)$，则固定各能带的条件信息梯度有唯一极限及 $O(s^{\beta/2})$ 误差 | C51–53、[低能带右逆](../copy/frame.md)。尚需真空开缝费用的速率 |
| C61 | **[远端量子测量后的分离](event.md)** 任意预读真角以后，正离量子两端的互信息在远端任一成功概率 $p$ 的量子分支上按真概率计至多 $C(1+R/w)^2p^\beta$，$\beta>0$ | [两次测量](../entropy/collar.md)、[壳振幅谱尾](../guard/amplitude.md)、[信息密度矩](../guard/tail.md)。无需后选态的正振幅 |
| C62 | [预读图外的多段白表](moment.md)在避让幂次固定时给任意逆幂的剩余信息。[已有指数矩](../surplus/seam.md)直接将 C61 加强到 $p\log(e/p)$ | [白表计划 (4)](../twoleg/design.md)、[分段分隔 (10)](../twoleg/ramp.md)、[图形预读](../guard/square.md)、[删边支配](../transmission/cost.md)、C61 |
| C63 | **[固定球谱的条件信息梯度](band.md)** 在不动场上无须开缝幂率。任意固定低带 $E_l JG_s$ 一致收敛，各短管二进项投影范数 $O_{l,\epsilon}(h^{3/2-\epsilon})$，有号势的一套固定表可直接求和，跨场带识别连续 | C51–53、C58、C60–61、[补片模估计](../selection/remote.md)、[完整物理球谱](../copy/physical.md)。未识别两场的实际差商 |
| C64 | **[有限个半径的消去](cancel.md)** 同心夹逼不再要求伸缩光滑。整套势有号表的远端响应有盘模四分之一次幂的正幂控制，系数绝对和一致有界的有限个半径保持两场真空差，消去共同外部方向的任意固定幂 | C53、C60、C63、[远端模估计](../selection/remote.md)、[全径向热迹](../copy/purity.md)。须有共同的外方向 |
| C65 | **[整片外部测量的一阶式](label.md)** 一侧为整外部的互信息在该侧测量后有精确的一阶项和三个有界片的相对熵余项。一端有限探针的平均信息损失不增。有界两处改动则只多一份相对熵差 | C47、C51–53、C60、C64、[有限矩阵两端对偶](../pulserow/complement.md)。用两份相同的经典标号 |
| C66 | **[一端两组有限试验](menu.md)** 在任意固定精度，有隙 CMI 或内外普通 MI 可同时对全部不动场及所有远处量子效果，用三个有界片上的固定阶数矩阵联合态集比较。只要两次正离试验，共用一端仪器 | C40、C43–47、C51、C53、C65。远端阶数与所需间隙仍依赖精度 |
| C67 | **[两场实际势差比较](actual.md)** 同一外侧效果在有限多个缩放上的一阶项只付任意预定幂，余项仅付截断档数乘盘模读数平方。任意精度的两场势差只须再比较真实固定阶数联合态集 | C58、C64–66。未从磁割线的估计取得该精度下的匹配 |
| C68 | **[三份私有检测的两场差](triple.md)** 只以 $X:Z$ 两槽信息挑选条件槽，真实三槽联合态之间的 Bures 比较有 $O(u\sqrt{C L_d(C)}+u^2 L_d(u))$ 代价，$C$ 为 CMI，$L_d$ 只含一端阶数及其后自变量的对数。短管系数的一次负幂消失 | C51–52、C65–67、[有限共同读数](../fixed/matrix.md)。实际精度匹配仍待取得 |
