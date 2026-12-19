# 右半平面割线给出的正场质量比较

取单位圆铁磁模型，在全空间自由穷竭下写 $K_h(x)=\langle Y_0Y_x\rangle_h$，场沿 $X$。令
$$
 m_T(h)=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\}.
$$
固定有限正最近邻耦合，任意维数均可。对 $0<h'<h$，
$$
 \boxed{\qquad
 \frac2\pi\arcsin(h'/h)\,m_T(h)\le m_T(h')\le m_T(h).
 \qquad}                                                                \tag{1}
$$
特别地质量在正轴连续，且在零附近 $m_T(h)\gtrsim h$。这里是同一轴质量在任意两个正场间的比较。与 [Fröhlich–Rodriguez 的右半平面解析法](https://arxiv.org/abs/1512.05707)可比较的是固定正场质量下界。下文直接使用实正轴整段的逐项单调性作内边界，证明不依赖其大场估计。

## 复场的一致有界性

使用[正负荷变量](response.md)，指数中的单点源为
$$
 \tfrac12(s_i^+ e^{i\theta_i}+s_i^-e^{-i\theta_i}).
$$
各变量都在开右半平面时，配分函数无零点。对任一指标 $a=(i,\pm)$，对数偏导 $U_a=\partial_{s_a}\log Z$ 实部非负。事实上，该性质对稳定多项式逼近逐项成立，因为固定其他变量后，各根都在闭左半平面，导数为各个倒数之和。由复紧集上收敛传到真配分函数。

先在有限自由盒令所有变量同为 $z$，记 $\widetilde U_a(z)$ 为此限制。在 $z=1$，$0\le \widetilde U_a(1)\le1/2$。半平面的 Schwarz–Pick 比较给
$$
 |\widetilde U_a(z)|\le \frac12\frac{1+|w|}{1-|w|}
 \le\frac{|1+z|^2}{2\Re z},\qquad w=(z-1)/(z+1).
$$
若初值为零则实部最小值原理使函数恒零。对单个变量 $s_b$ 再用半平面 Schwarz–Pick 微分式，得到
$$
 |\partial_{s_b}U_a|_{s=z\mathbf1}
 \le\frac{\Re\widetilde U_a(z)}{\Re z}.
$$
此处左边表示在同一复场点求偏导数的模。在所有场共同为 $z$ 时，偶对称性给 $\langle Y_i\rangle_z=0$。沿 $Y_i$ 的场偏导为 $\mathrm i(\partial_{s_i^-}-\partial_{s_i^+})$，从而在任意有限盒和任意位置都有
$$
 |K_z^\Lambda(x)|\le 2\,|1+z|^2/(\Re z)^2.                               \tag{2}
$$
也可只在有限盒使用解析估计后取极限。实正轴的点态极限存在，因为 $K_h(x)$ 是两项单调矩之差。

## 实段上的两常数估计

固定 $0<\epsilon<h'$。在域
$$
 \{\Re z>\epsilon\}\setminus[h,\infty)
$$
取解析函数 $F(z)=K_z^\Lambda(x)/(1+z)^2$。式 (2) 给全域上界 $2/\epsilon^2$。在割线的两侧，按[实场横向核的逐项单调性](response.md#正场与分离源)，有 $|F|\le K_h^\Lambda(x)$。变量
$$
 u=\arcsin\frac{z-\epsilon}{h-\epsilon}
$$
取实段 $(\epsilon,h)$ 对应 $(0,\pi/2)$ 的分支，把此域共形映到 $0<\Re u<\pi/2$。确实逆映射为 $z=\epsilon+(h-\epsilon)\sin u$，两条直线边界分别给原竖线和割线两岸。三线定理遂给
$$
 K_{h'}^\Lambda(x)\le
 (1+h')^2(2/\epsilon^2)^{1-\alpha}
 \bigl(K_h^\Lambda(x)\bigr)^\alpha,\qquad
 \alpha=\frac2\pi\arcsin\frac{h'-\epsilon}{h-\epsilon}.                     \tag{3}
$$
先对全空间取极限，上界常数与位置无关。

任取 $s<m_T(h)$，$0<s'<\alpha s$。由[正场的固定指数衰减](screen.md#正场统一衰减)，存在 $\eta>0$ 使 $\sum_x K_h(x)e^{\eta|x|_1}<\infty$。令 $b\in(0,1)$ 足够接近一使 $\alpha b s>s'$。Hölder 先给
$$
 \sum_x K_h(x)e^{b s|x_1|+(1-b)\eta|x|_1}<\infty.
$$
将此被加数取 $\alpha$ 次幂后，仍有额外可用的因子 $e^{-\alpha(1-b)\eta|x|_1}$。再用 Hölder 和 (3) 得 $\sum_x K_{h'}(x)e^{s'|x_1|}<\infty$。故 $m_T(h')\ge\alpha m_T(h)$。最后送 $\epsilon\downarrow0$，得到 (1) 左侧，右侧由实轴单调性直接成立。

为说明质量有限，在[横向开路展开](screen.md#任意源的不等式)中只取沿第一坐标的直路，每步积分允许全区间。沿该路改变耦合和源的指数差绝对值至多 $(2d\beta+h)(n+1)$，因此 $K_h(ne_1)\ge 2^{-n-1}\beta^n e^{-(2d\beta+h)(n+1)}$。固定场的正性和 (1) 一起给出前述连续性及小场线性下界。
