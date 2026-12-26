# 裸线的二荷势与外沿

**研究推导，待复核。** 沿用[只按外沿计费](../channel/surface.md)的三维临界 XY、非零全格距极限、磁窗和 FK 接合。用 $g_r=G(0,re_1)$ 表全格临界复二点，$a_r^2=g_r$，$b_r=\sqrt{\langle z_0^2\bar z_{re_1}^2\rangle}$。由[二荷尺度比较](../pole/exponent.md)，$1<2\Delta<D_2\le3/2$。于是所引文 (1) 的几何条件可放宽成
$$
   \boxed{\qquad
       f(B)+\frac{D b_D}{s}|\partial B|+\sum_i(r_i/s)^d\le\epsilon.
   \qquad}                                                          \tag{1}
$$
其中 $D=\lfloor s^\eta\rfloor$，$d,\eta>0$ 及其余条件均如原文，$\epsilon$ 可调整。比如半径 $s^{\eta'}$ 的一根实心轴管，内点无论怎样重访，只要 $\eta'<(D_2-1)\eta$ 就可按原接合结论使用。

## 一枚线点

对边长 $s$ 的体窗上的概率 $f_i\le C/s^3$，任取两点 $x,y$，写 $r=\min(s,1\vee|x-y|_\infty)$。有
$$
           H_{fy}(x)=\sum_i f_i\langle z_x^2\bar z_i\bar z_y\rangle
                                      \le C g_s b_r .               \tag{2}
$$
由[一个远端 (2)](../../large-charge/onefar.md#结论)，设 $l=1\vee|x-i|_\infty$。若 $l<r$，付 $C g_r b_l$，求和至多 $C s^{-3} r^3 g_r b_r\le C g_s b_r$。若 $l\ge r$，付 $C g_l b_r$，求和同样足够。

按[真一访及重数](../../large-charge/twotrail.md#单点次数与访问概率)，(2) 上界全格零场实际 $f\to y$ 路在 $x$ 的命中质量和步数积分，至多差常数。先取有限图时由 Ginibre 恢复全格。令 $\ell$ 为每层至多一点的确定线的均匀权，每点权不超过 $1/s$，再沿层面均匀平移一个半径 $D$ 的向量。则
$$
    \mathbb E_{\rm shift}\sum_y \ell_y b_{\min(s,1\vee|x-y|_\infty)}
             \le \frac C s
                  \left[D b_D+\sum_{j=D}^s b_j\right]
             \le C D b_D/s .
$$
距该点所处层至多 $D$ 层的线点，利用 $D_2<2$ 在平移平面求和。其余点按层差并用 $D_2>1$。若以 $f$ 取代线权，左边至多 $C b_s\le C D b_D/s$。这样[外沿论证](../channel/surface.md#先在原全格作测试)中从 $B$ 外起步的损失至多是 $C g_s|\partial B|D b_D/s$，其余部分完全不变，即得 (1)。

## 给定路径的局部势

在[给定边支撑的路径](../channel/potential.md#有界势的线)中，若 $K_h(f,y)\ge c g_s$，则其式 (4) 的右端还可改为
$$
        C_c\sum_x b_{\min(s,1\vee|x-y|_\infty)}(-\log p_x).
$$
确实其证明中只需控制测试路在 $x$ 的实际访问次数，对非负场可先撤去纵场，再用 (2)。为了不计入远离窗的原路部分，也可以只取留在一座大盒内的测试路。只要盒外的测试质量小于 $c g_s/2$，对该部分归一后作同样的 Jensen 比较，保留盒内的势，左边的分子换为 $c g_s/2$。测试盒外的损失可用全格离盒上界，在完整子图中先保留全格留域路径，再加弱场，如[初始软端](../arm/transfer.md#保留软端占据)。最近距离处的势现在按 $b$ 计；若在 $O(s)$ 的盒中支撑点数满足 $|S\cap Q_l(y)|\le M l^{d'}$，$d'<D_2$，按壳有一致的 $C M$ 上界。给定原路径边支撑后，利用所引文的条件对数期望界即可保留正比例的测试质量。该估计尚未控制在所有横切位置都超过二荷势阈值的厚路径。
