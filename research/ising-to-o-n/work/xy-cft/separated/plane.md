# 一侧真记录下的磁矩与同步位移

三维最近邻零场铁磁 XY，固定自由磁化率阈值的自由态。以下为研究推导，待复核。第一部分适用于任一[已收敛的磁场列](../normalization.md)。第二部分只附加极限场的标度律和维数范围，使用平面反射，不要求球面反射、真实磁记录的 Markov 分隔或正边界单臂估计。

## 格点条件预测的全部分离差分

格距为 $a$，位置 $x\in a\mathbb Z^3$ 的点腿取 $Z_a^j(x)=z(a)s_{x/a}^j$，场为 $a^3\sum_x Z_a(x)f(x)$。设该场沿 $a\downarrow0$ 依律收敛，$z(a)$ 与一个固定非零窗的方差单位相当。记极限混合矩的分离密度为 $S$，下文省略随位置一起移动的分量标号。

固定坐标面 $P$，格点面 $P_a$ 向它收敛，规定它**穿过格点**，反射记为 $\theta_a$。取 $P_a$ 后侧含面所有真自旋生成的 $\mathcal A_a$。前侧点表 $\mathbf x=(x_1,\ldots,x_n)$ 的预测记为
$$
 U_a(\mathbf x)=\mathbb E\left[\prod_{i=1}^n Z_a^{b_i}(x_i)\ \middle|\ \mathcal A_a\right].
$$
对另一前侧点表 $\mathbf y$，允许点数、颜色不同。各表内部互离，不限制两表间重合。有限差商 $D_a^\alpha$ 在各槽取物理单位的坐标前差或后差，可任意混合。则在两表各自位于极限开前侧分离紧集时，局部一致有
$$
 \boxed{\quad
 \langle D_a^\alpha U_a(\mathbf x), D_a^\beta U_a(\mathbf y)\rangle_{L^2}
  -\partial_{\mathbf x}^{\alpha}\partial_{\mathbf y}^{\beta}
                   S(\theta\mathbf x,\mathbf y)\longrightarrow0 .
 \quad}                                                        \tag{1}
$$
右边导数在反射换元之后取，包括相应符号。两边均允许等时。这里与下文均把分量视为实的。

由[整层 Markov 性](../../ising-ii/plane.md)及反射对称，未差分的左侧内积恰为两表分别反射、保持后拼成的格点磁矩。有限差商与条件期望交换，故只需对拼成的一表应用[分离解析图](../../ward/flux/chart.md)。这张表仍在分离紧集，哪怕 $\mathbf x=\mathbf y$。特别地，(1) 给出所有差商范数的极限及任意有限个移动构形的联合 Gram 矩阵，换用后侧的任一子记录或独立随机化只会减小每个线性组合的预测平方。

