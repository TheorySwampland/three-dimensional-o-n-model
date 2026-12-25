# 正场角响应与零场幂

研究推导，待复核。三维最近邻单位球面，$N\ge3$，$0<h\le1$。写
$$
  M=\mu_h X_0,\qquad T(x)=\mu_h(Y_0Y_x),\qquad
  s=M/h=\sum_x T(x),\qquad \xi^2=s^{-1}\sum_x |x|_\infty^2 T(x)
$$
其中纵场沿 $X$，$Y$ 为任一横轴。零场取偶周期局部极限，二点点积为 $G$，盒和为 $X_R$。令
$$
           D(h)=h^2 s\xi^2.
$$
在任意正紧逆温区间上 $D(h)\le C$。假定 $m_*=0$ 且 $0<a<2$，则
$$
 \boxed{\begin{aligned}
   X_R=O(R^a)&\quad\Longrightarrow\quad
        M^2s^{(2-a)/a}\le C D(h),\qquad M=O(h^{(2-a)/(2+a)}),\\
   X_R=o(R^a),\quad s\to\infty
       &\quad\Longrightarrow\quad
        M^2s^{(2-a)/a}=o(D(h)),\qquad M=o(h^{(2-a)/(2+a)}).
 \end{aligned}}                                                       \tag{1}
$$
更一般地，对任意 $R\ge1$，
$$
 \boxed{\quad
  s\le C(1+\xi^2/R^2)
       \left[X_R+\sum_{j\ge1}2^{-2j}
           e^{-c\,2^j R h^{2/3}} X_{2^j R}\right].
 \quad}                                                             \tag{2}
$$
这里取统一的 $c,C>0$，不含对 $G$ 的先验幂界。(1) 中首项常数另依赖幂界。式中 $D$ 只测同一温度下的正场角响应，不对变温作单调性假设。

## 证明

在偶环面上取最小非零格频率 $k=2\pi/L$。由[转角公式 (5)](stiff.md#单个频率)的第一式，左侧的角流谱非负，故
$$
        h^2\sum_x |x_1|^2 T(x)\le C\beta .
$$
这里先读周期距离，另两根格轴也一样。只用了一次转动，该式不受该文开头的分量数限制。由[同场切面 (3)](overlap.md#正场尺度)，固定正场时横核在周期极限中无矩的损失，故得 $D(h)\le C$。

取 $d=\lceil C_0 h^{-2/3}\rceil$。在 $d/2$ 到 $d-1$ 的某一壳上，切面系数和至多 $C h^{-2}d^{-3}<1/2$。这与[正场尾 (5)](overlap.md#取零场和正场的几何平均)相同，只改了二次矩的上界。首个盒外质量仍按实际二次矩上估，后续各盒外质量按切面迭代。因此对任意 $R>0$，
$$
     \sum_x (1+|x|_\infty^2/R^2)
                    e^{c|x|_\infty h^{2/3}}T(x)
                    \le C s(1+\xi^2/R^2).
$$
事实上 $Q_d$ 内指数有常数上界，$Q_{ld}$ 外质量至多 $C2^{-l}s\xi^2/d^2$，在外面估计无权项时还可换用 $C2^{-l}s$。在[半圆重叠 (4)](overlap.md#取零场和正场的几何平均)中作加权 Cauchy，零场一份按二进壳估计，便得 (2)。

若 $X_R\le C R^a$，取 $R=1+\xi$，舍去 (2) 中的指数衰减后仍有 $s\le C'(1+\xi)^a$。单点和邻点均有统一正下界，因而 $\xi$ 有统一正下界。具体地，$\xi^2\ge1-T(0)/s$ 在 $s\ge2$ 时已足够；在 $s<2$ 时由任一邻点 $T(e_i)\ge c$ 即得，后者来自给定 $\lvert Y\rvert$ 及其它坐标后的铁磁符号二点和两处的有限能量界。故 $s^{2/a}\le C\xi^2$。若 $s\to\infty$ 且原假设为小量，则 $\xi\to\infty$，同一求和把最后的界改成小量。乘上 $M^2/s$，再用 $D(h)\le C$，即证 (1)。

## 角响应的幂与普通二点的幂

设 $\beta\in\mathcal D_N$，$m_*=0$。若某个 $0\le\gamma\le1$ 满足
$$
                        D(h)\le C M^\gamma ,
$$
则
$$
  \boxed{\qquad
       \limsup_{R\to\infty}
             \frac{X_R}{R^{12/(16-5\gamma)}}>0 .
       \qquad}                                                      \tag{3}
$$
事实上由[弱场幂 (1)](average.md)有 $M\ge c s^{-5/6}$、$s\to\infty$。在 $a=12/(16-5\gamma)$ 时，$(2-a)/a=5(2-\gamma)/6$。因此 $X_R=o(R^a)$ 与 (1) 矛盾。若 $D(h)\le M^{1-o(1)}$，(3) 给出任何严格小于 $12/11$ 的幂。

一般分量数上，(3) 的前提尚未得到。即使已有 $\xi^2\le Cs^2/\log s$，它也只给 $D(h)\le C M^2s/\log s$，不足以把 $\gamma$ 取成一。[开迹用箭 (4)](../thermal/route.md#条件图与结论)消去了其中的对称行走部分，留下的反对称项可另按[有向圈](circulation.md)处理。
