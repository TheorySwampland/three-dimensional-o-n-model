# 从无向重数估计倾斜电流

在三维铁磁 XY 的有限图中加齐次正场 $h$，每个格点到共同固定角标签有一条强度 $h$ 的源边。给边指定参考方向，用 Fourier 正权定义净流。第一份在时间边有纯虚偏移 $-\mathrm i\mu$，第二份无偏移，独立取样，净流分别记作 $I_\mu,I_0$。本文的条件估计也适用于不齐次正耦合与任意第一份实化学势轮廓。所用 $I$ 是含全部边的向量，源边也计入。

## 一致的条件误差

只保留两份相加的逐边无向重数 $M$，不保留方向，也不保留分别属于哪一份。定义
$$
 J(M)=\mathbb E[I_\mu\mid M].
$$
则对任意实边测试 $f$ 与实数 $s$，
$$
 \boxed{\begin{aligned}
 \mathbb E\,\operatorname{Cov}(I_\mu\mid M)&=\operatorname{Cov}(I_0),\\
 \operatorname{Cov}(J(M))&=\operatorname{Cov}(I_\mu)-\operatorname{Cov}(I_0),\\
 \mathbb E\exp\{s f\cdot(I_\mu-J(M))\}
     &\le \mathbb E\exp(2s f\cdot I_0).
 \end{aligned}}                                                          \tag{1}
$$
这给出了[整数电流协方差比较 (3)](../continuity/cumulant.md)中差矩阵的条件均值表示。

具体地，在每条边给 $M_e$ 个副本编号。按[共同无向图展开](../continuity/cumulant.md)设 $S$ 是第一份和第二份原方向的合并，$S'$ 是第一份与反向第二份的合并。有
$$
 2I_\mu=S+S',\qquad 2I_0=S-S'.
