# 三、四分量的周期发散与任意弱易面有序

**研究证明候选，待复核。** 三维最近邻单位球面，$N=3,4$，$P=(X,Y)$ 为指定平面，$Q$ 为正交余部。对
$$
 \sum_{ij}\left[\gamma P_i\cdot P_j+\kappa Q_i\cdot Q_j\right]
                   +\sum_i(u|P_i|^2+t X_i+h Z_i),
                \qquad \gamma\ge\kappa\ge0,\quad u,h\ge0
$$
记 $\mathcal M(\gamma,\kappa,u,h)$ 为体压强对 $t$ 在零的右导数，$Z$ 是余部的一根实轴。边为无向最近邻，按一次计。两块同强、无额外势和被动场时 $\mathcal M(\beta,\beta,0,0)=m_*(\beta)$。此处的发散用[入口的偶周期定义](../../ENTRY.md#研究问题)。

## 结论

对每个 $\beta>0$，
$$
 \boxed{\qquad
 \beta\in\mathcal D_N
      \quad\Longleftrightarrow\quad
 \mathcal M(\beta,\beta-q,0,0)>0
              \quad\text{对每个 }0<q\le\beta .
       \qquad}                                                       \tag{1}
$$
在 $N=3$ 两侧还分别等价于
$$
 \begin{aligned}
   &\mathcal M(\beta+s,\beta,0,0)>0 &&\text{对每个 }s>0,\\
   &\mathcal M(\beta,\beta,u,0)>0   &&\text{对每个 }u>0 .
 \end{aligned}                                                       \tag{2}
$$
$N=4$ 时 (2) 中两项等价，任一项都蕴含 (1)。在 $\mathcal D_4$ 的任一右聚点，两项也都成立。这里只讨论实际球面模型。没有断言任意增大各向同性 $\beta$ 会打开磁化，更未假定 $\mathcal D_N$ 连通。证明用到本单元和原单元的研究稿，未作独立复核。

## 先由假想带取得同一个参数

若 $\beta\notin\mathcal D_N$，则[可和区邻域](../disorder/stable.md)允许被动小减键和活动小增键，也允许小单点易面，因 $u|P|^2=u-u|Q|^2$。于是这三种微扰都仍无磁化。反方向中，活动磁化随减小 $\kappa$ 不减，随 $\gamma,u$ 不减。有限图先给定半径，两块为圆周或符号，半径边缘满足格条件。再用正活动场的割线送到体压强，见[真实活动平面](../stream/cone.md)。特别 (1) 右侧只需在一列趋零的 $q$ 上取得，且 $m_*(\beta)>0$ 时立即成立。

反设 $\beta\in\mathcal D_N$，但对一个 $0<q_*<\beta$ 有 $\mathcal M(\beta,\beta-q_*,0,0)=0$。这正是[假想带 (A)](../passage/scale.md#结论)。只需排除这样的正减量。取其证明、[三分量移用](../loading/ratio.md)、[两极端中性差](../shield/volume.md)、[整面响应](../relay/strong.md)及[固定中性词预测](../enhancement/anchor.md#固定中性词)所用的共同好参数 $q\in(0,q_*)$。可先对有理余量、整阶矩及整数盒作可数交，再用几何包含和固定比例比较。好参数确定以后，所有原格距离、磁聚点及沿同一格距列的物理实现都在这一个温度和键强上。下文不在 $q=0$ 处使用几乎处处的结论。

## 三项熵输入及两端共形

用[探针归一的磁流](orbit.md)及[全自旋的物理网](../flat/rotation.md)。列出把[直臂的整轨积分](limit.md)用于它们所需的全部额外输入。

* L 由[真实逐尺度预算](../flat/budget.md#每个尺度上的费用)给出。所用的单点熵见[真面表示](../flat/guard.md#真实平面表示)。各向平均取在真量子熵之后。
* R 的正距矩形及曲边部分由[弧端开缝 (1)](../flat/joint.md#结论)给出。固定方向的条带比较见[原格矩形 (1)](../flat/budget.md#矩形和固定方向的条带)，各方向在同一列上的率为[完整物理率 (1)](../flat/strip.md#完整物理率)，有限臂为[相切的物理端](../flat/arm.md#相切的物理端)。尤其不需以单次压缩把相离区域分开相乘。
* S 由[固定截线的割线损失](../flat/tilt.md#结论)和[两肩输运 (1)–(2)](../flat/transport.md#读数与结论)给出，$\epsilon^{1/16}\le v\le1$ 时误差 $O(\epsilon^{1/8})$。取平滑的时间窗，两标签均为零。此步只比较有限割线，不需未截小角的瞬时率有界，也未使用物理运动管的结论。

由 L、R 在[光面](light.md)构造[实际运动表](arm.md)，得到 $e_P(v)/v-Z_P(2)\ge-Cv^{\log_2(7/6)}$。由 S 取角逐档减小，把初斜率缺额 $h\ge0$ 沿任意一条完整伸缩轨道的积分控制在常数内。由下半连续性，任一轨道两头的聚点在整个伸缩轨道上缺额为零。再用[圆盘四角、射线和两次轴试验](limit.md#在零缺额的整个轨道上取角上界)，得到每个这样的端点都是共形不动场。第二次轴试验用[真实无迹应力](../flat/shear.md)的导数以及[迹判据](trace.md)，无需把全部物理激发当磁场。这正给[条件 (T)](../enhancement/estuary.md)。

## 取峰值列矛盾

同一 $q$ 上，[原格中性响应](../enhancement/budget.md)及[三分量版本](../loading/triple.md)使固定中性词在整个球外的真实预测小于任意低于三的幂，见[峰值 (1)](../enhancement/anchor.md#固定中性词)。在共形磁点上则有[三以下的单重首标量](../flat/first.md)，对[全族真球](../enhancement/hull.md)有共同的正余量。此处的内外比较是对变化支撑的有界矩读数作，不能由这两条幂本身推出矛盾。

确切地，使用[正窗峰值列](../enhancement/anchor.md#先固定一对正窗再放大观测半径)。其极限按一枚轴向二点归一，因[分离点的正距代表](leg.md#一荷的点代表)，与探针归一连续相差正标量，两种归一下 (T) 等价。内端可用[一荷向量消去](../enhancement/rudder.md)，外端可用[一维作用](../enhancement/berth.md)。以[两份独立真样本](../enhancement/duet.md)的同步正核取行列式，[判据的最后两步](../enhancement/estuary.md#首标量的方向差)迫使已归一为一的远端作用趋零，矛盾。这证得 (1)。

由[活动增键与单点易面的固定比较 (2)–(4)](../stream/cone.md#在各条参数路线上读出磁化)，三分量的三种小参数扰动等价，四分量的 (2) 两项等价。若 $\beta$ 是发散集的右聚点，给 $s>0$ 取 $\alpha\in\mathcal D_N\cap(\beta,\beta+s)$。由 (1) 取减量 $\alpha-\beta$，再增活动键到 $\beta+s$，即得 (2)。任意较大参数由同一单调性给出。

## 原温方向的剩余问题

(1) 只排除了[实际无序带](../passage/scale.md)，等于[弱轴实场路线](../approach/gate.md)中作为输入的任意减键有序。那条路线的积分斜率条件还没有证明。特别地，仍可能有对角线上非孤立的零磁化发散点，或者发散后又回到可和区。上述结论也没有比较任意确定性外边界。
