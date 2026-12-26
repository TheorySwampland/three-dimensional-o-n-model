# 用一份环通量的标量响应检测应力

**条件推导，待复核。** 固定[格点逆能量读数](bridge.md)的复返磁列，并要求[共形磁矩](../stress/diagonal.md)及 $1/2<\Delta<1$。以下判据只测一份环通量与一枚指定向量的实配对。格点通量已经构造，不要求带权压强有界。尚缺将其相应读数分给小片的界。

## 实验几何

固定 $U\Subset W$ 两个矩形。取一段闭线段 $\Gamma$ 在 $W\setminus\overline U$ 内，有正长度并与两边界正离。用一内一外两枚磁窗 $f,g$，各自有短平滑时间平均。用[逆能量差分](bridge.md)的 $c_{f,g}, b,W_R,W_b$ 及环通量 $J_{00,R}$，记
$$
    L=\lim_R\Re\langle J_{00,R}\Omega_R,W_R\rangle
         =-c_{f,g}/2,\qquad
    \mathcal T_b(z)=\mathcal T(f,g;z)-\mathcal T(f_b,g_b;z),
$$
其中下标 $b$ 表同时空间平移 $b$，矩阵取自[实投影公式](project.md#结论)。选取可使
$$
                 L\ne0,\qquad
                 K=\int_\Gamma|\mathcal T_b(z)|\,d\ell(z)>0 .         \tag{1}
$$
$|\cdot|$ 为 Frobenius 范数。

例如取 $a>0$，$U,W$ 均以 $a e_1$ 为中心，半边长分别为 $a/2,\ 3a/2$。按[两个具体位置](project.md#一对具体位置)，在 $(\tau,a e_1)$ 和 $(0,-a e_1)$ 取足够窄的概率窗，$\tau\ne0$ 充分小。$c_{f,g}\ne0$，且 $\mathcal T(f,g;0)\ne0$。共同外移 $b$ 足够远，第二矩阵一致小，因为两分母长度均为 $|b|+s$ 量级，反演后的方向一致有界，被积式为 $O((|b|+s)^{-6})$。取过零点的一段短线即可。亦可取一条完整的闭矩形边界，只要在上述环内经过一个这样的点。

## 最小代价

将 $\Gamma$ 分为 $n$ 等段，长度 $r=|\Gamma|/n$，中点 $z_i$。取实局域向量 $\xi_i\in K_r(z_i)$，即该处半径 $r$ 双锥内的自伴磁词作用真空的实闭包。记
$$
    D_n=\inf\left\{
     \max_i r^2\|\xi_i\|:\quad
        \Re\left\langle\sum_i\xi_i,W_b\right\rangle=L\right\},
$$
空集取 $+\infty$。则
$$
            \boxed{\qquad
             \lim_{n\to\infty}D_n
                        =\frac{4|L|}{\sqrt{5 B}\, K}.
                         \qquad}                                   \tag{2}
$$
若 $B=0$，右端读作正无穷。因而只要求存在无界多个 $n$，在代价统一有界时读到 $|L|$ 的任一固定正比例，就足以得到 $B>0$。

证明时按[实投影 (1)](project.md#结论)取两对外点的差。该证明在最后取范数以前是对读数线性的，故在 $\Gamma$ 上一致有
$$
                 \|\Pi_r(z)W_b\|
                       =\tfrac{\sqrt{5B}}4\,r^3|\mathcal T_b(z)|+o(r^3).
$$
独立选择每条实向量的符号并沿实投影本身取极值，得到
$$
               D_n^{-1}=|L|^{-1}r^{-2}\sum_i\|\Pi_r(z_i)W_b\|.
$$
积分和取极限即证。把 $K_r(z_i)$ 换为有限实线性组合的自伴磁词亦得相同下确界，因为所测只有固定的实配对，稠密逼近后再作一个共同标量修正即可。

## 不必指定小片的位置

另一种充分条件允许每个 $r\downarrow0$ 自选有限个球，中心 $z_i$ 落在任一共同的、与两对磁窗空间投影正离的紧集内。只要存在 $\xi_{i,r}\in K_{c r}(z_i)$ 满足
$$
        \sum_i\|\xi_{i,r}\|\le A r^{-3},\qquad
        \limsup_{r\downarrow0}
          \left|\Re\left\langle\sum_i\xi_{i,r},W_b\right\rangle\right|
                                                         \ge\eta>0, \tag{3}
$$
就有
$$
     \sqrt B\ge
            \frac{4\eta}
                   {\sqrt5\,c^3 A\sup_z|\mathcal T_b(z)|}.
$$
若分母为零，(3) 不成立。该界直接由各项的实投影得出。对 $i$ 的数目及各项间的夹角没有要求。

## 真格点的读法与待证部分

可以先对每个 $r$ 选若干自伴的格点算子 $D_{i,r,R}$，各自在真空上的范数有界，界可依赖 $r,i$。它们只需满足
$$
   \begin{aligned}
       &\xi_{i,r}=j^*[D_{i,r,R}\Omega_R]\in K_{c r}(z_i),\qquad
                     \sum_i\|\xi_{i,r}\|\le A r^{-3},\\
       &\limsup_{r\downarrow0}\left|
              \lim_R\Re\left\langle
                 (J_{00,R}-\sum_i D_{i,r,R})\Omega_R,W_R\right\rangle
                                            \right|<|L| .
   \end{aligned}                                                     \tag{4}
$$
这里 $R$ 先沿所选磁嵌入超滤。由 $[W_R]=j W_b$，(4) 即给 (3)。可将第一行的范数直接用相应的原格真空范数上极限估计。没有要求整份 $J_{00,R}\Omega_R$ 的范数有界或取得磁强极限。

例如用双锥内磁酉的自伴部和有限实线性组合，可按[强实现](radius.md#局部实现)在稍扩大的真实方窗上取得所有这些实向量的有限精度逼近。若用其它量子切口，真格点的方窗支撑本身还没有证明压缩后的向量属于所要求的实闭包。特别，不能只由对类空磁外部的交换断言这一点。参看[共形网的模结构与对偶](https://arxiv.org/abs/funct-an/9302008)在 Minkowski 空间与共形覆盖空间中给出的不同范围。另一处缺口是将整个环上 (1) 的非零值交给各小片，付 (4) 的总代价。本文没有在临界 XY 补出这两处输入。
