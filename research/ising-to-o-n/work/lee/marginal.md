# 随尺度变化的单层增长率与质量下界

取三维最近邻自由 $XY$，$\beta=\beta_\chi$，记号见[整段历史](history.md)。这里给出[按球估计开路的 $16/25$ 上极限](../large-charge/occupation.md)的定量加强，不假定任何指数存在。记 $s(h)=\log(1/M(h))$。有固定常数 $D>0$ 使
$$
 \boxed{\displaystyle
 \limsup_{h\downarrow0}
 \chi_T(h)m_T(h) M(h)^{16/25}
 \exp\left(\frac{D\,s(h)}{[\log s(h)]^2}\right)=+\infty .}            \tag{1}
$$
此外，在每个充分大的 $T$ 上都能在 $\sqrt T\le s(h)\le T$ 内找到同类下界。这里的 $D$ 未作优化。该结论不表示可以省略指数修正或把上极限换为下极限。

## 同一个场强下比较所有较小半径

记
$$
 Y_r=\sum_{x_1=0,\,|x|_\infty\le r}G(x),\qquad
 A=1+\chi m,\qquad J=\lceil1/m\rceil .
$$
对每个大整数 $R$ 及满足 $A\le R^{12/25}$ 的充分小正场，有
$$
 \boxed{\quad
 Y_R\le C R^2 M^2+
 C A\log^2(2R)\max_{1\le r\le R}
     \frac{Y_r}{r}\min\{Y_r,A\}.
 \quad}                                                            \tag{2}
$$
把 $A\le R^{12/25}$ 放宽为 $A\le C_0 R^{12/25}$ 也可，允许 $R$ 的下界依赖 $C_0$。式 (2) 同时使用 $Y_r$ 给出的壳上二点上界和访问数上界，不将两者分别用预设幂次代替。

证明沿用[加权访问矩](moment.md)的首达事件 $E$，按[整段历史 (6)](history.md)令 $\Pr(E)=H(t)/2$，远层 $t$ 在固定场强和半径后选择。将首达前每步的深度记为 $k_n=t-(z_n)_1\ge1$。仅计 $k_n\le R^2$ 的部分
$$
 W=\sum_{n<\tau,\ k_n\le R^2}\ell_n G(i-z_n).
$$
由[逐坐标压缩](../infrared/scale.md)有 $X_{2r}\lesssim rY_r$，$g(\lceil r/2\rceil)\lesssim Y_r/r^2$。这里 $Y_{2r}\lesssim Y_r$ 可直接把外环点积以 $g(r)$ 控制，而 $Y_r\gtrsim r^2g(r)$。对距离不超过 $r\le\min(J,R)$ 的加权访问用[估计 (3)](moment.md)，条件均值至多
$$
 C r\log(2R)\min\{Y_r,A\}.
$$
当 $J<r\le R$，先用[整段历史 (5)、(6)](history.md)估计 $k_n\le J$ 及 $J$ 以上的二进带，访问总数的条件均值至多 $CA r\log(2+A)$。由 $\chi\lesssim X_{C_1 J}\lesssim JY_J$，此时也有 $Y_r\ge Y_J\gtrsim A$，所以相同上界仍成立。前一式用[坐标尾界 (3)](history.md)取 $C_1$ 充分大。以半径 $R,R/2,\ldots$ 的球壳求和并作整数取整，距离不超过 $R$ 的贡献至多
$$
 C\log^2(2R)\max_{r\le R}\frac{Y_r}r\min\{Y_r,A\}.
$$

距离大于 $R$ 而 $k_n\le R$ 时，用 $G(i-z_n)\le C Y_R/R^2$ 和层访问数的上界 $C A R\log(2+A)$。对 $R<k_n\le R^2$，由[滑动红外界](../infrared/scale.md)有
$$
 G(i-z_n)\le C X_R/(R^2 k_n)\le C Y_R/(R k_n).
$$
每个深度二进带 $u\le k_n<2u$ 的条件访问数至多为 $C A u\log(2+A)$，仍是 (5)、(6) 的直接结果。因此距离大于 $R$ 的贡献至多
$C A Y_R\log^2(2R)/R$。

对所有 $k_n>R^2$ 的访问，改用[整段删减](history.md)式 (7) 的第二项，条件均值
$$
 \mathbb E\left[\sum_{n<\tau,\ k_n>R^2} R^2/k_n^2\,\middle|\,E\right]
 \le C A\log(2+A).
