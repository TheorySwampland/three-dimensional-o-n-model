# 指数型各向异性能量的内部均值界

研究推导，待复核。三维，给定 $J$ 在固定正紧区间，置
$$
  \Phi_J(t)=t\operatorname{arsinh}(t/J)-\sqrt{t^2+J^2}+J,\qquad
  \Phi_J^*(v)=J(\cosh v-1).
$$
两者互为凸对偶。能量沿三条坐标分别计算。为了从离散格流使用这个模型，以下不要求先有光滑极值，也不让估计常数依赖于最大、最小椭圆系数之比的正幂。

## 截断问题

取 $M\ge4$。令 $g=g_M$ 在 $|s|\le M$ 等于 $\cosh s$，外侧按接点的二阶 Taylor 多项式延拓。置
$$
   \Psi(v)=J\sum_{i=1}^3(g(v_i)-1),\qquad
   F(v)=1+\Psi(v),\qquad v\in\mathbb R^3 .
$$
令 $Q$ 为立方体，$u$ 使 $\int_Q\Psi(\nabla u)$ 在给定 $H^1$ 边值下最小。若 $\fint_Q F(\nabla u)\le e^M$，则有
$$
 \boxed{\qquad
 \operatorname*{ess\,sup}_{Q/2} F(\nabla u)
                  \le C M^C \fint_Q F(\nabla u).
            \qquad}                                                \tag{1}
$$
$Q/2$ 表示同心缩小一半。固定截断后，能量上下均为二次增长且 Hessian 严格正定，故直接法给出唯一极小点。以下常数只读 $J$ 的正紧区间。

## 选取同时看三个方向的辅助函数

对 $m=\lceil M\rceil$，令
$$
  N(v)=\left(\|v\|_{2m}^2+|v|^2/M\right)^{1/2},
  \qquad K(v)=g(N(v)),\qquad b(v)=\min\{F(v),e^M\}.
$$
设 $a_i=Jg''(v_i)$，下标 $F_i$ 指原函数的第 $i$ 个偏导。有
$$
 \begin{aligned}
    &K\asymp F,\quad \max_i a_i\asymp b,\quad
       |F_i|^2\le C a_i F,\quad b |v|^2\le C M^2 F,\\
    &D^2 K\succeq c M^{-2} b I,\qquad |\nabla K|^2\le C b F .
 \end{aligned}                                                       \tag{2}
