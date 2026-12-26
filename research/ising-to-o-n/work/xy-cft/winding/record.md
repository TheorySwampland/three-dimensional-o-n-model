# 普通与二荷的增长纪录，及平方可积的非高斯列

**研究推导，待复核。** 三维最近邻 XY，在 $\beta_\chi$ 的零场全格自由态。取
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad
 K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,\quad Q_R=[-R,R]^3\cap\mathbb Z^3.
$$
写 $a_R=X_R/R^3,\ g_R=G(Re_1),\ b_R=\sqrt{K(Re_1)}$。这里 $a_R$ 与[普通增长纪录](../drift/record.md)一致。定义
$$
 \mathcal B_\rho(R)=\max_{1\le s\le R}(s/R)^\rho b_s,\qquad
                      3/2<\rho<3.
$$
$A_R$ 表示[无限臂](../../embedding/association/residence-power.md)在 $Re_1$ 的一访概率，写 $\tau_R=A_R/a_R,\ t_R=A_R/g_R$。本页不要求有全格距极限。

## 两方向的纪录传递

取二进 $R$。余下半径可取任意正整数，二进条件由位置单调性补到全部整数只改常数。

* 若 $p>1$ 且
$$
           X_s/X_R\le C_0(s/R)^p\qquad(s\le R),
$$
  则对 $\max(3/2,4-p)<\rho<3$，
$$
 \boxed{\qquad
    \mathcal B_\rho(R)\lesssim b_R,\qquad
    t_R\asymp\tau_R\asymp b_R/a_R .
 \qquad}                                                           \tag{1}
$$
* 反过来，若某个 $0<\sigma<3$ 有
$$
             b_s/b_R\le C_0(R/s)^\sigma\qquad(s\le R),
$$
  则
$$
 \boxed{\qquad X_s/X_R\lesssim(s/R)^{3-\sigma}
                                    \qquad(s\le R).\qquad}        \tag{2}
$$

常数允许依赖已固定的指数及 $C_0$。

