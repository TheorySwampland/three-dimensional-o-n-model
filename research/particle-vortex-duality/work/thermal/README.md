# 自由 XY 的温度形变、质量和单流阈值

**研究推导，待复核。** 除特别说明外，三维最近邻零场 XY 取全格自由耗尽，$\beta_c=\beta_\chi$ 是磁化率阈值。$G_b(x)=\mathbb E_b(s_0\cdot s_x)$，$X_R=\sum_{Q_R}G_{\beta_c}$，$v_R^2=X_R/R^3$。用 $1/R$ 为格距，磁窗乘 $1/(R^3v_R)$，正向键流为 $j_e=b\sin\nabla_e\theta$，光滑流窗乘 $1/R$。相位背景的微分保留所有同键接触项。无源整数净流的协方差是同键项减实角流协方差，不可直接把两种正号等同。

## 先看实际质量

本组只假设临界[标准柱曲率](../insertion/period.md)一致有界，无需已知磁场标度极限。取 $\beta_c/2\le b_R\le\beta_c$。

| 问题 | 结论与入口 |
| --- | --- |
| 原格质量由什么测出 | [有限横截面](strip.md)及[接线片的谱端矩](extreme.md)给 $0\le E_1(r)-m\le C\log^2(2+rm)/[r(1+rm)]$。[化学势](chemical.md)给任意缩放增压聚点的零区恰为真实缩放质量区间。[横向倍增](lateral.md)和[有源双盖](../mass/cover.md)给周期截面一荷能量的双侧指数误差 |
| 单流谱底在取极限后是否可见 | 若 $Rm_{\rm ax}(b_R)\to\mu<\infty$，则[分离单流阈值](edge.md)恰为 $2\mu$。用[点流能带](band.md)、[带荷平面片](plate.md)及[因果交换子的频谱引理](commutator.md)。不以原格磁窗谱权不逃逸为前提 |
| 有限距离和频率 | [全距离界](rate.md)给两类轴值及阈值附近谱权的下界。[固定平面片](single.md)和[定量传播](propagate.md)进一步给[两类流的阈值谱权](weight.md)，先取格距极限后，宽 $\delta$ 的下界为 $c\exp[-C\delta^{-2}\log^2(e/\delta)]$。[全频率乘子](symbol.md)与 $\lvert d\rvert^2(\lvert d\rvert+m)^{-1}\Pi(d)$ 一致可比，$d_i=2\sin(p_i/2)$ |
| 柱曲率只在一列有控制 | [小幂包络](weighted.md)给选中列的同样阈值和化学势零区，未在所有格距取得同一常数 |

磁记录自己的谱下端 $M$ 仍可能大于 $\mu$。参见[真实质量的反演与磁判据](../mass/README.md)、[磁双腿投影](../current/threshold.md)及[保留磁原子的一项充分条件](visibility.md)。辅助带荷片在更大的格点能带空间使用，不预设其为磁场的函数。

## 选择温度单位

以 $E_e=\cos\nabla_e\theta$，$\varepsilon_e=E_e-\mathbb E_c E_e$。记 $h(s)$ 为 $Q_{4s}$ 临界自由盒上，$\varepsilon_{(0,e_1)}$ 给定 $\partial Q_s$ 后的一阶预测范数。可选
$$
           p_R=\max_{s\le R}(s/R)^D h(s),\quad h(1)=1,\qquad
              0<D<2,\quad T_R=R^3p_R .
$$
这是[单标预测包络](unit.md)。两个等价的上盖单位分别只读[全格分离热热二点](pin.md)和[两次实际改温的混合压强](dose.md)。若另有磁尺度界 $v_s/v_R\lesssim(R/s)^{\Delta_*}$，$\Delta_*<1$，取 $2\Delta_*<D<2$ 可使 $T_R^{-1}\gtrsim R^\epsilon/X_R$。磁单位仍是原来临界的单位。

**参数换算。** 局部表写作 $\beta_c+b_R(e)/T_R$，体元各方向先求和，弱极限为 $b(x)d^3x$。多数整空间背景页用三向合计剂量 $q$，即每键减 $q/(3T_R)$。[归一压强](bulk.md)、[实际质量函数](rate.md)、[整空间微分](smooth.md)用每方向剂量 $t$，即每键减 $t/T_R$。两者满足 $q=3t$。增逆温的带号参数另记 $a=-t$。

## 同一列的热形变

在统一柱界及上述磁尺度界下，可从原磁列再共同选一次。以下将参考尺度一直保留到整空间极限。

