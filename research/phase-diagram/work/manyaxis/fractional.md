# 联合律相对自身边缘之积有一点高于一次的矩就有乘性熵界

**研究推导，待复核。** 本页是独立概率引理。用到相对熵变分和初等独立变量估计。为避免[多批熵估计](batch.md)里的加性一，只用乘积参考下的一个任意小的额外矩。

## 结论

$P$ 为任意有限份报告的联合概率，$P_j$ 为自身边缘，$Q=\bigotimes_j P_j$。若某个 $r>1$ 和 $K\ge1$ 满足
$$
           \|dP/dQ\|_{L^{r/(r-1)}(Q)}\le K ,
$$
则对任意改权概率 $R$，
$$
 \boxed{\qquad
          \sum_j D(R_j\Vert P_j)\le C(r,K)D(R\Vert P).
        \qquad}                                                     \tag{1}
$$
常数不读报告份数或取值空间。特别是 $P$ 与 $Q$ 相对密度无需一致有界。

## 保留最大的固定多项

取整数 $h>4r$，$B=8rh$。设实 $X_j$ 只读第 $j$ 份，$P_j X_j=0$，
$$
                \sum_j P_j[X_j^2 e^{B|X_j|}]\le d\le1 .
$$
则
$$
                  \log P\exp\Big(\sum_j X_j\Big)\le C(r,K)d .        \tag{2}
$$
只证 $d>0$。把模大于 $\sqrt d$ 的项中最大的 $h$ 项相加成 $Y$，不足 $h$ 时全取，其余项之和为 $Z$。由于 $Y$ 的模至多是最大项模的 $h$ 倍，
$$
         P[Y^2 e^{2|Y|}]\le h^2 d,\qquad Q[e^{8r|Y|}]\le C_r .
$$
第二式在最大项模大于一时用同样的平方因子，其余情形直接取常数。由独立和均值为零，对两个符号有
$Q\exp(\pm 8r\sum X_j)\le\exp(C_r d)$，逐项用指数的二次余项即可。故 Cauchy 给 $Q e^{4r|Z|}\le C_r$。

另有
$$
                            \|Z\|_{L^{4r}(Q)}\le C_r\sqrt d .
$$
确实，模不超过 $\sqrt d$ 的项之和，均值的模至多 $d/\sqrt d$，除以 $\sqrt d$ 后总二阶矩预算为一，且每个被加项模至多一。故仍用独立和指数的二次余项，两个符号的一次指数矩均有界。对于超过 $\sqrt d$ 而未放进 $Y$ 的项，其和的模至多为超限项数 $M$ 乘第 $h+1$ 大的模 $V$，不够该项数时 $V=0$。在 $Q$ 下 $M$ 是独立指标之和且均值至多一，所以各固定阶矩有界。对 $t\ge1$，
$$
          Q(V>t\sqrt d)\le
            \frac{(\sum_j P_j(|X_j|>t\sqrt d))^{h+1}}{(h+1)!}
              \le t^{-2(h+1)} .
$$
因此 $\|V\|_{8r}\le C_r\sqrt d$，再用一次 Cauchy 即可。

以上和假设给
$$
       P[Z^2 e^{2|Z|}]\le K\|Z\|_{L^{4r}(Q)}^2
                                      (Q e^{4r|Z|})^{1/(2r)}\le C d.
$$
将 $e^{Y+Z}-1-Y-Z$ 分成 $e^Y-1-Y$、$e^Z-1-Z$ 和 $(e^Y-1)(e^Z-1)$，最后一项用 Cauchy。$P(Y+Z)=0$，故得 (2)。只用 $P$ 保留各边缘这一事实控制最大的几项，避免稀有单项在 Hölder 后丢失一个幂。

## 对偶时先抬起零密度

设 $D(R\Vert P)<\infty$，$w_j=dR_j/dP_j$，$S=\sum_j D(R_j\Vert P_j)$，$g_j=\log((1+w_j)/2)$。则
$$
                 P_j g_j\le0,\qquad R_j g_j\ge D(R_j\Vert P_j)/2 ,
$$
后式用算术几何平均。取小的 $\lambda>0$，$X_j=\lambda(g_j-P_j g_j)$。只要 $B\lambda\le1/2$，有
$$
                   \sum_j P_j[X_j^2 e^{B|X_j|}]\le C_0\lambda^2 S .  \tag{3}
$$
这是因为对 $w\ge0$，
$$
          \log^2((1+w)/2)\exp\big(|\log((1+w)/2)|/2\big)
                            \le C(w\log w-w+1)
$$
在一附近两边二次，在无穷处比较增长即可。中心化用 $-\log2\le P_j g_j\le0$ 和 $P_j e^{|g_j|/2}\le C$，增加常数而已。

若 $S\ge 4\log K/\lambda$，由 Hölder、$r\lambda\le1$ 和 $Q$ 独立，
$$
                       \log P e^{\lambda\sum g_j}\le\log K
                                                             \le\lambda S/4 .
$$
否则选 $\lambda$ 只读 $r,K$ 且足够小，令 $4C_0\lambda\log K\le1$，则 (3) 允许使用 (2)，得
$$
                       \log P e^{\lambda\sum g_j}\le C\lambda^2 S
                                                             \le\lambda S/4 .
$$
两种情形在相对熵变分中取 $\lambda\sum g_j$，得 $D(R\Vert P)\ge\lambda S/4$。无界测试可先上截再取极限。由此证 (1)。