$$
这由上述二进带上界直接求和。利用 Markov 不等式与[条件终点概率的最大不等式](../large-charge/repeated.md#对条件终点概率取最大值)，可在 $E$ 中同时选到一条记录，$W$ 和最后这项至多为各自条件均值的固定倍数，且首达前及首达时每步均有 $\Pr(Z_1=t\mid\mathcal F_n)\le C m$。由[单点删减 (3)](../large-charge/deletion.md)望远镜并送大盒穷竭，如[加权矩推导](moment.md)得
$$
 Y_R\le C R^2 M^2+C A[1+\mathbb E(W\mid E)+\log(2+A)].
$$
因为 $A^2\log^2(2R)/R=o(1)$，可把大于 $R$ 的距离贡献吸收在左侧。又 $Y_1\ge1$，故得到 (2)。

## 下降一步

设 $p=16/25$。对每个整数半径 $R\ge2$ 写
$$
 t=\log R,\quad F(t)=\log Y_R,\quad a(t)=F(t)/t .
$$
此处 $t$ 改为对数半径。由[临界平面和下界](../large-charge/slide.md)及红外上界，
$$
 \tfrac12-O(1/t)\le a(t)\le1+O(1/t).
$$
选固定小常数 $b>0$ 使 (2) 中 $C b^2\le1/2$。由 $M$ 正轴连续且趋零，可取 $h=h_R$ 使
$$
 M=b\sqrt{Y_R}/R,\qquad
 s=\log(1/M)=t-F(t)/2+\log(1/b).
$$
这里 $h_R$ 仅指本页选择的场强。假定在该场上
$$
 \log A\le p s-D_0 s/(\log s)^2,                                      \tag{3}
$$
其中 $D_0>0$ 是待选的固定大常数。则 $A\le C_0 R^{12/25}$。由 (2) 取一个达到最大值的 $r$，得
$$
 2\log Y_r-\log r\ge F(t)-\log A-O(\log t),\quad
 \log Y_r-\log r\ge F(t)-2\log A-O(\log t).
$$
取 $B=p(1-a(t)/2)-c_1 D_0/(\log t)^2$，其中绝对常数 $c_1>0$ 充分小，使 $Bt\ge\log A+O(\log t)$ 所需的两项误差。下文只需 $t$ 大于依赖 $D_0$ 的下界。记 $a=a(t)$。首式给 $2\log Y_r-\log r\ge(a-B)t\ge c_2t$，因为 $a\ge1/2-o(1)$ 且 $B\le12/25+o(1)$。于是 $u=\log r\ge c_3t$，其中 $c_3>0$ 可绝对固定。两式合起来为
$$
 a(u)\ge \max\left\{\tfrac12+\frac{a-B}{2}\frac{t}{u},
                   1+(a-2B)\frac{t}{u}\right\}.                      \tag{4}
$$
若 $a>2B$，则直接由第二项得 $a(u)\ge1+a-2B\ge a+1/30$。若 $a\le2B$，第一项随 $u$ 递减，第二项不减，在 $u=(3B-a)t>0$ 相交。故
$$
 a(u)\ge \frac{B}{3B-a},\qquad
 \frac{B}{3B-a}-a
 =\frac{(49/25)(a-4/7)^2+
              (3a-1)c_1 D_0/(\log t)^2}{3B-a}.
$$
这个下界不要求交点位于实际半径范围内。两种情形均给绝对常数 $c_4>0$ 使
$$
 \boxed{\quad c_3 t\le u<t,\qquad
 a(u)\ge a(t)+c_4[(a(t)-4/7)^2+D_0/(\log t)^2].
 \quad}                                                             \tag{5}
$$
严格下降 $u<t$ 由严格增益和 $u\le t$ 得到。常数可预先选定，然后固定 $D_0$ 和充分大的起始半径。

## 不可能跨过整段尺度

取任意充分大的 $T$。若在 $\sqrt T\le s\le T$ 上均有 (3)，从 $R=\lfloor e^T\rfloor$ 开始重复 (5)，直至首次 $t<3\sqrt T$。在每个需要 (3) 的时刻，$3\sqrt T\le t\le T$ 确保 $\sqrt T\le s\le T$。由于每步 $u\ge c_3t$，总步数至少为 $c_5\log T$。另一方面 $x=a(t)-4/7$ 在 $[-1,1]$ 中严格增加，每步至少增加
$$
 c_4(x^2+\delta^2),\qquad \delta=\sqrt{D_0}/\log T .
$$
这种序列的长度至多为 $C/\delta$。事实上 $|x|\le\delta$ 至多停留 $1+2/(c_4\delta)$ 步，每边的区间 $2^j\delta\le |x|<2^{j+1}\delta$ 至多停留 $1+1/(c_4 2^j\delta)$ 步，求和即得。固定 $D_0$ 充分大，使 $C/\sqrt{D_0}<c_5$，得到矛盾。

因此每个充分大的 $T$ 都有某场使 $\sqrt T\le s\le T$ 且 (3) 失败。取 $D=2D_0$，用 $A\asymp\chi m$ 即得 (1)。更直接地，(3) 失效的场对应某个具体的平面和半径，并非在不同半径上分别挑选磁化和质量。
