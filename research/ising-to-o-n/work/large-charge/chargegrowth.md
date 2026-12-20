# 荷二二点和慢增长时的四阶亏损

采用[荷二增长判据](chargecriterion.md)的三维临界 XY、全空间零场自由态及常值磁窗 $M$。记 $d_R=1-\langle |M|^4\rangle/2$，$G$ 为普通点积，$K$ 为荷二二点，$X_R=\sum_{Q_R}G,\ Y_R=\sum_{Q_R}K$，
$$
 k(R)=K(Re_1),\qquad \rho_R=\frac{|Q_R| k(R)}{Y_R},\quad
 s=3-\limsup_R\frac{\log X_R}{\log R},\qquad
 t=\liminf_R\frac{-\log k(R)}{2\log R}.
$$
由[反射尺度下界](../os/reflection.md)，$1\le s\le3/2$。这里没有假设任何指数极限存在。

## 结论

对任意 $\delta>0$，全尺度成立
$$
 \boxed{\qquad d_R\ge c_\delta R^{-\delta}\rho_R^{4+\delta} .\qquad}    \tag{1}
$$
特别地，不论荷二二点是否按幂律衰减，
$$
 \boxed{\quad
 \liminf_R\frac{-\log d_R}{\log R}
 \le \min\left\{4(2t-3)_+,\ \frac{s(3-2s)}{2-s}\right\}.
 \quad}                                                               \tag{2}
$$
第二项相比[此前的纪录下界 (3)](slowdeficit.md)在 $1<s<3/2$ 严格改善。若 $t<3/2$，已由[荷二增长判据](chargecriterion.md)得到严格正常数的子列下界。若 $t=3/2$，(2) 给出一列半径，四阶亏损比任何固定负幂衰减都慢。

在剩下的 $t\ge3/2$ 分支，还有
$$
 \boxed{\quad
 \limsup_R\frac{-\log d_R}{\log R}
 \le 3-\frac{2}{5-2s}\left(3-\frac{s(3-2s)}{2-s}\right).
 \quad}                                                               \tag{3}
$$
例如 $1<s<3/2$ 时该数严格小于[原全尺度两项估计](allscale.md)的较小项。以下所有只依赖固定参数的因子均独立于半径。

## 任意半径的六点检验

沿用[六点交换证明](chargecriterion.md)的 $a=X_R/V,\ b^2=Y_R/V,\ V=|Q_R|$，$P_R=\sum_{x\in Q_R}\langle M^2\bar z_x^2\rangle^2$，$\xi=\sqrt{P_R/Y_R}$。同文的两个小盒改取中心 $\pm\lfloor R/4\rfloor e_1$、半径 $\lfloor R/40\rfloor$。仅需考虑充分大的 $R$。对跨盒点对 $x,y$，一范数距离至多 $R$，故
$$
 k(R)\le K(x-y)\le C b^2 .
$$
这也给 $\rho_R\le C$。重做该文 (7) 时，仅把正项的 $c a b^2$ 换成 $c a k(R)$，所有误差项的上界不变。记 $F=(\Re M)^2,\ U_i=(b|D_i|)^{-1}\sum_{x\in D_i}\cos(2\theta_x)$，则
$$
 \rho_R\le C\big(d_R+\xi+\operatorname{Cov}(F,U_1U_2)\big).
$$
该文 (9) 逐对反射界仍成立，求和改用 $Y_l\le Y_R$，得
$\|U_1U_2\|_2\le C\log(2R)$，且 $\|U_i\|_2\le C$。截断至 $[-L,L]$ 后协方差绝对值至多 $CL\xi$。对任意固定 $p>2$，在余项中用 $\|F-\langle F\rangle\|_p\le C_p$、乘积二范数及尾概率 $\le C/L^2$。因此
$$
 \rho_R\le C_p\big(d_R+L\xi+\log(2R)L^{-1+2/p}\big),\qquad L\ge1.        \tag{4}
$$

对任意 $\epsilon>0$ 和固定整数 $q\ge2$，[相遇矩 (1)、(4)](encounter.md)及 Hölder 给出
$$
 \xi^2\le C_{\epsilon,q}(d_R R^\epsilon)^{1-1/q}.
