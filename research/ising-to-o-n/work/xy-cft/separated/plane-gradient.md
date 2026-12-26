# 整面条件协方差的高矩与任意小面积格缝

**原格定理，研究推导待复核。** 三维零场最近邻自由 XY 的 $\beta_\chi$。沿用[整面协方差平方和](../smoothing/square.md)及[一步角梯度](../smoothing/slit.md)。记 $X$ 为时间零整面，$Y,Y'$ 为时间 $1,-1$ 两张整面，$\pi$ 是单面真实律，$A$ 是正转移。对任一有限点集 $I$，两色合成欧氏向量，令 $\Gamma_I=\operatorname{Cov}(Y_I\mid X)$。则
$$
     \boxed{\qquad
        \|\,\|\Gamma_I\|_{\rm HS}\,\|_{L^p}\le C p\sqrt{|I|}
                                  \qquad(p\ge2).
     \qquad}                                                       \tag{1}
$$
此处给的是未扣均值矩阵的高矩界。对 $G$ 支在时间 $\ge R$ 半空间，$u=E[G\mid X]$，则
$$
 \begin{split}
      \|\,|\nabla_I u|_{\ell^2}\,\|_{L^s(\pi)}
          &\le C_s |I|^{1/4}R^{-1/2}\|G\|_2,\qquad 1\le s<2,\\
      E|\nabla_I u|^2
          &\le C \sqrt{|I|} R^{-1}\log(2R)\|G\|_\infty^2 .
 \end{split}                                                       \tag{2}
$$
所以 $|I|=o(R^2)$ 即足够使第一行趋零，几何任意。特别可在看过 $X$ 后选用 $I$ 上的单位角速度。集合 $I$ 本身预先选定。

## 高矩

给定 $X$，$Y_I,Y'_I$ 独立同律，条件均值记为 $m$。由[镜像平方恒等式](../smoothing/square.md#正权估计)，对 $Z=Y_I\cdot Y'_I$，
$$
       \operatorname{Var}(Z\mid X)=
               \operatorname{Tr}\Gamma_I^2+2m^\top\Gamma_I m .
$$
故 $\|\,\|\Gamma_I\|_{\rm HS}\,\|_p\le\|Z-EZ\|_p$，由条件 Jensen 即得。对右侧用[双副本全组消去 (3)](../concentration/parity.md#以二点矩阵控制中心化和)，每项为两个实坐标词之和，每词两腿。配对核可取 $C(1+|i-j|_\infty)^{-1-\epsilon}$，由[轴向严格上界](../../large-charge/magneticpower.md)及[坐标压缩](../../infrared/scale.md#自由态与两个方向的反射)。它在平面上的平方行和一致有界。故均匀权下平方和的根、最大行和都至多 $C/\sqrt{|I|}$，得到 (1)。非偶阶取上邻偶数。同样的界对任意一张固定高度的镜像层成立，常数与高度无关。还可将 $I$ 赋给定非负权 $w_i$，把 $\Gamma_I$ 换成各侧乘 $\sqrt w$ 的条件协方差矩阵，此时 $\sqrt{|I|}$ 换成加权配对核的 Hilbert–Schmidt 范数及归一行和乘总权的较大值。

## 从矩阵到角导数

记 $g$ 为给定第 $R$ 层后 $G$ 的预测，$v=A^{R-1}g$，$V=\operatorname{Var}(v(Y)\mid X)$。由[一步条件波动 (2)–(3)](../smoothing/slit.md#一步条件波动)，
$$
            E V\le C R^{-1}\|G\|_2^2,\qquad
            |\nabla_I u|^2\le\beta_\chi^2\|\Gamma_I\|_{\rm HS}V .
$$
对 $L^2$ 输入可先截断，按同一估计闭合角导数，或用原层有限点换元直接微分。取 $p\ge\max(2,s/(2-s))$，以 (1) 及 Hölder 得 (2) 首行。若 $|G|\le1$，则 $0\le V\le1$，取 $p=\max(2,\log(2R))$ 有 $\|V\|_{p/(p-1)}\le(EV)^{1-1/p}\le C/R$。这给第二行。

特别在宽 $w$、长 $R$ 的缝上，若[给定面上余部的角 Poincaré 常数](../smoothing/slit.md#遮去狭缝)为 $o_{\Pr}(\sqrt{R/w}/\log(2R))$，则可在任意有界远半空间探针的预测中去掉此缝。若用一次范数的条件 Poincaré 比较，只需其常数为 $o_{\Pr}((R/w)^{1/4})$。对照 Ising 的[小块赔率比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Narrow/Power.lean#L22)及[平面窄缝撤去](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Transfer/Retreat.lean#L20)，这里尚缺相应的条件比较，直接用 (2) 不能替代任意固定外角的交比上界。
