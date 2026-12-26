# 用闭整数位移保留局部探针并排除小复倾斜的零点

**研究推导，待复核。** 在 Goldstein–Guevara（GG）的[固定版本](https://github.com/marikgoldstein/qed3-mass-gap/tree/ae798153b56caf21b5efdfac843fa8aeece07744)中，采用[共同反项](../gauge/family.md#选择一次反项)的选择过程。下文只把其中气体估计的小参数再减小一次，可在选大 $\ell$ 以前完成。所用 GG 输入在下文列出。本页的局部读数替换、插入传递与压强推论是额外的数学推导。

## 结论与参数

固定 $\kappa>0$、充分小的 $\delta_0>0$ 与相应充分大的 $\ell$。对每个固定 $N\ge1$，记 $n=M5^N$，$M$ 是所选 $j$ 的倍数。取原正方环面与所选的 $\delta m(N,n)$。在全部充分大的 $M$ 上，对任一实有界局部曲率观测 $O$ 的平移族 $O_x$，有
$$
 \boxed{\quad
 n^{-3}\log\mathbb E\exp\left(t\sum_x(O_x-\mathbb E O_x)\right)
          \le C_{N,O} t^2\quad (|t|\le c_{N,O}).\quad}                \tag{1}
$$
$O$ 取可测，支撑在固定细格盒内。这里 $c_{N,O}>0$ 可以极小，证明全程先固定 $N$。以固定偏差量应用指数 Markov 不等式，得到体积指数集中。此式用于[辅助双盖](cover.md#从正方环面的一个估计到原层极限)。

记 $g=e_f=e^{-\ell}5^{-N/2}$，$b=g B$，$F=db+2\pi m$ 是单位电荷联络的曲率。GG 的动能归一化曲率为 $F/g$。下文协变位移可直接用[原格权重](../gauge/source.md#参数和测试)验证。格点气体的最细高度为 $N$、最后高度为 $0$，顺序与[论文](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf#page=10)的下标相反。

## 一条边的整数轨道

在一条细格边 $b_0$ 上取单位整数一上链 $v$，$D=dv$ 有四个非零项，各为 $\pm1$。按
$$
              m\longmapsto m+kD,\qquad k\in\mathbb Z
$$
给整数表分轨。闭性及所有整数周期都保持。固定连接与半径，在每条轨道内的条件权为
$$
 \pi_F(k)\propto\exp\left(-\frac{\|F+2\pi kD\|^2}{2g^2}\right)
         \propto \exp[-8\pi^2(k-a_F)^2/g^2].
$$
只须读四个面，不同代表改变整数指标的原点。选四面中一个 $p$，令 $E$ 为该面的通量不在 $(-\pi,\pi]$。在整条轨道中恰有一个值使 $E$ 不成立。无论中心 $a_F$ 为何，该值的两个邻居中至少一个的权不小于它乘 $e^{-8\pi^2/g^2}$。所以
$$
 p_F=\pi_F(E)\ge p_*=(1+e^{8\pi^2/g^2})^{-1}>0.                       \tag{2}
$$
若选一批四面集互不相交的边，这些条件求和相乘。可先以每个指定面都在主值支内为代表，得到唯一的整数分解，再用非负计数测度分组。这里没有独立改动单个面数。

## 迫使一个探针落在同一个被保留的区域

取 $|O|\le1$。用细格第一步的 $5^3$ 个站点的块把 $O_x$ 所读全部面连同角点覆盖，补成相邻块的矩形 $B_x$。每个块取一条内部边使它的四个面连同角点都在此块内，例如从相对坐标 $(2,2,2)$ 沿第一轴走一步。按上一节在每个块选一个指定面并取对应事件。记 $P_x$ 为这些整数轨道上的条件平均，$E_x$ 为所有事件的交。令
$$
  Y_x(F)=\frac{\mathbf1_{E_x}(F)}{P_x\mathbf1_{E_x}(F)}\,P_x O_x(F).
$$
若每盒至多有 $s_O$ 个块，则 $|Y_x|\le p_*^{-s_O}$。$Y_x$ 只读 $B_x$ 内曲率，$P_x O_x$ 允许原探针直接读到被移位的面。对 $B_x$ 两两无交的一批下标 $T$，任取 $u_x\in\mathbb C$，有
$$
   \mathbb E\prod_{x\in T}(1+u_x O_x)
     =\mathbb E\prod_{x\in T}(1+u_x Y_x).                           \tag{3}
$$
事实上在全体轨道的条件平均下两边同为 $\prod(1+u_x P_x O_x)$。用此恒等式后才展开 GG 的气体。

**关键的几何事实。** 采用 GG 的真空展开，即两个预留的观测标记均不选用。记第一步被判违反的元素集为 $V$。只要一个结构的原积分因子非零，所有不在 $V$ 中的细格面都满足 $F_p\in(-\pi,\pi]$。这来自 [\(\mathrm{thZ}\) 的 \(\mathrm{lz}\) 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L69-L86)，它是整个第一步的乘数。由于没有已移除的盒，此时 $\mathrm{EE}$ 是全体元素。不能仅从第一项截断函数为零推此结论，因为远端的截断还会作一次有符号展开。

所以，若 $Y_x\ne0$，$B_x$ 中每个指定面均在 $V$ 中。调用[首步的几何定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L26-L74)及[逐步铺分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L101-L168)。同一 $5^3$ 块属于一个铺分胞，违反的面使此胞连同十一层邻居进入保留区。各块所有细格点遂都在第一步的保留集内，其逐次粗化像一直保留到最后的单位格。由[分离分量的并](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrSumProof.lean#L103-L127)，一个合法结构由成对分离的分量 $c$ 组成，各步违反集、保留集、末端区域分别取并。不同分量的单位区域 $W(c)$ 距离大于 $r\ge1$，相邻块的末端像距离至多一，故以上指定面及全盒站点同属一个分量。

## 在真空积分公式中插入

这里解释插入如何通过积分，尤其是如何避开原气体定理中只有两个标记的限制。对每一个分量 $c$，单独由其结构定义 $T_c$ 为那些 $x\in T$，使得 $B_x$ 的全部指定面均在该分量的首步违反集中。任一分离族内，各 $T_c$ 互斥。以 $F_c$ 记根据 $c$ 的保留变量与其末端标签恢复的真实曲率，按上文单位乘回 $g$。把 GG 真空展开的分量因子改为
$$
  \widetilde\Phi_c=\Phi_c\prod_{x\in T_c}(1+u_xY_x(F_c)).             \tag{4}
$$
对有预留标记的分量可以不改，反正它们不进入无标记配分和。下文只使用这个和。以 $E$ 表原来的指数与分量数据，$\widetilde E$ 只更改 (4)，则
$$
       \mathbb E\prod_{x\in T}(1+u_xY_x)
          =\frac{\sum_{\sigma\in\mathrm{fam}(\varnothing)}
                           \widetilde E.\mathrm{intStr}(\sigma)}
                  {\sum_{\sigma\in\mathrm{fam}(\varnothing)}
                                  E.\mathrm{intStr}(\sigma)}.        \tag{5}
$$

逐步核实如下。

* [原模型的结构求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSumProof.lean#L345-L376)在放入可测有界曲率函数时与选哪些盒分别成立，取空标记集合，函数取 (5) 左端的乘积。其有界常数此处可依赖整个环面。该步只是先插入质量一的平均核、逐步展开和取幺正规范，均保留最细曲率。
* 在一个固定结构中，[保留面曲率的等式 \(\mathrm{Fm\_held}\)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L354-L405)只要求该面四角全在分量的保留集。即便原面没有自由整数，该等式也给主值的精确读数。真实面整数按 [\(\mathrm{A\_supp}\) 与 \(\mathrm{mm\_inj}\)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L895-L953)在非零项上唯一换成分量整数。逐项传递时，未落入任何 $T_c$ 的 $Y_x$ 必为零，其余全部用 $F_c$ 读取。故在[最细一层的被积函数比较](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L853-L888)中，原标记乘积恒一的位置恰多出 (4) 的各因子。原来为零的项继续为零。
* 这些因子独立于尚待积分的细格变量。对给定保留变量与末端场，它们可从所有后续积分提出，原来的活跃场积分、真空常数及局部指数没有任何变化。参见[分量积分和总和的推导](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldUse.lean#L29-L137)。由于原比较是逐被积函数进行且乘子有界，可用同样的绝对可积界。最终分量因子只改变 (4)，得到 (5)。这里使用了原等式的证明步骤，不能仅凭带两个预留标记的结论推导 (5)。
* 分量因子的可读范围也不变。[\(\mathrm{ag\_ftr}\)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L716-L731)及[保留面版本](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L802-L809)表明只用原区域的末端场及原保留变量。此处末端场取构成该分量的那份场，即被移除的标签取自该分量的积分变量，其他所需标签在 $W(c)$ 内。因 $T_c$ 由结构本身决定，各乘数为原[分量数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L86-L113)允许的可测函数。这一步还保留了原分量因子的窗口条件和全部零集。

## 一次缩小气体的参数

在 [GG 的统一选择](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L64-L106)中，$\kappa_0=\kappa'/16$ 为气体估计的指数，与四次耦合比 $\kappa$ 区分。对同一类常数、仅把 $\kappa_0$ 换为 $\kappa_0/2$ 调用 [UnitBulk](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L61-L73) 的[证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtUnit.lean#L103-L130)与 [GasBulk](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtGas.lean#L192)。把得到的正小量 $\tau_3$ 与 $\tau_1/4,\tau_2$ 取最小，四倍余量供[两标记复制](local.md#以无标记分量承载两个读数)使用，之后再选 $\ell_{\min}$，其余[气体界的取得](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L210-L267)全不变。得到满足原有隙与四点结论的同一份反项，并有 $E.\mathrm{Conv}$ 及 $E.\mathrm{Bounds}$，其中指数仍为 $\kappa_0$，小量为上述最小值。没有因改变 $N$ 或 $O$ 再选新的反项。

每个 $x\in T_c$ 在该分量至少占一个细格站点，可以取所在块内的站点，且这些不同站点的末端像均在 $W(c)$。故 $|T_c|\le 125^N |W(c)|$。取
$$
      |u_x|\le d_N=p_*^{s_O}\big(e^{\kappa_0/(2\cdot125^N)}-1\big).
$$
则 $|\widetilde\Phi_c|\le e^{\kappa_0 |W(c)|/2}|\Phi_c|$。由 [\(\mathrm{Conv}\) 与 \(\mathrm{Bounds}\) 的具体条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L184-L246)，$\widetilde E$ 满足收敛和指数 $\kappa_0/2$ 的所有界。确实，单分量积分上界乘同一因子即可。各个连接项非零时需要的分量因子原来也非零，故连接项的界不变。各分量价格 $p_c$ 乘 $e^{\kappa_0 |W(c)|/2}$ 即可用于所有联合积分，而价格求和中原有 $e^{\kappa_0(|S(c)|+\mathrm{len}(c))}$，由 $W(c)\subset S(c)$ 足够支付。该论证保留复数因子的原值，只在上界中取模。故 UnitBulk 给 (5) 分子严格非零，结合 (3) 即得
$$
          \mathbb E\prod_{x\in T}(1+u_x O_x)\ne0
                   \qquad (|u_x|\le d_N).                            \tag{6}
$$

## 由根到集中

在 (6) 取共同参数 $u$。所得多项式常数一，次数至多 $|T|$，每个根模长大于 $d_N$。按根展开对数，对实 $|u|\le\min(1/2,d_N/2)$，
$$
 \log\mathbb E\prod_{x\in T}(1+uO_x)
        \le u\sum_{x\in T}\mathbb E O_x+C_{N,O}|T|u^2 .
$$
因 $e^{uO_x}\le (1+uO_x)e^{2u^2}$，该上界也给指数矩，常数加二即可。把全部细格点按 $B_x$ 相交图着色，最大度数只依赖支撑直径，故颜色数有与环面无关的上界。每色分别使用此式并用 Hölder 合并，即得 (1)。大于一的有界 $O$ 先按上确界除回。

此处仅对每个固定细度取得了小复参数区间。在 $N\to\infty$ 时 (2) 的下界趋零，不能据此推出连续极限的同一个压强解析域。