$$
给定 $M$ 后，两方向系统独立同律。无偏移时这由双射直接给出，每条副本在两方向相同时属于第一份，不同时属于第二份。若第一份有偏移向量 $A$，额外权为 $e^{A\cdot S/2}e^{A\cdot S'/2}$，仍保留条件独立同律。因此 $J(M)=\mathbb E[S\mid M]$，$\mathbb E[I_0\mid M]=0$，且两份物理流的条件协方差相同。全协方差公式给前两式。第三式先在 $S,S'$ 间用凸性，化为对 $S-J(M)$ 的估计。再给定 $M,S$，用 Jensen 将 $J(M)$ 换成 $S'$，即得右边。

另有逐个标号副本的读数。记 $j_c(M)$ 为副本 $c$ 在第一套合并方向中的条件方向均值，方向取 $\pm1$。写 $F_\Lambda(\mu,h)$ 为有限体积相对无场无偏移的单位体积增压。两份物理流在某源边副本的归属之差是两方向符号的乘积，故
$$
 \frac1{|\Lambda|}\mathbb E\sum_{c\ \mathrm{源边}} j_c(M)^2
     =h\partial_h[F_\Lambda(\mu,h)-F_\Lambda(0,h)].                      \tag{2}
$$
这也适用于时间周期边界。时间自由时由[倾斜磁化的开路估计](detachment.md)可直接控制右端。

## 一段斜坡上的指数误差

取时间自由、自由横截面 $B$ 的任意有限长方体，$N=|B|$，时间每步偏移相同。选其中连续 $n$ 个时间步，$f=1/n$ 在这段的全部正时间边，其他边取零。则 $f\cdot I$ 是该段的平均截面净流。在无偏移全格正场下写
$$
 \rho(h)=\tfrac12 h^2\sum_x x_1^2\langle\sin\theta_0\sin\theta_x\rangle_h.
$$
对 $b>0$ 和 $D=N\rho(h)/n$，有
$$
 \boxed{\quad
 \Pr\big( |f\cdot(I_\mu-J(M))|\ge b\big)
 \le 2\exp\left[-\frac b2\operatorname{arsinh}\frac{b}{2D}
             +\sqrt{D^2+b^2/4}-D\right].
 \quad}                                                               \tag{3}
$$
同样的界适用于 $f\cdot(S-J(M))$，因上面 Jensen 的第二步本身就足够。允许将 $I_\mu$ 换成给定 $M$ 后独立重抽取方向的两份样本之一。这些概率均含无向图的平均。

为证 (3)，只需给出 $\log\mathbb E e^{u f\cdot I_0}\le D(\cosh u-1)$。在全部时间层指定斜坡速度 $v_t$，所选段内每步升 $1/n$，两侧恒为 $0$ 与 $1$。以 $u v_t$ 作源的纯虚角，因流守恒恰得到所需增压。接长时间柱，在两侧新增层上保持相应的常数角，按[纯虚偏移增边增场比较](../lee/potential.md)只增加增压。由[实场横向核上界](../lee/screen.md)，并固定 $B,h$ 取无限时间极限，上界为
$$
 \frac{h^2}{2}\sum_{x,y\in B}\sum_{d\in\mathbb Z} K_{h,B}((0,x),(d,y))
                     \sum_{t\in\mathbb Z}[\cosh(u(v_{t+d}-v_t))-1],
$$
$K_{h,B}$ 为无限时间自由柱的正场横向核。固定 $d$ 至多 $n+|d|$ 个非零项，故固定正场的一致指数衰减允许该极限。因 $|v_{t+d}-v_t|\le1$，把差分拆成单步并用 Cauchy 不等式，最内和至多 $(\cosh u-1)d^2/n$。最后
$$
 \frac{h^2}{2N}\sum_{x,y\in B}\sum_d d^2 K_{h,B}((0,x),(d,y))\le\rho(h).
$$
这是[两段场的斜坡估计](pulse.md)中的自由横截面比较，也可在有限长柱上给全部时间边同一偏移，平铺后接边比较零点二阶项，最后取无限长极限。因此所需上界成立。在 (1) 末式取 $2s=\operatorname{arsinh}(b/(2D))$ 并同时处理反号即得 (3)。

## 在无界纪录上的量级

在 $\beta_\chi$ 取[特征线估计](characteristic.md)的序列，$G=g(\mu)$，$T=G/\mu^3\to\infty$。若正场满足 $\mu^2\rho(h)\le G T^{-\delta}$，$\delta>0$ 固定，令 $n=\lceil 1/\mu\rceil$，则对任意固定 $\eta>0$ 有
$$
 \boxed{\quad
 \Pr\left( |f\cdot(I_\mu-J(M))|\ge \eta N G/\mu\right)
 \le 2\exp[-c_{\eta,\delta}(NG/\mu)\log T].
 \quad}                                                               \tag{4}
$$
这是因 $b/(2D)\ge\eta T^\delta/2$，对充分大的 $T$ 即可。特别是 $N\asymp\mu^{-2}$ 时误差概率至多 $2e^{-c T\log T}$。由 Markov 不等式，除概率至多 $\sqrt2 e^{-c T\log T/2}$ 的无向图外，给定图后的条件误差概率也至多 $\sqrt2 e^{-c T\log T/2}$。这里仅在讲误差的尺度，未对特定有限柱的实际净流作下界。

若 $Q(h)^2=\rho(h)^3/(hM(h))$ 在零附近有界，则上述条件在 $G\le hM(h)\le G T^{2-\varepsilon}$ 中对 $\delta=\varepsilon/4$ 成立，见[特征线估计 (5)](characteristic.md)。在同一窗口，(2) 的迭代上极限至多 $C_\varepsilon G/\log T$，用有限体积的倾斜磁化估计与同页 (3) 的证明即可。即使源副本方向的均方偏置很小，每个斜坡上的电流仍可以从无向重数高精度读出。还缺少说明这类条件方向均值不能承担所需净流的估计。
