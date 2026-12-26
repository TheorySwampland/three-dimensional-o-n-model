# 删边总量与首根的有限图估计

**研究推导，待复核。** 取有限零场铁磁 XY，耦合 $J$ 削弱到 $0\le J'\le J$，允许断开。先保持非负实窗 $f$ 固定。用 $s_i=(X_i,Y_i)$，$F=\sum_i f_i X_i$，$C_{ij}=\langle X_i X_j\rangle_J$。写 $V=\langle F^2\rangle_J$，$d=-\kappa_4(F)$，首个正 Lee–Yang 零点为 $\lambda$。撇号表示弱图同一读数，无零点时倒数为零。设 $Z$ 是未加场的配分函数，$\Delta=J-J'$，定义
$$
 B=\sum_{i<j}\Delta_{ij}-\log\frac{Z(J)}{Z(J')}.
$$
则
$$
 \boxed{\quad
 V-V'+(\lambda')^{-2}\le
          \sqrt{\frac{d(2B+1)}3},\qquad 0\le B\le\sum_{i<j}\Delta_{ij}.
 \quad}                                                               \tag{1}
$$
$V-V'\ge0$。若 $V$ 有界且 $(1+B)d\to0$，弱图的四阶亏损也趋零。此结论一致允许弱图上再任意缩小各点窗系数，包含完整删点。比如在有界度、有界强度的图上，可以删去任意 $o(1/d)$ 个点，只要求以原来的单位传递 Wick 性。该估计允许单点全部入边同时置零，和[固定一点的补偿](../../non-gaussianity/zeroedge/angle.md#一组削弱)适用范围不同。

## 一个实场读数

记 $P_J(t)=\log\langle e^{t F}\rangle_J$，$H(t)=P_J(t)-P_{J'}(t)$。若弱图正零点的逆平方按重数为 $y_k$，则对所有 $t>0$，
$$
 V-V'+\sum_k\frac{t^2 y_k^2}{1+t^2y_k}
       \le \frac{d\,t^2}{12}+\frac{2H(t)}{t^2}.                       \tag{2}
$$
事实上，[零点乘积](../../dimer-color/diagram/zero.md#逐根响应)给 $P_{J'}(t)=\sum_k\log(1+t^2 y_k)$，$V'=2\sum_k y_k$，$d'=12\sum_k y_k^2$。非负 $x$ 上
$$
        \frac{x^2}{2(1+x)}\le x-\log(1+x)\le\frac{x^2}{2}.
$$
在原图用右侧，在弱图用左侧，相减即得 (2)。$d'\le 6 V'(\lambda')^{-2}$，而 $V'\le V$ 由 Ginibre。对弱图上更小的窗，方差与首根倒数都不会增加，后者仍用同一引用，断开的图取各分支首根的最小值。

置 $W=\sum_{i<j}\Delta_{ij}s_i\cdot s_j$。弱图相对于原图的密度是 $e^{-W}/\langle e^{-W}\rangle_J$，处处至少为 $e^{-B}$，故 $H(t)\le B$。零场配分函数随增强铁磁边不减，给出 $B$ 的上界。只取第一根且用 $t^2y_1^2/(1+t^2y_1)\ge y_1-t^{-2}$，(2) 的右侧再加 $t^{-2}$ 后对 $t$ 优化即得 (1)。若 $d=0$，直接令 $t\to\infty$。

还可逐边用
$$
 B\le \sum_{i<j}
 \left[\Delta_{ij}-\log\frac{I_0(J_{ij})}{I_0(J'_{ij})}\right] .
$$
因为在改变单边的过程中，它的点积均值至少是仅保留该边时的均值 $(\log I_0)'$。固定有限处的削弱及有限支撑的窗，以上式子均可从有限自由图传到自由耗尽极限。涉及 $Z$ 比值时按 $\langle e^{-W}\rangle_J$ 取极限，零点乘积直接用有限支撑版本。

## 改用相对熵

写 $G_{ij}=2C_{ij}$，$u_i=(Cf)_i$。有
$$
 \begin{aligned}
 H(t)&\le K+\big(\langle W\rangle_{J,tf}-\langle W\rangle_J\big)\\
     &\le K+\sum_{i<j}\Delta_{ij}
                         \min\{1-G_{ij},t^2u_i u_j\},\\
 K&=\log\langle e^{-W}\rangle_J+\langle W\rangle_J
       \le\frac12\sum_{i<j,\ k<l}\Delta_{ij}\Delta_{kl}
                             (G_{ik}G_{jl}+G_{il}G_{jk}).
 \end{aligned}                                                       \tag{3}
$$
第一行是对实磁场 $tf$ 下的 $\langle e^{-W}\rangle_{J,tf}$ 用 Jensen，$K$ 是原零场律相对于弱零场律的相对熵。第二行除点积至多一外，用[正场响应](../../lee/response.md#正场与分离源)。纵向协方差和横向二点各至多 $C_{ij}$，两纵向均值分别至多 $t u_i,t u_j$。最后，对 $s\mapsto\log\langle e^{-sW}\rangle_J$ 作带积分余项的二阶展开。二阶导数是 $J-s\Delta$ 上 $W$ 的方差。将两个点积各写成两种定向荷的平均，用[荷四点上界](../../sector/matching.md#二洞与四洞)减去各自均值的乘积，只剩交叉配对，再用 Ginibre 放大二点到 $G$，即得所列上界。

在 (2) 中可单独估计 $H(t)$ 的二次主项。例如 $V$ 有界，$d\to0$ 时，弱图同窗四阶亏损趋零，当且仅当存在一列 $t\to\infty$ 使
$$
        t^2d\to0,\qquad
        \limsup\left(\frac{2H(t)}{t^2}-(V-V')\right)\le0 .
$$
充分性用 (2)，必要性把 $t$ 取得足够慢使 $t^2(d+d')\to0$。这个检验允许弱图有非零的方差损失。[加入磁窗补偿](tangent.md)还可在原图的另一磁场下使用 Jensen。这里只控制指定总量或指定实场损失的削弱，未证明[任意单边的首根单调性](../../non-gaussianity/zeroedge/equivalence.md)。