[Ising II 的点取样](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Even/Moment.lean#L26)先对三个坐标投影各自单射的点表工作。[Huang，第 3 章](https://hexagonmath.org/pdf/2612.02399v2#page=24)的移动切缝和前引分离解析图处理退化投影。这里反射出另一表，是为了同时控制任意一侧真记录的预测，而不是只讨论原始矩核。

## 连续预测与反射向量

改取连续极限中的任意平面，记前后开半空间为 $H_+,H_-$，反射为 $\theta$。记 $\mathcal E$ 为 $H_-$ 中的全部磁记录或其中任意部分，允许先作独立随机化。对一个前侧的实柱函数 $F$，由反射正性及通常的 Cauchy 不等式，
$$
 \|\mathbb E[F\mid\mathcal E]\|_2
 \le \|[F]\|_{\rm OS},\qquad
 \|[F]\|_{\rm OS}^2=\mathbb E[(\theta F)F].                     \tag{2}
$$
事实上，对单位二阶范数的后侧 $G$，配对 $\mathbb E[GF]$ 是 $[\theta G]$ 和 $[F]$ 的反射内积，前一向量范数至多为一。用混合矩和次高斯界，实磁多项式在局部记录中稠密。再对局部区域穷尽即得 (2)。独立通道用条件投影处理。

取前侧点表的各槽分别作小窗逼近。在反射内积中所有镜像点与原点有隙，故反射向量有强极限 $V(\mathbf x)$，其 Gram 核为 $S(\theta\mathbf x,\mathbf y)$。(2) 给出一个固定收缩 $T$，使
$$
 M_{\mathcal E}(\mathbf x)=T V(\mathbf x)
$$
是磁词的条件预测极限，取值于 $L^2(\mathcal E)$。这也给出所有位置导数，因为两次差分作用到解析的 Gram 核上。格点给定整个过去时 (1) 取等，连续真实过去一般只得收缩。要识别两种预测范数为同一量，仍需证明此 $T$ 在相应向量上等距。

## 同步变形的平方积分

本节设极限二点为 $\delta_{ij}|x-y|^{-2\Delta}$ 且 $1/2<\Delta<3/4$。这可用尺度协变和相应维数范围得到。设 $Q$ 是前侧边长 $\ell$ 的立方体，距平面至少 $c_0\ell$。给定实参数 $u$，各槽按同一个映射
$$
 \varphi_u(x)=x+\sum_{j=1}^k u^j v_j(x),\qquad
 \ell^{-1}\|v_j\|_{\infty,Q}+\operatorname{Lip}_Q(v_j)\le L
$$
移动。令 $b_u(x)$ 为标量权，在固定复邻域内对 $u$ 全纯且模有界。可取常数一或光滑变形的 Jacobian 的固定幂，后者指 $v_j$ 一阶导数有界时的零点附近分支。设
$$
 M_{\mathcal E,u}(\mathbf x)=
     \left(\prod_i b_u(x_i)\right) M_{\mathcal E}(\varphi_u\mathbf x).
$$
对每个固定 $k$，存在 $C_k,u_0>0$，使 $0\le p\le k$，$|u|\le u_0$ 时
$$
 \boxed{\quad
 \sum_{\mathbf b}\int_{Q^n}\|\partial_u^p M_{\mathcal E,u}(\mathbf x)\|_2^2\,d\mathbf x
       \le C_k^n n!\,\ell^{(3-2\Delta)n},\qquad n\ge1 .
 \quad}                                                        \tag{3}
$$
常数可依赖 $c_0,L,\Delta$、权的上界和邻域，和点数、方位、尺度及后侧记录的选择无关。相同估计对 $V$ 成立。这是单格整体平方可积估计，适用于高斯观测的所有阶 Hermite 展开。

**实轴界。** 平面可先朝立方体平行移动至相距 $c_0\ell$ 处，保留原后侧记录。对原平面的向量估计也可如此做，因为从新平面回到旧平面只加一段正时间压缩。用相似换元把长度单位取为 $\ell$，二点权每槽贡献 $\ell^{-\Delta}$。在单位尺度上记
$$
 d=\min(1,\min_{i\ne j}|x_i-x_j|),\qquad
 W(\mathbf x)=\sum_{\pi}\prod_{(i,j)\in\pi}|z_i-z_j|^{-2\Delta},
 \qquad \mathbf z=(\theta\mathbf x,\mathbf x).
$$
$\pi$ 遍历 $2n$ 枚标签的全部配对。由[逐色 Wick 上界](../../os/cluster.md)及变形对距离的保比性，实轴向量范数至多 $B=C^n W(\mathbf x)^{1/2}$。跨面点对距离有固定正下界和固定上界，故 $B\ge c^n$。

**复邻域。** [同步运动的单变量延拓](../../ward/motion.md#同时位移的复邻域)中无条件的式 (5) 只用欧氏正交对称、平面反射的谱条件及实点矩的粗界。这里这些条件分别由[欧氏极限及重构](../../os/field.md)与 Wick 界给出。具体地，选排序方向使任意投影差至少是真距离除以 $8n^2$，以每一投影间距为单位移动其后缀。每个变量单独留出空带，谱条件给固定盘上的解析压缩，端向量范数用镜像 Wick 界。对 $O(n)$ 个变量作张量 Chebyshev 展开，系数在最大次数上指数下降，故全部相对位移小于 $c n^{-3}$ 倍原距离时有联合延拓，上界为 $(Cn/d)^{Cn}$。

将此论证用于 $S(\theta\varphi_s\mathbf x,\varphi_t\mathbf x)$。同侧相对位移受 Lipschitz 界控制，异侧有固定间隙，故 $s,t$ 在各自实点的 $c n^{-3}$ 复邻域内有上述界。由 Gram 核的混合差分和双 Cauchy 估计，向量本身可在略小的盘延拓，模不超过 $A=(Cn/d)^{Cn}$。具体地，其第 $j$ 阶实导数由有限差商在 Hilbert 范数内取极限，范数平方是 Gram 核的 $(j,j)$ 阶导数。因此导数范数至多 $A^{1/2}j!(Cn^3)^j$，给出所需延拓。乘权不改变这种界的形式。

**实轴与复界合用。** 和[同步运动的实轴截断](../../ward/motion.md#消掉粗界)一样，向量在一段固定实区间的 Chebyshev 系数同时以 $2B$ 及 $2A\exp(-c j/n^3)$ 为上界。取 $j$ 的截断为 $C n^3(1+\log_+(A/B))$ 的上整。由 $B\ge c^n$，截断只需 $C n^4(1+\log n+|\log d|)$。对前段用基多项式第 $p$ 阶导数的 $C_p(1+j)^{2p}$ 上界，对后段求指数尾，得
$$
 \|\partial_u^p M_{\mathcal E,u}(\mathbf x)\|_2
  \le C_k^n n^{P_k}(1+|\log d|)^{P_k} W(\mathbf x)^{1/2}.            \tag{4}
$$
这里保留实际配对和，未把所有点距都换成最小点距。

**积分。** 每一配对内的异侧因子有统一上界。同侧因子各自组成两份不交边的积，按原点和镜像两份分组。可取 $h>1$ 使 $4h\Delta<3$。每组的 $L^{2h}(Q^n)$ 范数至多 $C^n$，因为各因子涉及不同坐标。故每份配对积的 $L^h$ 范数至多 $C^n$。余下对数权在共轭指数下至多花 $C_k n^{C_k}$，由
$|\log d|^q\le\sum_{i<j}\log_+^q(1/|x_i-x_j|)$ 得到。总配对数 $(2n-1)!!\le 2^n n!$，颜色数 $2^n$，固定幂的点数吸入指数常数。还原尺度即得 (3)。

对平滑流而非所写多项式变形，在每个实参数处取相对坐标的 $k$ 阶 Taylor 多项式即可。只需各阶速度满足同样的归一化 Lipschitz 上界，实映射和逆映射的 Lipschitz 常数一致有界且与后方平面保持同阶空隙。权也只用到相应有限阶 Taylor 系数。
