# 易轴场对每条奇绕圈的计时

**有限图定理，研究推导待复核。** 取铁磁 XY，非负纵场 $h_i$，另加 $\sum_i g_i\cos(2\theta_i)$，先取 $g_i\ge0$。指定边集 $S$，只在 $S$ 上反射一端的 $Y$ 分量。写 $Z(h,g),Z^\rho(h,g)$ 为普通与反射配分，
$$
        R(g)=Z^\rho(h,g)/Z(h,g),\qquad r(g)=-\log R(g),\qquad
        F(g)=\log Z(h,g)-\log Z(h,0).
$$
无二荷场的[实配对](../../walsh/finite/mark.md#对齐开路与双标记)包括场腿间的开路和无端闭圈。以下 $\mathcal O$ 只表示经过 $S$ 奇数次的闭圈，按编号副本保留重数。对每一次接合赋予实际的平方振幅时间，如下定义。令 $T_i(\ell)$ 为线路 $\ell$ 在 $i$ 占去的时间，$T_{\ell}=\sum_i T_i(\ell)$，$G_\ell=\sum_i g_i T_i(\ell)$。以 $\mathbb E_0$ 记 $h$ 已保留、$g=0$ 的配对及时间。则
$$
 \boxed{\quad
     r(0)\le F(2g)-2F(g)+2r(g)
      \le F(2g)-2F(g)+4\log(2)\,
                  \mathbb E_0\sum_{\ell\in\mathcal O}e^{-G_\ell}.
     \quad}                                                          \tag{1}
$$
特别地，任意非负逐点场 $g$ 均可充当时间试探，不预设连续极限。最后一项没有小时间的对数损失。这里不以易轴图的双盖比较为前提。

## 时间和反射比

给定未着色实配对，点 $i$ 的总接合数为 $d_i$。在该点独立取 $d_i$ 个参数一、余下两个参数各为 $1/2$ 的 Dirichlet 分割。每处接合取其中对应的一个参数一的份额；两枚余份额的和记为 $T_{i,*}$。普通闭圈各自以公平符号赋色，正号为 $X$，负号为 $Y$；开路只取 $X$。此时 $X_i^2$ 可读为全部正号接合份额加上第一枚余份额，$Y_i^2$ 同理。确实按颜色计接合，未加二荷场时保留两色绝对值的平方在该表下服从两参数为本色接合数加 $1/2$ 的 Beta 律。这与[按颜色分割余振幅](../pulse/tilt.md)是同一个 Dirichlet 合并。该解释仅用于读绝对值与展开系数。

对余份额的比例积分给 $I_0(g_iT_{i,*})$，其中 $I_0$ 是零阶修正 Bessel 函数。再对闭圈颜色求和，令
$$
    \mathcal D_g=\prod_i I_0(g_iT_{i,*})
           \prod_{\ell\ \mathrm{开路}} e^{G_\ell}
           \prod_{\ell\ \mathrm{闭圈}}\cosh G_\ell ,
      \qquad
    d\mathbb P_g=e^{-F(g)}\mathcal D_g\,d\mathbb P_0.
$$
于是
$$
       e^{F(g)}=\mathbb E_0\mathcal D_g,\qquad
       R(g)=\mathbb E_g\prod_{\ell\in\mathcal O}\tanh G_\ell .
                                                                    \tag{2}
$$
在 $Y$ 反射下奇闭圈的两种颜色相减，$\cosh$ 改成 $\sinh$，其余不动。这也给出 (2) 对有限有号实场 $g$ 的版本。对于非负场，给定 $|Y|$ 的第二色符号仍是零场铁磁 Ising，故 $R(g)$ 仍是[投影 FK 中没有奇闭路](../../walsh/finite/route/torus.md#单层事件和同调秩)的概率。用 $g=0$ 这一联合律对该事件与 $e^{\sum_i g_i\cos2\theta_i}$ 作 Cauchy 不等式，得到 (1) 第一项。振幅的格条件也未改变，故 $R(g)$ 随各 $g_i$ 不减。

## 同时稀释几何和时间

在 $\mathbb P_g$ 下，奇闭圈连同其逐点时间是某个辅助圈族独立以 $1/2$ 保留后的分布。对此须在保留时间时核对[独立稀释的删圈步骤](../../walsh/finite/route/thinning.md#独立稀释)。

先将奇闭圈和奇开路都纳入，过缝奇偶只记普通边。按有序互异的若干条线路和其时间求和，作[标记删除](../../lee/circuit.md#单圈与全体)。在 $i$ 共删去 $l$ 对，余下 $m$ 对。保留选中的每一份时间 $t_1,\ldots,t_l$，$u=1-\sum_{j\le l}t_j$。当 $l>0$ 时，Dirichlet 边缘密度为 $(m+l)!u^m/m!$，乘上局部配对权之比 $2^{-l}m!/(m+l)!$ 后只剩
$$
              2^{-l} u^m\,dt_1\cdots dt_l .
$$
$l=0$ 时取 $u=1$。余下的各份额除以 $u$ 后仍为相应的 Dirichlet 分割。因此余图的普通边参数乘 $\sqrt{u_i u_j}$，纵场乘 $\sqrt{u_i}$，易轴场乘 $u_i$。选中的 $\cosh G_\ell$ 或 $e^{G_\ell}$ 留在余图之外。

若在余图每条奇对象上乘 $-1$，其条件均值正是对应图在 $S$ 上反转两个分量的配分比，严格为正。因为反转两色时奇闭圈和奇开路都只乘同一个负号，与颜色和时间无关。这给出稀释证明所需的每个阶数的非负性。余下的母函数展开可连同连续的时间标记逐项使用，有限图的总次数有任意指数矩，且 $\mathcal D_g\le e^{\sum_i |g_i|}$。最后只取闭圈这个边缘族。记所得辅助奇闭圈族为 $\mathcal K$。由 (2) 及 Jensen，
$$
 \begin{aligned}
       R(g)&=\mathbb E\prod_{\ell\in\mathcal K}
                         \frac{1+\tanh G_\ell}{2},\\
       r(g)&\le 2\log(2)\,
                   \mathbb E_g\sum_{\ell\in\mathcal O}(1-\tanh G_\ell).
 \end{aligned}                                                       \tag{3}
$$
这里用 $-\log(1-t/2)\le t\log2$ 于 $0\le t\le1$，辅助族的一阶强度为原族两倍。

## 撤掉余下的易轴场

在 $\mathbb P_0$ 上按一枚奇闭圈及其时间作强度加权，记所得测度为 $d\nu_0(\ell,T)$，余图继续用上节的 $u$。写 $F_u(g)$ 为按上节规则缩小参数后加易轴场的对数配分增量。再次用相同的删除公式，
$$
 \mathbb E_g\sum_{\ell\in\mathcal O}(1-\tanh G_\ell)
   = \int e^{-G_\ell}\exp\{F_u(g)-F(g)\}\,d\nu_0(\ell,T).
                                                                    \tag{4}
$$
确实选中闭圈的 $\cosh G_\ell$ 乘 $(1-\tanh G_\ell)$ 后只剩 $e^{-G_\ell}$。对 $g\ge0$，沿场强 $t g$ 积分，Ginibre 余弦比较给 $F_u(g)\le F(g)$。把此式代入 (4) 和 (3) 即得 (1)。

另一侧也可保留：由余振幅缩减和各余弦期望在 $[0,1]$ 中，
$$
     0\le F(g)-F_u(g)\le
        \sum_i T_i(\ell)\left(g_i+h_i+\sum_j J_{ij}\right).
$$
该粗界只按格点次数计价，并未给出由远程增压决定的反向控制。
