# 仅用分离二点时的半径集中检验

**条件推导，待复核。** 取[磁窗与分离二点](../match/pair.md)的逆温和格距列，$R\to\infty$ 可为实数，$0<\beta_R\le\beta_\chi$。保留磁窗逐紧盒二阶矩有界及一对同色分离磁窗协方差有正下极限。本文不加真空流的方差条件，也不要求平坦接触的镜像窗有界。假设每对**支撑正距分离**的紧支光滑流窗二点都存在有限极限。下文考察在此基础上还缺少哪一段半径的控制。

用[法、切轴值](strip.md) $N_R(l),U_R(l)$，下标 $R$ 此处标记温度列。取
$$
 B_R(l)=\log\big[1+\log(1+l^4 U_R(l))\big],\qquad
 \mathcal E=\lim_{\eta\downarrow0}\liminf_{R\to\infty}
                    \frac1R\sum_{1\le l\le\eta R}B_R(l).
$$

## 结论

若 $\mathcal E=0$，则有模型常数 $c,\delta>0$ 使 $t_j=2^{-j}$ 时
$$
    \boxed{\quad
    \limsup_{n\to\infty}\frac1n
      \#\left\{1\le j\le n:\,
           \lim_R(t_j R)^4 N_R(\lfloor t_jR\rfloor)\ge c\right\}
                                      \ge\delta .
    \quad}                                                             \tag{1}
