# 振幅小块与真半空间的分离

**研究推导，待复核。** 三维零场自由 XY，取自由磁化率阈值 $\beta_\chi$。写 $d_i=(s_i^1)^2$，$K(x)=\langle e^{2\mathrm i(\theta_x-\theta_0)}\rangle$。用[荷二幂次界](../../large-charge/chargedrop.md)的 $\tau>0$，有 $K(x)\le C(1+|x|_\infty)^{-2-2\tau}$。以下总变差取事件概率差上确界。

给定坐标半空间 $H=\{x_1\le0\}$ 上的**全部真自旋**。$S\subset\{x_1\ge R\}$ 任意有限集，$R\ge1$，$m=|S|\ge1$。定义
$$
 \mathcal I_2(S;H)=
 \mathbb E\int\left(\frac{d\mathcal L(d_S\mid s_H)}
                          {d\mathcal L(d_S)}-1\right)^2d\mathcal L(d_S).
$$
对任意 $\epsilon>0$ 有
$$
 \boxed{\quad
   \mathcal I_2(S;H)\le C_\epsilon^m R^{-2-2\tau+\epsilon}.
       \quad}                                                       \tag{1}
$$
$S$ 不必连通。取同一个任意全局内轴仍成立。这里先给出振幅盒间的一条维数无关估计，再用镜像去掉对半空间一侧的振幅限制。

## 两个振幅向量

有限图零场自由 XY，边强 $J_e\ge0$，$\sum_{e\ni x}J_e\le D$。取不交有限集 $S,T$，$X=d_S,Y=d_T$。则
$$
 \begin{aligned}
 \|\mathcal L(X,Y)-\mathcal L(X)\otimes\mathcal L(Y)\|_{\rm TV}
 &\le C_D \sum_{i\in S,j\in T}\operatorname{Cov}(d_i,d_j)\\
 &=\frac{C_D}8\sum_{i\in S,j\in T}\langle\cos(2\theta_i-2\theta_j)\rangle .
 \end{aligned}                                                     \tag{2}
