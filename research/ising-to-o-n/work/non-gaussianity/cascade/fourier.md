# 对总表作指数平均时的负势比较

**研究推导，待复核。** 将[增边图上的负势](rank.md#一个极点的两个压强)所需的对数凹性先改为对一份共同总表的积分，可以得到正确符号。不要求整数分量。下式证明保留了同一表上的两份配分，尚不能固定每个点的长度。

## 径向积分

固定有限铁磁图，$A(u)=\operatorname{diag}u-J/2$。取 $\kappa>1/2$ 和任意非负格点表 $h$。令 $B_r(q)$ 为径向配分，归一到
$$
       \int e^{-u\cdot q} B_r(q)dq=\det A(u)^{-r}.
$$
即[按强度分色](thinning.md#有限图的鞅)中的总表密度，形状为 $r>0$，在不正的表上零延拓。$r=0$ 时按原点单位原子理解。对 $0\le p\le1$，取
$$
     Z_p(q)=\int e^{-h\cdot a}
               B_{\kappa p}(a) B_{\kappa(1-p)}(q-a)\,da .
$$
所以 $Z_p/Z_0$ 是给定总表的前份颜色占用负势。若 $d=2\kappa p,N=2\kappa$ 是整数，则等于前 $d$ 根实轴的 $\exp(-\sum h_i |P_d s_i|^2)$ 均值，自旋含长度 $\sqrt q$。

对任意 $p-\delta,p+\delta\in[0,1]$ 和充分大的正表 $u$，
$$
 \boxed{\quad
   \int e^{-2u\cdot q}
       [Z_p(q)^2-Z_{p-\delta}(q) Z_{p+\delta}(q)]dq\ge0 .
       \quad}                                                       \tag{1}
$$
取 Fourier 变换，写 $A_y=A(u+\mathrm i y)$，$A^h_y=A(u+h+\mathrm i y)$，
$$
         F_p(y)=\exp[-\kappa(1-p)\log\det A_y
                                -\kappa p\log\det A^h_y] .
$$
连续对数沿各虚部从零起取，正定实部使之有定义。上式是 $e^{-u\cdot q}Z_p(q)$ 的 Fourier 变换。各变换在二阶可积，因为以对角因子提出后，两份行列式余下的因子及其倒数一致有界，原变换模至多 $C\prod_i(1+|y_i|)^{-\kappa}$。用 Plancherel，(1) 左边等于
$$
      \int |F_p(y)|^2
         \big[1-\cos(2\kappa\delta\,
                 \operatorname{Im}(\log\det A_y-\log\det A^h_y))\big]
                                \,\frac{dy}{(2\pi)^{|I|}},
$$
其中 $I$ 为图的顶点集。这也允许给 $\delta$ 在零处取二阶导数。两份行列式的连续辐角在有限图有界，例如按正定实部共轭后各特征相位在 $(-\pi/2,\pi/2)$。

## 比较只差的方向

四分量取 $\kappa=2,\ p=\delta=1/4$。若能在 (1) 前再乘任意一组 $\prod_i q_i^{2m}$ 而保留符号，那么取 $u_i=m$、$m\to\infty$ 就给[未平均的比较 (2)](rank.md#一个极点的两个压强)。确实除去共同常数后是独立 $\operatorname{Gamma}(2m+1,2m)$ 向量上的平均，固定图下各 $Z_p$ 连续，至多受常数倍 $\prod_i q_i^{\kappa-1}e^{C\sum_i q_i}$ 控制。故此时可以固定到单位总表。

不过在 Fourier 一侧，相应地要对每份 $F$ 各作 $m$ 次逐点微分，简单的模相等已经失效。例如单点图取 $\kappa=2$，令 $z=u+\mathrm i y$，则
$$
      -\partial_u F_p=2F_p[(1-p)/z+p/(z+h)] .
$$
方括号的模平方是 $|z+(1-p)h|^2/|z(z+h)|^2$。在 $|y|>u+h$ 时它关于 $p$ 的对数严格凸，不能沿用 (1) 的逐点比较。这里没有否定微分后的积分符号。
