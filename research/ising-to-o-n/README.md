# 三维临界球面自旋

[问题](ENTRY.md) · [主要结论与条件](output/README.md) · [Ising I、II、III 的源码入口](input/README.md)

研究稿，尚待复核。最近邻三维 XY 采用零场自由态。$\beta_\chi$ 是自由磁化率首次发散点，$\beta_m$ 是固定角磁化阈值。两个端点均有[非零 Wightman 重构子列](work/os/field.md)。[双流换向](work/continuity/current.md)给出 $m^+(\beta_m)=0$，[有序区的延伸](work/continuity/order.md)给出全温度的[平移不变态分类](work/continuity/state.md)。尚未由此证明两阈值相同。

[镜面折叠](work/sector/fold.md)现已给出 XY 的反射差分下界。对 $\beta_\chi\le\beta\le\beta_m$，[尺度推论](work/os/reflection.md)有 $X_R/R^{4/3}\to\infty$、$B_R\ge c\log R$，并有同一列尺度使 $X_r/X_R\le C(r/R)^{3/2}$ 对所有 $1\le r\le R$ 成立。还要把指数严格推过 $3/2$ 并去掉子列限制。

## 下一步

* **非高斯性。** [四阶判据](work/os/gaussian.md)只需一个正窗。优先攻[横向正弦电流](work/continuity/wave.md)的一个小指数矩，或[立方环绕数](work/continuity/winding.md)的全部指数矩。任一条件给出[两端扭转上界](work/lee/spectrum.md)，从而排除所有二点非接触的高斯子列。另可攻[扣除二点项的双层压力](work/dimer-hit/subtraction.md)，或[镜面标记](work/sector/README.md)的多尺度传递。
* **唯一性与共形性。** [热迹与平面信息](work/ising-ii/thermal.md)用到更弱的绕数条件，接[整层 Markov 性](work/ising-ii/plane.md)和[外部信息](work/ising-ii/purification.md)。任意混号场的同图比较在[横向](work/ising-ii/background.md)及[纵向](work/continuity/longitudinal.md)均有反例。[红外单位的全极限](work/os/vector/infrared.md)容许零场。
* **应力与 Ward。** [平移荷](work/ward/charge.md)无需共形假设。[局域双自旋与接触推导](work/ising-iii/README.md)仍需磁场共形极限、径向谱控制和正的自旋二读数。另见[观测屏蔽的高斯检验](work/ward/gaussian.md)。

各页区分 $G_{xy}=\langle s_x\cdot s_y\rangle$ 与单分量核 $G_{xy}/N$。一般 $N$ 的选择与适用范围见[高温侧端点](work/os/vector/endpoint.md)和[树上单泡定理](work/sector/tree.md)。
