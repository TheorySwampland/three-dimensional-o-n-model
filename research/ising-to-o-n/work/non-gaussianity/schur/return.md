# 首穿权上的任意固定数目额外角对

**研究推导，待复核。** [真实余图的负矩](inverse.md)可以直接支付[按入点返回余图 (4)](carrier.md#按入点返回余图)中的困难项，所需的是给**未归一**磁均值作比较。这里只控制单份右分子，不对同一右分母的若干次幂应用该估计。

## 正磁源

在零场真实余图 $\lambda$ 上记
$$
          Z_\lambda=\lambda(e^{t(z_h+\bar z_h)}),\qquad
          M_x=\lambda(\bar z_x e^{t(z_h+\bar z_h)}),
                         \quad h\ge0,\quad t>0 .
$$
$z$ 用实际半径。令 $G_\lambda(x,h)=\lambda(\bar z_x z_h)$。则
$$
                t G_\lambda(x,h)\le M_x
                             \le t Z_\lambda G_\lambda(x,h).        \tag{1}
$$
第一项直接留一次项。第二项固定正源 $t z_h$，从零引入负源 $t\bar z_h$。$\bar z_x$ 的归一均值沿此路不增，由[固定反号源的同号比较](../reconnect/pin.md#钉点后的同号源)。在只有正源时其值为 $t G_\lambda(x,h)$。

用[真实留侧余图](inverse.md#结论)的 $\Pi,E$，$h$ 为未动侧非负窗，在原图的方差有统一上界。则每个固定 $l>0$ 都有
$$
                  \int_E Z_\lambda^l\,d\Pi\lesssim_{l,t}1 .
$$
只须取 $l\ge1$。先用 Jensen 把 $l$ 放入指数，给定[镜面上的真实自旋](../slow/half.md#改动一侧的完整路径)，未动侧的条件律仍是原图条件律，留侧桥的镜面密度有界于二范数。用 Cauchy 和原图磁窗次高斯界即可。故在 [W 和 $X_s\lesssim s^3g_s$ 的两个假设](inverse.md#结论)下，对未动侧任意两点 $p,i$ 及每个固定 $l>0$，
$$
     \int_E (M_i/M_p)^l\,d\Pi
             \lesssim_{l,t} (2+|i-p|_\infty)^{C_l}.                \tag{2}
$$
由 (1)、[负矩 (1)](inverse.md#结论)及 Cauchy 得到。允许交换 $p,i$。窗 $h$ 非零时取正分母的情形。

## 中心割

沿用[真实首穿的产生算子](../splice/raise.md#产生与消去)与[首穿旋转的设置](carrier.md#结论)，在 $\beta_*$ 先过偶周期热力学极限，再沿宽二荷纪录 $R$。取 (2) 的两项假设。给定至多 $R^A$ 个首穿位置 $p\in I$，每个 $p$ 上指定右侧若干格点 $i_a(p),j_a(p)$，$1\le a\le b$，$b$ 固定。只要求 $|i_a(p)-p|_\infty\le L$。将
$$
      W_p=\prod_{a=1}^b z_{j_a(p)}\bar z_{i_a(p)}
$$
添到右侧。在中心割对每个 $\epsilon>0$，存在 $\delta>0$，使 $L\le R^\delta$ 时
$$
       \boxed{\quad
       \int\sum_{p\in I}Y_{c,p}(n)
               B_c(W_p e^{t(z_h+\bar z_h)};n)\,d\lambda
                           \lesssim_{t,A,b,\epsilon} R^\epsilon .
       \quad}                                                       \tag{3}
$$
使用和[返回余图](carrier.md#按入点返回余图)相同的右侧角方向。若两边同时反向，相近要求相应落在正腿上。式子也控制在首段乘任意模至多一的测试后对积分取绝对值。$b=2$ 且两对相同时即为该文 (4) 的小幂距离版本。

确实，先将左侧的产生算子移到右侧，粘回右侧入点多一枚 $\bar z_p$ 的真实余图。每份首段扣量后，在正配对中 $b+1$ 枚负腿至少有一枚接到辅助正场。依次指定这枚腿并提出它到辅助场的普通桥，按[实场桥的末腿公式](../amplitude/transverse.md#精确的后验与两条解析界)，剩余的 $2b$ 枚腿在实际余图上模至多一，留着实场指数取绝对值即得
$$
        0\le\lambda_*(\bar z_p W_p e^{t(z_h+\bar z_h)})
                              \le M_p+\sum_{a=1}^b M_{i_a(p)}.
$$
右边的各量都在该首段的余图 $\lambda_*$ 读取。

计入首段权时，对每个 $p$ 在最后一条割边以前是未动侧以外的一条完整桥，从 $f$ 到该边左端。其起窗总质量至多 $R^{C_0}$，穿边强度有界。按 (2) 及 $\int_E Z_\lambda^2\,d\Pi\lesssim1$，对每个 $i=i_a(p)$ 有
$$
    \int_E M_i\,\mathbf1_{\{M_i>R^\epsilon M_p\}}\,d\Pi
                     \lesssim_{l,t}
                      R^{-l\epsilon/2}(2+L)^{C_l/2}
$$
于起窗已除去总质量时。这里用 $M_i\le Z_\lambda$。先取 $l$ 使 $l\epsilon/2>A+C_0+2$，再取 $\delta>0$ 充分小，全部异常合计有界。其余部分直接由 $R^\epsilon M_p$ 支付，而
$\int\sum_pY_{c,p}H_c\,d\lambda\le\int B_c(z_f)H_c\,d\lambda\lesssim_t1$，得到 (3)。

这个比较保留了实际入步，仍缺[第二份平方权 (5)](carrier.md#第二份平方权)中给定同一有荷表时的分母比上尾。
