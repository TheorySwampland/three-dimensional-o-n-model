# 双副本的接触界与投影上的平方根密度

**研究推导，待复核。** 三维最近邻，$N\ge2$ 固定，任意 Gibbs 态 $\eta$。预选轴 $e$，$r_i=|e\cdot s_i|$，$t_{ij}=\beta r_i r_j$。取[实际开边](subspace.md)，再对同一份自旋独立开第二份边。原图称一份图，两份开边取并称两份图。同号边在后者上的条件开率为 $1-e^{-4t_{ij}}$。

在两份图中分别从原图全部正、负无穷开簇出发，沿任意有限开路扩张，得到两集合 $A_+^2,A_-^2$。原图两号无穷开簇的点集记为 $A_+^1,A_-^1$。设 $C^{k,l}$ 为一端在 $A_+^k$、另一端在 $A_-^l$ 的最近邻边。这里保留原图作为起点，不把两份图上的新生无穷簇自动计入。

* 对任何分量数，[给定全部垂直投影](entropy.md#三维格的次数)后的对数配分比满足
$$
         \widehat\eta_e\log(Z_+/Z_-)
                  \le C_\beta\,\widehat\eta_e
                       \sum_{a\in C^{1,2}:\,a\text{ 触及 }D}t_a .     \tag{1}
$$
右侧不带空间权，也可交换两号。这里 $\widehat\eta_e$ 包括需要的第二份独立边。
* 若 $m_*(\beta)=0$ 且
$$
                     \sum_a \sqrt{\widehat\eta_e(a\in C^{2,2})}
                                <\infty ,                            \tag{2}
$$
则 $N=2,3$ 时 $\eta=\pi$。$N=4$ 时另有一根与 $e$ 垂直的轴没有无穷开簇，也有 $\eta=\pi$。本页还给出只对实际条件二点差取平方均值的版本。

[原图的空间权判据](scale.md)没有增开。这里通过增开减少对位置分布的要求。只给 $C^{1,2}$ 有限期望时，(1) 未控制投影的代价。

## 固定长度的两个响应

取有限符号图，给定 $P,M$ 两组外号，分别考虑全正、正负两种 Ising 律。其余点自由，无其它场。分别用 $\tau,\sigma$ 记独立取出的两份号。令 $b_i=\tau_i\sigma_i$。给定 $b$ 后，$\sigma$ 是边强 $2t_{ij}\mathbf1_{b_i=b_j}$ 的符号图，$P,M$ 在两种不同的 $b$ 区内。沿用[Chayes 等的双副本簇表示，定理 2 及其后注，第 27–28 页](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf#page=11)的分歧点分解。这里两组端点用不同的副本边界，直接推导如下。

在相同 $b$ 的边上按 $2t$ 作开边，则每一块只接触一种号。因自由开簇可独立翻转，写 $m_i^\pm,G_{ij}^\pm$ 为全正、正负两律的一点和两点，有
$$
 \begin{aligned}
    m_i^+-m_i^- &= 2\Pr(i\leftrightarrow M),\\
    G_{ij}^+-G_{ij}^- &=
     2\Pr(\{i\leftrightarrow P,j\leftrightarrow M\}
                         \cup\{j\leftrightarrow P,i\leftrightarrow M\}).
 \end{aligned}                                                      \tag{3}
$$
第一式用 $(b_i-1)\sigma_i$，第二式用 $(b_i b_j-1)\sigma_i\sigma_j$。舍去相同 $b$ 的限制，只在同 $\sigma$ 号上以强度 $2t$ 开边，会增加这两个右侧。于是 (3) 可由原来正负律的两份开边控制。

## 只探索正端

记正负开边律为 $\phi_-$，全正为 $\phi_+$。由[条件到不相连](weight.md#逐步给定的变量)，
$$
           D(\phi_-\Vert\phi_+)=\log(Z_+/Z_-).
$$
逐条读与已知 $P$ 开簇相接的边，直到探索完整个开簇。用任意固定的确定规则，连接两个已知点的边也可跳过。探索记录已经决定两端是否相连，故由两律的密度比只读该事件，记录保留全部相对熵。

在正负图可达的过去上，下一边 $a=xy$ 的 $x$ 已在正端，$y$ 尚不在。已开边缩入正端，已关边删除，未读部分仍为上述两份符号规格。两律给该边打开的概率是
$$
                  u_\pm=(1-e^{-2t_a})(1+m_y^\pm)/2 .
$$
$m_y^\pm$ 用仍含本边的图，$y$ 在负端也允许。由 $m_y^+\ge0$，$u_+\le1-e^{-2\beta}$，两点分布的相对熵至多为
$$
           \frac{(u_+-u_-)^2}{u_+(1-u_+)}
                         \le C_\beta t_a (m_y^+-m_y^-)^2 .
$$
用 (3)，末项至多为 $C_\beta t_a$ 乘 $y$ 在未读图中按双倍强度接负端的条件概率。给定真实过去，可用实际未读边加一份独立同号边来实现。$x$ 已经通过实际边接正端，且 $y$ 到负端的路径不会经过正端。因此这一步只向已读的 $a$ 在一正两负接触中出现的概率计费。各边最多读一次，熵链给出 (1) 的有限图版本。

回到[外部记录](contact.md#只给定外部记录)的缩点图。外部有限簇缩成的点可以用真实的外部开路连通，触盒的两组指定端点各已在同号无穷外簇中。因此有限图的两类接触都包含在上述相应全格接触内，按实际资料平均即得 (1)。

## 积分长度后的密度比紧性

仍先给定盒外记录 $W$。$\nu,\mu$ 为同号化后和原来正负图的垂直投影概率，$q=q(W)=\mathcal Z_-/\mathcal Z_+$。用 $z_i=s_i-(e\cdot s_i)e$，$h(z)=Z_-/Z_+$，则
$$
                d\mu=(h/q)d\nu,\qquad 0<h\le1 .
$$
写 $\Delta_a=G_{ij}^+-G_{ij}^-$，二点用给定 $W,z$ 后的有限符号图。以下两个条件就足够，
$$
  \sup_D\mathbb E_W\mu[-\log h]<\infty,\qquad
  \lim_{K\uparrow\mathbb Z^3}\sup_D
      \sum_{a:\,a\cap D\ne\varnothing,\ a\not\subset K}
                      (\mathbb E_W\mu\Delta_a^2)^{1/2}=0 .          \tag{4}
$$
$D$ 取居中立方盒，$W$ 按原记录分布取，$K$ 为有限点集。由 (1)、(3)，(2) 保证 (4)。

固定 $K$，用 $\nu$ 给定 $z_{K\cap D}$ 后的单符号投影方差界。在 $D\setminus K$ 取任意确定权 $w_i>0$，$w=\sum_i w_i$。给定的可见点和外部记录只留下铁磁的符号识别，可用[固定投影的逼近](cable.md#只对读到的点付方差费用)。由[逐点权的方差式 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#结论)，取 $F=\sqrt h$ 有
$$
    \nu\operatorname{Var}_\nu(F\mid z_{K\cap D})
         \le C_\beta \sum_{i\in D\setminus K}
                        \frac{w}{w_i}\nu[r_i^2|\partial_{z_i}F|^2].
$$
确实隐轴二点 $K_{ij}$ 在该式中至多为 $C_\beta r_i^2$，因给定其它号后 $i$ 的符号均值模至多 $6\beta r_i$。$h$ 只读各 $r_i$，其对数沿 $r_i$ 的导数为 $-\beta\sum_{j\sim i}r_j\Delta_{ij}$。由 $r_i^2|\partial_{z_i}r_i|^2\le1$，除以 $q$ 再对 $W$ 平均，以 $(\mathbb E_W\mu\sum_{j\sim i}\Delta_{ij}^2)^{1/2}$ 为 $w_i$，零值取正逼近，得到
$$
   \mathbb E_W\left[q^{-1}\nu\operatorname{Var}_\nu(\sqrt h\mid z_{K\cap D})\right]
       \le C_\beta\left[
           \sum_{a:\,a\cap D\ne\varnothing,\ a\not\subset K}
                     (\mathbb E_W\mu\Delta_a^2)^{1/2}\right]^2 .     \tag{5}
$$

对固定 $K$，$d\mu_{K\cap D}/d\nu_{K\cap D}\le C_K$ 一致于 $D,W$，因为各自可先给定其它全部自旋，所读点只接触有界多条原作用。于是对 $0<\delta<1$，
$$
         q^{-1}\nu\big[\nu(\sqrt h\mid z_{K\cap D})^2\big]
             \le 2 C_K^2 q/\delta+2\mu[-\log h]/\log(1/\delta).
$$
在 $h\ge\delta$ 上用 $\sqrt h\le h/\sqrt\delta$，在其余处用条件 Cauchy 即得。左边加上 (5) 左边取外部平均之前的相应项恰为一。乘 $\mathbf1_{q\le t}$ 再取 $W$ 平均，依次用 (4) 取大 $K$、取小 $\delta$、再取小 $t$，得到
$$
                  \lim_{t\downarrow0}\sup_D\Pr_W(q\le t)=0 .
$$

## 固定点

在 $N=2,3$ 时，按[指定位置的条件磁化](weight.md#指定位置的结论)，固定点的加权入无穷簇概率至多为 $\Pr_W(q\le t)+C_o R^{-\kappa}/t$，故为零。四分量时按[保留正交轴的论证](project.md)，只需将 $\eta_V\ll\nu_V$ 的获得改为下面一步。按原外部记录平均同号化后的归一概率，任取局部极限 $\zeta$。对固定有限窗的任一垂直投影测试 $0\le g\le1$，
$$
                      \eta(g)\le t^{-1}\zeta(g)+\sup_D\Pr_W(q\le t).
$$
先对连续测试传极限，再扩到全部可测测试。因此 $\eta$ 的垂直投影对 $\zeta$ 的对应投影绝对连续，剩余的正交轴尾条件及参考符号唯一性照旧。
