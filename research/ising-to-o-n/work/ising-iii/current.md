# 从整面通量到单条键的 XY 旋转流

三维最近邻 XY 自由态，温度任意。以下结论只用磁窗矩的有界性，既不预设共形性，也不预设标度维数。所得单次插入是**内部** $SO(2)$ 流，空间应力另见[双自旋模板](pair.md)。这里统一按单位自旋、弧度和每条正方向键计一次定标。

## 有限盒中的正性与总和

令 $J(v_1,v_2)=(-v_2,v_1)$。在格距一的记号下，

$$
j_i(x)=\beta\det(s_x,s_{x+e_i})
=\beta\sin(\theta_{x+e_i}-\theta_x).
$$

关于一张垂直于 $e_i$ 的半整数坐标面 $H$ 折叠对称自由盒。右半格点记为 $x$，镜像为 $\bar x$，写

$$
U_x=\tfrac12(s_x+s_{\bar x}),\qquad
V_x=-\tfrac12J(s_x-s_{\bar x}).
$$

这里 $V$ 的符号选择使正向穿面键 $b$ 上 $j_b=2\beta U_x\cdot V_x$。独立先验下给定 $r_x=|U_x|$ 时，$U_x=r_x n_x$、$V_x=\epsilon_x\sqrt{1-r_x^2}n_x$，$n_x$ 是均匀圆方向，$\epsilon_x$ 是独立公平符号。面内两侧成对的相互作用为 $2\beta(U_x\cdot U_y+V_x\cdot V_y)$，穿面键的指数只依赖 $2r_x^2-1$。故按坐标展开半盒内的边指数，每个 $U,V$ 坐标单项式期望非负。此结论允许乘任意有界非负的全体 $r_x$ 的函数。见[两独立副本的相似正性](vector.md)。

设 $F$ 是折叠坐标单项式，允许重复及非负线性组合。在第 $k$ 个位置把 $V$ 改为同坐标 $U$，记得 $F^{k\to U}$，反向类似。令 $D=\frac12\sum_{x\text{ 右}}(\partial_{\theta_x}-\partial_{\theta_{\bar x}})$。则 $DU=-V/2$、$DV=U/2$，$D$ 作用于 Gibbs 对数权得 $-\sum_{b\pitchfork H}j_b$。分部积分给

$$
\boxed{\begin{aligned}
&\langle j_b F\rangle\ge0\quad(b\pitchfork H),\\
&\sum_{b\pitchfork H}\langle j_b F\rangle
=\tfrac12\sum_{k:V}\langle F^{k\to U}\rangle
-\tfrac12\sum_{k:U}\langle F^{k\to V}\rangle .
\end{aligned}} \tag{1}
$$

