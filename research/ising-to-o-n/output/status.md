# 三维球面自旋的研究进展

本页取零场、最近邻、单位球面、每条无向边只计一次，$N$ 为固定有限整数。各项为研究证明，待复核。精确前提及推导见所链原稿。[长目录](README.md)另列其它方向。

## 已得结论

* **齐次相。** [任意 $N\ge2$](../work/continuity/sphere.md)，每个固定 $\beta>0$ 的平移遍历 Gibbs 态有相同的磁化长度 $m_*$，由磁化向量唯一指定。$m_*$ 在正温区连续。记 $\beta_{\rm ord}=\inf\{\beta:m_*>0\}$，$\beta_*$ 为偶周期极限的磁化率首次发散点。已得 $\beta_*\le\beta_{\rm ord}$，两个端点各自固定温度均有唯一平移不变 Gibbs 态，是纯态，点积二点不可和，[有非零场论重构子列](../work/continuity/endpoint.md)。在 $N=2$，$\beta_*=\beta_\chi$ 也等于自由磁化率阈值。
* **有序相。** [任意 $N\ge2$](../work/continuity/transverse.md)，对任意正磁化平移遍历态，在全部实尺度 $R\to\infty$ 下，$R^{-5/2}$ 中心化磁窗恰给 $N-1$ 个独立等振幅的横向无质量高斯自由场。单横向协方差为 $A/(4\pi|x-y|)$，[刚度](../work/continuity/stiffness.md)为 $\rho=m_*^2/A$。[变温与弱场](../work/continuity/thermal-limit.md)另给联合极限。[单分量](../work/continuity/scalar.md)的同尺度极限为零，有独立的相分类和拉伸指数衰减论证。
* **电荷。** [各荷能量严格凸](../work/continuity/charge-face.md)，[多平面固定荷首能量](../work/continuity/charge-sum.md)只读各荷绝对值之和。[化学势零增压区](../work/continuity/charge-mass.md)端点恰为轴向质量。$N\ge3$ 有[正荷长波激发](../work/continuity/charge-wave.md)。$N\ge4$ 固定正密度，至少两荷各占正比例时，[分别固定各荷](../work/continuity/charge-split.md)仍有至少 $\exp(c L^2\sqrt v)$ 个态距首能量不超过 $vL^2$，先固定充分小的 $v$ 再放大横截面。
* **定荷首态。** 对 $N\ge2$ 的周期横截面，$|q|=o(L^2)$ 时，[固定时空窗的多层读数](../work/continuity/charge-local.md)的任何聚点都是平移不变 Gibbs 概率。零磁化时全列收敛，含两个临界端点。有序相若另有 $|q|/L^{3/2}\to\infty$，则极限是磁化方向在指定平面内均匀分布的纯态混合。对[定荷周期盒](../work/continuity/charge-box.md)，$a,L$ 可同时任意趋于无穷，分别指定各平面整数荷且绝对值之和为 $o(L^2)$。零磁化时同样有固定窗密度全列收敛，含 $a=L$。
* **分荷与时间长度。** $N\ge4$ 时，固定正密度并假定对偶压强在支撑斜率处可微，[任意增长方窗共用同一随机方向](../work/continuity/charge-order.md)，另有[稀荷版本](../work/continuity/charge-dilute.md)和[横向涨落的 Weyl 极限](../work/continuity/charge-weyl.md)。取两个非负荷、总和固定且至多 $L^2$，两荷差的绝对值增大至少 $2\delta L^2$ 时，[热迹比](../work/continuity/charge-thermal.md)在正整数时间 $a=o(\log L)$ 下趋零。先固定 $L$ 送时间趋于无穷则比值趋一。在 $N\ge4$、共同化学势 $\mu$ 大于轴向质量时，[两平面化学势之差的响应](../work/continuity/charge-cusp.md)在每个固定时间周期都有零一阶导数，先送周期趋于无穷则有压强尖点。
* **绕数。** 对 $d$ 个正交平面指定总荷 $q>0$，固定横截面将时间周期送至无穷，[绕数服从参数为 $d$ 的 Ewens 分拆](../work/continuity/charge-cycle.md)，再送 $q\to\infty$ 并除以 $q$ 得 $\mathrm{PD}(0,d)$。包括 XY 的 $d=1$。对同一条绕圈，[两种长度](../work/continuity/charge-length.md)在各自的绕圈总量中所占的份额都趋近其绕数除以 $q$。若 $N\ge3$ 且随后 $q/L^2\to0,\ q/L^{3/2}\to\infty$，[两种宏观圈长的系数](../work/continuity/charge-length-limit.md)由零场纯态的键和单点二次矩给出。零磁化时只要求 $q/L^2\to0$，两个系数均为零。
* **Ward 恒等式。** [格点平移荷](../work/ward/charge.md)可处理多次嵌套插入。[XY 内部旋转流](../work/ising-iii/current.md)已得单次插入。两者的量词及归一化不同。

