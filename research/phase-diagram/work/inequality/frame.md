# 任意图各阶同号荷的两份行列式

研究推导，待复核。取任意有限零场铁磁单位球面图，$N\ge3$，令 $z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2$，$z(p)=\sum_i p_i z_i$。以下的矩阵阶数正好等于所取荷数，不随图的大小变。与[四分量二部图行列式](../center/determinant.md)和[三分量的四元数表示](../interface/quaternion.md)不同，此处不要求二部图，给定矩阵后两组端点独立，且只用同一份半正定矩阵的两次读数。

## 结论

令 $r\ge1$ 为整数。存在随机半正定 Hermite 矩阵 $M_i$，阶数都是 $r$，总和为 $I_r$。写 $M(p)=\sum_i p_i M_i$。对所有实列 $p,q$ 同时有
$$
 \boxed{\qquad
       \frac{\langle z(p)^r \bar z(q)^r\rangle}
                           {\langle |z(\mathbf1)|^{2r}\rangle}
            =\mathbb E_r\det M(p)\det M(q).
        \qquad}                                                     \tag{1}
$$
两边均为多项式，允许延拓 $p,q$，此时 $\bar z(q)=\sum_i q_i \bar z_i$。可用的数域如下，四元数上用 Moore 行列式。

| 矩阵的数域 $\mathbb F$ | $\delta=\dim_{\mathbb R}\mathbb F$ | 适用的 $N$ |
| --- | --- | --- |
| $\mathbb H$ | $4$ | $N\ge3$ |
| $\mathbb C$ | $2$ | $N\ge4$ |
| $\mathbb R$ | $1$ | $N\ge6$ |

每个样本的多项式 $\det M(p)$ 系数非负且总和为一。因而按单项式系数看，(1) 左侧是两份**给定矩阵后独立同律**的端点重数表。给定后在任意集合内的端点总数服从 $r$ 个独立 Bernoulli 之和，参数为 $\sum_{i\in S}M_i$ 的本征值。这里没有假设同一份内的各端点是独立的。

## 完全正协方差的多项式

