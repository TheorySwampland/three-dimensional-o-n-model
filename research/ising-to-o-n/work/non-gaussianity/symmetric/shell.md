# 所有可积二荷纪录上的独立相遇二阶矩

**研究推导，待复核。** 在[独立普通桥](intersection.md#记号与结论)的模型、几何和时间规范下，$N\ge3$ 固定，下面将 $1<\rho<7/6$ 放宽到
$$
       1<\rho<3/2,\qquad b_l\le C_0(R/l)^\rho b_R,\qquad 1\le l\le R .
$$
记 $b=b_R$，$Y_R=R^3 b^2$。不假设 W。论证同时适用于带场的多条开链及一条开根闭迹。

## 结论

归一化同窗普通桥在两个位置的实际时间为 $T_i,T_j$，$M_{ij}=\mathbb E T_i T_j$。对任意 $\epsilon>0$，
$$
         \boxed{\qquad
       M_{ij}\lesssim_\epsilon
                b^2\left(\frac R{1+|i-j|_\infty}\right)^{\rho+\epsilon},
                   \qquad i,j\in I .
          \qquad}                                                  \tag{1}
$$
从而对每个 $0<\eta<3-2\rho$，
$$
          \sum_{i,j\in I:\ |i-j|_\infty\le l}M_{ij}^2
                    \lesssim_\eta Y_R^2(l/R)^\eta,
                                \qquad 1\le l\le R .                \tag{2}
$$
特别，两份独立桥的相遇量 $\sum_{i\in I}T_iT_i'$ 在一访和有正确下界时，以一致正概率至少为 $cY_R$，同原文。另有以下两种应用。

* 在[带场的二次报告](quadratic.md#带场的两枚标记)中，以 $E_{ij}(t)$ 取代 $M_{ij}$，$i\ne j$，对 $0\le t\le t_0$ 一致有 (1)、(2)。故[二次报告上界 (1)](quadratic.md#二阶上界)及[径向起点 (3)](initial.md#初始能量有界)适用于三、四分量的整个可积范围。
* 在[根闭迹的三次矩初值](../discovery/origin.md#三个颜色)中，$i,j$ 距根均至少 $\delta R$，以 $X_0^2-Z_0^2$ 代替磁窗之差。所得 $M_{ij}$ 的 (1) 右端再乘 $b$，(2) 右端再乘 $b^2$。因此该页 (1) 中关于三分量的平方和及其近对幂尾也都适用于 $1<\rho<3/2$。

## 把高阶差分与正的局部平均合用

写 $a=1$，根闭迹时写 $a=b$。$r\le |i-j|_\infty<2r$ 为一个二进距离档，$1\le r\lesssim R$，置 $B=b(R/r)^\rho$。考虑 $(i,j)$ 在各自边长小固定倍数 $r$ 邻域中的移动，取常数使两点仍相距至少 $c r$ 且保留磁窗间隙。根闭迹在 $r\ll_\delta R$ 时两点靠近，存在与根分开的共同坐标空带。$r\asymp_\delta R$ 时，在根闭迹的[三个颜色 (2)](../discovery/origin.md#三个颜色)中把一枚不同的张量换到孤立端，用该文 (4) 的证明已有 $O(b^3)$ 上界。其余两种情形仍可在固定磁窗间隙中取面。

对这些移动点 $i',j'$，三种待估量 $F(i',j')$ 都非负，均有形式
$$
                  F(i',j')=\langle L D_{i'}D_{j'}\rangle ,
                       \qquad D=X^2-Y^2 .
$$
三种 $L$ 分别是[两访 (2)](intersection.md#远反射给逐对增益)的 $X_f^2-Z_f^2$，[场下两访](quadratic.md#带场的两枚标记)的 $e^{t X_f}-e^{t Z_f}$，以及根上的 $X_0^2-Z_0^2$。在上述空带的中分面，$L$ 的反射范数至多 $C a$，用同轴磁矩或单点镜像。对任一固定阶 $m$ 的坐标差分，
$$
                     |\Delta^m F(i',j')|\lesssim_m a B^2 r^{-m}.  \tag{3}
$$
确实把差分全留在两点一侧，取该侧的反射平方范数，等于四枚同平面二荷的 $2m$ 阶差分，各点间距至少 $c r$。用[分离点差分 (1)](chart.md#点上的界)即得。这里用其混合差分版本，证明中的多项式可以同时对各个位置作单位差分。有界小 $r$ 用零阶界调整常数。

另一方面，对这个邻域的任意固定 $0<\lambda<1$，
$$
       \sum_{i',j'} F(i',j')
           \lesssim_\lambda a r^6 b^{1-\lambda} B^{1+\lambda}.       \tag{4}
$$
取包含两处邻域的 $O(r)$ 大盒 $U$，必要时与保持磁窗空带的区域相交。开根时同样保持根的距离。对同窗桥用[时间盒矩 (4)](intersection.md#一访和高次时间)，带场用[带场版](quadratic.md#时间二矩的带场版)，根闭迹用[远根高矩 (3)](../discovery/origin.md#远根的一次和高次)。这三处的盒矩证明只用 $2\rho<3$。一阶上界是 $C a r^3 b$，任意充分大奇数 $k$ 阶上界是 $C_k a(r^3B)^k$，故插值至二阶并取 $1/(k-1)<\lambda$ 即得 (4)。带场的归一化因子在紧集有界，可先对 $t_0$ 的非负级数估计各个常数。

在六个坐标上各取支撑于 $[-h,h]$ 的[消矩平均](../../large-charge/pointprediction.md#一个消矩平均)，权的单点绝对值至多 $C_m/h$，保留次数小于 $m$ 的多项式。由 (3) 和一维离散 Taylor 逐坐标替换，平均误差至多 $C_m a B^2(h/r)^m$。因为 $F$ 非负，平均项可直接用 (4)。因此
$$
        F(i,j)\lesssim_{m,\lambda}
            a\left[(r/h)^6 b^{1-\lambda}B^{1+\lambda}
                                   +B^2(h/r)^m\right].
$$
取 $\lambda\rho<\epsilon/2$，$0<\delta'<\epsilon/12$，$m\delta'>\rho$。用 $h$ 为 $c r(r/R)^{\delta'}$ 的整数部分，$c$ 固定足够小。若此值小于一，直接用 (4) 中的整份和，$r^6\lesssim (R/r)^{6\delta'}$，无须平均误差。代入得到 (1) 及两项改型。

对角上 $M_{ii}\le\mathbb E T_i\lesssim a b$，由 $b R^\rho\gtrsim1$ 足够。场下只要求异点，二次报告的同点仍按[单点 Beta 律](quadratic.md#同点项)处理。按每个 $i$ 在二进环求平方和，取 $2\epsilon<3-2\rho-\eta$ 给出 (2)。根闭迹的所有列依[平移到根](../discovery/origin.md#三个颜色)换元即可。
