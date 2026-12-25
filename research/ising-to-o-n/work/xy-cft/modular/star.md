# 正平方根 XY 星图的模读数不满足所需次模性

**研究推导，待复核。** [一次磁向量的角均值](../equality/mean.md)需要排序以后的平均不超过排序以前的平均。如果对任意两片已经有
$$
       F(DA)+F(DB)\ \ge\ F(D)+F(DAB),                              \tag{1}
$$
则无需四切分精确取等即可完成一次排序。以下给出最近邻有限 XY 树的正平方根态，表明即使只在一个中心单磁向量上，(1) 也不能由普通熵的强次可加性、正振幅和铁磁性直接得到。例子并未否定临界三维模型的宏观角均值。

## 中心和三枚叶

取角变量 $\theta,\theta_1,\theta_2,\theta_3$，每个圆周带均匀概率测度。单位向量为
$$
    \Psi=\prod_{k=1}^3 g(\theta-\theta_k),\qquad
    g(u)=\frac{e^{J\cos u}}{\sqrt{I_0(2J)}},\qquad J>0 .
$$
其模方是星图上边强 $2J$ 的铁磁 XY 律。此星图可取作正方格的诱导子图。将中心记为 $D$，三叶分别为 $A,B,X$。取 $M=\cos\theta$，对含 $D$ 且外部非空的切分 $C$，定义
$$
    F(C)=\frac1{2\pi}\langle M\Psi,
                  (\log\rho_{C^c}-\log\rho_C)M\Psi\rangle .
$$
这里 $\rho$ 是相应的约化密度。只在各自的正谱支撑取对数。$M\Psi$ 在这些支撑中，见下式。这是[四切分压缩](../equality/compression.md#压缩的模读数与虚幂)的同一符号。

令 $n$ 为外部叶数。圆周空间到 $C$ 内侧 Hilbert 空间的等距嵌入为
$$
      f(\theta)\longmapsto
           f(\theta)\prod_{k\ {\rm 内}}g(\theta-\theta_k).
$$
$\rho_C$ 支在这个像空间，在此坐标中为卷积，核为
$\left[\int g(\theta-u)g(\theta'-u)\,du/(2\pi)\right]^n$。所以正特征值按圆周 Fourier 模式编号为
$$
    \lambda_q^{(n)}=(p^{*n})_q,\qquad
    p_j=\frac{I_{|j|}(J)^2}{I_0(2J)},\qquad q,j\in\mathbb Z .
$$
每个特征值严格正。$M$ 只把内侧编号各以 $1/2$ 移到两个邻点，不改外侧编号。由 Schmidt 展开，略去上标 $(n)$ 有
$$
     F(C)=F_n=\frac1{8\pi}
       \sum_{q\in\mathbb Z}(\lambda_q-\lambda_{q+1})
                     \log\frac{\lambda_q}{\lambda_{q+1}} .             \tag{2}
$$

## 弱耦合的符号

当 $J\downarrow0$，有 $\lambda_0=1-O(J^2)$，$\lambda_1=\lambda_{-1}=nJ^2/4+O(J^4)$。对 $0<J\le1/2$，
$$
     c_n\,\frac{(J/2)^{2|q|}}{(|q|!)^2}
          \le\lambda_q\le C_n J^{2|q|}.
$$
下界只取一枚叶携带全部 Fourier 编号，保留 Bessel 级数首项。上界用
$I_j(J)\le e^{J^2/4}(J/2)^j/j!$ 对 $j\ge0$ 成立，从卷积抽出 $J^{2|q|}$ 后其余级数绝对可和。这也保证 (2) 绝对收敛。除 $q=0,-1$ 两项外的总和为 $O(J^2\log(1/J))$。故
$$
       F_n=\frac1{4\pi}\log\frac{4}{nJ^2}
                          +O(J^2\log(1/J)).
$$
代入 (1) 得
$$
       2F_2-F_3-F_1\longrightarrow\frac1{4\pi}\log\frac34<0 .
$$

于是给定中心的两枚叶在原自旋律中条件独立，也不足以推出所需模不等式。这个例子保留连续自旋、实第一分量、内部旋转不变和各切分有限熵，缺少的恰是宏观空隙与零向弧的几何。
