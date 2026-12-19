# 三维临界球面自旋

[问题](ENTRY.md) · [主要结论与条件](output/README.md) · [Ising I、II、III 的源码入口](input/README.md)

研究稿，尚待复核。最近邻三维 XY 采用零场自由态。$\beta_\chi$ 是自由磁化率首次发散点，$\beta_m$ 是固定角磁化阈值。两个端点均有[非零 Wightman 重构子列](work/os/field.md)。[双流换向](work/continuity/current.md)给出 $m^+(\beta_m)=0$，[有序区的延伸](work/continuity/order.md)给出全温度的[平移不变态分类](work/continuity/state.md)。尚未由此证明两阈值相同。

[镜面折叠](work/sector/fold.md)现已给出 XY 的反射差分下界。对 $\beta_\chi\le\beta\le\beta_m$，[尺度推论](work/os/reflection.md)有 $X_R/R^{4/3}\to\infty$、$B_R\ge c\log R$，并有同一列尺度使 $X_r/X_R\le C(r/R)^{3/2}$ 对所有 $1\le r\le R$ 成立。还要把指数严格推过 $3/2$ 并去掉子列限制。

## 下一步

* **非高斯性。** [四阶等价判据](work/os/gaussian.md)只需一个正窗。[分离两端扭转](work/lee/phase/angle.md)在非退化尺度上把问题化成排除完全锁角。[重叠压力](work/dimer-hit/edge.md)在有平方泡图上界的尺度上给出精确的极点判据。格点主攻方向是[带标记四流](work/triality/identity.md)与[切面估计](work/sector/residue/flux.md)。单配对独立全相交的比较已被[一维链](work/loop/obstruction.md)排除。
* **唯一性与共形性。** 先看[整层 Markov 性](work/ising-ii/plane.md)及[条件信息](work/ising-ii/seam.md)。任意背景下的同图协方差控制有[反例](work/ising-ii/background.md)。[红外单位的全极限](work/os/vector/infrared.md)容许零场，未给出方差单位的全律收敛。
* **应力与 Ward。** [平移荷](work/ward/charge.md)无需共形假设。[局域双自旋](work/ising-iii/pair.md)及[接触推导](work/ising-iii/contact.md)仍需磁场共形极限、径向谱控制与正的自旋二读数。单个四磁腿读数足以定标，另见[最低磁层](work/ising-iii/vector.md)。

各页区分 $G_{xy}=\langle s_x\cdot s_y\rangle$ 与单分量核 $G_{xy}/N$。一般 $N$ 的选择与适用范围见[高温侧端点](work/os/vector/endpoint.md)和[树上单泡定理](work/sector/tree.md)。
