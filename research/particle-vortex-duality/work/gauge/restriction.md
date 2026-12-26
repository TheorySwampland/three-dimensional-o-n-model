# 用同一反项把末层移到任意固定的较细高度

**研究推导，待复核。** 这是[单流谱弱极限](density.md)和[粗面展开](expansion.md)的量词加强。固定一份 GG 的[共同反项选择](family.md#选择一次反项)，在选择底层类与 $K,c_R,\eta$ 时保留本文用到的有限份 `TPre` 输入和前述的局部指数。先固定充分小的 $d=\delta_0$。保持此后每个 $\ell$ 的原反项、热力学层族及连续聚点。

## 结论

对每个固定整数 $i\ge0$，记
$$
d_i=d5^{-i},\qquad \ell_i=\ell+\tfrac i2\log 5 .
$$
对充分大的 $\ell$，可在**同一份**有限环面上，把重整化步骤的末层设在高度 $i$，使用 $d_i,\ell_i$ 的[末层局部输入](expansion.md#附加的已有输入)。电荷仍为 $e=\exp(-\ell_i)/\sqrt{d_i}$。常数与门槛允许依赖 $i$。取原两次极限后，可在同一连续聚点上使用这一级的粗面矩展开。

这并不要求在另一个模型独立选出的反项和原反项相等。起点是原无去除区的流在**所有**高度的界。改变停止高度只用这些界及新的末层展开，不要求新的末层再次满足相关质量系数为零。

## 高度的平移

取原步数 $N>i$，原末层边长 $M$。置
$$
N'=N-i,\qquad M'=5^i M .
$$
新高度 $h$ 对应原高度 $h+i$，格点、键、面及相邻五倍分块逐一相同，因为 $M'5^h=M5^{h+i}$。凡用 $N'-h$ 的指数皆等于 $N-(h+i)$。尤其有
$$
\epsilon=d_i5^{-N'}=d5^{-N},\qquad
g=\exp(-\ell_i)5^{-N'/2}=\exp(-\ell)5^{-N/2}.
$$
[原模型的反项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L102-L110)在充分大的可容许环面上取 $2\mu_0 g^2$。以下保持这一个 $\mu_0$。

原证明的一组数据满足 [`RPar.Good`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L56-L84)，特别有 $|\mu_0|\le C_W$ 以及每个 $h\le N$ 上的
$$
\mathrm{Loc}\big(p,\gamma,c_D,h,\mathrm{WW}_p(\mu_0,h),C_W\big),\qquad
|\mathrm{mm}_p(\mu_0,h)|\le C_W25^{N-h}.
\tag{1}
$$
为得到新数据，取[核 `GKer`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L97-L118)的
$H'_h=H_{h+i},\ C'_h=C_{h+i}$。其方程、平均为零和树上为零的条件以及指数界逐个保持，因为 [`Qb`、`prj` 和 `th`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L45-L78)只用从该高度到最细高度的步骤。$C$ 的附加条件只要求正高度，移位后原条件足够。新 $M'$ 仍有 $50k.M_1$ 的整除性。

[参数 `Par`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L104-L120)中的 $\delta,M_c,c_0,g,x_0$ 取原值，窗为 $\chi'_h=\chi_{h+i}$。这正是 [`parF`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L190-L205) 对 $d_i,\ell_i$ 的数值，因为尖窗半径 $K^2\ell_{h+i+1}^8$ 完全相同。这里上标与下标的变化处理的是同一组真实格参数。

## 无去除区的递推逐步相同

为传递 (1)，特别要检查 [`solv`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L34-L43) 的选择。它从 `Crit` 方程及 $c_0$ 球中的解任选一个，没有解时取零。给定任意数据，旧、新两套解的定义条件相同。[`Crit` 与 `FBd`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFine.lean#L146-L166) 的各项只用已匹配的核、分块、尺度和细格。并且 [`MinF1` 的唯一性子句](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65) 对球内**任意两个解**成立，不要求所给数据另外落在用于存在性的邻域。它只需共同类的整除条件和 $x_0 5^{N-h-i}\le c_2$，后者由 $d\le c_D\le c_2$ 得到。因此两边的求解器逐输入相等，包括无解回零。这一步避免把两次不定选择直接认作相同。

由此 [`dsp`、`actS`、`win`、`wgF` 和 `densF`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L115-L137) 及 [`SS`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L50-L58) 在平移高度后逐项相同。标量数据、核能量、`mE` 的定义同样仅用同高度及其上方的格层。于是对任意相等的输入相互作用，抽取系数 `kq` 和 `aX` 也相等，因所求复导数的函数相同。按[`flow` 的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L112-L124)从最细一层的共同 $\mu_0$ 归纳，得
$$
\begin{aligned}
\mathrm{WW}_{p'}(\mu_0,h)&=\mathrm{WW}_p(\mu_0,h+i),\\
\mathrm{mm}_{p'}(\mu_0,h)&=\mathrm{mm}_p(\mu_0,h+i)
\qquad(0\le h\le N').
\end{aligned}
$$
[`Loc` 的各条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L30-L42)也逐项保持。故取得新数据的全部 (1)。

原无去除区的[`FlowA`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopG.lean#L19-L25)另能取原末层 `mm` 为零。其后实际用的 [`GoodEx` 构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L246-L275)已经丢掉这个等式，只留 (1) 与 $\mu_0$ 的界。新的末层 `mm` 一般不作零处理。

## 重建几何并过极限

以相同 $A,K,c_R,\eta$，用 $M',N',d_i,\ell_i$ 在 [`goodEx` 的几何部分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L303-L380)重新取半径、铺分与观测盒。取 $M'$ 足够大即可满足该部分的边长条件。所有几何与窗口要求按该证明逐一取得。其 `G` 直接代入上述受限核，在 `rparF` 代入旧 $\mu_0$，两个关于无去除区的要求已由 (1) 给出。这是直接使用几何构造对其输入的依赖，不再调用一次存在性去另选质量。特别新半径第零项要按新第一项定义，无需继承旧的第 $i$ 项。

[`TPre`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132) 在 $d_i$ 后允许另取足够大的 $C_t$ 及后续小参数。$d$ 原已低于共同类的固定上界，$d_i$ 只会更小。故对每个固定 $i$，$\ell$ 充分大时满足新门槛。以新末层应用[`IntUAt` 与 `BulkW`](coarse.md#末层的输入)及[局部展开](expansion.md)，真实模型用的是同一细环面和同一 $2\mu_0g^2$。所需环面大小依赖 $i,\ell,N$，在每个 $N$ 的原热力学极限中终会满足。原来的 $N$ 子列略去 $N\le i$，恰有 $N'\to\infty$。物理面心、格距 $\epsilon$ 和 $e$ 相同，原连续源及其所有读数不变。因而每个级别上的推论都对原聚点成立。

## 全部有限质量区间

在[谱密度定理](density.md#定理)给出任意有限 $R>1+\mu$，选**固定**的 $i$ 使 $d_i\le d_0(\kappa,R)$，再在同一原反项下用该定理。因为 $e$ 与 $Y$ 不变，其结论对 $R$ 以下的原 $\rho_\ell$ 成立。于是对固定 $d$ 与固定处方，有整个 $[0,\infty)$ 上的局部弱收敛
$$
\boxed{\qquad
\frac{(M-1)^2}{e^2}\,d\rho_\ell(M)
\ \longrightarrow\
\mathbf1_{M>1+\mu}
\frac{1+((M^2+1-\mu^2)/(2M))^2}{2\pi(M+1)^2}\,dM .
\qquad}
$$
每个紧支测试只需一个固定 $i$。尚无 $i$ 与 $\ell$ 任意联动的估计。此式尤其不主张在整个半轴上对质量二次权的总量收敛。
