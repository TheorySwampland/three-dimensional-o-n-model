# 牛顿尺度与二荷的内外传递

**研究推导，待复核。** 返回[非高斯性结果清单](../RESULT.md)。取三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。$g_r,b_r$ 为轴向一荷二点和二荷二点的平方根所用的[单位](cross.md#结论)，即 $g_r=G(0,re_1)$、$b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle$。下表列出传递所需的直接依赖，各项不预设 W。

| 项 | 直接依赖 | 结论 |
| --- | --- | --- |
| N1 | [普通增长](../twoplane/regular.md)、[两窗](../arrival/distant.md)、[分格高矩](../arrival/apart.md) | 设内端 $b_h\lesssim(r/h)^\rho b_r$，$3/2<\rho<3$，外端 $X_s\lesssim s^3g_s$。$u=g_s/g_r,\ v=b_s/b_r$。内外桥一访至少为 $c b_r\sqrt u$，外桥两访至多为 $C_\theta b_r^2v^\theta$，$\theta$ 可任意接近一 |
| N2 | N1、[角图双角比较](../onset/planes.md) | [分开两处标记](cross.md)在 $\rho<2$ 给 $v\gtrsim_\epsilon u^{2+\epsilon}$。[外窗双角](outer.md)允许 $\rho<9/4$，保留 $b_r/g_r^2$ 的三分之一次幂。$N=3,4$ 可直接用[逐项积](../reconnect/product.md)得 $v\gtrsim u^2$ |
| N3 | N1、[两份角图](../arrival/planes.md) | [内窗混合亏损](defect.md)在 $N\ge4,\ \rho<12/5$ 给带条件亏损的一访上界。[振幅比较](reveal.md)在 $N\ge5$ 将它换成删去真起点后的总变差界 |
| N4 | N1、[逐点停报](../onset/clock.md) | [定位](locate.md)在 $2\le\rho<3$ 给外臂表与起点对切口的预测。结合 N3 得[两种涂色](sector.md)的可辨性比较。另有[按真起点筛选](selection.md)，以接受率乘条件磁相关度量任何事后保留的切口 |
| N5 | [逐点停报](../onset/clock.md)、[弱窗三次比较](../returnpath/cube.md) | [同一张末图](terminal.md)给 $v\gtrsim u^2\Lambda^2$，$\Lambda$ 为两份起点律的重叠。[强型估计](transport.md)保留多步起点移动。[留侧比较](patch.md)用[余图点对](../onset/pixel.md)给未动侧的共同均匀下界 |
| N6 | [上指数路线](cap.md)、[平坦尺度](edge.md)、[去重迹下界](trace.md)、[合并上界](../returnpath/midpoint.md) | [磁上指数二](limit.md)时 $p=\limsup\log_R(R^3 b_R)\ge15/11$。较早的次数改进与一般 $x$ 的结果见总表 B10、B15、B22 起的条目 |
| N7 | N1、N4 的逐项平方、[可变阶数](../continuation/alternative.md) | [截去大矩阵元](truncation.md)在 $2\le\rho<12/5$ 给 $b_s/g_s^2\gtrsim Y^{6/\rho-2}[1+\log(2+Y/u)]^{-C}$，其中 $Y=b_r/g_r^2$ |
| N8 | [有向反平均值](../schur/report.md)、[两端窗同号亏损](../../../../phase-diagram/work/doubling/twin.md)、[一根弱腿](../unmarked/extra/weak.md)、N1 内端 | [固定一枚远腿](directed.md)跨两个普通磁尺度。长步付距离比平方，短步只要求末半径的同窗亏损足够小 |
| N9 | N8、[分离格差](../continuation/visits/lattice.md)、[相对平坦判据](slice.md) | [长短步合计](relay.md)不假设 W 即给 $x=2\Rightarrow p=2$。加 W 后有 $v\gtrsim_\epsilon(s/r)^{1-\epsilon}u^2$，内端允许 $3/2<\rho<3$ |
| N10 | N9、[普通轴值比较](../twoplane/regular.md) | [普通磁纪录](magnetic.md)指数 $\alpha>1$ 在 W 下自动给二荷指数 $5-2\alpha<\nu<3$，从而 $p\ge2x-2$。不假 W 时 $x$ 充分接近二也有 $p>3/2$ |
| N11 | N10、[普通磁链](../tensor/apply.md)、[上升量回归](../onset/recurrent.md) | [两种选列](tangent.md)在 W 下分别给回归指数 $\beta\ge x$ 和对全部 $t>0$ 成立的 $G(t)\le t^{x-3}$ |
| N12 | N10、[分离薄端](../replica/roughend.md)、[单层投影](../onset/gap.md) | [硬触面下界](plane.md)在普通磁指数大于一的纪录上收回对侧半空间预测，多质量时严格大于单层预测 |
| N13 | N12、[增长判据](../continuation/ising/growth.md)、[区间荷比](../continuation/scales/interval.md) | [预测误差与磁幂](iteration.md)在 W 下将镜像误差 $e\le1/2$ 转成全区间 $2-Ce$ 的磁增长下界，允许任意小幂损失 |

N9 在 W 下直接越过了指数二。N4 尚缺保留固定比例并有磁相关正下界的筛选，N5 尚缺留侧质量。两者若能补齐，可望省去 W。
