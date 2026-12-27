# 允许非磁物理荷的格长选择

三维最近邻零场自由 XY，取 $\beta_\chi$。以下为研究推导，待复核。$\mathcal H\subset\mathcal K$ 分别为磁空间及完整物理空间，$D$ 取后者上的径向能量。只研究[选择定理](../comparison/choose.md)所需的同一不动聚点附近的访问。

| 编号 | 结果 | 上游及限制 |
|---|---|---|
| E1 | [无散 Ward 整壁误差](curl.md)。原格散度旋度以光滑测试求和，在自由壁一阶预测内有正幂误差 | [真实网](../copy/rigid.md)、[应力](../copy/stress.md)、[实际条件导数](../pulse/rigid.md)、[反向对数矩](../entropy/iterate.md)、[镜奇](../oddgain/mirror.md)、[偶预测](../pulse/direction.md)。只将未展开的整份得分转入自由盒 |
| E2 | [完整的原格峰](peak.md)。实际散度峰在所有物理荷上是一枚能量三态的梯度，非零峰不丢物理范数。额外荷无三次态时必有固定磁矩检测 | E1、[真实格长速度](../copy/speed.md)、[完整径向谱展开](../pairball/radial.md)、[球面代数](../copy/cylinder.md)、[磁配对](../copy/peak.md)。允许非磁峰，标量筛选只在磁分量使用 |
| E3 | [无维三方向时的访问](quiet.md)。只需 $r_P=0$ 且非磁空间无三次态，实际晚期同段不能到达不同的不动场，删去两头后各磁矩的总变差有统一小量 | E2、[实际访问](../secant/crossing.md)。不需全空间等于磁空间 |
| E4 | [标量与闭矢量共用消元](filter.md)。同一批能量至三的磁表，给标量余项 $B^{-3-6\delta}$ 和闭的均值零矢量余项 $B^{-4-6\delta}$，另计一次旋度 | [完整径向展开](../pairball/radial.md)、[单镜传递](../screen/crossbox.md)、E2 的强向量旋度计算。只假定全部非磁物理荷底能严格高于三 |
| E5 | [单腿相消保留消元幂](contact.md)。端点接触误差在改动转移的范数内仍有正幂，因此双端与三臂的任意一次微分可以保留略小于原收缩幂的任意幂 | [加权首项](../twoleg/matrix.md)、[逐腿标记](../copy/actual.md)、[三臂分区](../copy/triad.md)。一荷自由壁估计无须 E4 |
| E6 | [三次速度方程](history.md)。实格长上有 $v'=-D_*v+O(a^2)$、$D_*'=-4\pi\mathcal C(v)+o(a)$。梯度穿过每次消元时准确抵消一次缩放，无需四次层预解 | E1–2、E4–5、[中心同构](../copy/center.md)、[时间平均](../copy/history.md)。E4 的谱条件，任意三次重数 |
| E7 | [单根空环及四点方程](triad.md)。第三臂的梯度先移到整份消元读数上，在空环上分部积分，再对标量根求和 | E6、[修正根](../copy/empty.md)、[三次极点](../copy/fourpoint.md)。对称磁三层一维 |
| E8 | **[低能物理空间选择](choice.md)**。零维仅留非磁恰有三次态的例外。一维只须非磁物理荷在三及以下不出现，即可使用原来的自三点与四点选点条件 | E3、E6–7、[一次访问的变化](../comparison/variation.md)、[原选择定理](../comparison/choose.md)。仍未排除全部例外 |