例如 $F=U_x^c V_y^c$ 时右边恰为 $\langle s_x^c s_{\bar y}^c\rangle/2$。取 $F=j_d$ 且 $d\pitchfork H$，右边为 $\beta\langle s_{d^-}\cdot s_{d^+}\rangle$。点镜面的相近二磁腿公式见[触面迹与通量](../sector/residue/fold-moment.md#近面层的通量与访问)。

取对称自由盒耗尽。左端任意部分和非负且不超过右边，故在无限自由态中仍有相同的**上界**。这里没有交换无限面求和与热力学极限。有限点三角多项式的自由极限可从 XY 铁磁余弦矩的单调性或已取定的自由态得到。

## 单键的面积因子

取正归一 $z(a)$，$\Phi_a(f)=a^3z(a)\sum_x f(ax)\cdot s_x$。记

$$
M_{a,n}(R)=\|\Phi_a(\mathbf1_{[-R,R]^3}e^1)\|_{L^n},
$$

其中 $e^1$ 表示第一颜色，$n$ 取正偶数。平移不改变该量。假定每个固定 $n,R$ 的 $M_{a,n}(R)$ 有界。实际上只需 $n=2$，由[逐颜色 Wick 上界](../os/cluster.md)即可推出其余情形。

设 $a\le L$，$b$ 是任一正向键，$f_k$ 均支撑在以 $b$ 的物理中点为中心、半边长 $R$ 的立方体内。则

$$
\boxed{\quad
a^{-2}\left|\left\langle j_b\prod_{k=1}^n\Phi_a(f_k)\right\rangle\right|
\le \frac{C_n}{L^2}\, M_{a,n}(R+2L)^n
\prod_{k=1}^n\|f_k\|_\infty .
\quad} \tag{2}
$$

奇数 $n$ 和真空时读数为零。更强地，在左端先将各磁腿展开成格点及颜色，逐项取绝对值再求和，仍有相同的界。

**证明。** 把磁腿按右、左两侧分别写成 $U+JV,U-JV$。逐项取绝对值时由 (1) 可将所有系数改成非负，并以各窗上确界乘公共指标窗支配。对穿面键及所有磁腿一同作切向格平移，平移量各坐标绝对值至多 $\lfloor L/a\rfloor$，有至少 $(L/a)^2$ 种选择，绝对值和不变。这些穿面键互异。所有平移后的右侧窗都可改用同一半边长 $R+L$ 的大窗，按原键居中。每个新折叠词的穿面流相关非负，故可对整面求和并套用 (1) 的上界。只留 $V\to U$ 的至多 $n$ 项。每项中的每个折叠磁窗是原磁窗和其镜像的半和或半差，$L^n$ 范数由 $M_{a,n}(R+2L)$ 控制。这里用原自旋坐标单项式期望非负和两种颜色对称。Hölder 不等式完成证明。

特别地，前提仅为磁窗二阶矩时，常数 $C_n$ 可取 $nC^n$，再用 Wick 界 $M_{a,n}^n\le(n-1)!!M_{a,2}^n$。测试区域穿过镜面、甚至含电流键的一个或两个端点都不改变证明。

## 单流与全部磁阶的共同极限

令 $b_i=(0,e_i)$，对连续位置 $p\in\mathbb R^3$ 定义

$$
K_{a,i}(p;f_1,\ldots,f_n)=
a^{-2}\left\langle j_i(0)
\prod_k\left[a^3z(a)\sum_x f_k(p+a(x-e_i/2))\cdot s_x\right]\right\rangle .
$$

在物理键中点上它就是相应的格点读数。对 $p$ 的微分只落在 $f_k$ 上，故 (2) 给全部阶导数在紧集上一致有界。在共同的磁矩收敛列内可再取一个子列，使所有 $i,n$ 及所有光滑紧支窗的 $K_{a,i}$ 均在 $C^\infty_{\rm loc}(dp)$ 收敛。取可数稠密窗的对角列，再用 (2) 即可。对固定 $p$，极限是磁坐标空间上的局部有限有符号测度。联合平移、空间立方对称、内部 $O(2)$ 行列式变换和 (1) 的折叠正性在适当测试下保留。正性可先用位于右开半空间内的光滑窗，再按需要另行讨论半空间边界。

任取实值 $\xi\in C_c^\infty$。在有限盒作角变分 $\delta\theta_x=\xi(ax)$ 并取自由极限，得

$$
\sum_{x,i} [\xi(a(x+e_i))-\xi(ax)]
\left\langle j_i(x)\prod_k\Phi_a(f_k)\right\rangle
=\sum_k\left\langle \Phi_a(-\xi J f_k)
\prod_{l\ne k}\Phi_a(f_l)\right\rangle .
$$

因此对任意重叠的磁窗有

$$
\boxed{\quad
\sum_i\int \partial_i\xi(p)\,K_i(p;f_1,\ldots,f_n)\,d^3p
=\sum_k\left\langle\Phi(-\xi J f_k)
\prod_{l\ne k}\Phi(f_l)\right\rangle .
\quad} \tag{3}
$$

从左到右只需中点 Riemann 和与 (2)。若两不相交的光滑窗之间有非零同色磁协方差，取第一、第二颜色各一腿并让 $\xi$ 在两窗分别为一和零，(3) 迫使单流非零。该定标不含非普适振幅。

本页尚未给出两个分离电流的一致上界。因而不能仅凭 (3) 把单流识别为磁场径向空间中的局部态，也不能仅凭内部流推断空间应力非零。
