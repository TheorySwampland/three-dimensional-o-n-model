# 横向高斯窗比较两组指定双臂的时间

**研究推导，待复核。** 三维最近邻单位球面模型，固定 $3\le N<\infty$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的零场态。实色 $X,Z,Y$ 为三条正交轴上的**实际**自旋，$z=X+\mathrm i Z$。记 $G(i,j)=\langle z_i\bar z_j\rangle$。分别给两臂从 $o$ 到非负有限窗 $a,b$，总质量及归一概率记为
$$
        B(a,b)=\tfrac12\langle z_o^2\bar z_a\bar z_b\rangle ,
                  \qquad P_{ab}.
$$
这是[双臂的时间切口](spine.md#双向移动实际时间原点)，一根普通桥的质量是 $G$。记 $T_i$ 为两臂在 $i$ 的总实际时间，$q_i=1-T_i$，以 $P_{ab}$ 抽路径后在余图抽一次球面自旋，其各色均乘 $\sqrt{q_i}$。本页的 $Y_i$ 在有路径时总指含此半径的余图色。全部计算先在有限图进行，涉及临界估计时先送偶周期图到无限体积，允许取子列。

## 比较式

给任意非负有限窗 $\lambda$，记
$$
 T=\sum_i\lambda_i T_i,\quad
 D=\sum_i\lambda_i(Y_i^2-q_i/N),\quad
 V=\sum_i\lambda_iY_iY'_i,\quad
 Q=(D+D')/2+V .
$$
撇号表示独立抽样的另一份路径和余图。对 $s>0$ 有
$$
 \boxed{\quad
 B(w,w)B(u,u)\, E_{ww}e^{-sT}\, E_{uu}e^{-sT}
       \le B(w,u)^2\, \big(E_{wu,wu}e^{4NsQ}\big)^{1/2}
                        E_{wu}e^{-2sT}.
 \quad}                                                             \tag{1}
$$

对实横场 $h$，先在原图作
$$
        B_h(a,b)=\tfrac12\langle z_o^2\bar z_a\bar z_b e^{h\cdot Y}\rangle.
$$
此处仍按零场配分归一。由[两种独立荷源的稳定逼近 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)，在正荷 $o$ 求两次导后令正荷为零，得到负荷方向的稳定二次式。代入两窗的非负线性组合，其二元判别式给
$$
                    B_h(w,w)B_h(u,u)\le B_h(w,u)^2 .
$$
系数非负还可由下式直接看出。按[实际时间密度](../traceaxis/active.md#普通链的绝对时间)读完两臂，
$$
                 B_h(a,b)= B(a,b)\,E_{ab}e^{h\cdot Y}.
$$
确实，先展成横色腿，$Y$ 与 $z,\bar z$ 不能相接，指定双臂读完以后所有横色腿均在余图上。两种相接方案通过互换根标号等权。有限图指数级数绝对收敛。

取独立 $h_i\sim\mathcal N(0,2Ns\lambda_i)$，对判别式两边乘 $\exp(-2s\sum_i\lambda_i)$ 后平均。两副本上的场因子恰为
$$
                        e^{-s(T+T')+2NsQ}.
$$
给定两份路径，余图零场使 $Q$ 的条件均值为零。左边用条件 Jensen，右边对两项指数用 Cauchy 即得 (1)。

## 多层环窗

下面只假定
$$
 \begin{gathered}
     G(o,w)=G(o,u)=1,\qquad B(w,u)\ge c_0>0,\\
     G(i,w)+G(i,u)\le C_0\qquad (|i|\le 2L).
 \end{gathered}                                                      \tag{2}
$$
$|\cdot|$ 表示欧氏长度。选光滑非负 $\phi$ 支在 $1<|x|<2$，令 $\ell_j=2^{-j}L$，$j=1,\ldots,K$，$\ell_K\ge1$。置
$$
        \lambda_i=\frac{d_L}K\sum_{j=1}^K
                             \ell_j^{-2}\phi(i/\ell_j),
                         \qquad 0< d_L\le C_0 .
$$
则对每一固定实数 $t$，
$$
       \boxed{\qquad
                E_{wu,wu}e^{tQ}=1+o(1)\qquad (K\to\infty).
              \qquad}                                               \tag{3}
$$
下文只需 $K$ 沿任意指定整数 $m=m(t)$ 的倍数趋远，证明同时说明任意 $K$ 都可。各界在 (2) 下对 $L,w,u$ 一致。红外界给
$$
    G(i,j)\le \frac C{1+|i-j|},\qquad
    \mathcal B(\lambda)=\sum_{i,j}
            \frac{\lambda_i\lambda_j}{(1+|i-j|)^2}\le C/K .         \tag{4}
$$
同层或相邻层在去掉 $1/K^2$ 后各付常数，间隔更大时付小半径除以大半径，故可求和。

### 两个二阶界

在余图上按旋转不变性，$\langle Y_iY_j\rangle_q=G^q(i,j)/2$，而
$\langle (Y_i^2-q_i/N)(Y_j^2-q_j/N)\rangle_q$ 是 $\langle z_i^2\bar z_j^2\rangle_q$ 的固定正倍数。这里余图所有外腿均含半径。若 $|j|\ge|i|$，对 $d=1,2$ 有
$$
  0\le 2B(w,u)\,E_{wu}\langle z_i^d\bar z_j^d\rangle_q
     \le\langle z_o^2\bar z_w\bar z_u z_i^d\bar z_j^d\rangle
     \le C(1+|i-j|)^{-d}.                                           \tag{5}
$$
第一上界只放开四枚特殊标号必须内部相接的限制。平面展开所有合法配对均为正。第二上界用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)逐一与真空交换，得到常数乘所有异号配对的 $G$ 乘积和。每个 $-j$ 都接 $+i$ 或 $+o$，其代价由 (4) 及 $|j|\ge |i-j|/2$ 控制。余下各项由 (2) 控制。于是
$$
                  E_{wu}D^2 + E_{wu,wu}V^2\le C/K .                \tag{6}
$$
第二项用了两副本独立，故 $Q$ 依概率趋零。

### 固定一组相邻环

将上面 $K$ 个环中的连续 $m$ 个取出，只在这组内平均，分母改成 $m$。仍用 $\lambda,D,V,Q$ 表示所得各量，令 $\ell$ 为组内最大半径。证明存在 $c>0$ 与 $m$ 和组的位置无关，使
$$
                E_{wu,wu} e^{c\sqrt m |Q|}\le C_m .                \tag{7}
$$
常数 $C_m$ 可以依赖 $m$，但对 $L,\ell,w,u$ 一致。

先看未插路径的原始真空。写
$$
       A=\sum_i\lambda_i\operatorname{Re}z_i^2,\qquad
       U=\sum_i\lambda_i X_i X'_i .
$$
真空下对 $p\ge1$ 有
$$
                   \|A\|_p+\|U\|_p\le C p/\sqrt m .               \tag{8}
$$
第一项用[无迹二次场指数矩 (1)](../../large-charge/tensorpressure.md)及 (4)。第二项对两副本各用一次[有符号高斯支配 (2)](../../continuity/ergodic.md#一任何平移不变态的高斯支配)。这里不变投影为零，由红外界和空间平均即得。令 $P=\beta_*^{-1}(-\Delta)^{-1}$ 限于窗支撑，$\Lambda=\operatorname{diag}\lambda$，则
$$
   E e^{tU}\le E \exp\big(t^2 X^{\mathsf T}\Lambda P\Lambda X/2\big)
       \le\det\big(I-t^2(P^{1/2}\Lambda P^{1/2})^2\big)^{-1/2}.
$$
第二个上界先用辅助标准高斯线性化该平方，再用一次支配。矩阵 $P^{1/2}\Lambda P^{1/2}$ 的平方迹至多 $C\mathcal B(\lambda)\le C/m$，故 $|t|\le c\sqrt m$ 时右边有统一常数界，得 (8)。

现在把余图换回原图。给定路径后
$$
     Y_i^2-q_i/N=N^{-1}\sum_{a=1}^N\big(Y_i^2-(s_i^a)^2\big)
$$
其中 $s_i^a$ 是含半径的余图色。对所有位置用同一个 $a$，先加权求和再用凸性，非零差的条件分布都等于余图的 $\sum_i\lambda_i\operatorname{Re} z_i^2$。对于 $V$，两副本各自整体旋转可将 $Y$ 换成 $X$。令 $S=z_o^2\bar z_w\bar z_u$，则对每个偶数 $n\ge2$
$$
 \begin{aligned}
   2B(w,u)\, E_{wu}D^n&\le \langle S A^n\rangle ,\\
   4B(w,u)^2\, E_{wu,wu} V^n&\le \langle S S' U^n\rangle .
 \end{aligned}                                                       \tag{9}
$$
确实 $\operatorname{Re}z_i^2=(z_i^2+\bar z_i^2)/2$ 与 $X_i=(z_i+\bar z_i)/2$ 的展开系数全为正。和 (5) 一样只须放开接合限制。

以下说明 (9) 右侧至多 $C_m(Cn/\sqrt m)^n$，其中底数内的 $C$ **与 $m$ 无关**。按位置和正负号展开，对每份原图只抽出 $S$ 的四枚特殊标号。每次指定一枚尚未抽出的特殊标号，按[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)与真空交换，抽它及一枚异号伙伴，付该对的 $G$。若指定的是负号就整体换号后使用。每次代价至多 $C^n$，次数至多八次，每次伙伴选择至多 $2n+4$，故总损失仍为 $C^n$。按伙伴的编号和已碰到的因子的符号分组。剩下未碰到的因子可放开符号选择重新求和，因为每个平面单项式的期望均非负。它们在真空上还原成 $A^{n-d}$ 或 $U^{n-d}$，其中 $d\le8$ 是碰到的因子数。

具体计每枚特殊标号的代价，记 $\xi_o=\ell^{-1/2}$，$\xi_w=\xi_u=\ell^{1/2}$。特殊标号 $a,b$ 若彼此相接，必是根接窗，$G(a,b)=1=\xi_a\xi_b$。在窗支撑内，
$$
        G(a,i)\le C_m\xi_a/\sqrt\ell,\qquad
              \lambda_i\le C_m/\ell^2,\qquad
                        \sum_i\lambda_i\le C_m\ell .
$$
每个被碰到的因子有两个标号。两枚都被抽出时，按位置求和付
$\sum_i\lambda_i G(a,i)G(b,i)\le C_m\xi_a\xi_b$，允许它们位于两个副本。若只抽出一枚，另一枚在所属副本给出
$\sum_i\lambda_i G(a,i)z_i$ 或共轭，真空 $L^{32}$ 范数至多 $C_m\xi_a$。这用有符号高斯支配和 $Q_{2\ell}$ 内格林核双和 $O(\ell^5)$。特殊窗的求和可逐枚独立做，故这些估计包含所有位置和。每份四枚标号的 $\xi$ 乘积为一。对至多八个一次场和剩余幂用 Hölder 和 (8)，所得上界为
$$
          C_m C^n \max_{0\le d\le\min(n,8)}
                      (C n/\sqrt m)^{n-d}
             \le C'_m (C' n/\sqrt m)^n .
$$
至多八个缺失幂只增加前因子。由 (2)、(9) 与偶数阶的指数级数得到 (7)，$D,D',V$ 之间只用 Hölder。

### 放大指数

给定 $t$，选 $m$ 使 $c\sqrt m>2|t|$。将 $K$ 个环分成每组 $m$ 到 $2m$ 个相邻环，$K\ge m$ 即可。原来的 $Q$ 是各组 $Q$ 的凸组合。按组用 Jensen 和 (7) 得
$$
                  E_{wu,wu} e^{2|t||Q|}
                         \le \max_{m\le j\le2m} C_j .
$$
先固定 $m$ 再放大 $K$，结合 (6) 即得 (3)。该步骤只在固定长度的一组内允许前因子依赖环带宽度。
