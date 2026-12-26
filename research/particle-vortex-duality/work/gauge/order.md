# 逐站质量序与质量窗口外的磁通界

**研究推导，待复核。** 采用[中心反项](../diagonal/period.md#结论)，在真实细格作用中另加
$$
             \tfrac12\epsilon^2\sum_x t(x)\rho_x^2 .
$$
$t$ 可因格距、环面及位置而异，允许越过[有隙构造的质量区间](../diagonal/crossover.md)。固定 $\kappa,d$，$\epsilon=d5^{-N}$，$0<e\le e_\circ$，取[同一参考电荷上端](../diagonal/crossover.md#结论)。在每个固定 $e$ 先取偶环面的热力学聚点，再按原顺序取连续聚点，所用的细格在每个固定层足够大。两次都可再抽子列。以下不假定区间外的极限唯一。

## 有限环面

写 $Y=J/c_e$，$c_e=e/(2\pi)$，$J$ 为[单位磁通流](source.md#参数和测试)。对任意实线性读数 $X=Y(h)$，若 $t\le t'$ 逐点，则
$$
\boxed{\quad
 \mathbb E_t X^2\le\mathbb E_{t'}X^2,\qquad
 \mathbb E_t e^X\le\mathbb E_{t'}e^X,\qquad
 \mathbb E_t e^{iX}\ge\mathbb E_{t'}e^{iX}>0 .
\quad} \tag{1}
$$
尤其第一式是整个协方差算子的序。任意站点处
$\partial_{t(x)}\mathbb E_t F=-\tfrac12\epsilon^2\operatorname{Cov}_t(F,\rho_x^2)$。
[模长差的符号](conditional.md#逐点负性)对非齐次基线照旧成立，证明只需两副本同站权相同。对 $F=\cosh X$，副本差为
$2\sinh((X+X')/2)\sinh((X-X')/2)$，仍给带负号的平方和。对 $F=\cos X$ 换成 $-2\sin((X+X')/2)\sin((X-X')/2)$，总符号相反。反号对称及[有限格的严格正性](../lattice/maxwell.md#定理二分出-coulomb-自能)即得 (1)。若把 $\rho_x^2$ 换为任一正偶次幂且可微分，协方差的符号相同。

[Maxwell 支配](../lattice/maxwell.md)只要求有限径向权和 Bessel 展开的非负性，在这里对所有 $t(x)$ 成立。因而在任一固定 $e$ 的两次聚点选择中，可对可数稠密的光滑紧支测试同时取联合律和各阶矩，得到全部实 $L^2$ 测试上的真空流。具体地，先在固定层对所有有限表抽取，再对连续测试用[面心采样、闭性与二阶界](source.md#极限和全阶界)。取对偶格梯度即可使极限严格消去纵向测试。记 $P_T$ 为连续横向投影，则
$$
             1\le \mathbb E_t e^{Y(h)}
                  \le \exp(\|P_T h\|_2^2/2).
\tag{2}
$$
在同一列上按需加取所有比较族，(1) 保留。任意一族的聚点都可先固定，再追加比较族。

## 移动长度上的夹逼

取[中心差](../diagonal/crossover.md#相邻的中心)
$t^\diamond_{e,N}=4\kappa+\Delta_{N,K}$，沿相应子列其极限为 $t^\diamond_e$。这里 $K=\lfloor\log_5(e_\circ^2/e^2)\rfloor$。
以 $s>0$ 表示观察长度的倒数，令
$$
   Y_s(h)=s^{3/2}Y(h(s\,\cdot)),\qquad
   J_s(h)=sJ(h(s\,\cdot))=\frac{e}{2\pi\sqrt{s}}Y_s(h),\qquad
   u(x)=\frac{t^\diamond_{e,N}-t(x)}{4\kappa s^2}.
$$
$s$ 在每轮取连续聚点时固定，之后允许 $s,e$ 联动。取两次聚点时，$u$ 的上下限均含对全环面取上下确界。在这种意义下可将 $t^\diamond_{e,N}$ 换成 $t^\diamond_e$。令 $Y_{{\rm P},m}$ 为高斯场，协方差乘子是
$$
        \Pi_T(p)\frac{|p|^2}{|p|^2+m^2}.
$$
$m=0$ 给纯 Maxwell，$m=+\infty$ 表示零场。

若 $e^2/s\to0$，则有以下结论。

* 若 $\sup_x|u(x)-a|\to0$，$0<a<\infty$，则 $Y_s\Rightarrow Y_{{\rm P},\sqrt a}$。
* 若 $\limsup\sup_x u(x)\le0$，则 $Y_s\Rightarrow Y_{{\rm P},0}$，允许质量增量在空间中任意向上变化。
* 若 $\inf_x u(x)\to+\infty$，则 $Y_s\Rightarrow0$。

收敛对任意有限组实 $L^2$ 测试的联合律、全部矩、复生成函数的紧集一致收敛均成立。三种情形都有 $J_s\to0$。最后一条对 $J_s$ 也直接由 (2) 得出。

**证明。** 对每个固定 $v>0$，比较齐次质量 $t=t^\diamond_e-4\kappa s^2v$。它的 $\lambda=s\sqrt v$ 满足 $\lambda/e^2\to\infty$，故最终在[有隙构造 (1)](../diagonal/crossover.md#结论)的范围内。按该处 (3)，$Y_\lambda$ 收敛到质量一的场，换到 $Y_s$ 即质量 $\sqrt v$。给定下、上界 $0<v_1<v_2$ 且 $v_1\le u\le v_2$ 时，(1) 把 $Y_s$ 的实矩母函数夹在质量 $\sqrt{v_2}$、$\sqrt{v_1}$ 两个极限之间。取 $v_i\to a$ 即得第一种情形。第二种只用 $v_2$ 作下界并令 $v_2\downarrow0$，(2) 给同一个上界。第三种只用 $v_1$ 作上界并令 $v_1\to\infty$。当比较值需严格吸收取极限前的偏差时，将 $v_1,v_2$ 向外各移一个任意小的常量即可。所有收敛先用于实窗，(2) 给整函数局部一致有界，逐变量唯一性与 Cauchy 公式给其余结论。

用[整数物质流的源变换](../diagonal/matter.md#横向场)，相同三种情形的互补场 $R_s(h)=s^{3/2}R(h(s\,\cdot))$ 也收敛到高斯场，乘子为
$\Pi_T(p)m^2/(|p|^2+m^2)$，端点用极限解释。该变换在任意径向权下成立。它分别给出两份律，未给出二者的正联合律。

特别对固定长度 $s=1$，当 $e\to0$ 且 $\liminf\inf_x t(x)\ge4\kappa$ 时，整个 $Y$ 极限是 Maxwell。若 $s^2\gg e^4(1+\ell)$，由[校准有限部](../diagonal/offset.md#结论)，可将比较式中的 $t^\diamond_e$ 换成 $4\kappa+2e^2D(d)/d$。当 $s\asymp e^2$ 时此替换的误差尚大于待测窗口。

## 电荷平方尺度的下界

固定 $C_0\ge0$。若质量表满足
$$
                 t(x)\ge t^\diamond_{e,N}-C_0e^4
\tag{3}
$$
或在取两次极限后满足这个一致下界，则有 $A,c>0$，仅依赖 $\kappa,d,e_\circ,C_0$，使任意真空流聚点满足
$$
\boxed{\quad
  \mathbb E_tY(h)^2\ \ge\
  c\int \frac{|p|^2}{|p|^2+A^2e^4}
                   |\Pi_T(p)\widehat h(p)|^2\frac{d^3p}{(2\pi)^3}.
\quad} \tag{4}
$$
故在 $s=e^2$ 时，$J_s(h)$ 的方差对每个固定横向部分非零的测试都有与电荷无关的严格正下界。实矩母函数在该处也一致大于一。

确实取 $A>5/e_\circ^2$ 充分大，使 $4\kappa A^2>C_0$。比较齐次质量 $t^\diamond_e-4\kappa A^2e^4$，对应 $\lambda=Ae^2$ 和有效电荷 $1/\sqrt A$，可直接进入[重标估计 (7)](../diagonal/crossover.md#两个尺度区间)所用的[全动量二次比较](../diagonal/uniform.md#用两只固定时间窗读全动量误差)。在 $\lambda$ 单位上，协方差不小于 $1-O(1/A)$ 倍质量一的 Proca。常数在相应末层粗格距紧区间可共用。将 $A$ 预取到使该因子至少 $1/2$，用 (1) 换回原单位得 (4)。在 $s=e^2$ 时，右端对 $J_s$ 成为
$$
          \frac{c}{4\pi^2}\int\frac{|p|^2}{|p|^2+A^2}
                  |\Pi_T(p)\widehat h(p)|^2\frac{d^3p}{(2\pi)^3}.
$$
这里使用的是一个固定的参考有效电荷，无需让窗口外模型本身满足重整化群估计。

**齐次质量。** 若 $t$ 逐环面为常数，极限还有平移、立方群与坐标反射正性。最后一点直接取偶环面上相隔半周的两张格点镜面，给定面内角、半径及整数面表，所有闭性约束、跳跃与曲率平方项都只在单侧或镜面内，两侧条件积分给模平方。极限中对严格正时间的紧支柱函数使用该不等式，再按 (2) 逼近即可。时间平移的反射半群由[直板论证](../diagonal/rotation.md#直板和斜板)的坐标部分得到。没有使用面对角反射正性。

因此若单流谱底 $M_J>0$，由[低动量展开 (5)](momentum.md#实解析性与低动量展开)及 (4)，单位磁通的二次系数满足
$$
     \frac{c}{4\pi^2 A^2 e^2}\le \chi_t\le\frac{e^2}{4\pi^2 M_J^2},
     \qquad M_J\le A e^2/\sqrt c .
$$
无隙时最后的不等式自动成立。所有这些结论都允许 (3) 的左端任意大。它们没有证明每个固定小 $e$ 下调过 (3) 后一定出现无隙相，也没有把 $t^\diamond_e$ 识别为临界点。
