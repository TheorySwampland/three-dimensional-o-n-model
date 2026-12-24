# 三、四分量时磁振幅无条件满足双对数幂上界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先取热力学极限。用[逐级慢变时的速度](logarithm.md)的 $z,g_R,b_R,a_j=2^jg_{2^j}$，以及[递减列](../arrival/radial.md#结论) $M_j$。本页没有慢变、W 或指数假设。

## 结论

固定任意 $\rho_1>1$，记 $R_j=2^j$。存在 $C_1<\infty$，使得
$$
       \boxed{\qquad
       \#\left\{0\le j\le J:
              \max_{1\le l\le R_j}(l/R_j)^{\rho_1}b_l>C_1 b_{R_j}\right\}
          \lesssim 1+\log(M_0/M_J) .
              \qquad}                                               \tag{1}
$$
因此有固定 $\epsilon>0$ 使
$$
       \boxed{\qquad
          R g_R+R^{-2}\sum_{x\in Q_R}\langle z_0\bar z_x\rangle
                             \lesssim (\log\log R)^{-\epsilon}
                         \qquad(R\ge16).
                   \qquad}                                         \tag{2}
$$
分量数的限制只来自[逐项积的跨段比较 (3)](../reconnect/product.md#任意两尺度的二荷下界)。对任一更大的固定有限分量数，只要有同样的比较，以下证明不变。可以把该式中 $g_s/g_r$ 的幂二放宽成任一固定小于三且大于一的幂，以下写幂二。

## 从普通磁振幅到宽纪录

取 $2<\rho_0<3$。置
$$
   d_i=\log(M_i/M_{i+1}),\qquad L(i,j)=\sum_{k=i}^{j-1}d_k .
$$
这些数非负，$d_i$ 一致有界。以下反复使用一维计数事实。给 $f_i\ge0$，固定 $\delta>0$，$0\le j\le J$ 中存在 $i<j$ 满足 $\sum_{k=i}^{j-1} f_k>\delta(j-i)$ 的 $j$ 的数目至多 $\delta^{-1}\sum_{k<J} f_k$。从最右的这种 $j$ 开始，每次删去全部 $(i,j]$，保留下来的区间不交即可。

先固定 $\delta_0>0$ 足够小，使 $2\delta_0<(\rho_0-2)\log2$。取 $j$ 满足
$$
            d_j\le t_0,\qquad
            L(i,j)\le\delta_0(j-i)\quad(0\le i<j).                 \tag{3}
$$
$t_0>0$ 固定充分小。在 $0\le j\le J$ 的例外数至多 $C(1+L(0,J))$，$d_J$ 可单独计一次。[轴值与盒和](../arrival/radial.md#结论)给 $a_j\asymp M_j$、$X_{R_j}\lesssim R_j^2M_j$。

取 $i\le j$ 为 $2^{\rho_0 i} b_{R_i}$ 的历史最大值处。由[角流下界](../twoplane/current.md#结论)，$j\to\infty$ 时 $i\to\infty$。按轴向不增性，$i$ 自身是参数 $\rho_0$、常数 $2^{\rho_0}$ 的宽纪录。由[任意两尺度下界](../reconnect/product.md#任意两尺度的二荷下界)及 $a_i\lesssim M_i$，
$$
   \frac{2^{\rho_0 i}b_{R_i}}{2^{\rho_0 j}b_{R_j}}
       \lesssim 2^{-(\rho_0-2)(j-i)}(a_i/a_j)^2
       \lesssim 2^{-(\rho_0-2)(j-i)}e^{2L(i,j)}\lesssim1 .
$$
对非二进内距再用一次轴向单调。因此全部充分大的 (3) 点均为同一常数 $C_0$ 的宽纪录。可先为所有小于某个门槛的 $t_0$ 固定 $C_0$。

## 从宽纪录到任意指定的纪录

只须证明 $1<\rho_1<3/2$。取 $1<\gamma<\rho_1$。固定整数 $k$ 足够大，使 $2^{-k}/\sqrt2>2^{-k\gamma}$。再缩小 $t_0$，则对每个充分大的 (3) 点，
$$
                        b_{R_{j+k}}\ge2^{-k\gamma} b_{R_j}.          \tag{4}
$$
确实若失败，取 $d_j\to0$ 的失败列。由[单步下降趋零时的极限](../arrival/radial.md#单步下降趋零时的极限)，有普通磁牛顿核和磁场 Wick 四点。使用刚证的宽纪录和[分离张量链 (3)](../tensor/apply.md#结论)，相应比值下极限至少为 $2^{-k}/\sqrt2$。这里只用该尺度的 Wick 性，见[所用 Wick 条件的范围](tower.md#所用-wick-条件的范围)。这一步不要求 $j+k$ 满足 (3)。

令 $E$ 由所有违反 (3) 的位置和所需的固定初段组成。对于 $j\notin E$ 以及任意 $i<j$，
$$
       \log_2(b_{R_i}/b_{R_j})
           \le\gamma(j-i)+C_2(1+\#(E\cap[i,j))) .                 \tag{5}
$$
为证此，从 $i$ 向右走。当前位置属于 $E$ 时直接走到下一处不属于 $E$ 的位置，最晚是 $j$。此段长 $l\ge1$，用右端的宽纪录，代价至多 $\rho_0 l+\log_2 C_0$，整段只用到 $l$ 枚不同的例外点。当前位置不属于 $E$ 时用 (4) 向右走 $k$ 步，余程不足 $k$ 步时用轴向单调以同一代价走到 $j$。完整步的单位代价至多 $\gamma$，不足 $k$ 步的尾项只有一次。这证明了 (5)。

将开头的计数事实用在 $f=\mathbf1_E$ 上，取 $\delta=(\rho_1-\gamma)/C_2$。除 $O(1+L(0,J))$ 个 $j$ 外，对全部 $0\le i<j$ 有 $b_{R_i}\lesssim2^{\rho_1(j-i)} b_{R_j}$。补入非二进半径即得 (1)。

## 推出普通磁振幅上界

固定 $1<\rho_1<3/2$，用 (1) 选择合格常数。由[四荷接触的步数限制 (6)](../reconnect/gap.md#按缺少二荷纪录的次数计费)得到
$$
              \log\log(3+J)\lesssim1+L(0,J).
$$
所以 $M_J\lesssim(\log(3+J))^{-\epsilon}$。由 $a_J\lesssim M_J$ 及 $X_{R_J}\lesssim R_J^2 M_J$，再用邻近二进半径即得 (2)。
