# 局部中性余弦的可和性

在三维铁磁最近邻 XY 的零场自由态中，取两个有限支撑的整数向量 $p,q$，各自的坐标和为零。记 $C(p)=\cos(p\cdot\theta)$，格边点积简记为 $C_e$，$\tau_x$ 为格点平移。$l(p)$ 表示以最少多少个有向最近邻差 $a-b$ 相加可以得到 $p$，允许重复边。本文证明在任意紧温区 $0<a<b<\infty$ 有

$$
 \boxed{\quad
 \int_a^b\sum_{x\in\mathbb Z^3}
    \operatorname{Cov}_\beta\big(C(p),\tau_x C(q)\big)\,d\beta
 \le \exp\{C_{a,b}(1+l(p)+l(q))\log(2+l(p)+l(q))\}.
 \quad}                                                                    \tag{1}
$$

若实现两个荷的路径组中每条底边使用次数至多 $m$，右侧可换成 $\exp\{C_{a,b,m}(1+l(p)+l(q))\}$，这里 $l$ 可用所选路径组的长度。特别地，几乎每个温度上，任意两个固定局部、整体 $O(2)$ 不变的实三角多项式之间的协方差绝对可和。这里的满测集可同时覆盖所有这类多项式。这个结论对任意维数照常成立，未要求零磁化或二点函数可和。

## 双端增强移到单端

在有限自由图写 $Z(J)$ 为配分函数，$H_{ef}(J)=\operatorname{Cov}_J(C_e,C_f)$，$P_{ef}=Z^2 H_{ef}$。由[双角正性](scale.md#自由态与两个方向的反射)，$P_{ef}$ 在全部边耦合中是绝对收敛的非负系数幂级数。取基准温度 $J_e=\beta\in[a,b]$。给两个互不相交的有限边集 $E,F$，记 $D_E=\sum_{e\in E}C_e$，$J+tE$ 表示在 $E$ 上增加 $t$。令 $c=2+1/a$。当 $0\le t,s\le1$ 时逐项 Cauchy–Schwarz 给出

$$
 P_{ef}(J+t E+s F)\le
 \sqrt{P_{ef}(J+c E)P_{ef}(J+c F)}.                                          \tag{2}
$$

事实上每个坐标上的新耦合至多是右边两个耦合的几何平均。由于更改总量为 $M$ 时配分比在 $[e^{-M},e^M]$ 内，(2) 右边去掉各配分函数只须付出 $\exp(C_a(|E|+|F|))$。

对 $\log Z(J+tE+sF)$ 用矩形混合差，结合 $0\le e^u-1\le u e^u$ 对 $u\ge0$，有

$$
 0\le\operatorname{Cov}_J(e^{D_E},e^{D_F})
 \le e^{C_a(|E|+|F|)}
   \sum_{e\in E, f\in F}\sqrt{H_{ef}(J+c E) H_{ef}(J+c F)}.                 \tag{3}
$$

具体地，混合差 $u$ 为 $\int_0^1\int_0^1\sum_{e,f} H_{ef}(J+t E+s F)\,dt\,ds$。协方差恰为 $\langle e^{D_E}\rangle\langle e^{D_F}\rangle(e^u-1)$，前两因子乘 $e^u$ 至多 $e^{|E|+|F|}$。

单端项还可由初始温度的温度响应控制。对 $e\in E$ 及任意 $f$，

$$
 H_{ef}(J+c E)\le e^{C_a |E|}
    \operatorname{Cov}_J(e^{(c+1)D_E},C_f).                                 \tag{4}
$$

确实，后一协方差除以 $\langle e^{(c+1)D_E}\rangle$ 是将 $\langle C_f\rangle_{J+tE}$ 从 $0$ 到 $c+1$ 的总增量。只留 $[c,c+1]$ 和 $e$ 这一项，$P_{ef}$ 在此段不减，配分函数比的代价如上。交换两边组得到另一端的式子。

固定 $E,F$ 及 $e\in E,f\in F$。先对 (3)、(4) 取自由极限，增强是有限更改，不需要改变极限的选取。再将 $F$ 换成 $x+F$，在满足 $E\cap(x+F)=\varnothing$ 的 $x$ 及 $\beta$ 上一起用 Cauchy–Schwarz。在第一端，(4) 后所需的积分至多为

$$
 \int_a^b\sum_x \operatorname{Cov}_\beta(e^{(c+1)D_E},C_{x+f})\,d\beta
 \le \langle e^{(c+1)D_E}\rangle_b-\langle e^{(c+1)D_E}\rangle_a
 \le e^{(c+1)|E|}.
$$

这是先在有限盒对齐次温度积分，再用所有项非负和 Fatou。非负性来自 $e^{uD_E}$ 在 $u\ge0$ 时可按非负系数展开为整数荷余弦和。第二端先平移 $-x$，同理。这就证明了 (3) 左侧的平移和温度积分至多为 $e^{C_{a,b}(1+|E|+|F|)}$。若有公共边，至多 $|E||F|$ 种平移，直接用上确界估计即可。

## 从局部扰动到谐波

用实现 $p$ 的有向差选取底边集 $E$，记各边使用次数为 $k_e$。在 $e^{D_E}$ 的展开中，$C(p)$ 的系数至少为 $2^{-\sum k_e}\prod_e(k_e!)^{-1}$。对 $q$ 同样操作，所有余弦间的协方差非负，故保留相应两项即得 (1)。恒等观测时协方差为零。整数荷可数，实三角多项式的整体旋转不变性只允许中性项，反号不变性去掉正弦项，由此得绝对可和性。

对单条长键 $C_{0z}$ 和它的平移，沿最短路取 $m=1$。在 (1) 后将各项除以 $e^{C' |z|_1}$ 再对 $z\ne0$ 求和，取 $C'$ 足够大，得到几乎每一温度处有一个共同的有限 $A_\beta$ 使

$$
 \sum_x\operatorname{Cov}_\beta(C_{0z},C_{x,x+z})\le A_\beta e^{C' |z|_1}
 \qquad(z\ne0).                                                             \tag{5}
$$

因此任意固定这类局部读数在[体积平方根定标](noise.md)下都具有白噪声的二点极限，协方差系数是各平移协方差的和。此处只用可和性。更一般读数的高阶极限需另行估计。指数代价也仍然不够把 (5) 用在与外窗同阶的长键上。