$$
这是因为 $U_R(\epsilon)\le R^\epsilon Y_R$，这里 $U_R(\epsilon)$ 指该文的尺度最大值。若 $C_p d_R\ge \rho_R/3$，(1) 已成立。否则取
$L=(C'_p\log(2R)/\rho_R)^{p/(p-2)}$，使 (4) 的最后一项至多 $\rho_R/3$。于是
$$
 d_R\ge c_{\epsilon,p,q} R^{-\epsilon}
  \rho_R^{\,2q(1+p/(p-2))/(q-1)}
  (\log(2R))^{-2qp/((q-1)(p-2))}.
$$
先固定足够大的 $p,q$，再取 $\epsilon=\delta/2$，吸收对数即得 (1)。有界半径可用正权四腿重合项的严格亏损处理。

若 $t\ge3/2$，由位置比较及逐壳求和 $Y_R=R^{o(1)}$。在定义 $t$ 的子列用 (1)，再令 $\delta\downarrow0$，得到 (2) 第一项。若 $t<3/2$，则直接用荷二增长判据，(2) 的左端为零。

## 慢增长时消去二阶矩的幂次代价

以下只在 $t\ge3/2$ 下工作。对每个 $r$ 取 $Q_r$ 上的归一常值磁窗 $M_r$，记
$$
 P_r^*=\sum_{y\in Q_{2r}}\langle M_r^2\bar z_y^2\rangle^2 .
$$
对任意固定 $\zeta>0$，
$$
 d_r\ge c_\zeta r^{-\zeta} P_r^* .                                   \tag{5}
$$
事实上以 $2r$ 为尺度用[相遇矩](encounter.md)，$Q_r$ 磁窗符合其上界，因为 $X_{2r}\lesssim X_r$。得
$$
 P_r^*\le C_{\epsilon,q} Y_{2r}
           ((2r)^\epsilon d_r)^{1-1/q}.
$$
由[三条同窗腿下界](../dimer-hit/rigidity.md)有 $d_r\gtrsim X_r/r^3\gtrsim r^{-3}$，故 $d_r^{-1/q}\lesssim r^{3/q}$。用 $Y_{2r}=r^{o(1)}$，先固定足够大的 $q$、足够小的 $\epsilon$ 即得 (5)。每次都是先固定所有参数及半径取自由态，最后才令半径增长。

若 $1\le s<3/2$，取 $s<p<3/2$，沿 $X_r/r^{3-p}$ 的上纪录半径应用[平均反射停止 (7)](slowdeficit.md)，其假设 $X_j/X_r\le (j/r)^{3-p}$ 对 $j\le r$ 正好满足。得到
$$
 P_r^*\gtrsim_p (X_r^2/r^3)^{-p/(2-p)} .
$$
由 $X_r\le r^{3-s+o(1)}$，代回 (5) 并令 $\zeta\downarrow0,\ p\downarrow s$ 得 (2) 第二项。$s=3/2$ 的结论也将由下面的全尺度估计给出。

## 全尺度的传递

取 $1<p<s\le3/2$。则 $B=\sup_j X_j/j^{3-p}<\infty$。用[有质量内壳 (3)–(5)](allscale.md)，每个充分大的 $R$ 都有半径 $r\le R$ 满足
$$
 X_r\gtrsim X_R/\log(2R),\quad
 r\ge R^{2/(5-2p)-o(1)},\quad
 P_r^*\ge r^{-b(p)}(\log(2R))^{-C_p}c_{p,B},
 \qquad b(p)=\frac{p(3-2p)}{2-p}.
$$
这里 $-b(p)=-1+2(p-1)^2/(2-p)$。由 (5)，$d_r\ge r^{-b(p)-\zeta}R^{-o(1)}$。在 $Q_R$ 内放置 $\gtrsim(R/r)^3$ 个不交的 $Q_r$ 平移盒，由四点亏损逐项非负及方差 $\asymp r^3 X_r$，
$$
 d_R\gtrsim (R/r)^3 (r^3 X_r/(R^3 X_R))^2 d_r
      \ge R^{-3-o(1)} r^{3-b(p)-\zeta}.
$$
取 $\zeta$ 足够小使最后的指数为正，用 $r$ 下界并令 $\zeta\downarrow0,\ p\uparrow s$ 得 (3)。若 $s=1$，用 $d_R\gtrsim X_R/R^3$ 和[反射下界 (3)](../os/reflection.md)中的 $X_R\gtrsim R^{3/2}/\sqrt{\max_{j\le R}X_j^2/j^3}$，再用 $X_j\lesssim j^2$ 只给出 $R^{-2}$。此时改用[有质量内壳的第一步](allscale.md)中的 $X_R\sum_{j\le R}jG(je_1)\gtrsim R^2$。以 $j=\sqrt{X_R}$ 为界，前段用 $G(je_1)\lesssim j^{-1}$，后段用 $\sum_{j\le R}j^2G(je_1)\lesssim X_R$（位置比较分壳），故该和至多 $C\sqrt{X_R}$。得到 $X_R\gtrsim R^{4/3}$，即 (3) 在 $s=1$ 时的界。

(1)–(3) 没有排除无穷慢的亏损消失。若不存在非高斯重构子列，荷二增长判据迫使 $Y_R=R^{o(1)}$，此时 (3) 必须成立，且上述推导对这条分支没有额外的正则性前提。