$$
这里计数用上密度。若还知道极限的这些无量纲轴值有任意固定倍数的指数上界 $C e^{Cj}$，则计数可用下密度。按[法向分离窗的谱下界 (3)](../match/flat.md#转移谱怎样读这组窗)，同一批指标给严格正距的镜像窗统一正下界。因而按[规范侧的二点比较](../match/flat.md#一组固定形状的法向窗)，若仅匹配每对正距分离的窗，仍须
$$
                   e_l^2L_l\longrightarrow\infty,\qquad
                   \sup_l M_lL_l<\infty.
$$
特别若一条规范侧再取列具有一致有界的二点乘子，或物理单位下反射隙趋于无穷，则有以下必要后果。只要这一再取列有全部正距分离的二点匹配，就必有 $\mathcal E>0$，且下节的异常值在该列每个充分大的格子上都要出现。

## 只须留意极慢收缩的间距

令
$$
            d_R=\big[\log\log R\,\log\log\log R\big]^{-1}
$$
于充分大的 $R$。在 $\mathcal E$ 的和中可以删去 $l<d_R R$。确实 $U_R(l)\le\beta_\chi^2$，故所删费用至多 $C d_R\log\log R=o(1)$。若 $\mathcal E>0$，则有 $c_0>0$，在所有充分大的 $R$ 上能选 $l=l(R)$ 满足
$$
 \boxed{\quad
 d_R\le l/R\longrightarrow0,\qquad
          l^4 U_R(l)\ge
             \exp\exp\!\left(c_0\frac{R/l}{\log^2(2R/l)}\right).
 \quad}                                                              \tag{2}
$$
为证，对每个固定充分小 $\eta$，总和在 $[d_R R,\eta R]$ 上至少为 $cR$。而 $\sum_{l\le\eta R}(R/l)/\log^2(2R/l)\le C R/\log(2/\eta)$，按二进段即可求和。故必有一点的 $B_R(l)$ 至少为固定正数倍的 $(R/l)/\log^2(2R/l)$。向零缓慢选取 $\eta$，并适当减小常数消掉两个对数中的一，即得 (2)。

反过来，仅需沿某条子列在 $d_R R\le l\le R$ 给出
$$
           B_R(l)\le C\frac{R/l}{\log^2(2R/l)}
$$
便有 $\mathcal E=0$。以下更稀疏的检测也够用。取 $r_0>0$ 充分小，$r_{k+1}=\exp(-1/\sqrt{r_k})$，假设沿同一子列有固定 $C,p<\infty$ 使
$$
              P_R(B_{r_k})\le C\exp(r_k^{-p})
                 \qquad(r_kR\ge8).                                  \tag{3}
$$
这里 $B_r$ 为[法向测试](../match/flat.md#一组固定形状的法向窗)，与 $B_R(l)$ 的对数读数由参数区分。每一对测试都有正距，所需半径数只按迭代对数增长。由该页 (3) 及[法切比较 (5)](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)，当 $2r_{k+1}R\le l\le 2r_kR$ 且 $r_{k+1} R\ge8$ 时，
$$
          B_R(l)\le C'(1+\log(1/r_{k+1}))
                          \le C''/\sqrt{r_k}.
$$
这里可将 $8$ 换成一个足够大的固定整常数以使用法切比较。故该段在平均中的贡献至多 $C'''\sqrt{r_k}$，可和。最后一段若 $r_{k+1} R$ 小于该整常数，直接用 $l\le2r_k R$ 及 $\log R\le C+1/\sqrt{r_k}$，仍有同样的上界。对充分靠后的段求和趋零，其前各段同 $l/R\to0$ 无交，即证。若 (3) 右边仅为 $C r_k^{-p}$，则递推还可改为 $r_{k+1}=\exp[-\exp(1/\sqrt{r_k})]$，因为费用只含 $1+\log\log(1/r_{k+1})$。

(3) 比逐个固定 $k$ 有极限多了一项随格距增长的均匀性。未能仅从每个固定正距的二点收敛推出这项均匀性。

## 取分离点态极限

由[法向分离窗 (3)](../match/flat.md#转移谱怎样读这组窗)，每个固定 $t>0$ 有
$$
          \sup_{R\text{ 充分大}} R^4 N_R(\lfloor tR\rfloor)<\infty.
$$
这里必要时用一个更小的固定二进半径及轴向单调性。切向用另一轴比较。由正转移，每阶差分可在正间隙上再取 $C_k R^{-k}$，分别抽出轴值极限 $N(t),U(t)$。说明其为原列唯一极限。对间距为固定正物理量的任意两条键，沿间距最大的坐标作反射，留两边各一段正转移。轴值上界控制两端反射范数，乘积为 $O(R^{-4})$。中间仍有正比例 $R$ 的空带，[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)使任一位置差分再取 $C/R$。故重标两点在所有离零紧集有一致有界及等度连续插值。任两聚点都由相离小窗积分唯一确定，逐键线积分的 Riemann 和与这些积分相合。这一步无需全乘子紧性、旋转协变或接触项选择。

令 $w_j=t_j^4 N(t_j)$。由两方向比较及单调性，$w_{j+1}\ge w_j/16$ 且
$$
               t^4 U(t)\le Cw_{j+2}\qquad(t_{j+1}\le t\le t_j).
                                                                         \tag{4}
$$
磁轴值可沿再取列收敛到 $G(t)$，具有[分离磁点的界](../match/pair.md#单键估计传入极限)。尤其 $0<G(t)\le C t^{-3}$ 于 $t\le1$ 成立，
$$
       D(t)=\int_0^1\log\frac{G(tu)}{G(t)}\,du,\qquad
       \limsup_n n^{-1}\sum_{j=1}^n D(t_j)\le C_0                     \tag{5}
$$
见[磁下降平均 (6)](../match/pair.md#短距离的计数)。

## 对数的对数传入极限

若 $\mathcal E=0$，可选 $\eta_m\downarrow0$ 及趋于无穷的 $R_m$ 使 $l\le\eta_m R_m$ 的费用平均趋于零。但这本身没有控制 $\eta_m R_m<l\ll R_m$。下面只对每个固定有限需求选子列，以免交换这两个极限。

先固定 $t>0$。将[对数对数判据 (1)](majorant.md#把单键判据放宽到对数的对数)用于 $R'=\lfloor tR\rfloor$。磁部分可按 $1+\log(g(l)/g(R'))$ 放大，用[格点磁上界](../match/pair.md#单键估计传入极限)及 (5) 在每个磁聚点上传递。流部分用
$$
 \log\big[1+\log(1+(R')^4 U_R(l))\big]
       \le B_R(l)+4\log(R'/l).
$$
在 $l\ge\eta R$ 的任何固定紧段上 $B_R(l)$ 的 Riemann 平均趋于
$B(s)=\log[1+\log(1+s^4 U(s))]$ 的积分。为固定有限个 $t$ 同时控制其余部分，先取所需小的固定 $\eta$，再沿 $\liminf$ 实现 $l\le\eta R$ 的费用。更精确地，由正距收敛，每个 $0<\eta<1$ 均有
$$
 \liminf_R\frac1R\sum_{l\le R}B_R(l)
  =\liminf_R\frac1R\sum_{l\le\eta R}B_R(l)+\int_\eta^1B(s)\,ds .
$$
$\mathcal E=0$ 即给左边有限且恰为 $\int_0^1 B(s)ds$。沿实现左边的一列再取磁聚点，就同时有所有固定 $t\le1$ 的内段平均收敛。故
$$
 t^4N(t)\ge \exp\{-\exp[C(1+D(t)+\int_0^1 B(tu)du)]\}
                   \qquad(0<t\le1).                               \tag{6}
$$

## 从轴值到短距计数

若 (1) 左边的上密度小于 $1/64$，对充分大的 $n$，$[n,2n]$ 中总有一项 $w_k<c$。所以 $w_n\le C16^n$。以下只须在 $w_n\le C'e^{C'n}$ 的条件下证明下密度不小于 $1/64$。反设有任意大的 $n$ 满足 $1,\ldots,n$ 中 $w_i\ge c$ 的项少于 $n/64$。给每段相连的这些项向前再覆盖同样多步，覆盖数至多 $n/32$。按 (5) 可在 $[n/8,n/4]$ 中选未被覆盖的 $j$，使 $D(t_j)\le C_1$，$C_1$ 为模型常数。若 $j\le i\le n/2$，则 $w_i\le c16^{i-j}$。确实，对被标记的 $i$ 从右侧最近的未标记项反推即可，该段长不超过 $i-j$，且不可能触及 $n$。

取 $c\le1$，用 (4) 按二进壳求和，
$$
 \int_0^1 B(t_j u)\,du
 \le C\sum_{k\ge0}2^{-k}\log[1+\log(1+Cw_{j+k+2})]\le C_2 .
$$
对 $j+k+2\le n/2$ 用刚得的 $16^{k+2}$ 界，余段按 $C'e^{C'(j+k+2)}$，贡献随 $n\to\infty$ 趋零。于是 $C_2$ 可取模型常数。取 $c<\exp[-\exp(C(1+C_1+C_2))]$，就与未被覆盖的 $w_j<c$ 及 (6) 矛盾。这给 (1)。结论读的是严格正距的窗，(2) 记录了若仍想绕开这些下界，原格内侧必须出现的量级。