$$
确实 $\|v\|_\infty\le N(v)\le (1+C/M)\|v\|_\infty$，在 $\|v\|_\infty\le M$ 时只损有界加数，越过 $M$ 后二次延拓也只损常数倍。对 $s\ge0$，
$$
 \begin{aligned}
      g''(s)&\ge g'(s)/s\ge (c/M)\min(g(s),e^M),\\
      (g'(s))^2&\le C g(s)\min(g(s),e^M).
 \end{aligned}
$$
零处取极限。用 $D^2N^2\succeq 2 I/M$、$|\nabla N|\le C$ 和链式法则，得到 (2)。在 $v=0$ 使用 $C^{1,1}_{\rm loc}$ 意义下的链式法则即可。辅助函数负责 Hessian 的下界，对空间做微分时仍使用原 $F$ 的**逐分量**上界。

## 梯度方程

写 $v=\nabla u$。固定 $M$，利用 $J I\preceq D^2\Psi\preceq J\cosh(M) I$，弱方程作一阶差商，系数为两端间平均 Hessian。乘差商自身及内截断平方，Cauchy 给差商梯度的局部二次界，因此 $v\in H^1_{\rm loc}$，且
$$
                \sum_j \partial_j(a_j\partial_j v_i)=0 .
$$
为说明以下测试允许任意有限次幂，可先对各 $v_i$ 取普通一致椭圆的局部有界估计。具体地用 $\eta^2 v_i |v_i|^{p-2}$ 作测试，超过给定界的幂因子截平，得 $|\nabla |v_i|^{p/2}|$ 的局部平方积分上盖 $C_M p^2 \int |v_i|^p|\nabla\eta|^2$。三维 Sobolev 和 $p=2\cdot 3^l$、逐次减半的空间余距即可迭代到局部有界，这一步的 $C_M$ 不进入最终数值。

首步直接测试 $\eta^2 v_i$，得到
$$
 \begin{aligned}
       \int \eta^2|\nabla \sqrt F|^2
       &\le C\sum_{i,j}\int \eta^2 a_i|\partial_j v_i|^2
        = C\sum_{i,j}\int \eta^2 a_j|\partial_j v_i|^2\\
       &\le C\int b |v|^2|\nabla\eta|^2
                          \le C M^2 \int F|\nabla\eta|^2 .
 \end{aligned}                                                       \tag{3}
$$
第二处是 $\partial_j v_i=\partial_i v_j$。以下同样利用这一步交换。将 $Q$ 缩放为单位立方体，函数 $u$ 同比例缩放使梯度不变。由 (3) 和 Sobolev，
$$
          \|F\|_{L^3(0.9Q)}\le C M^2\fint_Q F .                       \tag{4}
$$

对 $p\ge3$ 置 $W=F+K/p$，于是 $F^{p-2}\le W^{p-2}\le C F^{p-2}$。在第 $i$ 个方程内测试 $\eta^2 W^{p-2} W_i$，再对 $i$ 求和。由 $p-2$ 产生的项非负，剩余主项是
$$
    \sum_j\int \eta^2 W^{p-2} a_j
                       D^2 W[\partial_j v,\partial_j v].
$$
用 (2) 及 $D^2 W\succeq c b I/(p M^2)$ 吸收击中 $\eta$ 的项，得
$$
    \sum_{i,j}\int\eta^2 F^{p-2} b a_j|\partial_j v_i|^2
                     \le C p^2 M^4 \int F^p|\nabla\eta|^2 .          \tag{5}
$$
的确余项先是 $C p^2 M^4\int W^{p-2}\sum_j a_j|\partial_j\eta|^2
|\nabla W|^2/b$，用 $|\nabla W|^2\le C b F$ 和 $a_j\le C F$ 即得。

## 处理二次延拓所在的区域

记 $S(R)=\operatorname*{ess\,sup}_{RQ} F$。在 $RQ$ 内有 $F/b\le 1+e^{-M} S(R)$。交换 (5) 左边的 $a_j$ 为 $a_i$，再用 $|F_i|^2\le C a_i F$，得对支在 $RQ$ 内的 $\eta$，
$$
    \int \eta^2 |\nabla F^{p/2}|^2
          \le C p^4 M^4(1+e^{-M} S(R))\int F^p|\nabla\eta|^2 .
$$
从 (4) 开始迭代，$1/2\le r<R\le0.85$，取 $p=3^{l+1}$，余距 $(R-r)2^{-l}$。三维 Sobolev 每步将幂乘三，因此
$$
     S(r)\le \frac{C M^C}{(R-r)^C}
                      (1+e^{-M}S(R))^{1/2}\fint_Q F .               \tag{6}
$$
指数为 $\sum_{l\ge0}3^{-l-1}=1/2$。每轮先固定 $S(R)$，不要求在一开始就能去掉它。令 $B=\fint_Q F$；沿从 $1/2$ 到 $0.85$ 的二进半余距反复用 (6)，利用 $1+a\sqrt x\le (1+a)\sqrt{1+x}$，得到
$$
    \boxed{\qquad
            S(1/2)\le C M^C B(1+e^{-M}B).
           \qquad}                                                 \tag{7}
$$
具体可令 $Y(r)=1+S(r)/B$，先用 (6) 得
$Y(r)\le C M^C(R-r)^{-C}(1+e^{-M}B)^{1/2}Y(R)^{1/2}$。固定 $M$ 时最外的 $Y(0.85)$ 有限，连乘即可。

因此 (1) 在 $B\le e^M$ 下成立，以下只用这一范围。若 $B>e^M$，本页仅取 (7) 的上界。