## 尚缺的结论

1. **全体临界 Gibbs 态唯一。** 固定 $\beta_{\rm ord}$，$N\ge2$，须对每个固定内盒证明任意两份确定性外自旋导致的边缘总变差之上确界趋零。已有[任意两个独立格平移下唯一](../work/os/vector/surface.md)，另有[记录比较](../work/center-kernel/affinity-profile.md)。异常点数 $o(L^2)$ 允许原点例外。
2. **零场普通自由盒固定中心。** $N\le4$ 已得[全整数半径收敛](../work/ising-ii/center.md)。$N\ge5$ 时只需将同截面的自由对数配分按键长作[三项差](../work/ising-ii/prism/sampling.md#临界常数)，证明 $[P(L)+P(3L)-2P(2L)]/L-2\log L\to-\infty$。已得[端面曲率](../work/center-plane/tilt-cost.md)一致小于面积除以端距的阶。令 $f(\mu)=2g(\mu)/\mu^2$，$g$ 为单平面体化学势增压。已知 $f\to0$，若 $\limsup f(\mu)\log(1/\mu)<1/16$ 就够。[平滑旋转 (1)](../work/continuity/smooth-charge.md)给一侧比较，反向 (7) 仍缺。
3. **相界。** 尚缺 $\beta_{\rm ord}\le\beta_*$，以及 $N\ge3$ 时 $\beta>\beta_{\rm ord}\Rightarrow m_*>0$。参看[阈值路径](../work/periodic-threshold/README.md)和[温度响应](../work/phase-diagram/README.md)。[三分量零磁化推出零刚度](../work/continuity/loop-spread.md)也未完成。
4. **非高斯性。** 任意有限 $N\ge2$，若[正场相关体积](../work/continuity/response-volume.md)有界或在所有充分大二进 $L$ 有 $E_L(\lceil L^{4/3}\rceil)\ge c L$，则有非高斯重构子列。参看[超界频率](../work/continuity/volume-frequency.md)、[能量带](../work/continuity/charge-band.md)及[分荷热迹 (3)](../work/continuity/charge-window-trace.md)。周期截面上的能量条件等价于在周期立方体上要求[单个净绕数](../work/continuity/heat-cost.md) $W_1=\lceil L^{4/3}\rceil$ 的概率至多为 $\exp(-cL^2)$。在 $N=2$ 或 $N\ge4$ 时，该概率负对数除以 $L^{5/3}$ 已趋于无穷。对 $N\ge3$，[平滑反射](../work/continuity/charge-reflect.md)把单荷检验降到 $q=\lceil L^{2/3}d_N(L)^{2/3}\rceil$ 和 $E_L(q)\gtrsim d_N(L)$，其中 $d_{3,4}(L)=1$，更高分量取 $\log^2(2L)$。也只需在周期立方体上有 $\Pr(W_1=L)\le e^{-cL^{3/2}}$。这些充分条件目前均待证。
5. **临界场的全尺度唯一性、共形性和局部应力。** [整面信息](../work/ising-ii/thermal.md)尚需热迹控制。[局部双自旋模板](../work/ising-iii/pair.md)及[接触项](../work/ising-iii/contact.md)尚需共形磁矩、谱控制及正的自旋二系数。固定临界格点态的唯一性本身不保证连续场标度极限唯一。
