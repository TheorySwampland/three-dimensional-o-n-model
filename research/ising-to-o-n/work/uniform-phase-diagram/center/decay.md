# 零磁化点的对数衰减和大分量数的固定中心

三维最近邻单位球面铁磁，有限整数 $N\ge4$，$m_\beta=0$。取[有限频率上界](frequency.md)的 $f,F,\theta$，置 $r=\lfloor N/2\rfloor$。以下为研究证明，待复核。

## 结论

取
$$
             0<\nu<\frac{\log r}{\log(9/(2\theta))}.
$$
在正紧逆温区间的零磁化点上，采用[统一磁化指数](../ordering/bubble.md#结论)时，分母是 $\log 567$。下述常数允许依赖 $N,\nu$ 和此区间。
$$
 \boxed{\qquad
             f(t)+F(t)\le C_\nu(\log(2/t))^{-\nu},
                         \qquad 0<t\le1.
        \qquad}                                                       \tag{1}
$$
对边长都与 $L$ 可比的矩形自由截面 $B$、两端距离 $L$ 的柱，[自由端残余对数配分](../../ising-ii/center.md#结论)有
$$
 \boxed{\qquad
        0\le q_L(B)\le C_\nu L(\log(2L))^{2-\nu}.
       \qquad}                                                        \tag{2}
$$
常数另可依赖可比常数。

因而 **$r>9/(2\theta)$ 时，普通自由立方盒以原点为固定中心，沿全部整数半边长局部收敛到唯一平移不变 Gibbs 态**。固定长宽比有界的居中自由长方体也成立。特别地，在**每个 $N\ge1136$** 的任意零磁化点，包括磁化起点，均有此结论。没有要求无序区连成一个区间。此结论只选定了一种边界和观测位置，未断言所有 Gibbs 态相同。

对 $5\le N\le1135$，(2) 仍缩短了[随机半边长的窗口](../../ising-ii/center.md#典型边长不需要绝对斜率)。三个半边长在 $[L,L+w_L]$ 的整数中分别独立均匀选取，$w_L\le L$，只需
$w_L/(\log L)^{2-\nu}\to\infty$，中心局部律就依概率收敛到上述态。此范围的全部半边长结论还缺。对 $N=2,3,4$，已有[所有温度下的全列结论](../../ising-ii/center.md#两到四分量的无对数结果)。

## 一　两个方向的迭代

选择 $0<b<a<2\theta/9$ 满足 $rb^\nu>1$。再取充分小的固定 $\epsilon>0$ 使 $1+\epsilon<rb^\nu$。由[上界 (1)](frequency.md#结论)及[正交平面比较 (1)](../../continuity/smooth-charge.md#结论)，
$$
   f(t)\le F(t^a)+C t^\delta
      \le \frac{1+\epsilon}{r} f(t^b)+C_\epsilon t^{2(a-b)}+C t^\delta .
$$
令 $s=\log(1/t)$，则 $s^\nu f(e^{-s})$ 至多为其在 $bs$ 处的值乘固定小于一的数，再加一个有界项。迭代至 $s\le1$ 即得第一项的界。再在正交平面比较中取 $k=t,\eta=\sqrt t$ 得第二项。

## 二　柱端积分

由[端面扭转 (1)](../../center-plane/tilt-cost.md#结论)，对两端任意同向非负轴场和两边任意自由延伸长，角曲率 $T$ 满足
$$
            \frac{L T}{|B|}\le f(L^{-1/4})+C L^{-1/2}
                            \le C_\nu(\log(2L))^{-\nu}=:b_L .
$$
矩形版只需将该文的横截面平铺换成沿两坐标各以对应边长平铺，取两者公倍数的大正方形，每点割边代价仍是 $O(1/L)$。相应地在[四图交比 (3)](../../ising-ii/center.md#两面加场和自由端的交比)中，末项的 $\beta$ 可换成 $b_L$。取端场上限 $H=L^4$，$d=b_L/L$，四份积分中每份绝对值至多
$$
       2 |B| d \left(1+\log(H/d)+\tfrac12\log^2(H/d)\right).
$$
对充分大的 $L$，$\log(H/d)\le C_\nu\log L$，而三个含 $H$ 的角点在交比中共花 $C |B|/\sqrt H=O(1)$。再送延伸长到无穷即为 (2)。

若容许 $\nu>1$，则 $q_L=o(L\log L)$，由[半步采样 (1)](../../ising-ii/prism/sampling.md)沿三方向得到所有聚点平移不变，结合[平移不变态的唯一性](../../continuity/face.md)即得全列结论。一般地，[典型边长证明](../../ising-ii/center.md#典型边长不需要绝对斜率)中的斜率差总和由凸性至多为 $C q_L/L$，故由 (2) 得所列随机窗口。
