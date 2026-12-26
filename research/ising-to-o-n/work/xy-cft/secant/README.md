# 平面割线、圆角和闭口

三维最近邻零场自由 XY 在 $\beta_\chi$。下述结论均为研究推导，待复核。平面曲线先按同一转角和格胞平移读格点，再平均量子熵。周期面与后选部分保留原坐标。**尚未证明任意晚的实割线足以支付完整条带缺额。**

## 当前结论

记 $P_k$ 为[实际周期压强费用](../modular/mean.md#共同的尺度代价)，$F_v$ 为相对臂长 $v$ 的有限割线，$X$ 为完整条带缺额。在任一长度为 $m\ge1$ 的可测末端集 $I\subset[0,k\log2]$ 上，
$$
  \mathbb E_{t\in I}
     \left|\int_0^t(F_v-X)
              +\frac{N(2e^t)}{2\pi}+\frac{D_*(1)}{\pi}\right|
       \lesssim P_k\left[m^{-1}
                            +(1+|\log v|)^{-1}\right].
$$
$N$ 是两根横梁给定两根分离竖臂的条件互信息，$D_*$ 为扣周长的圆盘熵。取 $0<v\le1/16$，见[全部短边的合计](sector.md#结论)和[有号比较与取等](balance.md#有号公式和取等)。这里没有附加压强均值要求。由[全尺度压强](../cofinal/bound.md)，$P_k\asymp k+1$，由[方环开缝](../guard/ring.md)及[逐档几何费用](../selection/bootstrap.md)，$N=O(1)$。结合[圆盘的对数下界](exponential.md)及[割线损失](../selection/torque.md#直臂力和有限割线)，每个 $T\ge1$ 上都有
$$
 \left|\frac1T\int_0^T(F_v-X)\,dt\right|
    \lesssim \frac{\log(2+T)}T+\frac1{1+|\log v|}.
$$
[固定开角的输运](local.md)进一步给出任意长一的时间窗上的 $\int F_v\lesssim 1+\log(1+|\log v|)$，并消去[同场端点 (6)](../selection/endpoint.md#只比较固定开角)对局部包络的要求。局部时间窗内仍需[控制抵消](../selection/window.md)。

## 依赖

* [同高外包](extension.md)由强次可加和[进入公式](../action/polygon.md)给有限割线的下界，保留两份真实条件互信息。[圆角比较](round.md)加入[单肩预算](../modular/variation.md)，把它接到保留的角带，从而与[删角的上界](../modular/secant.md)共同识别[短臂极限](limit.md)。
* [跑道横向变分](stadium.md)用[半边斜率](../modular/complement.md)和[半圆盘尾](../modular/trapezoid.md)加强删角上界。硬角截止 $\eta$、固定臂长 $w$ 时的积分代价为 $O(\min(1,\eta/w)P_k)$。这是单独的原格计算。
* [凹角和凸角的局部式](corner.md)从[凸角端点](../selection/polygon.md)和[阶梯格](../entropy/turn.md)出发，允许任意远端条件。[方环公式](ring.md)再用[横梁的恒等式](../action/elbow.md)和[平带起步](../action/start.md)，得到方形基准 $C=-N/2$ 加局部费用。
* [一对相切圆角](cap.md)把局部式用于逐段减小的折线。它也给所有正多边形一直圆到内切圆盘的统一误差。[等半径作功](work.md)据此把[双肩变分](../modular/fillet.md)接到角的一阶矩。其[两半径扩展](../selection/work.md)和[前缀恒等式](../selection/prefix.md)只在取普通时间均值时需要一列受控前缀。
* [同号和异号相切](join.md)第一节的力和单调性、[直线端](line.md)的有限框转动独立于前缀均值。[反角阶梯转矩](../selection/torque.md)及[单侧圆角上界](../selection/tip.md#圆角的单侧上界)给出可和性。[有号比较](balance.md)再把正多边形每次分边的费用局限到该边长度。
* [一批短边共用同一张凸帽](sector.md)在每个方向上只留两处截线，扣去所有角的主项后用[角度档可和性](../selection/torque.md)处理短边的尾积分。给出 $\int_0^{k\log 2}|D_*(e^t)+N(2e^t)/2|\,dt\lesssim P_k$。
* [尖射线的两个极限](join.md#两个方向有相同的跃差)与[两个尺度的延迟](delay.md)记录另一种辨认零角质量的办法。在[反角转矩比较](../selection/torque.md)成立后，其普通前缀极限中的两份零角测度均为零。定量结论不依赖先取这些弱极限。
* [截平角和无限角](clip.md)用[一根薄带对一根斜翼](../selection/power.md#一根薄带对一根斜翼)及[有限框内的折线](../selection/straight.md#一段折线的双侧截断)，在每个固定的距离比内同时控制两种接合的角矩差。它和上项转矩证明都不需[尚缺的异侧回链](../selection/same.md#直线两侧也能分离)。
* [精确周期边缘](period.md)由[空间棋盘](../../ising-iii/tile.md)和整数转移的 Poisson 展开得到。四个象限各自的边缘与真自由平面相同，整态可取为一半的规范纯化。[小概率熵尾](tail.md)用[窄隙分离](../action/narrow.md)、[逐边熵](../action/edge.md)、[方块分数幂](../action/volume.md)和 Whitney 分割。合并后有[同一周期面上的压缩和分离](transfer.md)，无需把无穷平面的整体状态换成周期极限。
* [整根时间柱的角记录](slab.md)在空间棋盘之后用过程相对熵。存在平稳过程，四格在全时间上的经典边缘各自精确，相对于真周期柱的每步相对熵至多 $\delta_n=\log\lambda_n-n^2\mathsf p$。取一层密度平方根作两端，真核的 $m$ 步路径与该过程相对熵至多 $m\delta_n$。
* [同一份周期低能态上的全部局部量子热词](word.md)用空间棋盘同时复制整段有号插入。令 $e=\sqrt{m\delta_n}$ 充分小。周期态支于 $H_n\le1/m$，平均能量至多 $C\delta_n$。任意一格内，带任意有限辅助的 $m$ 步收缩词期望同时误差 $O(e)$，所有半长热准备经同一外部等距对齐后强误差 $O(\sqrt e)$。本条与上一条是独立的空间复制。
* [周期磁点板](field.md)用[磁化长度负矩](../../non-gaussianity/cascade/radius.md)和[周期磁点棋盘](../stress/smallball.md)，把全尺度压强界降到带权的根尺度界 $H_{\lfloor\log_2 R\rfloor}=O(1)$。[两点动量差](momentum.md)和[热隙中的真实磁点](source.md)再用[初始斜率](../modular/periodic.md#一个与长宽比无关的初始斜率)得到原格双热隙磁点板的算子范数 $\epsilon$ 逼近。局部收缩词的总系数为 $O((1+|\log\epsilon|)^{7/2})$。故上项同一态、同一等距允许加入固定次数的真实归一磁点，保留各自的物理正热隙，误差只多对数幂。这里允许较小尺度的权指数任意大，较大尺度的指数须小于一，故[两种权的正下密度序列](../cofinal/tail.md)已适用。

[周期上整条带的切口](transfer.md#两根绕周柱带的切口)已由纯性和分离转移上盖。[保留内孔和外区的平面方环](../guard/ring.md)使用真角预读单独处理。磁场取等、同场端点和等式族的要求仍见[平面选择](../selection/README.md)。

[有隙双肩的竖直投影](vertical.md)用上下两种分解把有隙双肩换成尖角阶梯，保留中央水平边上的近角差 $Q_b$。[暂存水平段的比较](platform.md)只用同样的投影与[端斜率](../modular/complement.md)，允许同时把两根尖射线截为有限高度平台。

[双向规范纯化](canonical.md)加强精确周期边缘。在四个指定象限边缘下最大化真实周期转移，可以取同一个最优纯态同时实现两组平行缝的规范纯化。证明还给出了任意忠实且对称的指定边缘下最优态的唯一性。真实边缘用忠实扰动的极限，无须另设满秩。

[单一周期纯态上的全部局部热词](vector.md)由[六面预测](../../continuity/prediction.md)和[全尺度压强](../cofinal/bound.md)把周期混合态换成一个定荷单位向量。$n\gg R$ 时每个半径 $R$、时长 $R$ 的局部量子热词在该向量上的低能投影减去真空期望向量，范数至多 $C(R/n)^{1/6}$。所有半长制备在同一局部窗外对齐后的误差为 $C(R/n)^{1/12}$。每个整数时刻均可读，任意有限辅助不增加误差。这里选出的纯态无须与双向规范纯化相同。

[任意厚度的经典历史](history.md)也允许插在量子热词中。辅助可以对整段内实际的经典轨迹使用任意可测矩阵收缩。各格胞的厚段和量子切口时间表可以不同，混合铺法的范数用两次空间 Cauchy 和同一张表的乘积收缩控制。

[扣周长圆盘熵的指数矩](exponential.md)把[逐档几何费用](../selection/bootstrap.md)和[单阶梯尾部](../selection/torque.md)用于短边比较。沿 $t=\log R$ 有 $D_*(e^t)\ge-C\log(2+t)$，任何固定宽度窗内 $|D_*|$ 的上确界、$\int Y$ 和固定角双肩力在前缀均值下均有统一正指数矩。

[局部输运](local.md)先用[固定级数的角矩区间移位](exponential.md#从一侧的区间移到另一侧)控制等半径的全角表。由[径向多边形](../action/polygon.md)和[静角变分](../modular/angle.md)在一只固定角上吸收单位臂余项，再换回[任意臂长割线](../modular/secant.md)，得到每一只物理时间窗一致的删角代价。这里不需未截角的直臂总量 $Y$ 在每只窗内有一致上界。

[两端有光滑余量的薄带](rim.md)只用[双侧折线截断](../selection/straight.md#一段折线的双侧截断)和逐档几何费用。中央可以是任意有界 Borel 图，两边为斜率受控且导数 Lipschitz 的图时，厚度 $hR$ 的测试带对整个框外的条件互信息至多 $C\sqrt h$。更一般地两端只需导数满足 Dini 条件。

[滑动同号圆弧的接点](slide.md)给出逐开角有序的 $\mathcal G_b(t)=G_b(e^t)$，以及同号力的精确割线式。结合[三档半径](../fixed/kernel.md)和局部输运，在[平静窗](quiet.md)上把角势换到任意紧比半径。[回路的两处接触](loop.md)在两维物理半径平均下用固定首尾点及切向的双圆弧消去局部误差，再用同号割线把环的读数 $J-P$ 与双肩势配平。若有[可和的割线下界](../selection/pulse.md#幂次下界和全时间窗)，则[固定截角的回路](collar.md)给整个截角区间的模量。$J$ 已由[两处有隙变化](../cofinal/cut.md)在同场列上确定，[短弧管的压强比较](../selection/pressure.md)通过整个半圆的差给出了平静势的同场识别。

[不等角异号双弧](reverse.md)固定一只净转角，滑动接点并比较两个半径导数。等角作功在任意时间窗内可按二进角档累加，上界只读首尾两份角势之差及径向项之差。其证明用[同号滑动](slide.md)和[等角变分](../modular/fillet.md)。

[全部物理轨道的有限增量](flow.md)在[有限臂幂次下界 (8)](../selection/pulse.md#幂次下界和全时间窗)下给
$$
  h_P(t)=e'_{S_tP}(0+)-Z_{S_tP}(2)\ge0,\qquad \int_{\mathbb R}h_P\lesssim1 .
$$
用上面的异号作功、回路及[短弧管比较的局部可积版](../selection/pressure.md#只假设内在初斜率局部可积)，有[磁场聚点的内在势](potential.md)。$m(P)$ 有界上半连续，沿每一轨道的导数为 $\pi h_P$。三种固定角势先送格距再缩角，对所有实现列给出同一个 $m$。该结论目前仍依赖有限臂下界，不把初斜率取等自动认作共形。
