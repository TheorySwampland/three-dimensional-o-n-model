# 末层真空参数在正紧区间上的统一门槛

**研究推导，待复核。** 此处核实[固定物理质量差](range.md)中留下的末层量词。令 $a_-\le x\le a_+$，$0<a_-\le a_+\le d_{\max}$，$x$ 是改变真空参数后的最粗值，即源码的 $\delta_0$。这里的 $a_\pm$ 与气体参数 $a,b$ 无关。小场和几何类先定，$d_{\max}$ 可再减小一次。

## 要用的结论

[末层各定理的共同前提](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132)在指定 $x$ 后才选择 $C_0$，在 $C_t\ge C_0$ 及 $a,b>0$ 后才选择 $\ell_0$。对下面列出的输入，两个选择均可只依赖 $[a_-,a_+]$ 和排在各自之前的共同参数。只对给定紧区间作此断言。特别得到以下一致性。

* [联合局部律](local.md#结论)与[任意阶固定层累积量](separated.md)的常数在区间上共用，仍允许依赖各自注明的细度及支撑。隙在最粗格步单位有共同正下界。
* [压强有限差](pressure.md#结论)、[径向见证](witness.md#结论)和[粗面矩展开](../gauge/expansion.md#命题)可取一致误差。同一 $x$ 下的单位电荷、格距和归一化仍按实际值使用。

这是利用固定版本的证明给出的量词加强。单独对每个 $x$ 存在门槛，不能据区间紧就直接取一致门槛。

## 选数规则

将[合并与提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIntSumProof.lean#L21-L72)、[带参数的合并](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAsm.lean#L74-L117)中的 $\delta_0$ 条件限制到区间。对早于 $\delta_0$ 的常数仍取原次序的有限交，两个 $C_0$ 和两个 $\ell_0$ 分别取最大值。条件中的 $\mathrm{Good}$ 在缩小允许上界时按原单调性使用。在需要某个较小 $C_t$ 的结论时，先把它取成该引理已经取得的**统一**下端，然后再选满足后续要求的较大常数，例如[常数提升](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L30-L47)。因此后续调用任意依赖 $C_t$ 的存在性引理时，其输入是固定数。

对数值小量，所有 $x^{-1},x^{-2},x^{-3}$ 及 $-\log x$ 在上界处用 $a_-$，所有 $x$ 正幂在上界处用 $a_+$。实际模型和真实的等式 $P.p.\mathrm{xh}(0)=x$ 保持不动。若求门槛保证 $B(x)\ell^k e^{-c\ell}\le b(x)$，则以 $B$ 的共同上界和 $b$ 的共同正下界调用一次。不给任意全称定理的存在性选择预设连续性。

## 局部展开及收敛

以下给出所用证明里在 $x$ 之后的实质性选择，便于区分模型参数和估计参数。

| 输入 | 成为共同常数的部分 |
| --- | --- |
| [起步](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStartFProof.lean#L1140-L1165) | $C_b=7(C_t+512K)/x^2$，见[定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStartFProof.lean#L997)。用 $a_-$ 取得上界。$\min(c_1,\min(c_R/2,x)/C_m)$ 用 $a_-$ 取得正下界，两条指数小量及线性门槛随之固定。 |
| [局部界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLocProof.lean#L3333-L3375)、[远区](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFarProof.lean#L483-L512)、[近区](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGNear.lean#L79-L110) | 这里的 $t_0$ 早于 $x$，定 $C_t$ 后大数 $W$ 中只须界住 $2C_t/x$ 和 $2K^2/x$。另有 $-2\log x$。其余条件用已经定好的 $x$ 上界。 |
| [中间区](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperInterProof.lean#L645-L654)、[实积分收敛](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperConvProof.lean#L260-L269)、[保留积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKepIntProof.lean#L20-L32) | 中间区只用固定 $C_t$ 的小量。其余用 $512K/x^2,1/x^2,1/x$ 作指数小量的系数，另有 $-2\log x$。 |
| [结构的指数数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpExProof.lean#L253-L274)、[总积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldUse.lean#L101-L111)、[附末层函数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtC.lean#L78-L90) | 代数构造及可测性与 $x$ 无关。后两项只在前述输入外加 $-2\log x$。 |
| [能量下界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEnlProof.lean#L1397-L1409)、[逐点上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L1187-L1204)、[价格](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriceProof.lean#L96-L112) | 在下段的标签延拓之外，新增的是 $-2\log x$、$4\log(2C_t)$、指数小量中的 $C_t C_l/x$ 和两个分母为 $\mathrm{lamLo}\,x^2/1200$ 的门槛。$C_l$ 已只由 $C_t$ 确定。 |

各个表中出现的 $x$ 上端限制均可在取 $d_{\max}$ 前统一。其它只在小场常数及 $K,c_R,\eta$ 后作的选择按原次序。后面的[几何构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L277-L380)已由[逐层比较](range.md#闭合局部界)给出全区间的无移除轨道，$r$、铺分、最低边长及级别上的窗口小量只依赖共同的 $K,\ell,\eta$。

## 二次型及积分的下界参数

[末层实 Hessian](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFormProof.lean#L952-L995)取 $t_0=x/3$，原上界 $C_1$ 依赖 $x^{-2}$，小量门槛是 $-\log(x/48)$。将 $C_1$ 换成共同上界。对衰减逆矩阵所用的指数共轭估计，以
$$
        c_-=\mathrm{lamLo}\,a_-^2/150>0
$$
及共同上界调用一次即可，因为原证明已经逐个给出实际下界 $\mathrm{lamLo}\,x^2/150$。由此得到共同的逆矩阵衰减常数和 $C_t$ 下端。原较大的真实下界仍可保留。[Hessian 的矩阵元](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCpl.lean#L30-L67)和[行和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtH.lean#L19-L54)只需上述 $t_0$ 选择。对[标签延拓的参数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPtProof.lean#L870-L895)，在延拓引理中用 $c_-$ 和刚才的统一上界，取到相同的 $C_x,\nu_x$，两数均不再随真实 $x$ 改变。

[分量积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L146-L177)中的第九节高斯积分估计须特别处理。这里先对 $c=c_-/2$ 和共同上界 $C_3$ 用一次[三组标签不等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L65-L94)，得到 $C'$，随后要求 $C_t\ge\max(12 C',4 C_3/c)$。于是所用膨胀量 $1-1/\mathrm{lam}\le c/(2C_3)$。真实 Schur 型的下界至少 $c$。原积分的指数还有
$$
             -\frac{\mathrm{lamLo}\,x^2}{600}
                          \sum_{v\in V_1}q_v^2
                \le -\frac c2\sum_{v\in V_1}q_v^2 .
$$
故将这一系数换成 $c$ 只增大非负积分，正好得到该固定 $C'$ 的结论。此处在[实际代入位置](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L193-L253)使用逐点不等式就足够。价格项里依赖实际 $x$ 的能量损失保持原值。

最后，[气体条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L211-L241)中 $\mu$ 只用于 Hessian 的下界。故一旦对实际 $x$ 取得这些条件，可以直接把下界减到 $c_-$，其余全相同。于是在[集结聚簇和浓缩常数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L72-L97)及[绝对值分母比较](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCmp.lean#L688-L735)中，预先对 $c_-$ 取类的小量、隙、分母常数与后续气体参数，依[倾斜所需余量](tilt.md#一次缩小气体的参数)再缩小共同小量。对每个真实模型使用[原组装公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L210-L267)中的实际二次下界，交给气体定理前仅作上述一次减弱。这些选择不涉及对参数化气体定理求上确界。

## 末层矩与四点

[真空标签的全纯域](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGVz.lean#L31-L66)和[末层函数族](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L199-L235)中额外的数值门槛是 $-\log(x/48)$ 和 $3/x$。[内盒比较](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGTri.lean#L355-L389)的新增门槛由共同的速率和 $C_t$ 给出。[真实曲率的主值比较](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCpl.lean#L395-L415)的额外门槛与 $x$ 无关。这已足够给[有限阶展开](../gauge/expansion.md#双向比较)和[增广标量读数](witness.md#正律上的径向读数)的共同误差。

若直接保留 [GG 的四点组装](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMainSep.lean#L21-L25)，[五阶估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGFiv.lean#L159-L169)使用共同 $C_t$ 和[径向零分量与响应行和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGLfive.lean#L116-L162)。[内盒递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCore.lean#L2307-L2333)新增 $150/(\mathrm{lamLo}\,x^2)$。[四次经典系数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L3314-L3338)中的 $C_f$ 用统一的 Hessian 常数，[两个门槛](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGSev.lean#L3257-L3264)中只留下 $x^{-3}$ 及 $(384+131072\kappa x^2)/x^2$。[总装](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGlow.lean#L378-L391)只用上述有限交和 $2|\log(1/C_t)|$。故其粗面四阶下界也可统一。

也可直接用[粗面交换公式 (5)](../gauge/classical.md#对真实聚点的推论)。在新单位的格距 $x\in[a_-,a_+]$，选定一枚粗面。其帐篷测试对 $x$ 在 $L^2$ 连续，旋度非零。$\mathcal T(h)=12\langle |B_h|^2,G_{\sqrt{8\kappa}}|B_h|^2\rangle$ 对 $h$ 在 $L^2$ 连续，因为 $B_h=(1-\Delta)^{-1}\operatorname{curl}h$ 连续取值于 $H^1\subset L^4$。故主项系数在这个紧区间有严格正下界，阶数更高的误差已由前述一致性处理。由[分时逼近](../gauge/slice.md#固定有限套分离四点测试)得到非零分离四点。

## 用两只固定时间窗读全动量误差

令 $\Sigma_x(p)$ 为按新物理单位读取的归一磁通协方差。由[两个时间差检验](../gauge/vector.md#时间差检验)，
$$
    \left\|\Sigma_x(p)-
          \frac{|p|^2 I-pp^\mathsf T}{1+|p|^2}\right\|
                 \le C\,(E/\sqrt x)^2\,\frac{|p|^2}{1+|p|^2}.       \tag{1}
$$
本页给出所需的参数一致性。该处 $F_1,F_3$ 的两窗均取同一 $x$ 网格，二阶误差一致，质量下界可取最粗格步下界除以 $a_+$。正质量平方紧集上，热核积分及各阶导数关于 $x$ 连续，因横向帐篷的 $H^1$ 范数一致有界。大质量端由同一个热核上界一致趋零。于是该处的 $|F_1'(1)|$、$D(1)$、$-D''(1)$ 均有正下界。在一附近用统一的三阶导数，在其外用紧集及大质量端，得到 $D(1)-D(u)\ge c\min((u-1)^2,1)$ 的统一常数。其余 Taylor 比较直接给 (1)。
