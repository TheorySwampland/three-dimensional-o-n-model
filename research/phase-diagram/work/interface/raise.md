# 向上改温的径向包络

**研究推导，待复核。** 沿用[向下包络](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md)的三维零场自由 XY 记号。假定存在温带
$$
          \beta_\chi<a_-<a<b<b_+<\beta_m .
$$
对任何只在有限处增加边强度的表 $J\ge\beta$，写
$$
    L_\beta(J)=\lim_{|y|\to\infty}\frac{G_\beta(0,y)}{G^J(0,y)} .
$$
以下所用极限也可全部换成下极限。对于每个有限改动，原图与改图的比有一致正下界，极限的存在由[两端分离](../../../ising-to-o-n/work/xy-threshold/separation.md)的固定模板极限给出。具体地，在带源和真空图中把增加的有限个边指数按 Taylor 展开，两者各归一后求比即可。为说明带源图的尾截断，固定一条格边 $uv$，对任意固定中性荷 $q$ 及趋远的 $y$，沿有限序列 $q+k(\delta_u-\delta_v)$，Fourier 系数对 $k$ 对数凹，故正向连续比由初始比控制。多条边同时变动时还可直接用下文 (2) 对任意有界增量的比值给上界，对翻倍增量分别估计即有一致的几何尾。

## 待证的上侧估计

取不增的 $f\ge0$，满足 $\sum_{j\ge0} f(2^j)<\infty$。令 $|e|$ 为边两个端点到根 $0$ 的最大坐标距离的较小值，置
$$
   L_R(\beta)=\inf_{D\text{ 有限}}
    L_\beta\left(\beta+ f(|e|)\mathbf1_{\{e\in D,\ |e|\ge R\}}\right).
$$
待证的是存在只依赖温带的常数，使足够大的 $R$ 上有
$$
 \boxed{\qquad
    \int_a^b [1-L_R(\beta)]\,d\beta
       \le C\left(\frac1{\log R}+\sum_{j\ge c\log R} f(2^j)\right).
 \qquad}                                                          \tag{1}
$$
若成立，则几乎每个温度上 $L_R\uparrow1$。由 Ginibre，按同一个包络在远处任意有限处增加边强度时，远腿增益一致趋一。以下证明对数大小有限端点的版本，并指出直接逆用向下包络的障碍。

对每个 $R$ 预先选一个端点 $y_R$，只要求 $\log(2+|y_R|)\le C\log R$。即使在所有 $|e|\ge R$ 处同时增加 $f(|e|)$，记所得表为 $J_R^+$，则
$$
  \int_a^b\log \frac{G^{J_R^+}(0,y_R)}{G_\beta(0,y_R)}\,d\beta
                        \le C' f(R)\log R .
