# 冻结一根斜轴后的平均磁化率在夹角趋零时的阶

三维最近邻单位球面，任意有限 $N\ge2$，固定有序逆温度 $\beta$。零场纯态 $\nu$ 的磁化为 $m e$。取单位向量 $u$，$X_i=u\cdot s_i$，$r_i=|X_i|$，置
$$
                          a=m(e\cdot u)>0 .
$$
因而 $a$ 表示所取轴上的**一次磁化**，本页不作二次球谐使用。给定全格的 $u^\perp$ 投影后，符号为耦合 $\beta r_i r_j$ 的正边界 Ising 极限，记为 $\langle\cdot\rangle_r^+$，其协方差记为 $C_r$。这是[固定投影的正边界选择](../../../ising-to-o-n/work/continuity/scalar-variance/projection.md#固定环境的正边界选择)。该极限只依赖 $r$，故只给定绝对值时同样成立。以下为研究推导，待复核。

## 结论

对 $0<a\le m$，有
$$
 \boxed{\quad
      c_\beta a^{-4}\le
      \Xi(a):=\sum_{x\in\mathbb Z^3}\mathbb E C_r(X_0,X_x)
                       \le C_\beta a^{-4}\log(2/a).
     \quad}                                                         \tag{1}
$$
常数也可依赖 $N$。因此在同一个有序点，观察轴接近横向时的平均截断磁化率具有确定的对数斜率四。对未乘半径的符号磁化率也有同阶界，见末节。

原单元[斜轴符号尾 (1)–(2)](../../../ising-to-o-n/work/continuity/scalar-variance/projection.md#正磁化球面态中冻结投影后的-ising-截断二点)给出了 $a$ 固定时的拉伸指数衰减及 $\exp(C a^{-4})$ 的磁化率上界。下面仍用固定 $a$ 时可和来消去边界，幂次来自另一项估计。关键是两份符号不同的连通簇经过的格点中，正比例须落在两份相同部分具有足够正磁化的块上。因而不变块平方的方差可以支付这些簇的总质量平方。

## 两份符号

先按 $\nu$ 抽取环境，在大盒 $\Lambda$ 内给定 $r$ 独立抽两份正边界符号 $\sigma,\sigma'$，外端取真实幅值和正符号。按两份符号在各点是否相同分为一致集 $I$ 和相异集 $J$。记
$$
        A_i=\frac{X_i+X_i'}2,\qquad D_i=\frac{X_i-X_i'}2 .
$$
给定 $r,I,J$ 后，$A$ 仅在 $I$ 上非零，$D$ 仅在 $J$ 上非零。两图独立，内边各用两倍符号耦合，$I$ 继承两倍正外场，$J$ 无外场。原因是两份作用在跨集边上相消。在 $J$ 的零场 Ising 上再抽 Edwards–Sokal 开边，记其簇为 $\mathcal C$。给定开边后，$D$ 在每簇上是独立公平号乘 $r_i$。对点集 $S$ 记 $A(S),D(S)$ 为相应和，$w_C(S)=\sum_{i\in C\cap S}r_i$。于是
$$
     \mathbb E D(S)^2=\mathbb E\sum_{C\in\mathcal C} w_C(S)^2
             =\tfrac12\mathbb E\operatorname{Var}_{r,\Lambda}^+
                                                \sum_{i\in S}X_i .   \tag{2}
$$

取二次幂 $n$，在全格用边长 $n$ 的格立方块 $B$ 铺砌。对完整包含在 $\Lambda$ 的块定义
$$
           d_B=|B|^{-1}\mathbb E[A(B)\mid r,I,J].
$$
$d_B<a/2$ 时标坏。其余未完整落入的块不标坏。对任意有限块族 $S$，将其并记为 $U$。若每块都标坏，则条件均值之和低于 $a|U|/2$。对 $t>0$ 有
$$
  \mathbb E\exp\left(-t\sum_{B\in S}|B|(d_B-a)\right)
       \le \mathbb E\exp(-t(A(U)-a|U|))
       \le \nu e^{-t\sum_{i\in U}(X_i-a)} .
$$
第一步用条件 Jensen，第二步分别用两份样本的凸性，以及有限正边界比真实极限大，负指数递减。由[遍历高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md)，右侧至多为
$$
     \exp\left(C t^2 n^5
            \sum_{x,y\in S}(1+|x-y|_\infty)^{-1}\right)
$$
其中 $x,y$ 取块坐标。同块和相邻块用每点对 $O(n)$ 距离内的格点 Green 核之和为 $O(n^2)$，其余直接按距离。优化 $t$ 即得[坏块引理 (1)](animal.md#引理)，参数 $b=c a^2 n$。因此可取
$$
                        n\asymp_{\beta} a^{-2}\log(2/a)
$$
且使该引理 (2) 对 $P=8$ 成立，一致于 $\Lambda$。

## 好块上的簇质量

取完整块组成的大立方体 $Q'\subset\Lambda$。记
$$
     L_B=|B|^{-1}\left|\sum_{i\in B}s_i\right|^2,
          \qquad
     W_C=\sum_{B\subset Q',\ B\text{ 好}}w_C(B).
$$
在第二份符号下用相同的 $u^\perp$ 投影形成 $L'_B$。则
$$
               L_B-L'_B=4 A(B)D(B)/|B|.
$$
给定 $r,I,J$，对任意两块 $B,B'$，一致集的正关联给
$$
     \mathbb E[A(B) A(B')\mid r,I,J]\ge |B||B'|d_Bd_{B'}\ge0.
$$
而相异集给定开边后的 $D(B)D(B')$ 的均值为 $\sum_C w_C(B)w_C(B')\ge0$。故
$$
     4a^2\mathbb E\sum_C W_C^2
                   \le \mathbb E\left[\sum_{B\subset Q'}(L_B-L'_B)\right]^2 .
                                                                    \tag{3}
$$
固定 $Q'$ 送 $\Lambda$ 增大，右侧趋于两倍的平均条件方差，至多为 $2\operatorname{Var}_\nu\sum_{B\subset Q'}L_B$。由[不变块估计 (2)](shell.md#不变块)至多 $C_\beta |Q'| n$。

说明该处只需固定铺砌、取其中一部分块的版本。所引证明在取平移平均之前已有固定铺砌的界。只对所选块求和时，条件符号振荡和单点显式导数都只在 $Q'$ 内出现，期望微分引起的局部协方差在外部按[符号尾](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/force.md#一在一个点先求和)卷积，故各逐点范数平方和至多 $C|Q'|$。代表点上的力仍逐个 $n$ 块抵消，边长 $l\le n$ 的非零子块至多 $|Q'|/l^3$ 个，所引证明的每级代价为 $C\sqrt{|Q'|l}$。用以 $e$ 为纵轴的周期盒先在小正场送体积无穷，再送场为零，即得需要的不变读数上界。这里使用的是实际磁化方向 $e$，常数不随观察轴 $u$ 变化。

## 例外簇和外边界

称一个有限连通格点集例外，若至少四分之一的格点落在坏块内，或者至少四分之一满足 $r_i<\delta$。这里 $\delta>0$ 是足够小的固定数。后一个情形在指定的 $l$ 点连通集上的概率至多 $2^l(C\delta)^{l/4}$，因为单点 DLR 密度在 $X=0$ 附近一致有界，可逐点使用。含指定点的 $l$ 点连通集至多 $6^{2l}$ 个，沿生成树遍历即可。选小 $\delta$ 并合用[坏块引理](animal.md)，得
$$
       \Pr(\text{存在含指定点的 }l\text{ 点例外连通集})
                                     \le C(1+l)^{-8}.                \tag{4}
$$
因而 $Q'$ 内的例外簇的大小平方和期望至多 $C|Q'|$，只需逐点按所属簇大小求和。对每个完全含在 $Q'$ 内而不例外的簇有 $|C|\le 2W_C/\delta$。

令 $Q$ 是边长 $R$ 的立方体，$Q'$ 是同心扩成约三倍后由整块组成的立方体，取 $R\gg n$。对所有交 $Q$ 而伸出 $Q'$ 的簇，大小只在 $Q$ 内算。其大小平方和至多
$$
       |Q|\sum_{i\in Q}\sum_{j\in\partial_{\rm in}Q'}
              \mathbf1_{\{i,j\in J\text{ 且同簇}\}} .
$$
每个指标的均值是 $\tfrac12\mathbb E\operatorname{Cov}_{r,\Lambda}^+(\sigma_i,\sigma_j)$，用 (2) 两点极化，去掉振幅即可。固定 $R$ 先送 $\Lambda$ 无穷，再以固定的 $a>0$ 送 $R$ 无穷，由原单元的[拉伸指数尾](../../../ising-to-o-n/work/continuity/scalar-variance/projection.md)得此和的期望是 $o(|Q|)$。这一处无需尾常数对小 $a$ 一致。

于是由 (2)–(4)，即使在 (2) 两边都去掉振幅，亦有
$$
   \limsup_{R\to\infty}
      |Q|^{-1}\mathbb E\operatorname{Var}_r^+\sum_{i\in Q}\sigma_i
                      \le C_\beta(1+n/a^2).
$$
按平移不变性和逐对非负性，这等于符号截断二点的全格和。实际乘半径只会减小上界。这证明 (1) 的上界及符号版本。

## 从盒涨落到下界

令 $Q_R$ 为边长 $R$ 的格立方体，$S_R=\sum_{i\in Q_R}X_i$，
$$
                F_R=|Q_R|^{-1}\mathbb E C_r(S_R,S_R).
$$
有
$$
  \boxed{\quad
       c_\beta\min(R^2,a^{-4})\le F_R
                 \le C_\beta\min(R^2,a^{-4}\log(2/a)).
        \quad}                                                       \tag{5}
$$
上界一项已证，另一项用条件方差平均不超过全方差及遍历高斯支配。

当 $R\to\infty$ 且 $a\sqrt R\to0$ 时，按[一、二阶联合极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#结论)，
$$
                R^{-5/2}S_R\Longrightarrow\mathcal N(0,A c(0)),
$$
其中 $A=m^2/\rho$，$c(0)$ 是[单位立方体的 Green 积分](frozen.md#下界只需一根符号)。这是将观察轴按 $e$ 与一根固定横轴分解，纵向系数为 $a/m$，纵向项在该尺度消失。四阶矩有界，二阶矩收敛。另一方面，
$$
          W_R=R^{-5/2}\langle S_R\rangle_r^+\ge0,\qquad
          \mathbb E W_R=a\sqrt R,\qquad \mathbb E W_R^4\le C_\beta .
$$
后式用条件 Jensen。因此 $\mathbb E W_R^2\to0$，即
$$
                 F_R/R^2\longrightarrow A c(0).
$$
由序列判据，只要 $R$ 充分大且 $a\sqrt R\le\epsilon_\beta$，有 $F_R\ge c_\beta R^2$。其余较大的 $R$ 用条件 GKS 或 FKG 的截断二点非负，将盒内至少固定比例的体积分成边长 $\lfloor\epsilon_\beta^2/a^2\rfloor$ 的不交小块，得到 $F_R\ge c'_\beta a^{-4}$。有限个小尺度及 $a$ 离开零的情形，直接用同点条件符号方差和实际振幅二阶矩的一致正下界。符号本身的截断二点不小于乘振幅的版本，故下界也适用。

令 $R\to\infty$ 得 (1) 的下界。从 (5) 还可见，$a$ 趋零时在长度 $o(a^{-2})$ 的增长盒内，未条件化的横向高斯方差在主阶上全部保留为条件方差的平均。这个量并不表示每一份条件律都趋于高斯，见[条件六次方尾](law.md)。
