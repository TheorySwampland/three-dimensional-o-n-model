# 宽纪录上真面二荷预测的全部固定阶矩

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge2$，在偶周期磁化率端点取原温度周期热力学极限。用[逐腿权 (1)](../twoplane/envelope.md#分离多点)的 $b_l$，取二进 $R$ 和
$$
     b_l\le C_0(R/l)^\rho b_R
              \qquad(1\le l\le R),\qquad 1<\rho<2 .
$$
给定第一坐标为零的全部真自旋，记条件期望为 $\Pi$。对任意实对称无迹矩阵 $T$，$s_i$ 为位置 $i$ 的单位自旋。若 $i_1\ge c R$，则
$$
    \boxed{\quad
       \big\|\Pi(s_i^\top T s_i)\big\|_p\le C_{c,p}\|T\|_{\rm HS}\,b_R
                          \qquad(1\le p<\infty).
              \quad}                                                \tag{1}
$$
常数还可依赖 $N,C_0,\rho$。无需 W，也无需 $\sum_{|x|\le R}K(x)\lesssim R^3 b_R^2$。这是[多层物理矩递推](../../large-charge/mergepair.md#命题)配合新逐腿权的直接推论。这里给出细节，因为后面要用到真面预测二阶矩的一致可积性。

## 单层内的实权

由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)和坐标及半格反射正性可用正自伴 Markov 一步转移 $P$。取层上原点的 $Z=\Re(s^1+\mathrm i s^2)^2$，横向平移记作 $\tau_v$。令 $q=\sum_v f_v\tau_v Z$，实权支撑直径不超过 $R$。给定充分大的偶数 $p$，取 $\gamma=\rho-1<1-1/p$。对所有 $1\le t\le R$ 有
$$
         \|P^t q\|_p\lesssim_p A(t),\qquad
                 A(t)=R b_R(R/t)^\gamma\|f\|_2 .                    \tag{2}
$$
确实，[多层递推 (1)](../../large-charge/mergepair.md#命题)的第二个输入平方就是 $p$ 份 $q$ 的物理矩，层间距都至少 $t$。在每一项上把每枚双荷指向最近另一枚，截距到 $R$，由逐腿权及纪录，横向用核
$$
                  C_p b_R\left(\frac{R}{t+|v|_\infty}\right)^\rho
                             \mathbf1_{\{|v|_\infty\le R\}}.
$$
取最近位置的上界，可对每一点列出全部可选的出边，再取具有给定最近邻图的项。距离相同时按同一无序对全序破平局，故每个分支只有一个二环。该核的二范数至多 $C_p R b_R(R/t)^\gamma$。从叶到二环逐次用 Cauchy，于二环用 $2|f_u f_v|\le f_u^2+f_v^2$，给出 $C_p A(t)^p$。同层 $p$ 阶矩取 $t=1$，重合处距离下截为一。故两个输入都成立，零权可略。这里 $q$ 直接在完整无限层上定义，间隔可任意大，逐腿权只用向下截短的距离。

## 返回一个格点

只需处理 $i_1=l$，其中 $c'R\le l\le R$，其余由收缩或常数界。取 $B_h$ 为同层 $[0,h)^2$ 的均匀平移平均，$S_h=I-(I-B_h)^m$。$m$ 为固定大整数。取二进 $1\le h\le h_0\asymp_m R$，$m h_0\le R/4$。每个 $S_h$ 的权二范数至多 $C_m/h$，故 (2) 给
$$
       \|P^l S_h Z\|_p\lesssim_{c',m,p}(R/h)b_R .
$$
用[层内谱锥](../../../../phase-diagram/work/targetclock/projection.md#格上估计)，在能量 $E$ 上有 $|I-B_h|\lesssim h E$。因 $\|P^{\lfloor l/2\rfloor}Z\|_2\lesssim_{c'} b_R$ 由反射及纪录控制，另半段付 $E^m$，有
$$
         \|P^l (S_h-S_{2h})Z\|_2\lesssim_{c',m}(h/R)^m b_R .
$$
对任一所需阶数 $2<p'<p$ 插值，取 $m$ 足够大后可按二幂求和。$S_1=I$，故得点估计。增大 $p$ 可处理全部固定 $p'$。用实色旋转及有限维线性组合得到 (1)。
