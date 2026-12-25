# 整层热浴在扩散时间内的冻结

**研究推导，待复核。** [符号翻转的结论](glauber.md#三维磁窗)可以一次更新整层。下文允许重抽多个颜色，使用热浴投影之间的交换性即可，不要求转移保持递增函数。

## 协方差的提升

在任意有限体积概率空间中，令 $D_k$ 为 $L^2$ 上的正自伴压缩，$\mathcal L=\sum_k D_k$，$P_t=e^{-t\mathcal L}$。指标 $k$ 组成最大度数为 $d$ 的图，非相邻的 $D_k,D_l$ 彼此交换。给定一个可测资料 $\mathcal A$，$D_k$ 与所有有界 $\mathcal A$ 可测函数的乘法交换。取二阶可积读数 $M_i$，每个 $i$ 属于一层 $k(i)$，要求
$$
                    D_k M_i=0\qquad(k\ne k(i)).
$$
对确定性实表 $a$ 和有界随机测试 $w$，写
$$
        [a]=\max_{k\sim l}|a_k-a_l|,\qquad
        M(w)=\sum_i w_i M_i,\qquad (aw)_i=a_{k(i)}w_i .
$$
若 $w$ 是 $\mathcal A$ 可测的，则 $\mathcal L M(aw)=\sum_k a_k D_k M(w)$。取确定性 $v$，$F=M(v)$，对 $0<T<\infty$ 令
$$
       U=\int_0^T P_t F\,dt,\qquad H=\sum_k a_k D_k U .
$$
于是
$$
 \begin{aligned}
      \langle H,M(w)\rangle
               &=\langle (I-P_T)F,M(aw)\rangle ,\\
      \|H\|_2^2
               &\le \|F\|_2\|M(a^2 v)\|_2
                    +\left(\|a\|_\infty^2+d [a]^2 T/2\right)\|F\|_2^2 .
 \end{aligned}                                                       \tag{1}
$$
第一式由自伴性即得。第二式用
$$
      \|H\|_2^2
           =\sum_k a_k^2 \langle D_k U,\mathcal L U\rangle
                -\sum_{k<l}(a_k-a_l)^2\langle D_k U,D_l U\rangle .
$$
两个正自伴算子交换时，乘积仍然非负。对邻接项用平方和及 $D_k^2\le D_k$，故末和连负号至多 $d[a]^2\langle U,\mathcal L U\rangle/2$。将首和中的 $\mathcal L U$ 换成 $F-P_T F$，用对应于 $F$ 的单层公式得
$$
   \sum_k a_k^2\langle D_k U,F\rangle
                       =\langle(I-P_T) F,M(a^2 v)\rangle .
$$
对应于 $P_T F$ 的部分以 Cauchy 上控绝对值，至多
$\|a\|_\infty^2\sqrt{\langle U,\mathcal L U\rangle\langle P_T F,\mathcal L P_T F\rangle}$。两因子在根号内分别至多 $T\|F\|_2^2$ 与 $\|F\|_2^2/T$，用谱乘子即得 (1)。

## 条件整层更新

用[单点更新](glauber.md#三维磁窗)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 与可积牛顿纪录。取正交的固定实轴 $X,Z$，
$$
         M_i=\frac{\sqrt2\,s_i^X}{R^3\sqrt{g_R}},
            \qquad F=M(v),\qquad v_i=v(i/R),
                         \qquad v\in C_c^\infty(\mathbb R^3).
$$
在偶周期图上按第一坐标把全图分为整层，令 $\mathcal A$ 为全部 $(s_i^Z)^2$，令
$$
       D_k=I-\mathbb E[\,\cdot\,\mid
                    \mathcal A,\ (s_j)_{j_1\ne k}].
$$
故 $\mathcal L$ 的负号给每层速率一的热浴生成元，一次重抽该层全部自旋，保留本层的 $Z$ 轴平方。也可将 $\mathcal A$ 增加任意逐点资料，例如给出完整的 $Z$ 坐标，或只留下 $X$ 的符号未给。非相邻两层给定其它点及 $\mathcal A$ 后条件独立，因逐点资料只改变单点先验，图中两层间没有边。故相应的两个热浴投影乘积是同时对两层作热浴，次序可交换。其余假设均直接成立。

对每个固定 $C<\infty$，先取热力学上极限再取格距上极限，有
$$
             \boxed{\quad
                 \langle F,(I-P_{C R^2})F\rangle\longrightarrow0 .
                   \quad}                                            \tag{2}
$$
事实上取一维光滑紧支 $a$，在 $v$ 支撑第一坐标投影的邻域令 $a(t)=t$，在各层取 $a_k=a(k/R)$，则 $[a]=O(1/R)$。由磁窗二阶界，(1) 中 $T=C R^2$ 时 $\|H\|_2$ 有界。按[一次导数公式](../plateau/derivative.md#条件核与系数)，可取 $\mathcal A$ 可测的测试 $w$，使 $\|M(w)\|_2+\|M(aw)-F\|_2$ 按该页次序趋零，各个有限图的测试有界。故 (1) 第一式两边直接给 (2)。

同样可以只保留部分层，将未保留层上的全部自旋先积分。按周期次序，相邻两保留层间的带只给这两层间的作用，故在保留层间的循环图上仍有非相邻投影的交换性。此时需要在保留层上另行验证 (1) 所用的两项磁近似和乘子相邻差估计。