$$
允许事先按任意共同取值给定其余部分坐标的振幅。此时只用第一行，协方差在对应条件律下取。证明仅用[振幅的 FKG 格条件](../../ising-ii/mixing.md#两次使用单调回归)、它在边缘化及固定坐标下的保持，以及单点条件密度相对于 $\operatorname{Beta}(1/2,1/2)$ 介于 $e^{-2D},e^{2D}$。最后一条由单点 Gibbs 核再取条件平均。无条件时的第二行来自共同转角平均。

先取这样一份格条件律及递增有界函数 $f$。在任意一组坐标 $W$ 上有
$$
  \mathbb E|\mathbb E[f\mid W]-\mathbb E f|
       \le c_D\sum_{j\in W}\operatorname{Cov}(f,d_j).               \tag{3}
$$
事实上单坐标 $u$ 条件于此前历史时，对递增 $g$ 有
$\mathbb E|g(u)-\mathbb E g(u)|\le c_D\operatorname{Cov}(g(u),u)$。
对每个阈值函数，左侧是阈值两侧概率乘积的两倍，右侧的协方差是该乘积再乘两侧条件均值差。该差一致正，因为阈值不超过 $1/2$ 时上侧有固定概率落在 $[3/4,1]$，另一情形对称。对阈值积分得一般情况。按任意次序揭示 $W$，各步的条件预测为当前坐标的递增函数。用单坐标式估计鞅差的一阶绝对矩，得到 $c_D$ 乘该步条件协方差的平均。它至多是相应无条件协方差，因为两份先前预测都是递增函数，故协方差非负。求和得 (3)。

逐个揭示 $X$。固定此前坐标，记当前坐标为 $u$，$\nu_a=\mathcal L(Y\mid u=a)$，省略此前条件。$a\ge b$ 时 $d\nu_a/d\nu_b$ 递增，故总变差由递增事件 $E$ 取到。直接在 $\nu_b$ 下对递增函数 $h=d\nu_a/d\nu_b$ 用 (3)，得到
$$
 \|\nu_a-\nu_b\|_{\rm TV}
    =\tfrac12\mathbb E_{\nu_b}|h-1|
    \le \tfrac{c_D}2\sum_{j\in T}
             (\mathbb E_{\nu_a}d_j-\mathbb E_{\nu_b}d_j).
$$
取给定此前历史下独立同律的两份 $a,b$，交换顺序后每项用绝对值。因每个回归 $a\mapsto\mathbb E_{\nu_a}d_j$ 递增，用同一单坐标式和三角不等式，均值至多是常数乘 $u,d_j$ 在此前历史下的协方差。再取历史平均仍至多是无条件协方差乘该常数。最后对 $Y$ 的条件律测度值鞅用三角不等式，得 (2)。更明确地，每一步前的预测是 $\nu_a$ 关于 $a$ 的混合，所以本步总变差增量的均值至多为上述独立两份的均值。固定 $S,T$ 后取自由极限，有限窗密度收敛，得到全格版。

## 半空间与反射

设 $\vartheta$ 为关于 $x_1=0$ 的反射。对任一有界实函数 $F(d_S)$，
$$
 \operatorname{Var}(\mathbb E[F\mid s_H])
     =\operatorname{Cov}(F(d_S),F(d_{\vartheta S})).                 \tag{4}
$$
有限对称自由盒这是给定镜面自旋后两侧独立及反射对称。全格只须上界方向，取任意有限半空间柱函数与 $F-\mathbb E F$ 配对，先在盒中用 Cauchy–Schwarz，再作自由极限和柱函数逼近，即得该方向。若调用[真半空间的分隔](../separated/plane.md)，亦有等号。结合 (2)，得到对所有 $|F|\le1$ 同时成立的
$$
 \operatorname{Var}(\mathbb E[F\mid s_H])
   \le C\sum_{i,j\in S}K(i-\vartheta j)
   \le C m^2 R^{-2-2\tau}.                                         \tag{5}
$$
所以对单个任意有界函数的预测，允许 $m=o(R^{1+\tau})$。

要让检验函数依赖对侧数据，取单点 Beta 律 $\nu$ 的正交归一基
$$
    e_0=1,\qquad e_n(d)=\sqrt2\cos(2n\theta)
      \quad(d=\cos^2\theta,\ n\ge1).
$$
记乘积基为 $e_{\boldsymbol n}$，$|\boldsymbol n|=\sum_{i\in S}n_i$。由 (5) 得
$$
 \operatorname{Var}(\mathbb E[e_{\boldsymbol n}\mid s_H])
        \le C^m m^2 R^{-2-2\tau}.
$$
另一方面，给定 $S$ 外全部自旋，每一项指数单词均可把 $\theta_i$ 的积分路向相应方向平移虚部一，周期性消去侧边。涉及 $S$ 的指数相互作用的实部总和至多 $mD\cosh(2)$，原分母至少 $e^{-mD}$。因此条件均值绝对值至多 $C^m e^{-2|\boldsymbol n|}$，再条件于半空间仍成立。将方差的两界按 $1-\delta,\delta$ 取几何平均，对频数求和只多出因子 $(1-e^{-4\delta})^{-m}$。条件密度相对于 $\nu^{\otimes S}$ 有界，无条件密度至少 $e^{-2mD}$，所以 Parseval 给
$$
 \mathcal I_2(S;H)
     \le e^{2mD}\sum_{\boldsymbol n}
           \operatorname{Var}(\mathbb E[e_{\boldsymbol n}\mid s_H]).
$$
吸收 $m^2$，取充分小的 $\delta>0$ 即得 (1)。

## 切口内的历史

令 $A,Y$ 是半空间自旋通过任意联合通道产生的记录，给定 $s_H$ 后与 $d_S$ 独立。令 $L_1,\ldots,L_k$ 为依次读取的 $d_S$ 的任意函数或独立噪声观测，可按 $Y$ 及先前 $L$ 选取。通道不额外使用 $A$。则
$$
   \sum_{j=1}^k I(A:L_j\mid Y,L_{<j})
   \le I(s_H:d_S)\le\mathcal I_2(S;H).                             \tag{6}
$$
这是链式法则及数据处理。若待测点集 $S$ 由 $Y$ 在预定的一族块中选择，可先给每一候选块设计完整的条件策略，再在 $Y$ 的相应事件上限制各块的非负条件信息，故右侧可换为各块 (1) 之和。

例如在 $Q_{cR}$ 内区外相距 $R$ 处，取 $O(R^2\log R)$ 个点的一张立方薄切口。按面及任意次序切成不超过 $b\log R$ 点的小块，$b$ 足够小。每个面都有一个容纳内区的相应半空间。取 $0<\epsilon<\tau$，则全部小块的 (6) 右侧之和为 $O(R^{-\tau}\log R)$。因此在已知任意内区报告后按该报告选一块，整块振幅的影响可略去。对[两端后验乘积](../channel/sign.md#缺少的记录)，只估计内端的平均总变差就够，因对外端条件边缘积分质量为一。其代价由 (6) 和 Pinsker 控制。

这里的求和不包括在测一块之前已经给出其它块的振幅，也不允许 $Y$ 在半空间外读取该面附近的自旋。对整个切口的同时揭示，既要去掉这种额外历史，又要处理厚带中振幅累积的体积。仅有 (1) 不能替代这两步。