先限于 $N=2+4/\delta$。取 $n$ 个高斯指标，$A=\sum_\lambda d_\lambda d_\lambda^{\mathsf T}$，每列 $d_\lambda$ 逐项非负，列数有限。沿用[部分置换](chain.md#共同平移和开链)，记
$$
 P(A;p,q)=\sum_{\pi}\alpha^{c(\pi)}
      \prod_{i\to j\in\pi}A_{ij}
      \prod_{i:\deg^-(i)=0}p_i\prod_{i:\deg^+(i)=0}q_i ,
                  \qquad \alpha=1+2/\delta .
$$
取有限测度 $\mu$，它是对 $\lambda$ 求和的 $\mathbb F^n$ 上各中心高斯律。第 $\lambda$ 项各行独立，第 $i$ 行有 $\delta$ 个实坐标，每个方差 $d_{\lambda i}/\delta$。对 $k$ 列 $X=(x_1,\ldots,x_k)$ 定义
$$
 H_X(p)=[t_1\cdots t_k]\det\left(
      \operatorname{diag}(p)+\sum_{l=1}^k t_l x_l x_l^*\right).
$$
则有
$$
 \boxed{\quad
     P(A;p,q)=\sum_{k=0}^n\frac1{k!}
            \int H_X(p)H_X(q)\prod_{l=1}^k d\mu(x_l).
       \quad}                                                       \tag{2}
$$
在 $X$ 列满秩时，令 $U$ 的列为 $\ker X^*$ 的标准正交基，则
$$
            H_X(p)=\det(X^*X)\det(U^*\operatorname{diag}(p)U).
                                                                  \tag{3}
$$
秩不足时 $H_X$ 恒零。于是每个 $k$ 给出 (1) 的形式，$r=n-k$，只要该齐次部分不为零就能归一。

### 行列式的两种展开

实数与复数上用普通行列式。四元数上可按 Hermite 矩阵的全部实本征值之积定义，见 [Moore 行列式](https://ncatlab.org/nlab/files/RetakhWilson-Quasideterminants.pdf#page=39)。这里简述所用公式的推导。把四元数矩阵用每元标准二阶复块表示，Hermite 矩阵的行列式平方就是该复矩阵的行列式。行列式本身是多项式，可由单位阵附近
$$
     \log\det(I+Y)=\sum_{j\ge1}\frac{(-1)^{j-1}}j
                                      \Re\operatorname{tr}Y^j
$$
在 $Y$ 的各次齐次项求得，因为对实参数 $u$，$\det(I+uY)$ 是次数至多为阶数的多项式。对 $Y$ 加一秩一项后复块秩增加至多二，取平方关系即见原行列式关于这项的系数仿射。沿 $X$ 的像及其正交补分块，在 $\det(\operatorname{diag}(p)+tXX^*)$ 取最高的 $t^k$ 项即得 (3)。此处可在 $p>0$ 上对复行列式取正平方根，再按多项式延拓。同法，归一化 $S\succ0$ 时有 $\det(S^{-1/2}Y S^{-1/2})=\det Y/\det S$。实数和复数上都直接成立。

另一个展开是
$$
 \det Y=\sum_{\pi\in\mathfrak S_n}\operatorname{sgn}(\pi)
                 \prod_{\text{圈 }C\text{ 属于 }\pi}
                          \Re\left(\prod_{i\to j\in C}Y_{ij}\right).
                                                                  \tag{4}
$$
沿圈有向次序作乘积，实部与起点无关。确实在 $\det(I+D^{1/2} YD^{1/2})$ 取 $D$ 的全部对角变量乘积的系数。用上式对数展开，实迹允许循环移位，取平方自由项只用简单圈，$1/j$ 消掉选起点的重数。再取指数就是 (4)。该证明也覆盖实数和复数。于是
$$
         H_X(p)=\sum_{|I|=k}
               \left(\prod_{i\notin I} p_i\right)
                    \det (X_I X_I^*),
$$
$X_I$ 取行集 $I$。这也说明了系数非负。一般的 $\det M(p)$ 可将各 $M_i$ 拆成秩一和，同样作列选择。

### 配对证明 (2)

在两份 $H_X$ 中分别选行集 $I,J$。对每份在 (4) 中给置换的每条弧各分配一个不同的列号，$i\to j$ 带入 $X_{il}\overline{X_{jl}}$。确实这是取每列一次的系数，各份都用尽全部 $k$ 列。列号的高斯标签 $\lambda$ 先固定，最后求和。

* 若列号 $l$ 在第一份的弧 $i\to j$ 上，且 $i\ne j$，则另一份的同一列必须也在这两个点之间。否则某个独立的中心变量只出现一次。因此非自环的圈成圈地共用，方向相同或相反，两份置换符号相乘为正。每个共用圈给第二份两种对应，二圈也有两种，因为可交换列号。两份圈乘积的实部相同，反向只取共轭。沿圈的各乘子所用的行列坐标都不同，单位方向相乘仍均匀。故实部平方的期望给 $1/\delta$ 乘各列 $d_{\lambda i}d_{\lambda j}$ 的乘积。对 $\lambda$ 求和后，每个此类圈额外给 $2/\delta$。
* 剩下的每个列号在两份中各用于一个自环，设分别在 $i,j$。它给 $d_{\lambda i}d_{\lambda j}$，若 $i=j$ 则另乘 $1+2/\delta$，由单个高斯行的四阶矩即得。把它们画成从 $j$ 到 $i$ 的弧。所得部分是从 $J$ 剩下的点到 $I$ 剩下的点的双射，故所有开路的两端正好对应 $p,q$ 的未选行。

由第一份各弧分配列号的 $k!$ 消掉外部阶乘。对所得部分置换中长度至少二的圈，可按上面第一种方式得到，也可按第二种得到，圈权是 $1+2/\delta$；一圈本来就是这个权。每个开路的圈因子为一。得到的恰为 (2)。

## 还原单位球面

令 $\mathcal L$ 为带权图 Laplace 矩阵，$A=(2mI+\mathcal L)^{-1}$，为每个物理点放置 $m$ 个重复行列，重复后的矩阵写作 $A^\#$。有非负列分解，例如由 $A^{1/2}$ 的热核积分可见。各列独立、协方差 $A$ 的 $N$ 维高斯 $Y_i$，乘权 $\prod_i(|Y_i|^2/2)^m$ 后归一。密度正比于
$$
             \prod_i |Y_i|^{2m} e^{-m|Y_i|^2}
                 \exp\left(-\frac12\sum_{i\sim j} J_{ij}|Y_i-Y_j|^2\right).
$$
对前两轴构成的荷源作高斯平移，得到
$$
 F_m(p,q):=\mathbb E_m\exp\left(\sum_i
   (p_i(Y_i^1+\mathrm iY_i^2)+q_i(Y_i^1-\mathrm iY_i^2))/\sqrt2\right)
  = e^{p^{\mathsf T}Aq}
       \frac{P(A^\#;(Aq)^\#,(Ap)^\#)}{P(A^\#;0,0)} .
$$
这里两组变量交换不影响值。由独立半径平方的 Gamma 集中与格边权有界，$F_m$ 在复紧集上一致趋于球面荷源配分。前置指数趋于一。对每个固定 $r$，保留右端多项式部分两组各 $r$ 次的项，在 $\mathbf1,\mathbf1$ 归一，其极限正是 (1) 左侧。分母的严格正性由 $\langle |z(\mathbf1)|^{2r}\rangle>0$ 保证。

由 (2)–(3)，在这个次数先对 $\ker X^*$ 上压缩的行投影按物理点相加，再按 $2mA$ 作非负线性组合，得到总和为 $I_r$ 的 $M_i$。这里 $2m A\mathbf1=\mathbf1$。压缩矩阵的可取集合紧，所以取一条弱收敛子列即得到 (1)。

最后对 $N>2+4/\delta$，先固定其余 $N-2-4/\delta$ 个方向的分量。保留的球面方向仍为零场铁磁图，耦合换成 $J_{ij}b_i b_j$，其中 $b_i$ 是保留部分的半径，几乎处处正。对这张图的 (1) 以 $b_i p_i,b_i q_i$ 代入，按 $S=\sum_i b_i M_i$ 作合同，把矩阵换成 $b_i S^{-1/2}M_i S^{-1/2}$。权中多出的 $\det(S)^2$ 和条件图归一常数都是正数。可先用有限个条件图逼近所需有限维矩，再用紧性取极限，避免选取条件矩阵律的可测性问题。
