# 磁化在小场趋于平坦时的热响应

**研究推导，待复核。** 沿用[截断矩与平方积分](flat.md)的三维最近邻球面模型，固定有限 $N\ge2$。逆温度在任意给定正紧区间 $J$。下文同样既允许给定 $h$，也允许给定 $t=P_\beta(h)$，另一变量按温度读取。置
$$
          a=(hM-t)/t,\qquad W=|d(\beta,h)|/\sqrt t.
$$
$0\le a\le1$。若 $a$ 很小，当前磁化接近场上从零到 $h$ 的平均磁化。这个量不同于 $\delta=1-h\partial_hM/M$。

## 结论

对于 $0<q\le1/2$，两种给定方式分别有
$$
      \boxed{\quad
            \int_{J\cap\{a\le q\}} W^2\,d\beta
                              \lesssim q\log(2/q).
          \quad}                                                   \tag{1}
$$
因而[近线性场](flat.md#结论)以及此处近乎平坦的场段都不能在温度平均中提供平方根量级的主项。允许不连续的发散集及任意多个有序分支。

## 沿等增压线的正场比热

以 $p(\beta,h)$ 记体压强，$V=\partial_\beta^2 p(\beta,h)$ 在固定正场取导数。给定 $h$ 时，$\int_J V\,d\beta\le6$ 来自温度凸性和最近邻能量有界。给定 $0<t\le1$ 时有
$$
               \int_J V(\beta,b_\beta(t))\,d\beta\lesssim 1 .        \tag{2}
$$
确实记 $b=b_\beta(t)$、$x=\log b$，以撇号表示沿温度的导数。写 $C$ 为正场 Hessian 沿 $(1,b')$ 的二次型。由[等增压线的分布公式 (6)](remainder.md#固定场与等增压线)，
$$
         \frac{t}{bM}C\,d\beta
              =\frac{t}{bM}\mu-t(x''+x'^2).
$$
此等式只用压强恒等式和正场导数，对 $N=2$ 同样有效。系数在 $[1/2,1]$ 内。乘在 $J$ 为一的非负光滑紧支截断函数，$t\int x'^2$ 有界由[等增压线 (8)](strip.md#等增压线的导数平方)得到，分部即有 $\int_J C\lesssim1$。另一方面由 Hessian 半正定及 $p_{hh}\le M/b$，
$$
             V\le 2 C+2(b')^2p_{hh}
                  \le 2 C+4t x'^2 ,
$$
给出 (2)。这里没有把固定场的温度积分上界直接代入变场。

## 保留场积分中的一个因子

记 $h_0=q h$ 于给定场的情形，$h_0=b_\beta(q t)$ 于给定增压的情形。均有 $P_\beta(h_0)\le q t$。由正场混合导数的积分、Hessian 半正定及 Cauchy，
$$
    9|d(\beta,h)-d(\beta,h_0)|^2
       \le \left(\int_{h_0}^{h} s p_{hh}(\beta,s)\,ds\right)
            \left(\int_{h_0}^{h} V(\beta,s)\,\frac{ds}s\right)
       \le a t\int_{h_0}^{h} V(\beta,s)\,\frac{ds}s .
$$
最后一步用 $\partial_s(s M_\beta(s)-P_\beta(s))=s p_{hh}(\beta,s)$，下端量非负。右边最后一个积分再在 $J$ 上积分至多为 $C\log(1/q)$。给定场时由固定场比热积分界直接得到，给定增压时令 $u=P_\beta(s)$，$ds/s\le du/u$，再用 (2)。两种情形下 $\int_J |d(\beta,h_0)|^2/P_\beta(h_0)\lesssim1$ 均由[原平方积分 (8)](flat.md#给定场时的截断积分)及[等增压线](strip.md#等增压线的导数平方)得到。故该项除以 $t$ 后只需 $O(q)$，合并即得 (1)。

## 与压强归一的负部

若给定小增压 $t$，则在任何可测温度集 $D\subset J$ 上有
$$
   \sqrt t\int_{D\cap\{a\le q\}}\frac{[-d]_+}{P_\beta(h)}\,d\beta
                     \lesssim \sqrt{|D| q\log(2/q)} .
$$
给定场时若 $P_\beta(h)\ge u$ 于 $D$，可将左端前置因子改为 $\sqrt u$。这些界仍允许对数级别的反向响应，不能直接用[负部预算](budget.md#先用对数尺度排除重入)排除重入。
