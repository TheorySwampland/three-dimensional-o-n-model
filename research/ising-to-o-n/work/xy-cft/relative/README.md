# 等式场附近的相对配对

**条件定理，研究推导待复核。** 对象为三维零场最近邻铁磁 XY 在磁化率端点 $\beta_\chi$ 的自由态。以下先给模型无关的局部定理。它比较一次真实访问的两份等式极限，允许等式集含正维连续族。它不证明每份等式场在该集合中孤立。

目前输入较少的一条链从[全部有限盒的共同坐标](metric.md)出发。对数密度及高斯后验给真实步的逐盒紧性与有限维正定性。为了得到本页的长度估计，还需[大盒相对尾和投影漂移](metric.md#只留大空间盒的相对尾)或[对数时间窗上的读数](metric.md#允许一次对数时间窗和小幂损失)，以及相对互易。这一条链不用其它分支的真角分隔、柱曲率或错配预测条件。

[Ising II 的全列选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean)使用同一尺度步在等式场附近的解析坐标。[实际配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean)在驻定的形式参数上用标记二点的互易性，得到 $G(0)>0$ 和 $|\operatorname{skew}(G Df)|\lesssim|f|$。[弱原函数](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/ChartFinal.lean)再控制真实轨道。这里改用 XY 的[双向降维](../isolation/reduction.md)和[逐项加权估计](../isolation/weighted.md)。可以保留附加方程，只在一次访问的内部检验，配对有有限阶线性判据，也可以直接做两槽的实数比较。不要求控制所有径向极点或所有变分方向的谱。

## 结果与依赖

* R1 用[峰上的长度估计](#真实访问的两个端点)和[完美子集选择](../isolation/passage.md)从加权配对得全列选择。没有后向刚性假设。
* R2 用[解析模的分解](#有限阶的线性方程)把 R1 的配对存在性约化到一个有限维实代数。阶数依赖局部函数，未给统一上界。
* R3 用[同一对位置的两种放大次序](#固定两点的比较)给 R2 的充分条件。也可在[真实访问](#真实报告上的检验)中直接取得 R1 的估计。两项只检验降维截面的切向。
* R4 由[绕行例子](#真正需要的驻定信息)说明为何只在两份实等式场上逐一检验互易仍有缺口。关于只用两份共形场、无需访问的另一结论，见[反射正的割线比较](comparison.md)。
* R5 对[两道局部分隔壳](band.md)只用已积分的真角重抽误差，允许逐格距挑选有界精度。结合匹配白化和局部二点上盖，得真角分离核的强收敛。另加外部权的正矩和下尾条件，可在所有输出上控制一张有限正解析表。
* R6 由[一只镜像盒的奇分量预测](step.md#一枚奇分量就足够)和共同的最低奇谱隙，得到[共用的真实尺度步](step.md)。R5 的强核是该预测的充分条件。[盒内定标](step.md#只用固定概率通道)还可令通道完全固定。沿一次访问的两份等式极限都由各自的唯一报告律辨认。
* R7 在 R6 上加入[基准实后验累积量与零阶相容性](chart.md#一个中心字母的累积量)，可在[访问入口](chart.md#只在入口取强规格)只取一次强规格，随后在同一邻域精确解析更新。[同规格的终点](chart.md#同一规格的两份固定律)只需可求和的反向耦合误差。R7 仍未给出 XY 的各项后验界、单位圆谱分类和 R3 的驻定互易。
* R8 由[细盒压力的相消](pressure.md)给 R7 同规格终点单射的另一判据。只需各条相容实直线上中心字母对细边界的统一收敛，或在已排除体积本征值时只需[两份实律的一阶平均压力差](pressure.md#只看平均压力差)。无需所有后验唯一或全固定粗表压力可微。
* R9 改用[高斯格胞](gaussian.md)。[振幅导数的正值公式](gaussian.md#振幅导数不能消失)使[增益成为前向规格的解析函数](gaussian.md#把增益消进前向方程)，无需 R6 的真角预测或奇层隙。仍须有连续字母上的强规格、解析紧更新及入口。
* R10 由 H 的接线损失和[铁磁增边](gaussian.md#用铁磁增边辨认终点)直接辨认同规格的高斯格胞终点。也可用[实际强规格的单胞上盖](gaussian.md#实际强规格本身给远壳上界)导出正边界磁化检验，因而不必另假设 H。
* R11 仅用 R10 的远壳估计和两份伸缩场的实际实现，得到[单位体积相对熵的严格分离](gaussian.md#稀疏格上的相对熵密度)，可保留有限分箱。此项不假设强规格、共形性或全格距极限。
* R12 在 H、$h<1$ 下，[有限盒得分的截一差](gaussian.md#只比较两份实际历史上的得分)只要在两份真实历史各自的均值密度下极限为零，也能辨认两份场。
* R13 [连续字母的后验检验](gaussian.md#连续字母的有限后验检验)只在一阶要求紧性或收缩余项。[第零盒反例](gaussian.md#第零盒的障碍)排除在全部二次增长方向直接做高阶检验。
* R14 [真实格胞截面](section.md)由 R11 和一条对数似然恒等式取得实际坐标和定标。[保留一个方差](section.md#多留一个方差读数时的简化)时可只测一种随机振幅。再给[真实步长的相对余差](section.md#只在真实步长上作降维)，可免去全空间解析性。[混合变化](section.md#两份真实读数的混合变化)给 R1 配对的有限维检验。
* R15 [正权后验割线](metric.md#一步割线的正权公式)逐盒有[紧的一阶主项](metric.md#固定盒的全部大字母)，在任一有限维切空间可取[有限表的正定配对](metric.md#一张有限表的正定配对)。这里保留所有有限盒，因而不需 R14 的预测收敛。
* R16 [有限读数外的收缩](section.md#只在有限个读数外要求收缩)和[允许小幂损失的长度界](metric.md#允许一次对数时间窗和小幂损失)给两个进一步的选择判据。真实投影漂移的要求与先作谱分类的版本不同。尚未取得相应的相对余差及互易。

## 真实访问的两个端点

沿用[角势三项输入](../isolation/passage.md#轨道和角势)的紧空间轨道 $Y_t$ 和等式集 $E$。取任意非空完美集 $A\subset E$。只要求找到一处 $P\in A$ 及其邻域，有以下数据。

* 在局部取 $x_i=x(Y_i)\in\mathbb R^r$ 及 $x(S)$，$S\in A$，$x(P)=0$。后者连续单射，$i\to\infty$ 且 $Y_i\to S$ 时 $x_i\to x(S)$。取有界非负数 $d_i$，同样趋近时 $d_i\to0$。两步都在邻域时 $|v_i|\le C d_i$，其中 $v_i=x_{i+1}-x_i$。
* 固定 $0<q<q'<1$，记 $e_i=\max(q^i,\sup_{j\ge0}q^{|i-j|}d_j)$。只在 $i\to\infty$、$Y_i\to P$ 且 $d_i=e_i$ 的列上使用下面的估计，称这样的指标为峰。设零附近有实解析函数 $F=(f,g)$，值域为 $\mathbb R^r\oplus\mathbb R^s$，$s$ 可以为零，$F(0)=DF(0)=0$，且在峰上
    $$
        d_{i\pm1}\ge q'd_i,\qquad |v_i|\ge c d_i,\qquad
        v_i=f(x_i)+o(d_i),\qquad g(x_i)=o(d_i).                 \tag{1}
    $$
    [一次矩和余核](../isolation/reduction.md#一个有限维余项)的真实步展开正好给 (1)，该处取 $d_i$ 为报告步长。其推导在提取峰时未用后向刚性。也可直接给 (1)，不需要反向构造完整的报告方程。
* 取解析矩阵 $B=(M,N)$，$B(x):\mathbb R^{r+s}\to\mathbb R^r$。在所有峰的 $v_i/|v_i|$ 聚点 $u$ 上要求 $u^\mathsf{T} M(0)u>0$。对 $1\le j<k\le r$ 令
    $$
       L_{jk}(B)=(B DF)_{kj}-(B DF)_{jk},\qquad
       w_{jk}(x)=|x_j|+|x_k|.
    $$
    其中 $x_j$ 在 $w_{jk}$ 中是向量的分量。只要求在上述峰上
    $$
       \boxed{\qquad w_{jk}(x_i)|L_{jk}(B)(x_i)|=o(d_i).\qquad}  \tag{2}
    $$
    在零附近有 $|L_{jk}(B)|\le C|F|$ 已足够。即使 $g$ 在峰上一阶消失，$N Dg$ 也可用来抵消反对称项。

**结论。** 在一个较小邻域内，任何充分晚的整数访问 $[a,b]$ 都有
$$
      \sum_{i=a}^b e_i\le C'(e_a^\theta+e_b^\theta),\qquad
      0<\theta\le1 .                                             \tag{3}
$$
若两端分别趋于 $S,T\in A$，则 $S=T$。若每个非空完美 $A$ 均有上述一处，角势三项输入给全体 $Y_t$ 收敛，极限属于 $E$。

**证明。** 取一形式 $\alpha=(BF)\cdot dx$。由 (1) 及方向聚点的紧性，峰上 $|\alpha(x_i)|\lesssim d_i$，$\alpha(x_i)[v_i]\gtrsim d_i^2$。在 $d\alpha$ 中微分落在 $B$ 上的项均为 $O(d_i)$，故乘上 $w_{jk}$ 后也满足 (2)。由[逐项加权原函数 (3)、(4)](../isolation/weighted.md#原函数的误差)及其[峰上估计](../isolation/weighted.md#只在峰上使用)，有实函数 $h$ 满足
$$
       h(x_{i+1})-h(x_i)\ge c' d_i,\qquad
       |h(x_i)|+|h(x_{i+1})|\le C d_i^\theta
$$
于所有充分晚且落在足够小邻域的峰。该估计只用 $\alpha(0)=D\alpha(0)=0$、峰的三项不等式和解析性。由序列反证可一次固定邻域和门槛。若没有趋向 $P$ 的峰列，缩小邻域后无需此步。

写 $b_i=\max(q^{i-a}e_a,q^{b-i}e_b)$。严格满足 $e_i>b_i$ 的指标是一个整数区间，因为 $q e_i\le e_{i+1}\le e_i/q$。其折扣最大值来自内部某个峰 $j$。若 $j\ne i$，从 $j$ 向 $i$ 走一步，(1) 的 $q'>q$ 使折扣值严格增大，矛盾。因此整个严格区间都是峰。该区间首末的 $e_i$ 均至多 $q^{-1}\max(e_a,e_b)$，在其中对 $h$ 求和。余下部分按两端几何数列求和即得 (3)。

由等式场的有界偏移稳定性，端点处的 $e_a,e_b$ 均趋零。事实上先保留固定个偏移，各项均趋零，余项按折扣一致小。因此 $|x(S)-x(T)|=0$，由单射性得 $S=T$。若访问的样本集有 Hausdorff 极限，在其中任取两个 $A$ 点，用趋向两者的样本截出子访问，按时间顺序再取子列，同样得到两点相同。故[完美集选择的局部条件](../isolation/passage.md#轨道和角势)成立。对于 XY，使用[同一正方差单位](../normalization.md)即同时给任意确定性正单位下的非零子列分类。若所有等式场共形，才从这个结论推出共形。

## 有限阶的线性方程

令 $\mathcal O=\mathbb R\{x_1,\dots,x_r\}$ 为收敛幂级数局部环，$\mathfrak m=(x_1,\dots,x_r)$。可先取理想
$$
                  I=(f_1,\ldots,f_r,g_1,\ldots,g_s).
$$
也可对每个 $j<k$ 取更大的理想 $I_{jk}$，只需其每个元素 $p$ 在峰上满足 $w_{jk}(x_i)|p(x_i)|=o(d_i)$。满足此式的全体解析芽本身就是理想，记为 $J_{jk}$。其中包含 $I$。取 $I_{jk}=J_{jk}$ 时以下判据与 (2) 完全等价。取 $I_{jk}=I$ 时不需要知道峰的位置。

**有限阶判据。** 存在一个有限的 $m_*$，仅依赖 $DF$ 和所选的 $I_{jk}$。给定任意常数矩阵 $B_0$，有 $B(0)=B_0$ 且 $L_{jk}(B)\in I_{jk}$ 的解析 $B$，当且仅当存在次数至多 $m_*$、常数项为 $B_0$ 的矩阵多项式 $B_*$，使
$$
               L_{jk}(B_*)\in I_{jk}+\mathfrak m^{m_*+1}
                          \qquad(j<k).                            \tag{4}
$$
所以可以先求允许的常数矩阵线性空间，再在其中找正配对。若用同一理想 $I$，对某阶 $m$ 的检验只在
$$
           \mathcal A_m=\mathcal O/(I+\mathfrak m^{m+1})
$$
做一次线性代数。此处先在 $\mathcal O$ 对 $F$ 求导，再将矩阵系数取商。不能先令 $F=0$ 再求导。$F$ 所需的阶数是 $m+1$。如果并不知道 $m_*$，可以对任意大的阶数给出解。只看到连续几阶解空间相同不能保证已经到达 $m_*$。

**证明。** 设 $p=r(r-1)/2$，在 $\mathcal O^p$ 考虑子模
$$
       \mathcal N=\bigoplus_{j<k} I_{jk}
                    +L\big(\mathfrak m\,\mathcal O^{r\times(r+s)}\big).
$$
$L=(L_{jk})$ 对 $B$ 是 $\mathcal O$ 线性。所求恰为 $L(B_0)\in\mathcal N$。截断的可解性恰为 $L(B_0)\in\mathcal N+\mathfrak m^{m+1}\mathcal O^p$。这些条件在常数矩阵上给一列递减的有限维实线性子空间，最终等于其交。因此只需
$$
          \bigcap_{n\ge1}(\mathcal N+\mathfrak m^n\mathcal O^p)
                              =\mathcal N .                      \tag{5}
$$
这是 Krull 交定理在收敛幂级数环的情形。为说明这里不必把任意形式解本身当成收敛级数，给出直接证明。

将向量单项式 $x^\beta e_j$ 按总次数、字典序、分量顺序排列。$\mathcal N$ 中非零向量的首项指标对添加任意非负多重指标封闭。每个分量只有有限多个坐标偏序下的极小指标，否则在无穷列中逐坐标取非降子列会得到两个可比的不同极小指标。对每个极小指标选一个首项系数一的 $g_\nu\in\mathcal N$，记其首项为 $t_\nu$。若子模为零，(5) 直接成立。

可选正权 $a_j$ 和分量权 $c_j\ge0$，使每个 $g_\nu$ 中首项的权重 $a\cdot\beta+c_j$ 严格小于其余项。先给各变量权一，分量权零。在有限个首项次数之内依字典序依次加入足够小的正扰动，分量最后处理。更高总次数仍有严格间隔。对小 $\epsilon>0$，以所有系数绝对值乘 $\epsilon^{a\cdot\beta+c_j}$ 求和作范数。各 $g_\nu$ 收敛，且 $\|g_\nu-t_\nu\|/\|t_\nu\|<1/2$，由绝对收敛和上述严格间隔得到。

将任意待除向量 $u$ 的每个可除单项式分给首个能除它的 $t_\nu$，写成 $u=\sum h_\nu t_\nu+r$。所有项分开计费。用 $g_\nu$ 替代 $t_\nu$，误差范数至多为 $\|u\|/2$。对误差反复同样处理，所得商和余项在该范数收敛，因此仍是解析芽。余项 $r_*$ 只含不可除的项，且 $u-r_*\in\mathcal N$。若 $u$ 在 (5) 的左边且 $r_*\ne0$，取 $n$ 大于其首项次数。$r_*$ 与某个 $\mathcal N$ 中向量在 $n$ 次以下相同，故其首项可除，矛盾。得 (5) 及判据。

## 固定两点的比较

这里取 $I_{jk}=I$。在 $\mathcal A_m$ 上只需对截面切向给出如下两点数据。$D$ 表示先求出再取商的矩阵 $DF$。设 $K:\mathcal A_m^r\to V$、$L:\mathcal A_m^{r+s}\to V$ 为线性映射，$U$ 为 $V$ 上可逆算子，$H$ 为对称双线性型，均在同一实代数上。$V$ 可取有限自由模。只要求
$$
    LD=(U-1)K,\qquad
    H(UKu,Kv)=H(Ku,UKv)\quad(u,v\in\mathcal A_m^r).              \tag{6}
$$
定义 $B_m$ 为 $v^\mathsf T B_m c=H(Kv,Lc)$。它的常数项应为同一个 $B_0$，且 $M_0$ 在 R1 的方向上正。例如 $L_0(u,0)=\lambda K_0u$，$\lambda>0$，$H_0$ 在 $K_0$ 的像上正定且 $K_0$ 单射。由 (6)，
$$
       v^\mathsf T B_m D u=H(Kv,(U-1)Ku)=H(Ku,(U-1)Kv),
$$
故 (4) 成立。只需 $m=m_*$，或可对无界的一列 $m$ 各自取数据。不同阶之间只固定 $B_0$。不必选择一列相容的全空间本征基。

**第一式的来源。** 在[双向降维](../isolation/reduction.md#一个有限维余项)中用 $\mathcal F$ 表未降维的固定方程，$a^\circ$ 表截面，$\iota$ 表余核的固定线性嵌入，使
$$
      \mathcal F(a^\circ(x))=\iota F(x),\qquad
      \iota(u,0)=JU_{\rm c}u,\qquad U_{\rm c}=Da^\circ(0).
$$
微分得 $D\mathcal F(a^\circ)Da^\circ=\iota DF$。例如只有正向一步 $T$ 时 $\mathcal F=T-1$。若标记读数 $W$ 在 $Da^\circ$ 的各列上满足 $W DT=UW$，则取 $L=W\iota$、$K=W Da^\circ$ 即得第一式。只需这些列上的分配式，参见[XY 一阶分配](../isolation/quadratic.md#分配恒等式)及 [Ising 的截面传递](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Report/Arc/EntryCriterion.lean)。$U$ 可以已含三维体积因子。在含其它方程时，直接检验 $W D\mathcal F(a^\circ)Da^\circ=(U-1)K$ 即可。只有正向读数时可让 $W$ 忽略其它行，前提是所得常数配对仍检测实际峰方向。

**第二式的几何。** 取单位向量 $e$，$I_0(x)=x/|x|^2$，$\phi(x)=e+I_0(x-e)$。$\phi$ 将 $0,e$ 依次送到 $0,\infty$。固定 $b>1$，共形映射 $\phi^{-1}\circ(b\phi)$ 固定这两个点，其局部倍率分别为 $b,b^{-1}$，正交部分为恒等。原点处直接用链式法则，在 $e$ 处用 $I_0(b I_0(h))=h/b$，有限平移只引入 $O(|h|^2)$。因此标量标记在这两个位置的体积权相消。若余下的标记变化分别为 $U,U^{-1}$，二点比较只需
$$
                H(Ua,U^{-1}c)=H(a,c)
                 \quad(a=Ku,\ c=UKv).                             \tag{7}
$$
这正给 (6)。若原二点没有对称化，在两种次序上验证后再取平均。不要求 $K$ 的像在 $U$ 下不变。这里没有用无穷小 Ward 生成元或任意位置的多点 Ward。**(7) 是驻定截断代数上的等式**，它从共形基场只能得到常数项。Ising 中从[所有阶标记的递推](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ArcInduction.lean)推出[两点互易](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Report/Profile/PairReciprocity.lean)。若只有逐条一元形式弧上的等式，未必已经得到 (7) 在整个 $\mathcal A_m$ 上的等式，不能省去这一区别。

## 真实报告上的检验

这一版用邻近实际样本取代形式标记。取上节的 $a^\circ,\mathcal F,\iota$。假定 $a_i=a^\circ(x_i)+O(d_i)$，如[原降维的 (4)](../isolation/reduction.md#一个有限维余项)。设 $\mathcal H_a$ 是从原方程值空间和原报告坐标空间到实数的有界双线性型，沿截面实解析，在实际 $a_i$ 与 $a^\circ(x_i)$ 之间有 Lipschitz 界。假定 $D\mathcal F$ 也有此界。记 $p_j(x)=Da^\circ(x)e_j$。只需 $\mathcal H_0(JU_{\rm c}u,U_{\rm c}u)>0$ 于峰的单位步长极限方向，以及
$$
  w_{jk}(x_i)\,
  \left|\mathcal H_{a_i}(D\mathcal F(a_i)p_j(x_i),p_k(x_i))
       -\mathcal H_{a_i}(D\mathcal F(a_i)p_k(x_i),p_j(x_i))\right|
                         =o(d_i).                                  \tag{8}
$$
事实上，取
$$
        v^\mathsf T B(x)c=\mathcal H_{a^\circ(x)}(\iota c,Da^\circ(x)v).
$$
截面微分恒等式把 $L_{jk}(B)$ 正好写成 (8) 括号内的截面值。换回 $a_i$ 的损失为 $O(d_i)$，乘 $w_{jk}$ 后可略。于是直接得 R1。此处原报告空间可以无限维。若只在有限个方向上有实际观测值，与上述双线性式的差为 $O(d_i)$ 也够。

以 $\mathcal F=T-1$ 为例，$\mathcal H$ 对称时 (8) 只比较 $DT$ 放在左槽或右槽。给一个有限报告的读法。令输入参数 $a$ 给有限真记录 $X$ 的概率 $p_a$，条件报告 $Y$ 的核固定，输出律为同一族的 $p_{T(a)}$。假定概率严格正且参数可微，记输入、输出的得分分别为 $S_a(u)=\partial_u\log p_a$、$S_{T(a)}(u)=\partial_u\log p_{T(a)}$。若两端字母表不同，只要求在所用两层有相同的参数空间。逐项微分给
$$
         S_{T(a)}(DT(a)u)(Y)=E_a[S_a(u)(X)\mid Y].
$$
故取 $\mathcal H_a$ 为输出得分的协方差时，两槽之差恰为
$$
         E_a[S_a(u)(X)S_{T(a)}(v)(Y)-S_a(v)(X)S_{T(a)}(u)(Y)] .       \tag{9}
$$
这是同一份实际样本的一次反对称混合矩。若核依赖 $a$，输入得分须加上核的对数导数。用所有严格正有限概率的坐标时，局部解析性自动成立。若输出矩阵常数项正定、$J$ 在所选方向上为正倍数的恒等，则常数项条件也成立。式 (9) 本身不保证 (8)，两份边缘相同也不保证混合矩对称。实际 XY 尚未给出这样的封闭参数、分配和混合矩小量。特别地，[位置报告的一步](../isolation/integral.md)在固定场距离的单位下有一阶余量，尚不能把分母直接换成相邻两步的 $d_i$。

## 真正需要的驻定信息

在圆柱 $\mathbb R/\mathbb Z\times[0,1]$ 上，任取整数 $k\ge2$，令
$$
               T(y,z)=(y+z^k\bmod 1,\ z/(1+z^k)).
$$
底圆每点固定，$DT=1$，共同的欧氏配对于所有实际固定点自动互易。在任意局部坐标中，$f=T-1$ 及其低于 $k$ 次的所有导数沿底圆消失。取小正 $z_0$，则 $z_i\downarrow0$，且
$$
       z_{i+1}^{-k}-z_i^{-k}=k+O(z_i^k),\qquad z_i^k\sim 1/(ki).
$$
故水平位移趋零且和发散，整条底圆均为聚点。甚至可取角势恒零，三项角势输入和等式场的有界偏移稳定性全部成立，实时间轨道取逐步插值即可。

此例中 $I=(z^k)$。若 $B(0)$ 在水平方向正，则
$$
      (B Df)_{12}-(B Df)_{21}=k B_{11}(0)z^{k-1}+O(z^k)
                                      \quad(y=0).
$$
所以 $k-1$ 阶第一次出现障碍，之前所有阶都通过。取 $k\ge3$ 时连二次响应也完全对称。这个例子推广了[二次纯切向绕行](../isolation/radial.md#系数检验及其限制)。它说明光凭实固定点及任意预定低阶的配对不足以选出全列。它不是 XY 反例。R1 至 R3 所需的新信息来自真实访问或驻定方程保留的高阶系数。
