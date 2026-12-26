# 平面割线、圆角和闭口

三维最近邻零场自由 XY 在 $\beta_\chi$。下述结论均为研究推导，待复核。平面曲线先按同一转角和格胞平移读格点，再平均量子熵。周期面与后选部分保留原坐标。**尚未证明任意晚的实割线足以支付完整条带缺额。**

## 当前结论

记 $P_k$ 为[实际周期压强费用](../modular/mean.md#共同的尺度代价)，$F_v$ 为相对臂长 $v$ 的有限割线，$X$ 为完整条带缺额。在任一长度为 $m\ge1$ 的可测末端集 $I\subset[0,k\log2]$ 上，
$$
  \mathbb E_{t\in I}
     \left|\int_0^t(F_v-X)
              +\frac{N(2e^t)}{2\pi}+\frac{D_*(1)}{\pi}\right|
       \lesssim P_k\left[m^{-1}
                            +\exp\{-c(1+|\log v|)^{1/3}\}\right].
$$
$N$ 是两根横梁给定两根分离竖臂的条件互信息，$D_*$ 为扣周长的圆盘熵。取 $0<v\le1/16$，见[全部短边的合计](sector.md#结论)和[有号比较与取等](balance.md#有号公式和取等)。这里没有附加压强均值要求。若有 $P_k=O(k)$ 的前缀列，则在这一列的长末段上，平均的符号障碍只剩方环闭口信息的一次增长率。局部时间窗内还需[控制抵消](../selection/window.md)。

## 依赖

* [同高外包](extension.md)由强次可加和[进入公式](../action/polygon.md)给有限割线的下界，保留两份真实条件互信息。[圆角比较](round.md)加入[单肩预算](../modular/variation.md)，把它接到保留的角带，从而与[删角的上界](../modular/secant.md)共同识别[短臂极限](limit.md)。
* [跑道横向变分](stadium.md)用[半边斜率](../modular/complement.md)和[半圆盘尾](../modular/trapezoid.md)加强删角上界。硬角截止 $\eta$、固定臂长 $w$ 时的积分代价为 $O(\min(1,\eta/w)P_k)$。这是单独的原格计算。
* [凹角和凸角的局部式](corner.md)从[凸角端点](../selection/polygon.md)和[阶梯格](../entropy/turn.md)出发，允许任意远端条件。[方环公式](ring.md)再用[横梁的恒等式](../action/elbow.md)和[平带起步](../action/start.md)，得到方形基准 $C=-N/2$ 加局部费用。
* [一对相切圆角](cap.md)把局部式用于逐段减小的折线。它也给所有正多边形一直圆到内切圆盘的统一误差。[等半径作功](work.md)据此把[双肩变分](../modular/fillet.md)接到角的一阶矩。其[两半径扩展](../selection/work.md)和[前缀恒等式](../selection/prefix.md)只在取普通时间均值时需要一列受控前缀。
* [同号和异号相切](join.md)第一节的力和单调性、[直线端](line.md)的有限框转动独立于前缀均值。它们与上述几何一起用于[两折点](../selection/straight.md)、[短臂和作功的定量化](../selection/tip.md)。[有号比较](balance.md)再把正多边形每次分边的费用局限到该边长度。
* [一批短边共用同一张凸帽](sector.md)在每个方向上只留两处截线，扣去所有角的主项后用[可和的角度估计](../selection/shift.md)处理短边的尾积分。给出 $\int_0^{k\log 2}|D_*(e^t)+N(2e^t)/2|\,dt\lesssim P_k$。
* [尖射线的两个极限](join.md#两个方向有相同的跃差)与[两个尺度的延迟](delay.md)记录另一种辨认零角质量的办法。在[两折点比较](../selection/straight.md)成立后，其普通前缀极限中的两份零角测度均为零。定量结论不依赖先取这些弱极限。
* [精确周期边缘](period.md)由[空间棋盘](../../ising-iii/tile.md)和整数转移的 Poisson 展开得到。四个象限各自的边缘与真自由平面相同，整态可取为一半的规范纯化。[小概率熵尾](tail.md)用[窄隙分离](../action/narrow.md)、[逐边熵](../action/edge.md)、[方块分数幂](../action/volume.md)和 Whitney 分割。合并后有[同一周期面上的压缩和分离](transfer.md)，无需把无穷平面的整体状态换成周期极限。

[周期上整条带的切口](transfer.md#两根绕周柱带的切口)已由纯性和分离转移上盖。原方环没有占满整面，仍缺把内孔及外区一起保留时的上界。即使取得前缀有号平衡，磁场取等、同场端点和等式族的要求仍见[平面选择](../selection/README.md)。
