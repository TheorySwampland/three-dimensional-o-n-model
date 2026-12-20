# 一访与荷二的温区可和估计

三维最近邻零场铁磁 XY 取自由盒热力学极限。设
$\beta_\chi\le a<b\le\beta_m$，横线表示 $[a,b]$ 中的均值。写
$$
 \begin{gathered}
  G_s(x)=\langle z_x\bar z_0\rangle_s,\quad g_s(r)=G_s(r e_1),\quad
  k_s(r)=\langle z_{r e_1}^2\bar z_0^2\rangle_s,\quad
  X_r(s)=\sum_{Q_r}G_s,\\
  A_s(x)=\lim_{|y|\to\infty}
            \frac{\langle z_x^2\bar z_0\bar z_y\rangle_s}{G_s(y)},
     \quad t_s(x)=A_s(x)/G_s(x),\quad r_j=2^j .
 \end{gathered}
$$
$A_s$ 是普通无穷单臂的一访概率。距离取最大范数。下文给出保留温度均值的两条估计，仍是研究推导，待复核。

## 结论

固定 $0<\eta<1/2$，取充分大的固定二次幂 $D$，定义
$$
 \begin{aligned}
 V_j(s)&=\max_{0\le i\le j}2^{-\eta(j-i)}
                                r_i^{3/2}\sqrt{k_s(r_i)},\\
 T_j(s)&=\sup_{|x|\ge r_j/D} t_s(x).
 \end{aligned}
$$
有
$$
 \boxed{\qquad
 \sum_{j\ge0}\frac{r_j^{5/2}g_a(r_j)^2}{\overline V_j}
   +\sum_{j\ge0}\frac{r_jg_a(r_j)}{\overline T_j}
                  \ \le\ \frac{C_\eta}{b-a}.
 \qquad}                                                            \tag{1}
