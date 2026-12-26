# 两色平方差与正幂增长的观测剂量

**研究推导，待复核。** 在[中心平方](square.md)的全格距非零极限前提上，另取[可见伸缩展开](spectrum.md)，例如有标准柱曲率的固定比例删边比较。得 $1<q=2\Delta<3/2$，并有[严格偶通道增益](even.md#对所有固定阶真场范数统一) $q+\delta$。本页在一个统一小正幂的剂量范围给出**两种符号**的指数界，不要求真场分隔或匹配单环检验。

## 条件振幅把问题变成同号荷

取固定有界盒的等距 $h$ 格点表。每个位置 $x_i$ 有一枚非负光滑紧支形状 $\psi$ 的窗
$$
       X_i=\Phi^1(\psi_{x_i,h}),\quad Y_i=\Phi^2(\psi_{x_i,h}),\quad
       Z_i=X_i+iY_i,\qquad 0\le w_i\le C h^3 .
$$
下标 $i$ 和虚数单位由上下文区分。允许每格有固定次重复。记
$$
       Q_X=\sum_i w_i X_i^2,\qquad Q_Y=\sum_i w_i Y_i^2,\qquad
                       V=\sum_i w_i Z_i^2 .
$$
有固定 $c,C,\alpha>0$，对所有实 $|t|\le c h^{-\alpha}$，
$$
   \boxed{\quad
    1\le E e^{t(Q_X-EQ_X)}
       \le E e^{2t(Q_X-Q_Y)}
       \le 1+C t^2 h^{2\alpha}.
       \quad}                                                       \tag{1}
$$
因而 $\|Q_X-EQ_X\|_p\le C p h^\alpha$，$p\ge1$。有号权重分成正负两组，两个分量的和也用 Hölder，仍有同一小参数界，允许改变 $c,C$。

先在原格有限图证明中间第一步。给定平方振幅 $d$ 后两种颜色条件独立。写 $M_X=E[Q_X\mid d]$，$M_Y=E[Q_Y\mid d]$，则 $M_X$ 递增、$M_Y$ 递减，振幅律满足[格条件](../../os/cluster.md#分量不等式)。对任意实 $u$，
$$
 E e^{u(M_Y-EQ_Y)}
      \le E e^{u M_Y}E e^{-u M_X}
      \le E e^{u(M_Y-M_X)}
      \le E e^{u(Q_Y-Q_X)} .
$$
第一步用 $E Q_X=E Q_Y$ 和 Jensen，第二步两个指数总是同向单调。又
$$
              E e^{u(Q_X-M_Y)}\le E e^{u(Q_X-Q_Y)}
$$
由给定振幅和第一色的 Jensen 得到。将 $Q_X-EQ_X=(Q_X-M_Y)+(M_Y-EQ_Y)$，用 Cauchy 和两色交换即得 (1) 的第一处比较。对固定 $h$，先取有限图极限，再送原格距趋零，按[固定窗的严格次二次矩](../arm/power.md)可传递任意固定实指数。最后在极限磁场内估计 $h$ 的依赖。

## 逐个保留正荷顶点

取非负对称核
$$
            L(j,k)=\sum_i w_i
                   \langle Z_i^2\bar Z_j\bar Z_k\rangle
$$
作用在 $\ell^2(w)$。零权位置可删去。先证明
$$
       E|V|^{2n}\le (2n)!\,
           \max\{\operatorname{Tr}L,\|L\|_{\rm HS}\}^{n},
                  \qquad n\ge1 .                                   \tag{2}
$$
展开 $n$ 个正荷平方及 $n$ 个负荷平方。在每张真实开放迹配对中，每个正荷顶点的两腿都接到两枚负腿。只指定给各正顶点分到的负标签二元集，不指定组内顺序。至多有 $(2n)!/2^n$ 种分配。对每种分配，以一对正腿及分到的两枚负腿为一组，组与组之间没有真实开迹相连。按[组内保留完整原矩](../stress/ring.md#保留真实配对)，权重至多为各组的**完整同号四点**之积。此步先按每个固定 $h,n$ 在原格上作，最后以无条件磁窗矩传递。没有给单独一条指定路径假设增边单调性。

对所有正顶点位置求和，每组成为一个 $L$。负顶点各有两标签，图是若干个圈，可以有自环。长度一的圈给 $\operatorname{Tr}L$，长度 $k\ge2$ 的圈给 $\operatorname{Tr}L^k\le\|L\|_{\rm HS}^k$。不需要 $L$ 半正定。各圈长度之和为 $n$，证得 (2)。

## 两种圈的幂次

令 $S_{ijk}=\langle Z_i^2\bar Z_j\bar Z_k\rangle$，$d_{ij}=|x_i-x_j|+h$。由同号两正腿须分别过边的 Wick 上盖，
$$
                  0\le S_{ijk}\le C d_{ij}^{-q}d_{ik}^{-q}.
$$
另有
$$
     \operatorname{Tr} L=E|V|^2\le C h^{2\zeta},
                    \qquad 0<\zeta<\min(\delta,3/2-q),
$$
由[中心二次密度](even.md#二次密度的消失)对其实部和虚部使用；有界变化的格权在双端求和中先取绝对值即可。

对 Hilbert–Schmidt 范数，取 $h\ll r\ll1$。固定 $i$，当 $|x_i-x_j|$ 或 $|x_i-x_k|$ 小于 $r$ 时，
$$
             \sum_{j,k}^{\rm near} w_j w_k S_{ijk}^2
                                      \le C r^{3-2q} .
$$
这是由上盖和格点计数直接求和。对其余两腿，令 $f_{i,r}=\sum_{j:\,|x_i-x_j|\ge r} w_j\psi_{x_j,h}$。它有统一的紧支及上确界，且与 $x_i$ 至少相隔 $r/2$。以此窗同时读两枚负腿，用严格偶幂 $q+\delta$ 及 $E Z_i^2=0$，
$$
      \sum_{j,k}^{\rm far} w_j w_k S_{ijk}
          = \langle Z_i^2\bar Z(f_{i,r})^2\rangle
                    \le C h^{-q}(h/r)^{q+\delta}.
$$
这里 $h^q Z_i^2$ 有统一固定阶范数，整个外窗的高矩由 Wick 一致有界。再付一次 $C r^{-2q}$ 的逐项上界，得到
$$
    \|L\|_{\rm HS}\le
       \sum_i w_i \left(\sum_{j,k} w_j w_k S_{ijk}^2\right)^{1/2}
       \le C\big(r^{3-2q}+h^\delta r^{-3q-\delta}\big)^{1/2}.
$$
取 $r=h^{\delta/(3+q+\delta)}$，由此两种圈的常数均至多 $C h^{2\alpha}$，只须选
$$
       0<\alpha<\min\left(\delta,3/2-q,
                      \frac{\delta(3-2q)}{4(3+q+\delta)}\right).
$$
$Q_X-Q_Y=\operatorname{Re}V$ 的奇阶矩为零。对 (2) 求指数和即得 (1)。在 $t=\pm c h^{-\alpha}$ 用指数尾积分给所述任意阶范数。

## 真实后验的线性外场

考虑[高斯和二值报告](square.md#两种真实后验的改写)，允许任意先前记录，仍在真实报告平均下比较新旧后验。任选 $0<\xi<\alpha$，$0\le t\le h^{-\xi}$。两类报告都可在归一化后只保留线性随机外场，平均总变差误差为
$$
                   O(h^{\alpha-\xi}+h^{3-2q-2\xi}).
$$
事实上，高斯重权 $W=\exp(t(Q_X-EQ_X)/2)$ 满足 $E(W-1)^2\le C t^2 h^{2\alpha}$。二值情形的相应权为 $W e^{-R}$，$0\le R\le C t^2\sum_i w_i^2 X_i^4$。由 Wick，$\|R\|_2\le C t^2 h^{3-2q}$。用 $1-e^{-R}\le R$ 和 Cauchy，再按上述后验改写取真实平均即得。两实分量同时报告的版本用 (1) 的 Hölder 推论。这是固定磁场极限内的剂量幂，原格实现按固定 $h,t$ 先送原格距趋零。该范围未覆盖每格按自身单位给固定强度的整张匹配表。
