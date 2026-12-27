# 匹配报告的精度依赖

**研究推导，待复核。** [同协方差似然幂](renyi.md)的精度范围可改到 $p-1\asymp 1/T$。先在[薄层 Wick 平方和](../fock/layer.md)里保留最终箭头图的圈数，再于删层精度处对导数估计只读删掉坐标的后验协方差。第二步只用沿法向的正转移及同一格层的行和。

## 结论

取[同协方差似然幂](renyi.md#结论)的全部设置。三维零场最近邻单位球面，固定有限整数 $N\ge3$，先取偶周期磁化率端点的指定热力学极限，普通核满足 $3/2<\rho<2$ 的上界。$U$ 包含盒内全部颜色的 $\sqrt{2/(R^3g_R)}\,s_i$，$A=\pi(UU^{\mathsf T})$。可给定距盒至少 $bR$ 的真面及外半空间，写 $b_0=b^{-\rho}$，不预给时 $b_0=0$。

对有限步自适应报告，总精度至多 $TI$，$T\ge1$。记真实律为 $P$，把信号换成独立 $\mathcal N(0,A)$ 的报告律为 $Q^0$，两者均包括相同的预给资料。则无需 W，有
$$
    \boxed{\qquad
      \log\int(dP/dQ^0)^{1+\sigma}dQ^0
               \le C\sigma (T^{1+\rho}+T b_0),
                  \qquad 0\le\sigma\le c/T .
          \qquad}                                                  \tag{1}
$$
此处参考是无条件同协方差高斯信号。有预给真面时并未把真面预测加进参考。允许 $T$ 随格距增大，常数与 $T,b$ 无关。

## 按最终圈数计费

沿用[薄层 (2)–(3)](../fock/layer.md#结论)的 $M_k^*,l$ 和 $Y_t,Q_t$。本节 $b_0$ 对应当前一组薄层与所给真面的间隔。记条件报告密度为 $L_t=d\mathcal L(Y_t\mid\mathcal H)/dQ_t$。则
$$
 \boxed{\quad
    \mathbb E\int L_t^2\,dQ_t
        \le\frac{\exp(Ct l b_0+C t^3 l^{\,7-3\rho})}{1-Ct l},
                   \qquad Ct l<1 .
       \quad}                                                       \tag{2}
$$
独立的无条件版本取 $b_0=0$。

确实按[内部收缩证明中的逆向计数](contraction.md#只剩长度至少三的圈)，从改箭后的图只需标记每个原二圈的保留箭，即可恢复原图，至多 $2^k$ 重。标记只付这个因子，不用原二圈数控制最终圈数。考察有 $r$ 个根、$j$ 个长度至少三的有向圈的最终图。固定圈长的有序列表 $a_1,\ldots,a_j$，$a=\sum a_i$。按各圈的次序选标号，每圈再除以长度，其余非根各有至多 $k$ 个目标。对所有圈长列表求和，除去圈的排列，所得图数至多
$$
    \sum_{a_1,\ldots,a_j\ge3,\ a\le k-r}
         \binom{k}{r}\frac{(k-r)!}{(k-r-a)!}\,
              \frac{k^{k-r-a}}{j!\prod_{i=1}^j a_i}
                     \le \frac{C^k k!}{r!j!}.
$$
末步用 $k^s/s!\le e^k$ 及有序分拆数的指数界。$j=0$ 用空表。圈可带任意多棵入树。

[薄层的逐圈行和](../fock/layer.md#每个非根标号保留薄层幂)给每个长度 $a_i$ 的圈 $C^{a_i}l^{a_i+4-3\rho}$，其余每个非根付 $Cl$，根付 $Cl b_0$。所以
$$
          M_k^*\le C^k k!
             \sum_{r+3j\le k}
             \frac{(l b_0)^r l^{k-r}l^{(4-3\rho)j}}{r!j!}.
$$
乘 $t^k/k!$ 按 $r,j,k-r-3j$ 求和，用[匹配 Hermite 展开](../fock/layer.md#hermite-展开与熵)得 (2)。新的收敛半径中，三圈费用只影响指数里的常数。

## 删层的线性预测

在[分组删层](renyi.md#留有间隔的各组)中取
$$
        T\le t\le2T,\quad l=c_1/T,\quad
        s=\lfloor lR\rfloor,\quad 0<\delta<1/4 .
$$
每 $s$ 个法向格层删一段连续的 $a=\lceil\delta s\rceil$ 层，周期作均匀平移，按原盒裁短。若 $\delta s<2$ 则不删。$c_1$ 取到使法向盒长远大于 $s$。记 $D$ 为删掉坐标的正交投影，
$$
        B=A^{1/2}(I+t A^{1/2}(I-D)A^{1/2})^{-1}A^{1/2}.
$$
这是对匹配高斯信号只报告保留位置时的后验协方差。则
$$
                      \|D B D\|_{\rm op}\lesssim 1/T .              \tag{3}
$$

先看一个固定法向平移。把 $U$ 在第 $m$ 层的列写为 $U_m$，保留整个切向截面。沿法向取全格扩展。$C_j=\mathbb E U_{m+j} U_m^{\mathsf T}$ 满足 $C_{-j}=C_j$。由[反射及正转移](../../continuity/prediction.md#结论)，$C_j$ 对 $j\ge0$ 是一份支在 $[0,1]$ 的正矩阵测度的 $j$ 次矩。故 $C_j$ 在半正定序下不增且凸，$\|C_0\|\lesssim1/R$，最后一项只用 $\rho<2$ 的切向行和。对任意有限支撑列 $w_m$，
$$
    \operatorname{Var}\sum_m w_m^{\mathsf T}(U_{m+a}-U_m)
                   \le C(a/R)\sum_m\|w_m\|^2 .                    \tag{4}
$$
事实上差的块协方差为 $2C_j-C_{j+a}-C_{|j-a|}$。在 $|j|<a$ 直接用算子范数。在 $j\ge a$ 它是负半定，负号后的块之和至多 $a C_0$，按矩表示逐个积分几何级数即可。对每个负块的双线性型用两个自配的算术平均，再同时对层号及间距求和，得 (4)。此处只用二点，换成匹配高斯不变。

每段删层可整体移 $a$ 格到相邻的保留带，裁短处选择在原盒内的一侧，因 $s\ge 2/\delta$ 而 $2a\le s$。同方向移动没有重叠，两种方向合用重数至多二。对支在删层的任意测试，分别把两组系数移到已报告处，读相应的报告除以 $\sqrt t$。信号误差按 (4) 至多付 $Ca/R$ 倍平方和，噪声至多付 $2/t$ 倍平方和。最优线性预测给出 (3)。

## 回填

令 $p=1+\sigma$，记 $f(\Theta)$ 为精度矩阵 $\Theta$ 下的对数幂积分，$F(t)=f(tI)$。对固定平移，按[保留各组时的参考比较](renyi.md#留有间隔的各组)用 (2) 逐组给定前方的真面。组数为 $O(1/l)$，故可用 $\sigma\le c/T$。和该处一样，整体参考与各组参考之积的换测度费用至多 $C\sigma T^2 l^{3-2\rho}$。得到
$$
 \begin{aligned}
    f(t(I-D))
      &\le C\sigma\left(l^{-1}+T(\delta l)^{-\rho}
                      +T b_0+T^3l^{6-3\rho}+T^2l^{3-2\rho}\right)\\
      &\le C'\sigma\left(T^{1+\rho}\delta^{-\rho}+T b_0\right).
 \end{aligned}                                                       \tag{5}
$$
末行用 $3\rho-3\le1+\rho$ 及 $2\rho-1\le1+\rho$。取整后不删的情况仍用白噪声比较，因 $R\lesssim T/\delta$ 以及 $\operatorname{tr}A\lesssim R^\rho$ 即得末行。

在[热流导数 (6)](renyi.md#转成热流)中取 $\Theta_0=t(I-D)$，沿 $D$ 回填。该处倒推系数就是 (3) 左侧，因两个 $M^{\mathsf T}M$ 和 $MM^{\mathsf T}$ 有同一算子范数。因此从 $u=t$ 倒推到 $u=0$ 只付固定倍数，得到
$$
      F(t)-f(t(I-D))\le C T\,\partial_D f(tI).
$$
按平移平均，终点方向导数的平均至多 $2\delta F'(t)$。再从 $t$ 向右走 $h\le T$ 用同一导数式，得 $F'(t)\le C h^{-1}F(t+h)$。这次取 $\delta=c_2 h/T$ 即可使 $F(t+h)$ 的系数至多 $1/2$。依次用 $h_j=T/(2j^2)$，第 $j$ 步的 (5) 只多 $O(j^{2\rho})$，按几何权可和。得到 (1)，自适应情形仍用[完整报告的模拟](../posterior/prediction.md#一个强观测可以模拟整个试验)。
