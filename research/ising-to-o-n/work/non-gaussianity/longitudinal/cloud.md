# 纵源接出的全部开链与不接源的闭圈

**研究推导，待复核。** 本页把[横轴平方的方差问题 (4)](variance.md#一个有限图判据)化为同一张图上的开链总时间与闭圈二访的比较。所得两项均为正。在联合磁链可用的二荷快增长尺度，W 使前一项的方差恰按独立开链的量级增长，后一项保持原值。

## 含场的试验

固定有限铁磁图，$N\ge3$，各点平方半径 $q_i>0$，每个坐标均已乘实际半径。实坐标记为 $X,Y,Z$，本节不乘 $\sqrt2$。给定实非负 $h$ 加场 $\sqrt2 X_h$，磁母函数为 $P$。以
$$
   P^{-1}\sum_{k\ge0}\frac{1}{2^k k!}\,d\Pi_k^q
$$
抽取 $k$ 条编号普通链。这里 $\Pi_k^q$ 为[绝对时间公式 (4)](../traceaxis/active.md#普通链的绝对时间)，每条两端均按 $h$ 混合，单条质量为 $2\langle X_h^2\rangle_{q,0}$，多条依次读，每读完一条就扣去其全部时间，仍用零场，不另归一。确实磁指数展开到 $2k$，全部配对等权，$(2k-1)!!/(2k)!=1/(2^k k!)$。

记 $L=\sum_{\gamma}T^\gamma$，$p=q-L$。给定这批链后在 $p$ 上取**零场**球面图。由实色配对，除 $X$ 以外的全体坐标在原有场律下的联合分布，等于这一余图混合的相应边缘分布。因为任一纵源端只能配到另一纵源端。多项式的结论按紧支确定性即给分布。

令 $K_p(i,j)=\langle (Y_i+\mathrm i Z_i)^2(Y_j-\mathrm i Z_j)^2\rangle_{p,0}$，实表 $w$ 任意。写
$$
       A=\sum_i w_i Y_i^2,\qquad B=\sum_i w_i Z_i^2,\qquad
       k(w)=\mathbb E\sum_{ij}w_i K_p(i,j)w_j .
$$
用下标 $h$ 表原磁场期望。则
$$
 \boxed{\begin{aligned}
 \operatorname{Var}_h(A-B)&=\tfrac12 k(w),\\
 \operatorname{Cov}_h(A,B)&=\frac1{N^2}\operatorname{Var}(wL)
                                  -\frac1{4N}k(w),\\
 \operatorname{Var}_h(A+B)&=\frac4{N^2}\operatorname{Var}(wL)
                                  +\frac{N-2}{2N}k(w).
 \end{aligned}}                                                       \tag{1}
$$
在每张 $p$ 图上，$A,B$ 的条件均值都是 $wp/N$。其差为平面二荷的实部，故差的方差为余图二荷二点的二分之一。零场各轴平方的协方差矩阵在轴号上对角相同、非对角相同且行和为零，故不同轴的协方差为差的方差乘 $-1/(2N)$。代入全协方差公式即得 (1)。

## 闭圈二访的规范

还可在给定外链后抽取 $p$ 图中所有无色闭圈，按[圈份额](../amplitude/sparse.md#给定无色圈的独立染色)在每点给各个接合分配形状一、给余量形状 $N/2$ 的 Dirichlet 份额，乘上 $p_i$。把实际闭圈的时间向量记作 $J_\ell$。余量在每点再独立按以下方法拆成只在该点的零步圈。依次从余下的量中取 $\operatorname{Beta}(1,N/2)$ 比例，每一次独立。于是
$$
              L+\sum_\ell J_\ell=q\quad\text{几乎必然},\qquad
              \boxed{\quad\mathbb E\sum_\ell(wJ_\ell)^2
                           =\frac{N}{4}\,k(w).\quad}                 \tag{2}
$$
确实剩余比例的期望几何下降，各碎片所占比例的平方和期望为 $1/(1+N/2)$，按首个碎片递推即得。给每条闭圈一个独立均匀颜色，若为 $Y$ 记 $+1$，为 $Z$ 记 $-1$，其余记零。圈的这个标量方差为 $2/N$。原余量在 $N$ 个颜色分配上是形状均为 $1/2$ 的 Dirichlet，其颜色差的方差为 $2/[N(1+N/2)]$，与拆成零步圈以后一样，且在不同点条件独立。因此差 $A-B$ 的二阶矩恰是 (2) 左侧的 $2/N$ 倍。只需前两矩相同，无需另用碎片的全分布恒等式。

于是[方差判据 (4)](variance.md#一个有限图判据)取常数一等价于
$$
              \operatorname{Var}\bigg(\sum_\ell wJ_\ell\bigg)
                       \le \mathbb E\sum_\ell(wJ_\ell)^2 .
                                                                    \tag{3}
$$
取任意固定有限常数则等价于 (3) 允许任意固定有限倍。这里右侧只计**同一闭圈**的两枚记号。左侧是给定总占用后的方差，不能直接套用独立 Poisson 圈的等距公式。若 $h=0$，左侧为零。若有外链，左侧也是所有外链的总占时的方差。

## 在 W 下两项的精确费用

按[大纵场的记号](variance.md#两个平方之差和两者之和)和该页 (1) 取共同子列。令 $h_i=t f(i/R)/(R^3\sqrt{g_R})$，$w_i=v(i/R)/m_R$。对任意固定 $t$，
$$
 \boxed{\begin{aligned}
   \lim_R\mathbb E[wL]&=\tfrac12\alpha t^2\int v p_f^2,\qquad
                                  p_f=G*f,\\
   \lim_R\operatorname{Var}(wL)&=\alpha^2 t^2(p_fv,p_fv)_G,\\
   \lim_R\mathbb E\sum_\ell(wJ_\ell)^2&=\tfrac N4(v,v)_K .
 \end{aligned}}                                                       \tag{4}
$$
第一行用 $\mathbb E_h A=wq/N-\mathbb E[wL]/N$ 和[磁张量均值 (3)](variance.md#只需单个颜色平面上的连通式)，余下两行直接代入 (1)、(2)。取 $f$ 的极限磁方差一时，若把外链换成独立的[参考段](../polar/jordan.md#参考段及相互奇异)，条数取独立 $\operatorname{Pois}(t^2/2)$，由一、二阶势核恰好也给 (4) 的前两行。这里没有从两阶等式断言整批真实开链独立。
