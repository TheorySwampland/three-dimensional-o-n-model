# 相隔两点的实场响应及其对化学势的反馈

**研究推导，待复核。** 三维最近邻铁磁，任意固定有限 $N\ge2$。齐次正场 $hX$，写 $T_h$ 为单轴横向二点，$H_h$ 为纵向协方差，$B_h=T_h+H_h$，$D_h=T_h-H_h$。取
$$
     M=M(h),\quad \chi=M/h,\quad
     \xi^2=(6\chi)^{-1}\sum_y |y|_2^2 T_h(y),\qquad
                  \delta=1-hM'/M .
$$

## 距离平方的因子

对任意正紧逆温区间，$0<h\le1$，在每个 $d=|y|_\infty\ge1$ 有
$$
 \boxed{\qquad
       |\partial_h\sqrt{B_h(y)}|
              \ \lesssim\ \chi\,\min\{\sqrt\delta,\ \xi^2/d^2\}.
       \qquad}                                                      \tag{1}
$$
导数界也按任意正场间的积分差解释。距离一项使平方误差可以在三维求和。这一步不要求 $\beta$ 在发散集。

确实由[两荷源的混合三阶式](../neutrality/slab.md#任意两张正荷源表)及两表反向缩放不变性，沿实场射线有
$$
     |\partial_h\sqrt{B_h(y)}|
          \le \sum_z\sqrt{D_h(z) B_h(y-z)} .
$$
先在有限周期图用 $\sqrt{B_h(y)+\varepsilon}$，由[正场一致指数尾](../disorder/overlap.md#正场尺度)在每个固定正紧场区间送体极限，再送 $\varepsilon$ 到零。因 $\sum D_h=\chi\delta$，$\sum B_h\le2\chi$，得到第一项。

另一方面 $0\le D_h,B_h\le2T_h$。由[局部轴向平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)有
$$
    T_h(z)\le T_h(n e_1)\lesssim \chi\xi^2/n^5
                      \quad(n=|z|_\infty\ge1).
$$
该处只在轴点的 $\varepsilon n$ 邻域内平均。齐次正场仍保留相同反射，$Y$ 的均值仍为零。故将该文局部不等式乘 $n^5$，近轴球的项至多 $C_\varepsilon\chi\xi^2$，递推项为 $C\varepsilon n^5T_h(\lfloor c n\rfloor e_1)$，取 $\varepsilon$ 小可吸收。小 $n$ 由 $\xi$ 一致离零处理。现在将卷积拆开。

* 若 $|z|_\infty\le d/2$，远端平方根至多 $C\sqrt\chi\,\xi/d^{5/2}$。近端平方根之和用权 $(1+|z|_\infty)^2$ 的 Cauchy，至多 $C\sqrt\chi\,\xi d^{1/2}$。换端亦同。
* 其余点两端都在半径 $d/2$ 以外，各自的尾和至多 $C\chi\xi^2/d^2$，再用 Cauchy。

这给 (1) 的第二项。

## 全尺度改进

取 $\beta\in\mathcal D_N$，$m_*(\beta)=0$。取[异号分层](opposite.md)的 $R,\ell=\log R,L=\lceil40R\ell\rceil,a=R^3g(1/R)$，记 $C_0=C(R)$。则 $a\le1/2$ 时
$$
    \boxed{\qquad
       G(8Le_1)\lesssim (C_0/R^3)\,a^{3/2}\ell^3 .
         \qquad}                                                     \tag{2}
$$
因 $G(8Le_1)\gtrsim L^{-2}$，这给 $a\gtrsim(R/C_0)^{2/3}\ell^{-10/3}$。与 $C_0\lesssim R^2$ 合并，在所有足够小的化学势与定荷密度上有
$$
 \boxed{\qquad
      g(\mu)\gtrsim |\mu|^{11/3}\log^{-10/3}(1/|\mu|),\qquad
      e(v)\lesssim |v|^{11/8}\log^{5/4}(1/|v|).
   \qquad}                                                          \tag{3}
$$
$a>1/2$ 时首式自动成立。共轭计算与[异号分层 (2)](opposite.md#结论)相同，且每个固定有序点也满足 (3)。这里没有得到正刚度。

以下可设 $a\le\ell^{-2}$，否则 (2) 直接来自 $G(8Le_1)\lesssim C_0/(R^3\ell)$。沿用[平台区间](../neutrality/plateau.md#两个场端的估计)的 $x=R^3hM(h)$。在 $a^3\le x\le1$ 内，
$$
 \chi(h)\asymp C_0,\qquad
 \xi^2\lesssim R^2(1+a/x),\qquad
 \delta\lesssim x^{2/5}+(a^3/x)^{1/5}.
$$

## 先从零场回到实场

取 $k=17/13$，$q=a^k\sqrt\ell$。在 $d=|y|_\infty\ge8L$，$a^3\le x\le1$ 内，有
$$
 \boxed{\qquad T_h(y)\lesssim
         \frac{C_0}{R^3}
          \left(q+\mathbf1_{\{x>a\}} x(R/d)^4\right).
       \qquad}                                                      \tag{4}
$$
由坐标反射，$T_h(y)\le T_h(de_1)\le B_h(de_1)$。末步只用 $H_h(de_1)\ge0$，对纵向读数扣掉均值再反射即可。零场起值由[第一轮轴上界](opposite.md#结论)及轴值不增控制。用 (1) 时，区间 $0<x<a^3$ 的积分如[低端撤场](opposite.md#从低端回到严格零场)，至多为 $C\sqrt{C_0/R^3}\,a^{3/2}\ell$。从 $a^3$ 到 $a$ 用 $\sqrt\delta$，除以 $\sqrt{C_0/R^3}$ 后至多
$$
     C\int_{a^3}^{a}
           \sqrt z\,[z^{1/5}+(a^3/z)^{1/10}]\,\frac{dz}z
       \lesssim a^{7/10}.
$$
这里 $z=R^3sM(s)$，$ds/s\le dz/z$。两段都至多为 $C\sqrt q$ 乘相同因子。再从 $a$ 积到 $x>a$ 则用 (1) 的距离项，至多为 $C\sqrt{C_0/R^3}\,\sqrt x (R/d)^2$。平方给出 (4)。

将 (4) 代入 $D_h\le\min(M^2,2T_h)$，可得
$$
      \delta\ \lesssim\
                  x\ell^3+q^{2/5}(1+a/x)^{3/5}.                    \tag{5}
$$
确实，距离不足 $8L$ 用 $M^2$，再除以 $\chi$ 得第一项。外部的四次反幂求和至多付 $C x$。其余常数上界只用到
$d_0=R[(1+a/x)/q]^{1/5}$，在外面用 $\xi^2/d_0^2$。若 $d_0<8L$，可略去中段，尾项仍成立。关键是 $2k/5=34/65>1/2$。

## 第二次使用异号源

在[相隔两段的构造](opposite.md#随机层与源表)改用固定 $f=1/2$。在[射线积分 (4)](opposite.md#沿异号射线积分)里，总亏量用[两表单调性](thinning.md#单表比较)直接加满，因而现在以 $h=2t$，$x=R^3h M(h)$，有
$$
       \limsup\langle b_j\rangle_E\lesssim R^{-3}\min(a,x),
       \qquad
       \limsup\left\langle\sum_l A_{il}\right\rangle_E
                                      \lesssim R^{-3} x\delta .
$$
两式用在 $a^3\le x\le x_*=\sqrt a$，其上仍都可用 $C a/R^3$。令 $t_0,t_*$ 是新参数化下的两端。按[同一积分 (5)](opposite.md#沿异号射线积分)，
$$
 \limsup w(t_0)\lesssim
      \sqrt{a/R^3}+\frac{a}{R^3 t_*}+
       \sqrt{C_0/R^3}
       \int_{a^3}^{\sqrt a}
          \sqrt{\min(a,x)[x\ell^3+q^{2/5}(1+a/x)^{3/5}]}
                   \,\frac{dx}x .
$$
第一、二项均为 $O(\sqrt{C_0/R^3}\,a^{3/4})$，第一项还用 $C_0\gtrsim R^{9/8}$ 和 $a\gtrsim R^{-7/9}$。积分中 $x\ell^3$ 的部分至多为 $C a^{3/4}\ell^{3/2}$，另一部分在 $x\le a$ 按正幂积分，在 $x\ge a$ 至多多付 $|\log a|$，合计至多为 $C\sqrt a\,q^{1/5}(1+|\log a|)$。因 $1/2+k/5>3/4$，总量仍为 $O(a^{3/4}\ell^{3/2})$。

最后把 $t_0$ 的两表补齐，按[单表积分及低端撤场](opposite.md#从低端回到严格零场)换为严格零场。这里 $2t_0=h(R/a)$，补齐两次的中间导数可直接用全表的 $F/(V_0 t_0)$ 控制，$f$ 固定。误差至多 $C\sqrt{C_0/R^3}\,a^{3/2}\ell$。平方即得 (2)。
