# 一处无维三方向的不动场给邻域内的全段静止

**研究推导，待复核。** 在三维临界自由 XY 的[实际格长访问](../secant/crossing.md#三类实际访问)中，取不动聚点 $P$。假定
$$
    \boxed{\quad r_P=0,\qquad
        \mathbf1_{\{3\}}(D)(\mathcal K_P\ominus\mathcal H_P)=0 .
            \quad}                                                  \tag{1}
$$
$r_P$ 是内部及立方群不变的磁维三层的实维数，$D$ 是完整物理径向能量。无条件允许其它能级上存在非磁物理荷。

## 局部结果

存在 $P$ 的邻域 $V$，使任一列整段留在 $V$ 的晚期实段，若两端场各有伸缩不动极限，则两端极限相同且整段场直径趋零。

更精确地用[完整峰分类](peak.md#结论)中的 $A,H_\nu,\xi$，存在固定 $t_*$，使对任意 $I=[l,r]\subset[t_*,\infty)$，若 $Y_t\in V$ 在段内处处成立，就有
$$
   H_\nu(t)\le C\left(e^{-t^{\xi/2}}
                     +e^{-\nu\operatorname{dist}(t,\partial I)}\right)
                    \quad(t\in I).                                 \tag{2}
$$
事实上先记 $f(t)=e^{-t^{\xi/2}}$。对固定 $\nu>0$ 充分小，取 $t_*$ 充分大可使 $(\log f)'$ 的模不超过 $\nu$。在 $V$ 内且 $t\ge t_*$ 时
$$
                 A_{e^t}\le\tfrac14 H_\nu(t)+f(t).
$$
否则取 $t_i\to\infty$、$Y_{t_i}\to P$ 的反例，以 $c_i=H_\nu(t_i)$ 为除数，因 $c_i\ge f(t_i)$，满足完整峰分类的底项要求。由 (1) 和对称筛选，所得 $z$ 必为零，与 $A_{e^{t_i}}/c_i>1/4$ 矛盾。这就固定了 $V$。在 $H_\nu(t)$ 定义中，对段内部的 $u$ 有 $e^{-\nu|t-u|}H_\nu(u)\le H_\nu(t)$，同样的比较适用于 $f$。对段外用 $\sup A<\infty$。吸收四分之一即得 (2)。

对分离磁矩的实际读数 $g(t)$，由[实际速度 (1)](../copy/speed.md#实际磁坐标)可取共同的 $\nu$，在 $l\ge H\ge t_*$ 时
$$
       \int_{l+H}^{r-H}|g'(t)|\,dt
                  \le C_g\left(e^{-c_g H^{\xi/2}}+e^{-\nu H}\right),
                         \qquad r-l\ge2H .                         \tag{3}
$$
若访问段长有界，因端点不动，按[实格长的有界时间偏移](../secant/rise.md#在同一条访问中留下非静止的整轨)即全段极限相同。否则先取段长趋于无穷的子列。对固定 $H$，两头删去部分都趋于各自端点。令 $H\to\infty$，由 (3) 及[分离磁矩确定归一场](../comparison/variation.md#从趋向一点的估计到一个固定邻域)得任何两枚场聚点相同。紧性遂给直径结论。

## 选择后果

若 $P$ 可在[同段到达](../comparison/choose.md#同一次访问的局部障碍)的意义下到达其它不动场，则
$$
            r_P>0\quad\text{或}\quad
            \mathbf1_{\{3\}}(D)(\mathcal K_P\ominus\mathcal H_P)\ne0.
$$
整数段可先将邻域缩小，按有界偏移把中间实样本放进原邻域。特别，若以上并集至多可数，则 W 成立。否则 [三类访问](../secant/crossing.md#三类实际访问)的任一类都给该并集内的不可数族。前两类用同一子段的两点，第三类在每个小开闭片内取两枚所给的下降读数。反过来 W 使整份不动聚点集只有一点。
