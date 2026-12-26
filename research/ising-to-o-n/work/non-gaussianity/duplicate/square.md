# 双副本的平方和首个不同阶数的符号

**研究推导，待复核。** 在[宽二荷纪录上的磁链](../tensor/apply.md#结论)下，固定有限 $N\ge3$，取偶周期磁化率端点的平移不变态和反设 W，先取热力学极限，再取格距极限。这里先只用分离核。固定颜色平面，在极限中记
$$
   P=z/\sqrt{g_R},\qquad D=z^2/b_R,\qquad z=s^1+\mathrm i s^2 .
$$
$P$ 是协方差 $G$ 的圆复高斯场，含磁腿的连通式中可把 $D$ 换为 $\alpha P^2$。以 $P'$ 表独立的同律副本，考虑
$$
             D^\circ=\alpha\big(P^2+{P'}^2\big).
$$
同号平方只需按分离点 Wick 规则计算。有[可积纪录](../polar/moment.md)时也能在窗中按二次均值取极限。

## 逐阶比较

给定 $k\ge1$，取两组共 $2k$ 个互异的点 $x=(x_1,\ldots,x_k),y=(y_1,\ldots,y_k)$，记
$$
     M_k(x,y)=\Big\langle\prod_i D(x_i)\prod_j\bar D(y_j)\Big\rangle,
     \qquad B_k(x,y)=(2\alpha)^{2k}
                   \big(\operatorname{per}[G(x_i-y_j)]\big)^2 .
$$
$B_k$ 正是将 $D$ 换成 $D^\circ$ 的值。若对给定配置的每一对等势子表 $I,J$，$1\le |I|=|J|<k$，均有 $M_{|I|}(x_I,y_J)=B_{|I|}(x_I,y_J)$，则
$$
                     \boxed{\quad M_k(x,y)\le B_k(x,y).\quad}       \tag{1}
$$
$k=1$ 时重得 $K\le4\alpha^2G^2$。$k=2$ 只要四个跨组二点取等，就有四点上界。一般阶数的假设是此前各阶取等。

## 两处同号磁源

取互异的两点 $o_+,o_-$，避开已有配置。记 $F(t)$ 为在 $M_k$ 的词中加入两个普通磁源 $tP(o_+)+t\bar P(o_-)$ 后，去掉因子 $\exp(t^2G(o_+-o_-))$ 的结果。每个源系数中的同号磁腿先在互异处，格距极限后才靠拢。记
$$
            a_i=G(x_i-o_-),\quad b_j=G(y_j-o_+).
$$
按磁链公式，$F$ 可如下计算。形式上写 $D=\alpha P^2+E$，$E$ 的纯连通式取 $D$ 减去 $\alpha P^2$ 的相应连通式，含 $E$ 和 $P$ 两类槽的混合连通式都置零。这里所减的是两个连通式的值。因此分拆后给原有的全部矩。普通磁源只把 $P(x_i),\bar P(y_j)$ 换为 $P(x_i)+ta_i,\bar P(y_j)+tb_j$。同号磁腿没有相互配对，故上述靠拢只需相距正距离处的 $G$ 连续。由此 $F$ 是实偶多项式，次数 $4k$，首项系数为 $\alpha^{2k}\prod_i a_i^2\prod_j b_j^2>0$。

$F(\mathrm i u)$ 关于 $u$ 的根全实。为说明这一点，先在格点固定全表二荷，在每组另加 $d$ 个互异卫星，因子分别取 $1+tP/d$ 和 $1+t\bar P/d$。由[平面源的固定腿微分和一次截取](../tensor/coarse.md#平面标签的根式交换)，期望多项式在 $\Re t>0$ 无零或恒零，总荷使它为偶式。这里每个二荷用两枚同点同号的固定腿，系数皆乘正的归一因子。也可从 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1) 的有限铁磁图锥域出发，按[零方向的增长阶论证](../nullcone/diagram.md#实根的平方和)补上微分和截取。单轴加权和的偶矩界本身没有给出带这些固定腿的无零性。

先取分离极限，再把各组卫星靠拢到相应的 $o_\pm$。其 $t^{2l}$ 系数正是 $e^{t^2G(o_+-o_-)}F(t)$ 的相应系数乘
$$
            \left(\frac{d(d-1)\cdots(d-l+1)}{d^l}\right)^2
$$
（$l>d$ 取零），因为两组各须选 $l$ 个。由整级数的绝对收敛，送 $d\to\infty$ 在复紧集上一致收敛到该指数乘多项式。Hurwitz 定理和最高项非零给所称实根性。

## 平方的常数扰动

在双副本中作复酉变换
$$
      Y=(P+\mathrm i P')/\sqrt2,\qquad
      Z=(P-\mathrm i P')/\sqrt2 .
$$
于是 $Y,Z$ 独立且与 $P$ 同律，$D^\circ=2\alpha Y Z$。普通磁源给两份完全相同的平移。设 $\mathcal M$ 遍历这两组点之间的一切部分匹配，$I(\mathcal M),J(\mathcal M)$ 为其左右端集。双副本的去指数多项式为
$$
  F^\circ(t)=(2\alpha)^{2k}
    \left[
      \sum_{\mathcal M}
       \prod_{ij\in\mathcal M}G(x_i-y_j)
       \prod_{i\notin I(\mathcal M)}\frac{ta_i}{\sqrt2}
       \prod_{j\notin J(\mathcal M)}\frac{tb_j}{\sqrt2}
    \right]^2 .                                                    \tag{2}
$$
特别 $F^\circ(0)=B_k$，$F^\circ(\mathrm i u)\ge0$ 于全实轴。

两个模型含磁腿的连通式相同。按假设和分拆反演，任一真子表的纯张量连通式也相同，不平衡者同为零。故
$$
                 F(t)=F^\circ(t)+M_k-B_k .
$$
若常数差为正，$F(\mathrm i u)$ 在实轴严格正，与全实根性矛盾。这证明了 (1)。

## 扩大微小窗

以下形式允许只知道积分下界。给定 $r_n\downarrow0$、$g_n>0$，记
$$
 C_n(v)=G(r_n v)/g_n,\qquad
 M_{n,k}(x,y)=g_n^{-2k}M_k(r_n x,r_n y),\qquad
 B_{n,k}(x,y)=(2\alpha)^{2k}
            \big(\operatorname{per}[C_n(x_i-y_j)]\big)^2 .
$$
设 $C_n\le U$，$U\in L^2_{\rm loc}(\mathbb R^3)$，且对于每个 $k\ge1$ 和非负 $\phi\in C_c^\infty(\mathbb R^3)$ 有
$$
   \liminf_n\int (M_{n,k}-B_{n,k})\prod_i\phi(x_i)\phi(y_i)\,dx\,dy
                           \ge0 .                                  \tag{3}
$$
则对每个固定 $k$，
$$
                  \boxed{\quad M_{n,k}-B_{n,k}
                              \to0\quad\text{于 } L^1_{\rm loc}.\quad}       \tag{4}
$$
只需在每个紧集上能选到一个覆盖它的严格正窗来检验 (3)。

由[同号卫星的永久式界](../frequency/permanent.md#同号卫星)及 (2)，两项均有局部可积支配。具体用 $U$ 代替每条线，任一项中每个点度二，拆成两份完美匹配后用 Cauchy 即可。

按 $k$ 归纳，从任一子列再取子列，使低阶差在几乎处处的各对等势子表上趋零。对每份这样的配置取 $o_+,o_-$ 在放大前的物理坐标中，互异且非零，使 $a_i,b_j$ 收敛到有限正数。

将两处磁源的 $t$ 都换为 $\sqrt{g_n}t$，并把去指数多项式除以 $g_n^{2k}$。于是 (2) 中核变为 $C_n$，$a_i,b_j$ 不变。对几乎每个固定配置，一切核值及所用子表读数有界。按上面的连通式分拆，两多项式相减后非常数项的系数都趋于零，每项差至少含一个低阶子表的差。取收敛子列，一旦常数差有正聚点，就与实根性及 (2) 矛盾。实根性可传递，因为极限仍有正的最高项。由支配收敛，差的正部局部一次范数趋零，再用 (3) 即得 (4)。
