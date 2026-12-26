# 两组振幅上的首达系数与最优线性系数

**研究推导，待复核。** 在[镜面单窗判据](../onset/gap.md#有限图上需要哪一项)中，可把两个相同的最佳系数分别换成互补振幅上的**不同系数**。一份来自任意多点同时吸收的裸前缀，另一份在条件图上作最优线性预测。两份的矩阵加权均值相等，而且给定整组分隔点的振幅后仍相等。以下只用有限图。这个等式没有给所需的协方差定号。

## 一张无场图和两个系数

有限零场铁磁单位球面图，整数 $N\ge3$。$S$ 为非空观测集，$D$ 为其补，取支在 $D$ 的两根实窗 $f,g$，允许有符号。记 $V$ 为单实轴二点的两倍，$\mu$ 为[普通桥](../traceaxis/active.md#普通链的绝对时间)。两端组合按双线性延拓。令
$$
       H(f,g)=\int \mathbf1_{\{\gamma\text{ 访问 } S\}}d\mu_{fg},
       \qquad
       b_f=V_{SS}^{-1}V_{Sf},\qquad L(f,g)=b_f^\top V_{SS}b_g .
$$

与[首越染色](color.md)相同，给定第一组 $A$ 的平方振幅 $a$，第二组 $B$ 的平方振幅为 $1-a$，两块都有正维数。两条件图都用同样的二点单位，外腿含实际半径。记 $V_B$ 为第二块的二点，$K_A$ 为第一块普通桥在访问 $S$ 之前就终止于 $D$ 的核，即在原振幅和完整真空下只取从未访问 $S$ 的桥。置
$$
 \begin{aligned}
      u_f&=\tfrac12 J_{SD}K_A f,\\
      C&=(V_B)_{SS},\qquad  p_f=C^{-1}(V_B)_{Sf}.
 \end{aligned}
$$
$J$ 是原图边强，不再乘半径。$u_f(y)$ 正是第一次到达 $S$ 落在 $y$ 的质量，已算入步，未读 $y$ 处任何停留。故只要 $f\ge0$，$u_f$ 逐项非负。$p_f$ 是在 $B$ 条件图中的最优线性预测，未在系数上加符号限制。各振幅几乎处处严格位于零一之间，故 $C$ 正定。记 $|x|_C^2=x^\top Cx$。$u_f$ 有界，因为 $K_A$ 逐项受该块二点上控，而 $|p_f|_C^2\le V_B(f,f)$ 有界。

## 实际首达和条件均值

取任意一个与 $f$ 同侧的允许前缀区域 $U\subset D$，即从 $f$ 的支撑出发，在首次进入 $S$ 前只能走到 $U$ 内。令 $\mathcal F$ 为 $U$ 外的任意振幅子表生成的资料。则
$$
   \boxed{\quad
     H(f,g)=\mathbb E[u_f^\top C p_g],
     \qquad
     \mathbb E[C u_f\mid\mathcal F]
                 =\mathbb E[C p_f\mid\mathcal F].
   \quad}                                                            \tag{1}
$$
第一式的一对真端上，在第一次进入 $S$ 时把路切开，用第一组读裸前缀，用第二组读从到达点继续的路。按[两块卷积 (1)、(2)](../traceaxis/color.md#一份公共的底层测度)的证明，先将两部分接入完整时间表再在末图抽第一组振幅 $r$。若整条桥在第二组，则原振幅为 $r$，若前缀在第一组、余段在第二组，则原振幅为 $r+T^-$，其中 $T^-$ 为首达以前的实际时间。两者在 $U$ 外完全相同。于是给 $H$ 的表示式中两种分配同乘任意有界的 $\mathcal F$ 测试，仍然相等。第二个窗改成 $S$ 上一枚点时，整路必到达 $S$，故得第二式。这里没有用任意子表上的条件协方差代替 $C$。

特别 $\mathbb E C=V_{SS}$，且 $\mathbb E C u_f=\mathbb E C p_f=V_{Sf}$。因此
$$
          \boxed{\quad H(f,g)-L(f,g)
            =\mathbb E[(u_f-b_f)^\top C(p_g-b_g)].\quad}           \tag{2}
$$
$g$ 的支撑不要求在 $U$ 中。右边交换 $f,g$ 仍相等，即使两块维数不同。

## 给定观测点振幅的投影

令 $\mathcal F$ 只读 $S$ 上的振幅，或包含这些振幅且用两根窗共同允许的 $U$。写
$$
       C_0=\mathbb E[C\mid\mathcal F],\qquad
       b_f^0=C_0^{-1}\mathbb E[C p_f\mid\mathcal F].
$$
由 (1)，在内积 $\mathbb E x^\top C y$ 下，$u_f,p_f$ 向所有 $\mathcal F$ 可测系数的正交投影都是 $b_f^0$。具体可先用有界可测系数，极小值由逐样本配方得到，且 $\mathbb E|b_f^0|_C^2\le\mathbb E|p_f|_C^2$。有
$$
      H(f,f)-L(f,f)
          =\mathbb E |b_f^0-b_f|_C^2
                  +\mathbb E[(u_f-b_f^0)^\top C(p_f-b_f^0)] .       \tag{3}
$$
故要证 $H(f,f)\le L(f,f)$，只把最后的混合项定为非正通常还不够。还需它的负部支付振幅可见的那份预测收益。

若 $B$ 只有一根实轴且 $\mathcal F$ 正好给出 $S$ 上的振幅，$b_f^0$ 是在该轴的边界符号上回归的系数。具体地，用 $X_i=\sqrt2\,s_i^B$，则
$$
       C_0=\mathbb E[X_S X_S^\top\mid\mathcal F],\qquad
       C_0 b_f^0=\mathbb E[X_S X_f\mid\mathcal F].
$$
这里保留了 $X_i$ 的实际长度，改用符号时各系数要乘该长度。

## 互为镜像的两个非负窗

设图为两半沿 $S$ 粘合，$\theta$ 为反射，$f\ge0$ 支在一侧内点，$w=f+\theta f$。记 $H=H(f,f),B_*=V(f,\theta f),L=L(f,f)$。跨面桥必到达 $S$，故在 (2) 取 $w,w$ 得
$$
     \frac{H+B_*-2L}{2}
          =\mathbb E\left[
                (u_w/2-b_f)^\top C(p_w/2-b_f)\right].
                                                                    \tag{4}
$$
相反，用 $f-\theta f$ 有
$$
     \frac{H-B_*}{2}
          =\mathbb E\left[
             \tfrac14(u_f-u_{\theta f})^\top C(p_f-p_{\theta f})
                \right]\le0 .
$$
不等号来自[实场比较 (6)](../../continuity/real-wick.md#反射图和二阶球谐)。后一式里两组振幅上的差都有符号。前一式若能按同样方向上控，便给出[镜面单窗比较 (3)](../onset/gap.md#结论)。若只求沿定标成立，可保留 $o(B_*)$。这里没有把反射奇组合的符号推给偶组合。
