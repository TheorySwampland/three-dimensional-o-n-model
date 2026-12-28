# 实际底律上的局部换权

**研究推导，待复核。** 在同一份[真实窗口](../activation/velocity.md)内，真实字母律为 $q$，正驻定参照为 $p$。[驻定端较大时的统一上盖](../analytic/positivepeak.md)允许按 $p/q$ 从真实样本返回参照。真实端较大的异常不必求负矩，可放在一个允许等于零的局部因子中。每枚权 $1+z_i$ 的增量 $z_i$ 称为活动。

| 编号 | 结果 | 上游与限制 |
| --- | --- | --- |
| Ga1 | [好外圈上的两向有号比较及多圈存在性](collar.md) | [正向上盖](../analytic/positivepeak.md)、[地方试验](../joining/thin.md)、[驻定端内外乘积](../analytic/highmix.md)。多圈的联合上盖只用在 $p$ 端 |
| Ga2 | [异常位置按分量只放一枚权](component.md)。正向过大的分量在驻定端可直接舍去，非小活动位置互相分离 | Ga1、[有限多球](../leaf/separate.md)、[实际切盒](../analytic/remote.md) |
| Ga3 | **[增长盒上的有界乘积换律 (1)–(5)](return.md#结论)**。每阶绝对积总和有整阶幂及阶乘分母，误差可取任意预定幂 | Ga1–2、[驻定整圈](../tag/local.md)、[单镜到整壁](../screen/crossbox.md)。保留一份有界外部读数，未识别实际物理三次漂移 |
| Ga4 | [在有号读数和其余因子之间留一档空白，误差仍按有号真壁计费](gap.md) | Ga3、[反向任意幂](../extended/egress.md)、[三盒](../analytic/remote.md)。末项逐隔一档同时切出 |
| Ga5 | **[带权有号内测在实际真壁的一阶由驻定端镜距平方根控制，另付任意高幂](mirror.md)**。也可只付驻定端真一阶 | Ga4、[单镜传递](../screen/crossbox.md)、[驻定高带](../analytic/highmix.md)。配置乘的是整份局部权，未给未改样本这样的矩估计 |
| Ga6 | [带权真壁预测按任意预定幂通过一份有限维驻定磁带分解](column.md) | Ga5、[高磁带](../analytic/highcut.md)、[实核](../analytic/magnetickernel.md)。像空间还可有非磁分量 |
| Ga7 | [真实磁环带乘入局部权后，其真壁一阶按任意预定幂衰减](filter.md) | Ga5、[同律后验](../relative/matched.md)、[磁热步](../extended/wind.md)。环带按目标精度选，真角小壁可用同层的完整报告还原 |
| Ga8 | **[正向真空坐标按单个活动的三次分量逐轨道比较 (1)–(3)](source.md)** | Ga7、[Z86–87](../sixshell/cubic.md)、[Z88](../sixshell/apex.md)、[C111 的双位置估计](../closure/calibrate.md)。精度按几何预选。反向上界另用 [Z90](../sixshell/reflect.md) |
| Ga9 | [实际活动计数在真实平面的条件均值读出各条三次荷的截幅参数](plane.md) | [Z91–93](../sixshell/fullwall.md)、[单侧截幅](../pulse/lower.md)、[单盒检验](../fixed/test.md)。计数与截为一的计数均可使用 |
| Ga10 | **[本阶出现的全部三次荷在真面取到保球权，条件截幅参数恒为一](exact.md)** | Ga9、[C112–113](../closure/partner.md)、[完整径向展开](../pairball/radial.md)、[热正性](../fixed/fusion.md)。不推断更高代价的荷亦然 |
| Ga11 | [对任意固定几何消去网点小壁碰撞，正向归一行在任意有限磁词上有一份绝对可积核](probe.md) | Ga7–8、[C113](../closure/partner.md)、[一阶网点费](../extended/slope.md)。每次只改一枚网点预测，零次配对保持不动 |
| Ga12 | **[正向归一行的实际首项恰为单枚方向的物理插入导数，全部坐标共用同一向量](derivative.md)** | Ga11、[基点微分](../extended/base.md)、[真实速度](../activation/slow.md)。有限步球孔先取常数项，后送长度 |
| Ga13 | [磁外测与各轨道正向行合用，给至三全带的逆估计](test.md) | [原格高度排除](../extended/restriction.md)、[长行](../extended/ray.md)。余项按真实壁一阶计费 |
| Ga14 | **[消去有限磁带后，可由局部低权计数替代原输入，通过三次时有严格正幂余量](cancel.md)** | Ga7、Ga13、[Z98](../sixshell/octave.md)、[Ac14](../activation/block.md)、[Ac15](../activation/row.md)。计数与输入允许用同一样本 |
| Ga15 | [磁低层消去后的真实三次非磁响应恰为普通全空间积分](response.md) | Ga14、Ga11 的缩壁方法、[整带准确行](../extended/terminal.md) |
| Ga16 | **[磁模板的伸缩交叉块除以 $a$ 恰给 $-4\pi\mathcal C(v_*)$ 的对应块](matrix.md)** | Ga15、[慢速余量](../activation/slow.md)、[伸缩矩阵](../extended/moving.md)、[球内簇](../copy/fusion.md)。采用磁模板张成的图及其正交补，未消去换基项 |
| Ga17 | [对任意固定磁词同时读取准确三次行在磁图外的首项](general.md) | Ga14–16。非三次层用两个倍率的线性方程，三次层仍留同一模板图 |
| Ga18 | [以固定两中心的伸缩和旋转消去三以下及同层非对称项](centre.md) | [旋转壳](../extended/rotation.md)、[固定中心配对](../extended/probe.md)。本项不需接近实际活动 |
| Ga19 | [一枚对称三次点配全部磁词可由对面小盒准确行读取](inversion.md) | Ga17–18、[真实特殊共形运动](../extended/turn.md)、[实际分块](../activation/block.md)。取相同的两段对数长度，外测几何任意固定互离 |
| Ga20 | **[一枚非磁三次槽扣除磁分量后，真实数值除以 $a$ 恰为基点插入的球孔有限部之差](slot.md)** | Ga17、Ga19、[单槽商](../extended/modulo.md)。包括所有三次激发，允许任意磁三次重数 |