1. [分离热核](kernel.md)、[紧支热表](volume.md)和[整空间磁律](hot.md)给出构造。一个标量真空方差要在格点全距离减除，不能只删同键。可用[近对森林](pair.md)及[自由盒单标](collar.md)做到 $D\le7/4$。要允许全部 $D<2$，用[矩形积分热对](block.md)，先在两个小盒上求和再取绝对值。
2. [多流分块](partition.md)、[积分热对与接触](blend.md)及[真实背景生成函数](background.md)给所有紧支实热表及所有有界整空间非正表的同列极限。含同键和热流混合微分，互离流窗才是通常的流矩。[稀疏环带](annular.md)允许部分整空间有号表。
3. [双侧压强](pressure.md)、[有限尺度小接线](prefix.md)和[两侧温窗](cold.md)给 $\lvert b-\beta_c\rvert\le L/T_R$ 上的原格估计。允许降温侧有自发磁化。对固定非零齐次降温，没有从局部界推出整空间选态唯一性。
4. [真实均温上的二次形变](repeat.md)在原真空反项外还要减去与已有温差交叉的线性项。[实际单键预测](actual.md)仍保留同一 $p_s$。升温侧[局部增量](increment.md)、[体压强](bulk.md)和[状态方程](equation.md)给热力学及格距极限换序、归一零场压强一阶导和极限磁化率。
5. [质量函数](rate.md)在同一列沿全部移动剂量连续取得。由[紧支流方差](test.md#不需磁场的质量紧性)可去掉磁尺度条件。[有限临界矩判据](../mass/certificate.md)、[局部胞计数](count.md)及[两割段比较](modulus.md)给实际缩放磁质量的统一连续模 $C u^{1/3}\log(e/u)$。
6. 若某开区间有 $\mathfrak m(t)>0$，[整空间微分](smooth.md)在其内部给磁流和压强的固定阶导数一致收敛。[闭胞棋盘](gevrey.md)、[复温二次上界](screen.md)与[绕数一概率](winding.md)先给 Gevrey $4$ 及带对数的平方根连续模。进一步用[重叠区域的复无零盘](disk.md)，得磁流和零场压强的[统一 Gevrey $3/2$ 界](order.md)，真实缩放质量及其极限均有[无对数的平方根模](root.md)。
7. [相关长度处换基温](length.md)给 $h_b(l)\le C(s/l)^{2\gamma}h_b(s)$，$\gamma>1/2$ 为小接线幂。取 $1<\alpha<\min(2\gamma,3/2)$，$y=3-\alpha$，[全段响应](regularity.md)使零场压强首导、固定磁流词一致 $\alpha/y$-Hölder，并给高阶界随质量趋零的幂次。
8. [一荷算符变分](bend.md)及[周期谱端比较](extreme.md)先给[近 Lipschitz 模](almost.md)。再用[有源双盖](../mass/cover.md)，[质量导数](lipschitz.md)给出更强的全紧温段结论。$m_R(t)=Rm_{\rm ax}(\beta_c-t/T_R)$，$y=3-2\gamma<2$，则 $m_R^y$ 一致 Lipschitz，$m_R\to\mathfrak m$ 强收敛于 $W^{1,p}$，$1\le p<y/(y-1)$。正质量段内左右导数都存在，仅允许向下跳。
9. [远热预测的平方积分](budget.md)在全紧温段给出当温壳预测的可和性。对几乎每个 $t$，$\sum_{s=2^j,\ j\ge0}s^3(\limsup_R h_{b_R(t)}(sR)/p_R)^2<\infty$。还给更慢衰减时的例外集维数上界。
10. [稀疏半径](sparse.md)和[带权磁流](sparse-flow.md)把共同选列、所有紧支形变、整空间升温及实际质量收敛推广到足够小的柱曲率坏步尾部下密度。热单位改从选定半径构造。此版本不包含前面列举的全部双侧结论。

在不使用柱界时，另有[基于普通开迹的磁稳定窗](window.md)及[一次流输运](transport.md)。[一枚流的直接插入](insertion.md)、[Ward 减除](subtraction.md)与[单流的整空间截断](global.md)可在分离输入和预测假设下独立使用，便于识别各接触项。

## 尚缺的步骤

* 尚未证明临界标准柱曲率一致有界或所用坏步比例条件。统一版本未直接去掉磁尺度条件。
* [自由盒反射](reflection.md)及[留缝正壁](pin.md)表明达到包络比例时分离热二点非零。仍未证明任意预定列含这种半径，亦未证明每个 $D<2$ 的包络都由无界纪录决定。[压强剂量检验](dose.md)区分零响应、有界纪录和无界纪录。
* [热方向见证](witness.md)把真热信号转给磁窗时另用[匹配报告](report.md)。证明热方向可测与证明正质量是不同问题。[单胞通量](cell.md)和[一张外壳](island.md)给出尚未验证的充分条件，另可用[紧支流方差](test.md)或[化学势的体压强](chemical.md)检验质量正性。尚未在真实模型直接证明某个固定 $t>0$ 使 $\mathfrak m(t)>0$。
* 上述结果只涉及自旋侧。没有给定任意标量 QED₃ 族就认同两侧流或质量律，规范侧的参数、接触及顺序另见[研究进度](../../RESULT.md)。
