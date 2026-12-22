# 起初一段的费用消失

**研究推导，待复核。** 用[普通桥偏置报告](match.md)的假设、$X_*=R^3 g$、$C$ 及 $S(t)=C(I+t C)^{-1}$。取固定充分小 $u_*>0$，$t_*=u_*/X_*$。在 W 下可将[一次截断 (1)](window.md#结论)加强成
$$
  \boxed{\quad n_D b^2\ \le\
          C'\delta\left[o(bX_*)+
             \int_{t_*}^\infty B_D(t)\frac{dt}{t^2}\right].\quad}    \tag{1}
$$
这里 $o(bX_*)$ 是矩阵试验在 $[0,t_*]$ 的**全部**费用除以 $n_D$。实际上在这段的后半部若直接用 $B_D$，由[预测极限 (1)](match.md#结论)会得 $\asymp b X_*$。该费用是通过从一开始就使用非对角的 $K(0)$ 来消去的。仍未得到独立于 $q=b/g$ 的 $o(n_D b^2)$ 上界。

## 校准矩阵

仍用[初始矩阵](window.md#让初始矩阵多一项)的 $L,K_0,L_0$，仅以 $t_*$ 取代 $t_0$。有
$$
      \|P-\alpha q C\|_2=o(n_D b),\qquad
                \sup_{i\in D}\|C^i-C\|_2=o(X_*).
$$
第一式用[固定阶 (2)](match.md#固定阶系数的二阶收敛)末式取 $k=1$，第二式用首式取 $k=2$。于是
$$
     \left\|L_0-\alpha q C-(K_0-I)C\right\|_2=o(n_D b),
$$
因为 $L_0=P+L(K_0-I)$，$\|K_0-I\|_2\lesssim t_* n_D b$。代 $K_0-I=-t_*\operatorname{sym}L_0$，而对称矩阵 $\alpha q S(t_*)$ 精确满足
$$
       \alpha q S(t_*)=\alpha q C-t_*\alpha q S(t_*)C.
$$
取 $t_*\|C\|_{\rm op}<1/2$，相减并吸收即得
$$
      \|L_0-\alpha q S(t_*)\|_2=o(n_D b),\qquad
                    \|\operatorname{skew}L_0\|_2=o(n_D b).
                                                                    \tag{2}
$$
所以初始检验分子没有损失，具体为
$\sum H_{ij}(K_0)_{ij}=-\sum_i I_i^0/N+o(n_D b)$，由 $\|H\|_2=o(X_*)$ 即得。

## 精度内部

固定 $0<u\le u_*$，$t=u/X_*$。在[矩阵试验 (1)](dual.md#确定矩阵试验)中，$K(t)=I-(t_*-t)\operatorname{sym}L_0$，$J=-\operatorname{skew}L_0$。其向量为
$$
   U_i=y_i^i-(L_0 O)_i
        -(t_*-t)(\operatorname{sym} L_0)_{i\cdot}\,y^i
        +(\operatorname{skew} L_0)_{i\cdot}\int_0^t y^i(s)\,ds .
$$
用 (2)、[一次预测 (4)、(5)](match.md#整只盒的高斯报告)，按 $\sum_i\|\cdot\|_4^2$ 计费，误差为 $o(n_D q^2g)$ 地可将上式换成
$$
          \alpha q
            [S(t)-S(t_*)-(t_*-t)S(t_*)S(t)]O(t)=0 .
$$
具体地，普通行 $a$ 作用在 $O(t)$ 的四阶范数至多
$C\sqrt t\|a\|_2$，由真实报告对标准噪声的密度界。它作用在 $y^i$ 的四阶范数至多 $C\sqrt{X_*}\|a\|_2$，更早时间也有相同上界。因此 (2) 引起的误差平方和至多 $o((n_D b)^2/X_*)$。第三项改用 $y^{\rm lin}$ 的平方费用为 $t_*^2 o(X_*) O((n_D b)^2)$，第一项用保留融合系数的 (4) 单独处理。

乘上 $r_i^2/\iota_i$ 时用二阶范数 $O(g/b)$。故
$$
         (n_D b)^{-1}\sum_i\mathbb E[r_i^2U_i(t)^2/\iota_i]
                                           \longrightarrow0 .
$$
左侧又在 $0<u\le u_*$ 一致至多为 $C u^3$，见[低剂量消去](window.md#低剂量消去)。对 $du/u^2$ 支配积分，正好得到 (1)。本页只用定标的低剂量一段，未把横坐标报告改成已知自旋路径。