**证明 (1)。** 只在二进半径中取 $\mathcal B_\rho(R)$ 的最大点 $u$，所得最大值与原值可比。则 $\mathcal B_\rho(u)\lesssim b_u$，由[合格壳比较 (3)](../../embedding/association/residence-power.md)有 $A_u\asymp b_u$。且 $g_R\asymp a_R$，由普通历史先删去足够小的固定比例内盒，再用轴向对数凸性向外推即可。对 $u<R$，用[不需高斯性的两端比较 (3)](../../non-gaussianity/ratio/arm.md#两种端点)及上述多标记上界，
$$
   (u/R)b_u/a_u\lesssim (u/R)\tau_u\lesssim t_R
       \lesssim\mathcal B_\rho(R)/a_R
       \lesssim(u/R)^\rho b_u/a_R .
$$
由 $a_u/a_R\le C_0(R/u)^{3-p}$，得到 $(R/u)^{\rho+p-4}\lesssim1$。故 $R/u$ 有界。在 $u$ 处用一次固定倍率的合格壳比较，得 (1)。这里的指数较[全部磁窗满足 Wick 时的估计](../../non-gaussianity/ratio/record.md)宽，但只看当前普通增长纪录。

**证明 (2)。** 取 $\max(\sigma,3/2)<\rho<3$，$R=2^n$，在 $r_j=2^j$ 写
$$
    U_j=\max_{i\le j}2^{-\rho(j-i)}a_{r_i},\qquad
    B_j=\max_{i\le j}2^{-\rho(j-i)}b_{r_i},\qquad
    Q_j^*=B_j/U_j ,
$$
指标从零起。由[两个历史值之比 (2)](../drift/ratio.md#任意前两尺度的单向界)，$Q_n^*\lesssim Q_i^*$ 对所有 $i\le n$ 成立。又由 $b$ 的假设有 $B_i/B_n\lesssim 2^{\sigma(n-i)}$。因而
$$
                     U_i/U_n\lesssim 2^{\sigma(n-i)} .
$$
在 $U_n$ 的最大点 $k$，左边取 $i=k$ 时为 $2^{\rho(n-k)}$，故 $n-k$ 有界，$U_n\lesssim a_R$。由 $a_{r_i}\le U_i$ 即得 (2)。

## 同一列的两个性质

设有固定 $\epsilon>0$ 和 $C_0<\infty$，在趋于无穷的二进半径上满足
$$
           Y_s/Y_R\le C_0(s/R)^\epsilon
                                    \qquad(1\le s\le R).           \tag{3}
$$
可以把 $\epsilon$ 缩小到 $(0,1)$。那么沿这列有
$$
 \boxed{\qquad
       X_s/X_R\lesssim(s/R)^{(3+\epsilon)/2},\qquad
       1-\frac{\langle|\sum_{Q_R} z_x|^4\rangle}
                   {2\langle|\sum_{Q_R} z_x|^2\rangle^2}\ge c>0 .
 \qquad}                                                          \tag{4}
$$
特别，方差归一磁场的任一收敛子列都非高斯，且原格二点在磁场单位下局部强 $L^2$ 收敛，平方泡图的内尺度尾有一致正幂。

事实上，取 $\eta>0$ 充分小，(3) 给 $K(\lfloor\eta R\rfloor e_1)\gtrsim Y_R/R^3$。同轴半距处还有由位置单调性给出的相反上界，按对数凸性推至 $R$，得 $b_R^2\asymp Y_R/R^3$。而 $b_s^2\lesssim Y_s/s^3$，故能在 (2) 用 $\sigma=(3-\epsilon)/2$。第二项是[二荷增长的四阶下界 (2)–(3)](../../large-charge/chargecriterion.md#有限尺度形式)。该文也说明如何用一个固定光滑非负测试读出四阶差。第一项给每个固定紧集上的分片二点上界 $C(|x|+R^{-1})^{-(3-\epsilon)/2}$，平方可积。结合[分离点收敛](../../ward/flux/chart.md)即可。

因此只要 $\limsup\log_R Y_R>0$，取更小的 $\epsilon$，在 $Y_R/R^\epsilon$ 的二进纪录上就同时得到 (4)。这样的指标在某列二进前缀内还占正比例，因为 $Y_{2R}/Y_R$ 一致有界，每次刷新带来的对数增益有上界。未在此证明二荷和有正幂增长。

## 若二荷和次幂增长

已知[一访平方和比较](../../xy-threshold/dormant/residence.md#结论)给 $Y_R\to\infty$。若 $Y_R=R^{o(1)}$，在任何固定 $C_0$ 的三半普通纪录上，即 $X_s/X_R\le C_0(s/R)^{3/2}$，有
$$
   \boxed{\qquad
          R^{3/2} b_R=R^{o(1)},\qquad
          t_R\asymp b_R/a_R= R^{3/2+o(1)}/X_R .
   \qquad}                                                         \tag{5}
$$
上界由位置单调性。为得下界，取[跨壳比较 (1)](../../embedding/association/transit.md)，小端固定为任一充分大半径，大端 $R=2^n$。该处 $D^*_{i,n}\lesssim D_n=R^{-3/2}X_R$，指数加权平方和 $B=2^{o(n)}$，后者只用到 $Y_{2^j}=2^{o(j)}$ 和一个固定指数的几何尾。故 $t_R\ge 2^{-o(n)}/D_n$。由 (1) 得 (5)。

由[普通纪录 (3)](../drift/record.md#全部前缀)，(5) 在每个前缀的一个超三半纪录都可用。在这样的尺度 $R$，对固定正比例壳内两端，$b_R$ 的归一可由单点读出，但 $Y_R$ 可能主要来自早先的壳。仅知 (5) 不能在[相遇的二阶矩](../../large-charge/encounter.md)中把全部早先尺度换成当前的 $R^3 b_R^2$。
