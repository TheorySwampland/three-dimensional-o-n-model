# 用同盒四阶亏损修正单根命中纪录

**原格定理，研究推导待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，取全格零场自由态。沿用[近纪录的超三半增长](record.md)的 $x_j=\log_2 X_{2^j}$、$X_s=\sum_{i\in Q_s}G_\infty(0,i)$、$a_j=\log_2 A_L(2^j)$、$D_j$ 及 $J_j$。$A_L$ 是[从任一弱根至全部真实场端的命中比较常数](height.md)。$L$ 取充分大的固定整数。

## 结论

存在固定 $\sigma>0$ 使
$$
 \boxed{\quad
   \sup_s A_L(s)<\infty,\qquad
        X_t/X_s\lesssim(t/s)^{3/2+\sigma}\quad(1\le t\le s),
           \qquad\inf_j D_j>0 .
 \quad}                                                            \tag{1}
$$
这三项均不要求磁场全列收敛。因此盒方差归一的任一磁场弱聚点都非高斯。由[两头首入的区间比较](interval.md#只给普通盒和)，真二荷磁化率也有全尺度正下幂，故有[齐次场上下界](history.md)、[标准柱曲率界](../column/history.md#只检验真二荷磁化率)及[两弱端普通桥命中界](product.md)。本页没有证明磁场聚点唯一或任何指数的精确值。

从[任意尺度的单根命中 (1)](../twoleg/complete.md)取得第一项后，另两项只须一段短证。对任意 $n\ge N$，在[近纪录 (1)](record.md)中只要 $N$ 足够大就可用统一容差，因为 $0\le a_i\le C$。于是该文 (2) 直接给第二项，余下短段与非二进半径由单调性补齐。再取 $D_j$ 的历史最小点，按[亏损放大 (7)](../recurrent/chain.md#去掉全部接触)即可排除其趋零，详见[普通盒和的推论](interval.md#只给普通盒和)。

以下独立地一并证明 (1)，只用近纪录论证及其上游，不要求另有高斯区间的停后时间比较。

## 新纪录右端的全部普通历史

写
$$
        z_j=-\log_2 D_j,\qquad S_j=a_j+\varepsilon z_j .
$$
因 $0<D_j\le1$，两项均非负。由[四窗亏损比较 (1)](../virial/four.md#两组可能碰撞的腿)，存在 $B<\infty$ 使 $|z_j-z_{j-1}|\le B$。取 $\varepsilon>0$ 足够小，$\varepsilon B$ 小于[近纪录 (1)](record.md)的容差。若 $S_n$ 为历史最大值，则
$$
                  a_n-a_i\ge-\varepsilon B(n-i)\quad(i\le n).
$$
因此对每个 $1\le N\le n$ 均满足所引近纪录条件。取固定的 $0<c<1/8$ 充分小，可得
$$
          x_n-x_i\ge(3/2+2c)(n-i)-C_0\qquad(i\le n),              \tag{2}
$$
$C_0$ 与纪录无关。设
$$
         H_j=\max_{i\le j}\{(3/2+c)(j-i)-x_j+x_i\}.
$$
这里 $H_j$ 是一项历史亏量。由[滑动红外](../../infrared/scale.md)，存在固定 $C_1$ 使
$$
                     x_j-x_i\le2(j-i)+C_1\qquad (i\le j).
$$
固定 $M>\max(C_0,C_1)+2$。由[高斯聚点的亏损放大 (7)](../recurrent/chain.md#去掉全部接触)，有固定 $k_0$，对每个固定 $k\ge k_0$，
$$
 \boxed{\qquad
     H_j\le M,\quad D_j\to0,\quad j\to\infty
       \quad\Longrightarrow\quad
                  z_{j-k}-z_j\ge c k
             \quad\text{最终成立}.
        \qquad}                                                    \tag{3}
$$
取该文 $\rho=3/2-c$ 及 $t=2^{-k}$，则比值上极限至多 $C_M 2^{-2ck}$。二进历史给全部整数历史只需补相邻半径，常数对全部 $k$ 一致。对于固定 $k$，(3) 等价于存在固定充分小的亏损门槛及固定充分大的指标门槛，超过指标且低于亏损门槛时即有该下界。

## 纪录本身的亏损不能趋零

假定有 $S_n$ 纪录趋于无穷。先排除 $D_n\to0$ 的子列。给定任意充分大的固定 $k_*$，在 $i\le n-k_*$ 内取 $x_i-(1+\alpha)i$ 的最大点，$\alpha$ 是[首越增量](height.md#在全部高斯的区间上)所取的指数。因此 $J_i=0$，且 $k=n-i$ 满足
$$
             k_*\le k\le C_2 k_* .
$$
事实上由 (2)，
$$
 (1/2+2c-\alpha)k-C_0
    \le x_n-x_i-(1+\alpha)k
    \le (1-\alpha)k_*+C_1 .
$$
由于 $k$ 只在固定有限范围内变化，(3) 与纪录给
$$
                 a_n-a_i\ge\varepsilon(z_i-z_n)
                                   \ge\varepsilon c k .
$$
而由[普通历史起点的区间小幂 (12)](../column/height.md#从一个有普通历史的半径开始)，
$$
       a_n-a_i\le(\varepsilon c/2)k+C_{\varepsilon,c}
                              \qquad(J_i=0).
$$
在选择 $k_*$ 时已可令这两式矛盾。故只剩沿子列 $D_n\ge d_*>0$，即 $z_n$ 有界，$a_n\to\infty$。

## 纪录末段的亏损又必须指数回升

此时对所有 $i\le n$ 均有 $a_n\ge a_i-C$，因为 $z_i\ge0$。取 $N=\lfloor a_n/20\rfloor$，$N\to\infty$ 且 $N\le n$，后者也可由[区间小幂](../column/height.md#从一个有普通历史的半径开始)从零起步得到。在 $(n-N,n]$ 上，[近纪录证明的末段结论](record.md#非高斯部分的最后位置)适用。对数容差可取 $C/N$，且 $a_n/N$ 有正下界。因此
$$
   x_n-x_{n-N}=2N-o(N),\qquad
       \#\{j\in(n-N,n]:D_j>d\}=o(N)
                                      \quad(\text{每个固定 }d>0).   \tag{4}
$$
第二项由每份经验极限全高斯及 $D$ 的连续性得到。

现证有固定 $0<\theta<1/4$，在最后 $\lfloor\theta N\rfloor$ 档除去 $o(N)$ 个位置外，都有 $H_j\le M$。若 $j\ge n-\theta N$ 且 $i<n-N$，由 (2) 得
$$
 x_j-x_i-(3/2+c)(j-i)
       \ge c(j-i)-(1/2-2c)(n-j)-C_0-C_1 .
$$
取 $\theta$ 充分小，右侧最终为正。对 $n-N\le i\le j$，令
$$
         b_j=2j-x_j,\qquad
             B_j=\max_{n-N\le l\le j}b_l .
$$
此处 $b_j$ 只在这一段表示普通盒和的增量差。则 $0\le B_j-b_j\le C_1$，且由 (4)，$B_n-B_{n-N}=o(N)$。若 $H_j>M$，必有上述某个 $i<j$ 使
$$
                  B_j-B_i>(1/2-c)(j-i).
$$
从最右违反位置开始选一段见证区间 $(i,j]$，每次跳过整段。所选不交区间总长至多 $(B_n-B_{n-N})/(1/2-c)=o(N)$。故断言成立。

在 $[n-\theta N,n-\theta N/2]$ 中取一枚 $i$ 满足 $H_i\le M$，于是 $J_i\le M$。固定一次 $k\ge k_0$。由 (3)、(4) 及刚证的断言，$(i,n]$ 内除 $o(N)$ 个位置外均有 $z_{j-k}-z_j\ge ck$。例外项也至少为 $-Bk$。求和并用两端各 $k$ 项的相邻差界，得
$$
          k(z_i-z_n)+O(B k^2)
                =\sum_{j=i+1}^n(z_{j-k}-z_j)
                \ge ck(n-i)-o(N).
$$
因此 $z_i-z_n\ge c(n-i)/2$。由 $S_n$ 是纪录，
$$
                     a_n-a_i\ge\varepsilon c(n-i)/2 .
$$
这与 (12) 从 $J_i\le M$ 出发取上幂 $\varepsilon c/4$ 矛盾，因 $n-i\to\infty$。

故 $S_j$ 有界。由非负性，$a_j,z_j$ 均有界，单根命中比较通过[固定倍率覆盖](../column/height.md#从一个有普通历史的半径开始)延至全部整数。第二项由开头的短证得到，证完 (1)。