$$
这是因为分子由 Ginibre 至多为齐次 $\beta+f(R)$ 的值，平移积分区间后用[原图多项式下界](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md#从中间壳向所有远端传递)即可。在 $R_n=\lceil\exp(2^n)\rceil$ 上，右侧可和。因此几乎处处，各所选端点上的比趋一。此论证不能先固定 $R$ 再送端点至无穷远。

## 将全部增量所在的盒接线

把 $Q_s$ 内边任意增加，记新图为 $J$。在 $Q_s$ 外没有改动，取 $z,y$ 都在盒外，则
$$
 0\le G^J(z,y)-G_\beta(z,y)
       \le C\left(\sum_{u\in\partial^+ Q_s}G_\beta(z,u)\right)
             \left(\sum_{v\in\partial^+ Q_s}G_\beta(y,v)\right).
                                                                    \tag{2}
$$
这里 $\partial^+$ 是外邻。证明先用任意更大的自由盒。由耦合单调性，可将 $Q_s$ 全部内边强度升至无穷，等效于将域内各点缩成一个点。对域外点积测试可再令该点的角为零，这是整体转动不变性。将所得同向边界与 $Q_s$ 外的自由图相比，后者仍给原图的下界。[径向输运 (4)](../../../ising-to-o-n/work/lee/phase/exterior.md#同一条前缀的两种权)给两者之差至多是两个同向磁化乘积的两倍。该式的同一路径两种权推导在其中一图删除所有端场时也适用，下面给出直接验证。

令 $H_u=\beta\#\{v\in Q_s:v\sim u\}$。同向图和自由图同用任一顶点削弱 $p$，场乘 $p_u$，令 $D_{iy}$ 为两图点积之差，$m_i$ 为同向磁化。对 $i\ne y$，只把 $p_i$ 再乘 $r$，以 $Z(r)$ 记同向图的配分。由该页分部积分，使用自由图点积非负和两图所有内边点积的排序，有
$$
    \partial_r [r Z(r)D_{iy}(r)]
     \le r Z(r) p_i\left[H_i m_y(r)
                  +\beta\sum_{j\sim i}p_j D_{jy}(r)\right].
$$
$D_{yy}=0$，且 $m_y(r)$ 至多为未削弱磁化。对同向磁化 $m_i$ 的公式将 $D$ 换成 $m$、$m_y(r)$ 换成一并取等号。迭代至首次到达 $y$ 或取端场，有限图的阶乘尾见所引页。故差至多为两点未削弱磁化的乘积。由 [Ward 与横向单调性](../../../ising-to-o-n/work/xy-threshold/dormant/ambient.md#合并有限个锥体)，$m_z\le\sum_u H_u G_\beta(z,u)$，在有限自由图内也成立。由此传极限得 (2)。

更一般地，一个端点 $i$ 在 $Q_s$ 中时，接线仍给 $G^J(i,y)\le\sum_u H_u G_\beta(y,u)$。特别当 $i=0$、$|y|\to\infty$，该上界为 $O_s(G_\beta(0,y))$，足以用于开头的增量截断。

## 壳平均的方向

记 $G(z)=G_\beta(0,z)$，$H_r=Q_r\setminus Q_{\lfloor r/2\rfloor}$，$m_r=\sum_{H_r}G$。在 $s^8\le r\le s^{24}$ 的二进半径中，使用[原文式 (3)](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md#从中间壳向所有远端传递)的好壳，即
$$
    m_r\asymp X_r=\sum_{Q_r}G,\qquad
      G(z)\asymp X_r/r^3 \quad(r/4\le |z|\le4r).
$$
至少有 $c\log s$ 个。对任何 $|y|\ge s^{60}$、$z\in H_r$，有
$$
                G^J(z,y)/G(y)=1+O(s^{-4}).                           \tag{3}
$$
事实上原图上 $G(y-z)/G(y)=1+O(s^{-6})$，同一界适用于 $\partial^+ Q_s$ 的位移。式 (2) 的额外项至多为 $Cs^4G(y)/r$，用了 $G(z-u)\lesssim1/r$。这里允许 $J$ 为任意只增加 $Q_s$ 内边强度的有限表。

置 $m^J_r=\sum_{H_r}G^J(0,z)$、$q_r=m_r/m^J_r\le1$。在**原图**取两流叠加的 $0\to y$ 开迹，以 $G^J(0,y)$ 作分母，所得有限测度为 $\mathcal M$，访问指示为 $I_z$。这些计算只需先在有限自由图使用有限个观测，再取极限。一次与两次访问公式给
$$
 \begin{aligned}
    \mathcal M(1)&=G(y)/G^J(0,y),\\
    \mathcal M(I_z)&=G(z)G(y-z)/G^J(0,y),\\
    \mathcal M(I_z I_w)&\le
      \frac{\big(\sqrt{G(z)G(w-z)G(y-w)}+
                     \sqrt{G(w)G(w-z)G(y-z)}\big)^2}{G^J(0,y)}.
 \end{aligned}                                                       \tag{4}
$$

问题在于按 $m_r^J$ 归一的访问量 $V_r$ 满足
$$
      \mathcal M(V_r)=q_r\frac{G(y)}{G^J(0,y)}(1+O(s^{-6})).
$$
这里仍有待估比本身。因此不能用 $\mathcal M(1)\ge 2\mathcal M(V)-\mathcal M(V^2)$ 来给这个比下界。把式 (3) 代入 (4) 时，变成 $G^J(z,y)$ 的项在改图上无法平移成 $G^J(0,y)$。

## 强弱两图的行列式

另有一个无需把改动边数放入指数的精确式。对于任意有限图中铁磁耦合 $J\ge K\ge0$，记两图的余弦矩为 $G_J(q),G_K(q)$，差为 $D(q)=G_J(q)-G_K(q)$。对任意整数荷 $p,q$，
$$
  \boxed{\quad
    |G_J(p)G_K(q)-G_J(q)G_K(p)|^2
                       \le D(p+q)D(p-q).
   \quad}                                                            \tag{5}
$$
证明和[同一图的双角核](../../../ising-to-o-n/work/ising-ii/prism/replica.md#电荷间的正定核)相似。把两份角写成 $a-b,a+b$，每条边的指数为
$$
   (J_e+K_e)\cos(\nabla_e a)\cos(\nabla_e b)
      +(J_e-K_e)\sin(\nabla_e a)\sin(\nabla_e b) .
$$
展开全部指数，故 $\mathbb E[F(a)F(b)]\ge0$ 对任意实有界 $F$。在此型中计算 $\sqrt2\sin((p+q)\cdot a)$ 和 $\sqrt2\sin((p-q)\cdot a)$ 的 Gram 矩阵，两个平方范数为右侧因子，内积在换回原角后为左侧行列式，得证。任意自由穷竭极限保留此式。

例如 $K$ 是原图，令 $p=0-y,q=0-z$，以格点表示一枚单位荷。置 $r_x=G^J(0,x)/G_\beta(0,x)$，则
$$
         \frac{|r_y-r_z|^2}{r_y r_z}
            \le \frac{G^J(z,y)-G_\beta(z,y)}{G(y)G(z)}.
$$
这里用同点两荷上界 $G_J(2\delta_0-\delta_y-\delta_z)\le G^J(0,y)G^J(0,z)$，直接由[三角比较](../../../ising-to-o-n/work/infrared/charged.md#条件下界)取背景 $\delta_0-\delta_z$，两个增量 $\delta_z-\delta_0$ 和 $\delta_0-\delta_y$ 得到。式 (2) 在此右侧只给 $O(s^4)$。如能对该商在上述中间壳上作趋零控制，就有机会把有限端点替换为远腿。本文未得此界。
