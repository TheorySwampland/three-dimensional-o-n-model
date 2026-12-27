# 任意分量的磁二次型方差与同温热响应

研究推导，待复核。先取任意有限零场铁磁球面图，整数 $N\ge2$，实分量 $X,Y$ 正交。令 $G(i,j)=\langle X_iX_j\rangle$，$s=\|G\|_{\rm op}$。对任意实矩阵 $K$ 及任意平方可积读数 $F$ 有
$$
 \boxed{\begin{aligned}
   \operatorname{Var}\sum_{i,j}K_{ij} X_i X_j
                  &\le 5s^2\|K\|_{\rm HS}^2,\\
   \sum_{i,j}|\operatorname{Cov}(F,X_i X_j)|^2
                  &\le 5s^2\operatorname{Var}F .
 \end{aligned}}                                                     \tag{1}
$$
无需正权、正定或平移不变。也可只在所读磁腿的任一子集上取 $G$ 的压缩范数。对点积 $s_i\cdot s_j$ 用各分量相加，右边额外乘 $N^2$ 即足够。

## 三种收缩

记
$$
 \begin{aligned}
    a(ij;kl)&=G(i,j)G(k,l)-\langle X_iX_jY_kY_l\rangle,\\
    S(i,j;k,l)&=\tfrac12\{a(ik;jl)+a(il;jk)\}.
 \end{aligned}
$$
四阶累积量是三个不同分组的 $S$ 之和取负，见[两对变量的正性](../../../ising-to-o-n/work/non-gaussianity/summable/average.md#两对变量的正性)。固定 $k,l$ 时 $S(\cdot,\cdot;k,l)$ 半正定，由[正交配对二次型 (1)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/exchange.md#正交亏损的符号)。因此
$$
   0\le S(i,i;k,l)\le G(i,k)G(i,l),\qquad
   |S(i,j;k,l)|\le\sqrt{G(i,k)G(i,l)G(j,k)G(j,l)}.                \tag{2}
$$
第一式上界只用指定实配对非负。按连通块取正向量 $w$ 使 $Gw\le s w$，以下也可直接对选定子矩阵这样取。

只需考虑对称 $K$。把 $S(i,j;k,l)$ 视为行 $ij$、列 $kl$ 的矩阵。由 (2) 其绝对值乘列权 $w_kw_l$ 后求和至多 $(Gw)_i(Gw)_j\le s^2w_iw_j$。Schur 界给这项收缩至多 $s^2\|K\|_{\rm HS}^2$。

对交叉项令 $v_j$ 是 $K$ 的第 $j$ 列。先固定 $j,l$ 作半正定型的 Cauchy，再用对称性，
$$
 \begin{aligned}
 \left|\sum_{j,l}S(v_j,v_l;j,l)\right|
  &\le\sum_{j,l}\frac{w_l}{w_j}S(v_j,v_j;j,l)\\
  &\le\sum_j\frac{\|v_j\|_2^2}{w_j}\sum_{l,i}w_l S(i,i;j,l)
    \le s^2\|K\|_{\rm HS}^2 .
 \end{aligned}
$$
第二步用迹上界，最后用 $\sum_{l,i} w_l G(i,j)G(i,l)=(G^2w)_j$。另一交叉项相同。两项普通配对共给 $2\operatorname{tr}(KGKG)\le2s^2\|K\|_{\rm HS}^2$。得到 (1) 第一行，再对 $K$ 作二范数对偶得第二行。

## 频率保留同号亏损

在平移不变有限周期图上，写 $V$ 为点数，$\int$ 为频率的归一计数。令
$$
  D(i,j)=S(i,j;\mathbf1,\mathbf1),\qquad
  \widehat D(k)=\sum_j e^{\mathrm i k j}D(0,j)\ge0 .
$$
有 $\int\widehat D=D(0,0)=s^2-sL$，其中 $L$ 为[第二同号比值的零场系数](../disorder/slope.md)。确实对均匀场 $hX$，$D(i,j)$ 是 $\langle Y_iY_j\rangle_h-\operatorname{Cov}_h(X_i,X_j)$ 的 $h^2$ 项，由实配对或四阶累积量直接展开。对角差正好是 $M(h)^2-\langle(X_0+\mathrm iY_0)^2\rangle_h$。

取 $Z_k=V^{-1/2}\sum_x e^{\mathrm i k x} X_x$。任意四个频率有
$$
           |\operatorname{cum}(Z_{k_1},\ldots,Z_{k_4})|
           \le \frac3V\prod_{j=1}^4\widehat D(k_j)^{1/4}.             \tag{3}
$$
确实对每种分组，先把后一对频率的系数按模取出 $1/V$，在每一对固定格点上对前两个复窗作半正定型 Cauchy，再对格点求和作 Cauchy，得 $\sqrt{\widehat D(k_1)\widehat D(k_2)}/V$。两对交换再取几何平均即可。

记 $p_V$ 为每点对数配分。对任意实偶乘子 $b$，在所有真键上一起改变逆温度，得
$$
 \boxed{\quad
   \left|\int b\,\partial_\beta\widehat G\right|^2
       \le p_V''(\beta)
        \left[2\int b^2\widehat G^2+
                         3\left(\int |b|\sqrt{\widehat D}\right)^2\right].
 \quad}                                                            \tag{4}
$$
这是对 $\int b(k)|Z_k|^2$ 和总能量作 Cauchy。普通配对只留同频及反频，余项用 (3)。由二范数和一范数的对偶，亦即
$\partial_\beta\widehat G=\sqrt{p_V''}\,(\sqrt2\,\widehat G f+\sqrt3\,\sqrt{\widehat D}\,g)$，其中 $\|f\|_2,\|g\|_\infty\le1$。具体在 $(b\widehat G,b\sqrt{\widehat D})$ 的像上用两范数的加权和，按 Hahn–Banach 延拓即可。

## 可和处的实际斜率

三维最近邻模型，取 $s=S(\beta)<\infty$ 的零场偶周期极限，$G$ 仍为单实色，$H_0(\beta)=p''(\beta)$ 为[当点的零场能量和](../pressure/remainder.md#固定场与等增压线)。则
$$
 \boxed{\qquad
        \sum_x|\partial_\beta G(0,x)|^2
                \le (5s^2-3sL) H_0(\beta).
 \qquad}                                                           \tag{5}
$$
有限周期先对 (4) 用 Cauchy、$\widehat G\le s$ 及 Parseval 即得。常数 $5s^2$ 的版本直接用 (1) 取 $F$ 为总能量再除体积。由[可和点联合复邻域](../disorder/analytic.md#结论)及[导数收敛](../disorder/slope.md#体极限)，固定格距的温度导数、零场行和、每点压强曲率及同号系数都有相应极限。固定格距的导数也可由只在这两点取混合场导数再用一致复邻域得到。用 Fatou 即证。这里只付同一实温度的曲率，不涉及邻域极大函数。
