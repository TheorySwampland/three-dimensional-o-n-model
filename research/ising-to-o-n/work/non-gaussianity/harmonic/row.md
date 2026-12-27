# 极点尺度复场的协方差逐行趋近

**研究推导，待复核。** 对[宽纪录下的复场协方差](wide.md#结论)增加一个依赖空间几何的估计。沿用[格点四阶紧性](mesh.md#设定和结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、宽二荷纪录以及 $Y,K,A,\eta,n$。$e_{i,b}$ 是点 $i$ 的实颜色 $b$ 单位向量。

## 结论

存在 $a,c>0$ 使对确定的任意复色列 $|F_{l,i}|\le n^{-1/2}$ 有
$$
        \boxed{\qquad
   \sup_{i,b}\sqrt n\,|\kappa_4(e_{i,b}^\top Y,
                           F_1^\top Y,F_2^\top Y,F_3^\top Y)|
                              \lesssim\eta^{2+a}.
               \qquad}                                             \tag{1}
$$
设 $\Sigma(h)$ 为按 $e^{h^\top Y}$ 换权的协方差，配对用转置。对 $|h_i|\le c/(\eta\sqrt n)$，
$$
      \boxed{\qquad
          \max_i\sum_j\|(\Sigma(h)-A)_{ij}\|_{\rm HS}
                           +\|\Sigma(h)-A\|_{\rm HS}\lesssim\eta^a .
         \qquad}                                                    \tag{2}
$$
$ij$ 下标为两处间的颜色块。逐行界对单行取绝对值后求和，包括所有靠近盒界的点。整阵平方和沿用[复场协方差 (2)](wide.md#结论)。

## 第一位置的邻窗

以 $S_R$ 记 $Y$ 单位下未除 $\eta^4$ 的[两对四阶型](../summable/average.md#两对变量的正性)。对非负密度 $w$，窗列 $u=w/\sqrt n$，若
$$
                    d(w)\lesssim1,\qquad K w\lesssim\mathbf1,
$$
其中 $d$ 已除以 $\eta^4$，则当 $|f|,|g|,|k|\le u$ 时，
$$
   |S_R(e_i,f;g,k)|^2
        \le S_R(e_i,e_i;u,u)\, S_R(u,u;u,u)
        \lesssim (Ku)_i^2\,\eta^4\lesssim n^{-1}\eta^4 .            \tag{3}
$$
第一步先固定第二对的位置作 Cauchy，再按非负权求和。第二步由同号四点非负及 Wick 配对差的定义。换成任意四根颜色的累积量仅有固定倍数。

取 $r=\eta^\lambda$，$\lambda>0$ 固定充分小，令 $B$ 为距 $i$ 在 $2Rr$ 以内的格点子集。由[局部放大 (2)](packet.md#非负权放大的代价)和 $L_B\lesssim r^{3-\rho}$，可取 $w=\mathbf1+t\mathbf1_B$，$t=r^{-(3-\rho)/2}$，使 (3) 的两个前提成立。具体地，$m(B)+\eta^{4\epsilon}\lesssim L_B$，故允许的 $t_B$ 至少是 $c/L_B$，而 $t\|K\mathbf1_B\|_\infty\lesssim1$。

将三枚窗分别切到此球内外。只要有一枚在内，将它乘 $t$ 后用 (3)，这一项有 $t^{-1}$ 的额外因子。三枚都在外时，用[分离磁腿 (1)](../forecast/spaced.md#结论)，在选 $\lambda$ 充分小后，(1) 左边相应项至多 $C\eta^{4-1/2}$。这也允许唯一的自由点在盒界，因为其余三枚窗都已离开它。合并得 (1)。

## 允许数个小胞上的放大

更一般地，设非负密度 $w\ge1$ 满足
$$
    d(w)\lesssim1,\qquad \|w\|_\infty\le\eta^{-a_1/6},
$$
其中 $a_1$ 表示 (1) 的幂 $a$。下证当 $|h_i|\le c w_i/(\eta\sqrt n)$ 时，(2) 中的逐行估计仍有额外幂 $a_1/2$。事实上对于 $|F_{l,i}|\le w_i/\sqrt n$，(1) 的右边换成 $C\eta^{2+a_1/2}$ 即可。取实闭锥标记 $X$，以 $(-\mathrm iY^0,Y^\perp)$ 为坐标，密度界为 $3w$，则 $-\kappa_4(X)\lesssim\eta^4$。对任意一处实闭锥单位读数 $Z_i$，由[单腿交错 (3)](../forecast/palette.md#同一根场的全部次数)，$l\ge1$ 时
$$
 \left|[s^{2l+1}]\frac{\mathbb E Z_i e^{sX}}{\mathbb E e^{sX}}\right|
        \lesssim (C\eta)^{2l-2} n^{-1/2}\eta^{2+a_1/2}.
$$
取固定个锥方向分出实色，对标记从时间窗 $2w$ 的固定相对邻域插值到任意复色，每阶多付 $C^{2l+1}$。偶次均为零。对数配分四次及以后按[放大的累积量 (3)](packet.md#非负权放大的代价)求和，故所用小复盘确实无零。由此
$$
          \sup_i\sqrt n\, |(\mathbb E_h Y-Ah)_i|
                               \lesssim\eta^{-1+a_1/2}.
$$
在稍小复域内沿任意逐点模至多 $1/\sqrt n$ 的列取半径 $c/\eta$ 的 Cauchy 导数，得到 (2) 的逐行项。取相位时可逐行另选列。

下面给出使整阵平方和也保持统一幂的具体范围。固定小 $\lambda'>0$，$r'=\eta^{\lambda'}$，令 $B$ 为至多 $J^2$ 个直径 $C Rr'$ 的胞之并，$J=\log(1/\eta)$。可取固定 $\theta>0$ 和 $a_2>0$，不随 $\lambda'$ 继续缩小而改变，使
$$
 \boxed{\quad
       w=\mathbf1+(r')^{-\theta}\mathbf1_B,\qquad
       |h_i|\le c w_i/(\eta\sqrt n)
       \quad\Longrightarrow\quad\text{(2) 成立，幂取 }a_2 .
       \quad}                                                       \tag{4}
$$
确实 $L_B\lesssim J^2 (r')^{3-\rho}+\eta^\epsilon$，故 $d(w)\lesssim1$ 且 $K w\asymp\mathbf1$。取 $q>1$ 满足 $q\rho<3$，取 $\theta<\min(3-q\rho,3-\rho)/2$，再令 $\lambda'$ 足够小，便有 $\|w\|_\infty\le\eta^{-a_1/6}$ 及
$$
      \max_i n^{-1}\sum_j w_j
             \left(\frac{1+|i-j|_\infty}R\right)^{-q\rho}
                  \lesssim 1+ J^2(r')^{3-q\rho-\theta}\lesssim1 .
$$
所以[小盒的正对角变换](sieve.md#对角换窗)适用，以 $w/\sqrt n$ 作为新窗列时，$V=n^{-1}w^\top K w\asymp1$，新主列单位的亏损四次根仍 $\asymp\eta$，行的 $q$ 次矩有统一上界。由[复场协方差](wide.md#结论)得 (4) 的整阵平方和。由 $w\ge1$ 还可任取较小的点场。
