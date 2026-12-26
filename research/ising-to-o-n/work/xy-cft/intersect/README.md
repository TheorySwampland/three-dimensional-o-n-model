# 方柱交集

三维最近邻零场 XY，取自由态磁化率端点。以下为待复核的研究推导。

1. [正场刚度](stiff.md)把[普通磁二点的严格幂次](../../large-charge/magneticpower.md)传给标准柱，得到 $\mathcal T_r\le C r^{1-\delta}$。据[双盖和分片](pillow.md)，矩形方柱的空角棱损失为 $O(T)+o(d)$。
2. [矩形开口](diagonal.md)把 $x,t$ 互为行列的四面开口迹范数控制在体积主项乘 $\exp(C b+o(d))$ 内。关键是四个三角柱的 Hilbert–Schmidt 分解和一个平扭环面的两次双盖。
3. [联合权](join.md)在短 $y$ 周期 $2b$ 上结合[普通时间分半](time.md)，仅在两张 $y$ 面放权，代价至多 $\exp(C_q b+Cg+o(d))$。接[四象限热分解](../equality/thermal.md)及[伸长](../equality/extend.md)。$b/d,g/d$ 可先取任意小正数。

另有[两缝量子内插入](quantum.md)、[行列组合](pair.md)及[外插入重排](weight.md)。[四分之一开口](quarter.md)和[一次镜像](factor.md)记录直接的矩阵判据。[经典角帽](patch.md)、[末端报告](rim.md)及[边缘开方](root.md)另给正乘法权的归约，这一限制下仍缺末端费用估计。

## 真平面与角传播

* [周期内实现](gaussian.md)、[误差整块回传](bridge.md)与[真平面局部算子](local.md)去掉整个补因子的支撑上限，给出固定能量带上的正速度。方窗的严格单位速度见[单时间段的棋盘](../action/unit.md)及[内柱半径](../energy/radius.md)。
* [角区圆盘](corner.md)结合[长短两热隙](vector.md)、[十六枚图](angle.md)与[整面压缩的坐标](amplify.md)，对两枚小盒取得完整原格低能带上的欧氏速度，允许两侧分别附带任意独立辅助。
* [台阶变宽](step.md)在位置相隔的每道水平阶取得内外过渡代价，内侧有号图的欧氏消去仍待解决。

## 局部能量

1. [联合双交换](joint.md)用无权开口柱得到带任意外部的内变量核分解。通过[三向热间隙对数凸](rectangle.md)，可对任意严格嵌套矩形取整个内外联合代数及辅助上的指数小量。与[两份边缘](../modular/balance.md)相接。
2. [先后次序的频率窗](window.md)和[多片一阶式](many.md)把能量分成每项只在一片及公共未占区活动的和。[逐项能量界](partial.md)保留固定原格带上的双侧形式控制。
3. [分离矩形与各自的余量](separate.md)对有限个两两分离的矩形（可含一份无界外部）取得各份独立支撑、总余项避开所有严格内区的分解。仍缺相接补片的共同删除，故未推出[圆盘判据](../modular/disk.md)。

## 两副本交换

* [带修正的交换](swap.md)及[输入能量小段](packet.md)在任意窄的固定转移窗内保留严格次线性的负对数概率。[内外联合交织](exchange.md)接[相对归一化](../modular/normalize.md)和[整片的等距搬动](../modular/relay.md)。
* [交叠两区的联合读回](readback.md)将补区的去向压到共用四维参考的两个算子之间的变分比较。已有[两层交换保真度](../action/fidelity.md)，一般正收缩的比较仍缺。
