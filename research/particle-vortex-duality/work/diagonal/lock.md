# 归一单极二点的全距离控制

**研究推导，待复核。** 将[中性荷表下界](constellation.md#结论)和[任意远距上界](../bound/chess.md#结论)合用。以下把平台、单点时间转移的零能原子、Goldstone 留数三种读数分开。相关的谱结论见[单点时间转移](plate.md)和[共同远距极限](goldstone.md)。

## 全表与轴距

记 $\epsilon=d5^{-N}$，$c=c_e^2\epsilon$，$c_e=e/(2\pi)$。固定有限荷数上界 $k$，先选[下界](constellation.md#结论)所需的有限物理质量门槛，再在严格高于此门槛的任一固定紧段取质量 $t$。允许逐层改变。每层先送正方偶环面体积。对中性 $q$ 且 $\|q\|_1\le k$，有
$$
  e^{E_q/(2c)} z(q)\asymp_k \exp[-\mathcal D_{\le}(q)] .            \tag{1}
$$
常数还可依赖模型与所取紧段，对位置、距离和合并方式一致。确实在共同容许环面上直接合并两界。对各层其余正方偶周期，在上述紧段外各留一小段余地，用[质量序和可微点唯一性](platform.md#其余距离和周期)分别从下方和上方比较。上界的参照质量取在一个更大的固定非负紧段。$\mathcal D_{\le}$ 和 $E_q$ 不随该比较中的质量变化，故 (1) 也适用于任意固定层的周期聚点和单侧族。先固定各层的有限位置表，再取热力学极限。

固定整数 $b\ne0$，$2|b|\le k$。按[不变角](exterior.md#结论)的记号，取
$$
   A_\epsilon=\epsilon^{-2\Delta_b}e^{b^2G_*/c},\qquad
   S_\epsilon(x)=A_\epsilon z_b(x),\qquad M_\epsilon=A_\epsilon m_b .
$$
$G$ 是三维无限格 Green 核，$G_*=G(0)$。$S_\epsilon$ 的自变量先按格步计。对所有 $x$ 有
$$
 \boxed{\quad
   S_\epsilon(x)\asymp
       \big(\min\{1,\epsilon(1+|x|)\}\big)^{-2\Delta_b}
                 \exp\big(b^2G(x)/c\big).
 \quad}                                                             \tag{2}
$$
当 $\epsilon|x|\ge1$ 时由[截断后各荷拆开](constellation.md#截断回路)得到，另一范围可用同一证明将截断和补到全和，再用[无限格行列式有限部分](../lattice/fusion.md#逐点常数和全表公式)。$x=0$ 时核对原值一即可。特别 $M_\epsilon$ 有正的统一上下界。

## 从分离值控制更远处

以下选每层的单侧真空，或在可微点取共同律。设 $C_\epsilon(x)=S_\epsilon(x)-M_\epsilon$。有
$$
 \begin{aligned}
   |C_\epsilon(x)| &\le C/(\epsilon|x|),\qquad &&\epsilon|x|\ge1,\\
   C_\epsilon(ne_i)&\ge M_\epsilon
                    \left(e^{\delta b^2/[c(n+1)]}-1\right),
                         && n\ge0.
 \end{aligned}                                                       \tag{3}
$$
第二式由[指数反射下界](exterior.md#结论)。第一式关键是按[正间隙预测](../../../ising-to-o-n/work/continuity/prediction.md#结论)从正物理距离起算。由[角律的谱锥和删零原子](../lattice/stiffness.md#长程角的剩余方差)，对任意正整数 $l$ 和 $|x|\ge C l$，
$$
             |C_\epsilon(x)|
                        \le C\, l C_\epsilon(2l e_i)/|x| .
$$
确实将证明中的标号换为 $Z^b$ 的实、虚分量并去掉不变投影，余下反射谱无零能量，原来使用混合之处正由此保证。预测常数只用谱锥。取 $l=\lceil1/\epsilon\rceil$，在 $2l$ 处只用 (2)。尚余的有界正物理距离区间也由 (2) 覆盖。若只用未补偿点函数的范数，右边会多出发散的 $A_\epsilon$。

令
$$
     \mathcal L_\epsilon=\sqrt{A_\epsilon}\,L_b,\qquad
     \mathcal T_\epsilon=\sqrt{A_\epsilon}\,T_b
$$
取[固定层的实纵横标号](decay.md#结论)。两者轴向自配对非负且相加为 $C_\epsilon$，故均满足上述分离上界。按[空带上的差分](decay.md#反射核的远距导数)，$F_\epsilon,G_\epsilon$ 任取有限组这样的标号，$\epsilon|x|\ge r_0>0$ 时，
$$
   |\nabla^j E F_\epsilon(0)G_\epsilon(x)|
                 \le C_{j,r_0}\,\epsilon^{-1}(1+|x|)^{-1-j}.        \tag{4}
$$
这里 $r_0$ 固定，可任意小，$\nabla$ 为格步差分。以最大坐标为时间，正反射范数只在距镜面至少 $c'|x|$ 时估计，故可从 (2)–(3) 直接得到。角的体积平均用于反射词的逼近只在每个固定层进行，不把其近距方差带到 (4) 中。

## 物理尺度的锁定

将 $\epsilon x$ 作为物理坐标，对各层的分离二点可同时抽子列，使 $M_\epsilon\to M\in(0,\infty)$，并在所有离开原点的紧集上有局部一致极限，包括重标格差分的各固定阶。由 (4) 用分片插值和差分的分布识别即可。记总二点极限为 $S(u)$，则
$$
 \begin{gathered}
  S(u)\asymp \min\{1,|u|\}^{-2\Delta_b}
                   e^{a_b/|u|},\qquad a_b=\frac{b^2}{4\pi c_e^2},\\
  \lim_{|u|\to\infty}S(u)=M,\qquad
  \lim_{\substack{\epsilon\to0\\ \epsilon |x|\to\infty}}
                           S_\epsilon(x)=M                          \tag{5}
 \end{gathered}
$$
后两个极限沿这条共同子列。第一行由三维格 Green 渐近 $G(x)\sim(4\pi |x|)^{-1}$ 和 (2)。第二行由 (3)，对任意方向和任意共同速度成立。因而只要分离二点在该列收敛，平台也必收敛且由它确定，无需为平台再抽列。

还可对[远端真实概率](outward.md#远处半空间)直接使用 (3)。若右半空间距原点至少 $R\ge1$ 个物理单位，限制到其全体边的密度满足
$$
             E_0|L_H-1|^2\le C/R .
$$
因而任意在该处的有限组真面测试，包括随格距变化的测试，在全变差上与真空相差至多 $C/\sqrt R$。对试验的共同弱极限也有同样的平方密度界，由有界连续测试的 $L^2$ 对偶估计和稠密性即得。

这里没有把 (5) 的上下界写成精确函数值。原点附近的指数奇性使 $S$ 本身不可局部积分。任何固定阶的原点接触项均不能把这个正分离函数延成通常分布。事实上用一枚非负、支在单位环带而在其内部非零的光滑测试，将尺度缩为 $r$，(5) 给积分至少 $c r^{3-2\Delta_b}e^{a_b/(2r)}$，而紧集上的分布只允许固定多项式增长。此处后续所用正时间反射配对都留严格分离。