$$
各分母为正，且由[单臂融合](../zero.md)和[联合极限](../coherence.md#融合系数的上半连续性)，$T_j(s)\to0$ 在闭温带一致成立。具体地，若不然，取违例的一列 $x,s$，再对每个 $x,s$ 先按定义选充分远的 $y$；因 $G_s(y-x)/G_s(y)\to1$ 在固定 $s,x$ 成立，两个远端到融合点的相对三点函数就违背该联合极限。$s$ 的可测性由[一荷系数连续性](../coherence.md#一荷的联合极限)得到。

特别地，若 $k_b(r)\le C(1+r)^{-3}$，则
$$
                 \sum_{j\ge0} [r_j^{5/4} g_a(r_j)]^2<\infty .
$$
只知道 $k_b(r)\le r^{-3+o(1)}$ 时，仍有 $g_a(r)\le r^{-5/4+o(1)}$，这最后一个指数界也可由[两温度单尺度估计](../../infrared/harmonic.md)得到。

还有一个无需任何普通二点倍增假设的推论。设 $D_j>0$，对所有 $i\le j$ 有
$$
      D_i/D_j\le C_0\,2^{\delta(j-i)},\qquad 0\le\delta<1/2 ,
$$
并且所有 $s\in[a,b]$、$j\ge0$ 都有 $\sqrt{k_s(r_j)}\le D_j g_s(r_j)$。则
$$
        \boxed{\qquad
                    \sum_{j\ge0}\frac{r_j g_a(r_j)}{D_j}
                         \le \frac{C(C_0,\delta)}{b-a}.
               \qquad}                                              \tag{2}
$$
例如可取幂次乘任意固定对数幂，或 $D_j=C(1+j)^{-\xi}$，$\xi>0$。与[跨尺度权](../../infrared/chain.md)比较，(2) 不取普通二点在相邻尺度的比值，也不要求含 $D_j$ 的尾和可和。

## 所有内壳同时付费

省去 $s$ 下标。取固定 $B$ 为足够大的二次幂，使
$g(Br)\le g(2r)/2$ 对所有整数 $r\ge1$ 成立，见[预测的逐点比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。取 $D=4B$，$L=\log_2 D$。对 $L\le j\le n$ 取
$$
 R=r_n,\qquad y=R e_1,\qquad r=r_j/D .
$$
在每条横坐标 $z_1=0,\ |z|\le r/2$ 的直线上取
$u=t e_1+z,\ v=u+e_1,\ r\le t<Br$。记
$$
   G(u)=P,\qquad G(v)=Q,\qquad G(y-u)=E,\qquad G(y-v)=F.
$$
由位置比较，$P\ge Q,\ F\ge E\ge g(R)$。设
$H_{0y}(u)=\langle z_u^2\bar z_0\bar z_y\rangle$。由[单边行列式](../../infrared/sharpness/charge.md#有限图的行列式界)及[有限移荷](../../embedding/energy.md#有界电荷的局部换位)，
$$
     \operatorname{Cov}(C_{0-y}, C_{u-v})
         \ \ge\ c\,\frac{F^2(P-Q)^2}{H_{0y}(u)} .                    \tag{3}
$$
每一条线上，$P-Q$ 之和至少为 $g(2r)/2$，$\sqrt P-\sqrt Q$ 之和至少为 $(1-1/\sqrt2)\sqrt{g(2r)}$。

第一种分母估计来自[同号三角式 (3)](../../embedding/association/three-shell.md#不同根的一次损失)，
$$
          H_{0y}(u)\le PE[t_s(u)+t_s(y-u)]\le 2PF T_j(s).
$$
代入 (3) 得 $c g(R)(\sqrt P-\sqrt Q)^2/T_j(s)$ 的下界。沿线 Cauchy–Schwarz 后数至少 $r^2$ 条线，得到壳下界
$c g(R)r_j g(r_j)/T_j(s)$。

第二种分母估计是
$$
                    H_{0y}(u)\le C_\eta
                    \frac{X_R}{R^3}\,r_j^{-3/2}V_j(s).               \tag{4}
$$
用[任意两端的近腿估计 (1)](../../large-charge/nearleg.md)即可。该估计正文取磁化率起点，这里说明其证明对整个闭温带的适用性。直至其 (1) 证毕，只用位置比较、反射、同号与普通腿交换、三标记配对和有限图的混合链。普通二点所用的 $g(l)\lesssim X_l/l^3$ 及固定倍率的 $X_{cl}\asymp_c X_l$ 在每个自由态由位置比较成立。该证明 (5) 中对远端平均的链质量只需 $X_{2l}\lesssim X_l$，(7) 中的标记换色只用固定荷数的配对及 $\beta$ 的紧区间。分格迭代中首个 $k_s(1)$ 在闭温带由单边下界一致离零。故其 (1) 的常数可统一；不需要该文后面的指数推论。这里近距在 $[r,Br]$，远距与 $R$ 可比，故把近壳指标换成 $j$ 的代价有固定上界。

称 $n$ 在当前 $s$ 下合格，若 $g(R)\ge c_* X_R/R^3$，其中 $c_*>0$ 是稍后选定的小常数。此时 (4) 代入 (3) 后用 $(P-Q)^2$ 沿线求和，壳下界为
$c_{\eta,c_*} g(R) r_j^{5/2}g(r_j)^2/V_j(s)$。

各壳重叠次数有固定上界。有限图微分后只取这些非负项，在温度区间上积分再过自由极限，得到同一个满测温度集上同时对每个 $n$ 有
$$
 \begin{aligned}
  (\log g_s(r_n))'&\ge c\sum_{j=L}^n
                \frac{r_j g_s(r_j)}{T_j(s)},\\
  (\log g_s(r_n))'&\ge c_{\eta,c_*}\sum_{j=L}^n
                \frac{r_j^{5/2}g_s(r_j)^2}{V_j(s)}
                              \qquad(n\text{ 合格}).
 \end{aligned}                                                       \tag{5}
$$
此处满测集只用各个 $n$ 的单调性和 Lebesgue 微分。第二式的合格条件在有限项协方差下界传到全格后才用，未对随温度改变的指标集求导。

## 温度均值的分母

以下统一处理 (5)。第一式用 $(p,d_j,H_j)=(1,r_j,T_j)$，第二式用 $(2,r_j^{5/2},V_j)$。给定 $N\ge L$，置
$$
 \begin{gathered}
 u_j=\frac{d_j g_a(r_j)^p}{\overline H_j},\qquad
 b_j(s)=u_j\left(\frac{g_s(r_j)}{g_a(r_j)}\right)^{p/2},\qquad
 B_n(s)=\sum_{L\le j\le n} b_j(s),\\
 Z_N(s)=\sum_{L\le j\le N} u_j H_j(s)/\overline H_j .
 \end{gathered}
$$
有 $\overline Z_N=B_N(a)$。在 (5) 相应的行中，Cauchy–Schwarz 给
$$
          (\log g_s(r_n))'\ge c\, B_n(s)^2/Z_N(s),\qquad n\le N.    \tag{6}
$$
因为每个 $b_j^2$ 等于 (5) 中对应的被加数乘 $u_j H_j(s)/\overline H_j$。

第一式保留全部 $n$。第二式只保留合格 $n$，说明这不会损失总和中太多的质量。此时
$$
        b_n(s)=r_n^{5/2}g_a(r_n) g_s(r_n)/\overline V_n.
$$
此式也用于 $n<L$，该有限段之和有统一上界。$n$ 不合格时由位置比较分壳，
$$
  \begin{aligned}
        g_s(r_n)&\le C c_*\sum_{0\le j\le n}2^{-3(n-j)}g_s(r_j),\\
        b_n(s)&\le C c_*\sum_{0\le j\le n}
                          2^{-(1/2-\eta)(n-j)} b_j(s).
  \end{aligned}
$$
第二式用了 $g_a(r_n)\le g_a(r_j)$ 与 $\overline V_n\ge2^{-\eta(n-j)}\overline V_j$。首壳吸收原点时由 $g_s(1)$ 一致离零。取 $c_*$ 足够小，当 $B_N(s)$ 超过一个固定常数时，不合格项在 $L\le n\le N$ 的总和至多 $B_N(s)/2$。

因而只要 $B_N(a)$ 超过该常数，整个区间上均有
$$
        B_N'(s)\ge\frac c{Z_N(s)}
                     \sum_{n\text{ 保留}} b_n(s)B_n(s)^2
                 \ge c'\frac{ B_N(s)^3}{Z_N(s)}
                   \quad\text{几乎处处}.                            \tag{7}
$$
最后只要用保留项自身的前缀和替换 $B_n$ 并按立方差求和。单调函数 $-1/B_N^2$ 的总增量至少为它几乎处处的导数积分，故
$$
        B_N(a)^{-2}\ge c\int_a^b Z_N(s)^{-1}\,ds
                            \ge c(b-a)/B_N(a).
$$
再送 $N\to\infty$，有限首段由单边正下界及 $T_j(s)$ 的固定位置下界吸收，得到 (1)。后一固定位置下界也可由 $A_s(x)\ge G_s(x)^2$ 得到，这是[通行点一、二矩](../../infrared/sharpness/flow.md#通行点及其矩)及 Jensen。

## 用确定的荷比上界

在 (2) 的假设下选取 $\eta<1/2$ 使 $2\delta<1/2+\eta$。此次记
$$
        b_j(s)=\frac{r_j g_s(r_j)}{D_j},\qquad
        B_n(s)=\sum_{L\le j\le n} b_j(s) .
$$
$D_j$ 在有限首段上有统一正下界。展开 $V_j$ 中的最大值再用所给的荷比上界，
$$
 \begin{aligned}
  \sum_{j=L}^n \frac{V_j(s)}{\sqrt{r_j}\,D_j^2}
    &\le \sum_{j=L}^n\sum_{i=0}^j
          2^{-(1/2+\eta)(j-i)}
          \frac{D_i^2}{D_j^2} b_i(s)\\
    &\le C(C_0,\delta)\big(1+B_n(s)\big).
 \end{aligned}
$$
故在 (5) 第二式对内壳用 Cauchy–Schwarz，得合格 $n$ 上
$$
                (\log g_s(r_n))'
                        \ge c B_n(s)^2/(1+B_n(s)).
$$
不合格的质量估计此时更简单，$b_n(s)\le C c_*\sum_{j=0}^n 2^{-(2-\delta)(n-j)} b_j(s)$。选足够小的 $c_*$。若 $B_N(a)$ 超过固定常数，保留项仍至少占一半。求和得到 $B_N'\ge c B_N^2$ 几乎处处，积分 $-1/B_N$ 即为 (2)。

(1) 的分母只用到闭温区上的均值，未假定不同温度的二点函数有统一比较；(2) 的荷比上界则是逐温度假设。这些必要条件尚未互相矛盾，仍缺从原模型自身推出足够快的融合衰减。
