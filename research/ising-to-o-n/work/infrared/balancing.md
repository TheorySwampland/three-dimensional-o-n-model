# 有界伸缩下的两侧补荷

沿用[中段断面](slice.md)的柱、$B,S,n$ 和 $z=T+\mathrm i Z$。可以是在中段删去若干完整边后的图。原正负荷为
$$
                q^0=p^0+\mu\mathbf1_B,\qquad
             1\le\mu,\qquad \log\mu\le 2^{c_2 n}.
$$
$\mu$ 是中段单侧荷源，$p^0$ 只在两原端面非零。允许其余实场，但留一根未受场实轴 $Y$。任取中段点集 $D$，其点到中段外的距离均至少 $c_0 n$，其中 $0<c_2<c_0/2$。在 $D$ 补充两组非负源，写为
$$
   q_i=q_i^0+\mu h e^{\lambda_i},\qquad
   p_i=p_i^0+\mu^{-1} h e^{-\lambda_i},\qquad
       \lambda_i\in[0,4\log n],\qquad 0\le h\le1 .
$$
其余点不动。记目前对数配分为 $P(h,\lambda)$。则
$$
 \boxed{\qquad
   0\le \min_{\lambda\in[0,4\log n]^D}
                 P(h,\lambda)-P(0,0)\le C h |D| .
 \qquad}                                                             \tag{1}
$$
常数不依赖端场或中段的 $\mu$。特别在 $h=1$ 可以选取各点的两种补荷强度乘积恰为一，相对于 $\mu$ 的对数伸缩不超过 $4\log n$，只付每点常数的对数代价。

## 压强导数

令 $M_i=\langle z_i\rangle$、$N_i=\langle\bar z_i\rangle$，这里直接用整图均值。二者非负。由[异号荷的协方差符号](../center-plane/charge.md#全图的二阶符号)，
$$
        M_i N_i\le \langle z_i\bar z_i\rangle\le1 .
$$
最后一步因为给定平面外坐标后角积分严格正，而 $z_i\bar z_i$ 是已给定的实数。在给定 $h>0$ 的任何极小点，置
$$
       a_i=\mu e^{\lambda_i},\quad
       L_i=a_i M_i,\qquad R_i=N_i/a_i .
$$
则
$$
      \partial_h P=\sum_{i\in D}(L_i+R_i),\qquad
        \partial_{\lambda_i}P=h(L_i-R_i).
$$
内点有 $L_i=R_i\le1$。下面分别处理盒子的两端。

## 下端

若 $\lambda_i=0$，则 $L_i\ge R_i$，只需证明 $M_i\le C/\mu$。在整个 $B$ 内有 $q_j\ge\mu$，$p_j\le1/\mu$，故可以复用[条件圆周递推](null.md#只给一侧加大源)。确切地说，先在给定除 $T,Z$ 外的全部坐标后以 $\widehat M,\widehat N$ 表示条件均值，有
$\widehat M_j\le1$、$\widehat M_j\widehat N_j\le1$，
以及对相邻的 $j,k\in B$，
$$
 \langle \bar z_j z_k\mid\mathcal R\rangle
                 \le\widehat N_j(\widehat M_k+1/\mu).
$$
当 $j$ 及各邻点都在 $B$ 时，本点角分部积分给
$$
         (\mu\widehat M_j)^2
                \le \mu p_j+\tfrac12\sum_k J_{jk}(1+\mu\widehat M_k).
$$
与没有负源时的差只有 $\mu p_j\le1$。取常数 $C_1\ge1$ 满足
$C_1^2\ge1+(1+C_1)\max_j\sum_k J_{jk}/2$，从 $\mu\widehat M\le\mu$ 向内迭代 $r$ 步得到 $\mu\widehat M_i\le C_1\mu^{2^{-r}}$。取 $r=\lceil\log_2(2+\log\mu)\rceil$，对充分大的 $n$ 仍未碰到带外。再对记录平均，得到所需上界。

## 上端

若 $\lambda_i=4\log n$，则 $L_i\le R_i$ 且 $a_i=\mu n^4$。用[整体转动](null.md#单侧转动)得
$$
          R_i-L_i
                   =2\sum_j K_{ij}\,(q_j/a_i-a_i p_j),\qquad
                        K_{ij}=\langle Y_iY_j\rangle\in[0,1].
$$
右边原来的两端源因 $a_i\ge1$ 贡献非正。补充源也贡献非正，因为相应各项是
$h(a_j/a_i-a_i/a_j)\le0$。所以
$$
          0\le R_i-L_i\le 2 n^{-4}|B|\le C/n .
$$
由 $L_iR_i\le1$，这给出 $L_i+R_i\le2+C/n$。

综上，在任一极小点 $\partial_h P\le C|D|$。对固定有限图，极小值关于 $h\in[0,1]$ 是 Lipschitz 函数，因在紧盒子上原压强及其偏导连续。用当前极小点比较右差商，几乎处处的导数满足同样上界。积分并使用正荷展开的单调性即得 (1)。
