# 一次首标量记录给出实际键的下一尺度

研究推导，待复核。沿[低于体积幂的记录](history.md)，$0<\rho<3$，$U$ 取有限个中性余弦词的非负线性组合再减全格期望，允许词数和权依赖 $s$，保留该页的矩条件。随 $R$ 用两点在轴向单位距离的实际值 $g_R$ 作磁单位，复场 $Z_R=z/\sqrt{g_R}$。若记录 (1) 上的磁场极限是一份[伸缩不动场](../../../ising-to-o-n/work/xy-cft/comparison/fixed.md)，则有
$$
 \boxed{\begin{aligned}
     d&\le\rho,\qquad
     \frac{D(aR)}{D(R)}\longrightarrow a^{-d}\qquad(a>0),\\
     \frac{\operatorname{Cov}(U,\cos(\theta_x-\theta_y))}
                         {D(R)\,g_R}
     &\longrightarrow
         c_\varepsilon
      \frac{|u-v|^{d-2\Delta}}{|u|^d|v|^d}
         \qquad (x/R\to u,\ y/R\to v).
 \end{aligned}}                                                     \tag{1}
$$
末式中 $0,u,v$ 互离，取欧氏长度。$d,c_\varepsilon$ 是该场[首内部单态及两磁点定号 (1)、(8)](../../../ising-to-o-n/work/xy-cft/oddgain/simple.md)的量，$\Delta$ 是磁维数。这份场的首标量 $\varepsilon$ 取单位范数，球面上的 $V=U/D(R)$ 预测收敛到 $a^{-d}\varepsilon$，按球半径换回单位球。以上结论本身不假设所有聚点都固定。

## 整份有限带

由[整球范数](history.md#范数的保留)得到 (2) 的 $v_a$。在[真球面和径向空间的等距](../../../ising-to-o-n/work/xy-cft/oddgain/fixed.md)下，按各自半径拉回单位球面后的 $v_a$ 记为 $w_a$。以 $\mathsf D$ 表径向能量，则
$$
 w_b=(a/b)^{\mathsf D} w_a\qquad(a<b).
$$
于是 $w_1$ 在 $[\rho+\delta,\infty)$ 的范数至多 $C_* a^\delta$，任取 $\delta>0$ 再送 $a\downarrow0$。故 $w_1$ 属于能量不超过 $\rho$ 的有限带，与真空正交，且 $w_a=a^{-\mathsf D}w_1$。特别地 $\|w_1\|=1$，由首层下界得 $d\le\rho$。这一步用整球二阶范数保留了非零性。

## 两层半和差上的定号

取两份独立角 $\theta=\alpha+\eta,\ \theta'=\alpha-\eta$。$U(\theta')-U(\theta)$ 是若干
$2\sin(q\alpha)\sin(q\eta)$ 的非负组合。与[中性正核 (1)–(2)](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#以角度半和差作正核)中任一同步读数相乘，期望非负。选择该读数全部光滑位置窗在离原点正距处，先将 $V$ 换成足够小球外的预测。同步读数有强二阶极限，所需的平方可积性正是[原格幂 (1)](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md)给的 $2\Delta<3/2$ 及其统一余量。具体在多重同步乘积中两层独立，逐层 Wick 估计后每个位置最多两条腿，按[磁场极限的正锥](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#磁场极限的正锥)先逐腿平滑再撤平滑。故不等式传给 $\Omega\wedge w_1$ 与任意外侧读数的配对。

球反演后相同正核的同步权仍相同，各磁腿乘正的标量。允许在任意有界球内选读数，因为反演以前可以把内端预测半径选得任意小，且 $w_a=a^{-\mathsf D}w_1$。极点由微扰或零测窗截去。由[整份有限带的定号](../../../ising-to-o-n/work/xy-cft/oddgain/control.md#适用范围)，$w_1$ 只能是 $\varepsilon$ 的非负倍数，故是 $\varepsilon$。特别在 $[0,\rho]$ 还含别的内部单态时也得到同一结论。若 $\rho$ 低于下一层，首层单重及普通两腿定号就够。

对所有正有理 $a$ 已得首行，一般 $a$ 用范数单调夹逼。对两磁窗用强二阶预测及窗的 Wick 矩，得相应的三点式。由此也可同时测试任意固定个分离磁窗。

## 从窗到点

在 $0,u,v$ 互离的紧集，用[分离解析性](../../../ising-to-o-n/work/xy-cft/stress/visitor.md#混合分离核)的原格证明。三处取足够小的正比例盒；第一处的 $m_{\lfloor aR\rfloor}(V)$ 由[单镜传递](history.md#先恢复高阶可积性)上盖为 $C a^{-\rho}$，磁点预测由[全正外壁](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#两阶接线)及任意外角比较控制。各反射乘积仍由分离盒同时删边得到一致界。位置解析延拓和格差界只用这些上界。没有用应力插入、全格距极限或 $\varepsilon$ 以外的任一标量的原格实现。故已有窗极限确定整个分离核，三点式由[两磁腿系数](../../../ising-to-o-n/work/xy-cft/oddgain/simple.md#两磁点必有严格正耦合)及共形协变给出。非零首向量的唯一性使同一磁聚点的各子列结论相同。
