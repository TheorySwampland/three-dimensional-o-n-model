# 近极小格流保留局部大次数的高度

研究推导，待复核。取[格流内部估计](flux.md)的一块，能量参数 $J$ 在固定正紧区间内。$N_e$ 是非负数表，$0\le N_e\le 2K$，$K\ge 2$。假定 $Q_R$ 上有实流 $f$，其内点散度为零，边界散度不限，并且
$$
      \sum_{E_R}|N_e-|f_e||+I_R(f)
         -\min_{\operatorname{div}g=\operatorname{div}f}I_R(g)
                         \le C_1 M R^3, \qquad
                  M\ge C_0\log(2+K R).                              \tag{A}
$$
$C_1$ 固定，$C_0$ 充分大。记 $a$ 为上式的实极小流。

## 从格点到连续点

有
$$
       \sum_{E_R}\left(\sqrt{1+N_e}-\sqrt{1+|a_e|}\right)^2
                      \le C M R^3 .                                 \tag{1}
$$
因此 $K\ge M$ 时，$n_R(a)\le C K R^3$。在[原对偶插值](flux.md#同时插值两张表)所给的 $\Omega$、连续极小解 $V$ 上，置
$$
    Y(s)=\max_i J\cosh(\partial_i V(s)),\qquad
    X(s)=\max_i N_{x,x+e_i}\quad
                    (s\in x+[-1/2,1/2)^3).
$$
对 $K\ge M$ 有
$$
       \sup_{\Omega/2}Y\le C M^C K,\qquad
       \int_{\Omega/2}|\sqrt{1+X}-\sqrt{1+Y}|^2
                  \le C M^C R^3(1+K/R).                             \tag{2}
$$
上确界按本质读。定义 $X$ 时小立方体的边界取法没有影响。

给出证明。对 $\Phi=\Phi_J$，写 $D(s,t)=\Phi(s)-\Phi(t)-(s-t)\Phi'(t)$。因 $\Phi''(v)=1/\sqrt{J^2+v^2}$，
$$
  D(s,t)\ge c(s-t)^2/(1+|s|+|t|)
       \ge c'\left(\sqrt{1+|s|}-\sqrt{1+|t|}\right)^2 .              \tag{3}
$$
由 $\sum D(f_e,a_e)=I_R(f)-I_R(a)$ 与 $\left(\sqrt{1+x}-\sqrt{1+y}\right)^2\le|x-y|$ 得 (1)。

在原对偶插值中，令 $A$ 为按面通量插值的连续场。该处 (3) 第一式内的凸性余量也满足同一个 $C M n_R(a)/R$ 上界。确实两种密度的 Jensen 余量都非负，扣去原对偶积后连续的总余量仍非负，格上的总余量为零。对一个以 $x$ 为心的小立方体，第 $i$ 个通量分量写成 $A_i=(1-\tau)s+\tau t$，其中 $s=a_{x-e_i,i},t=a_{x,i}$。所用余量正是
$$
   \int_0^1\!\!\big((1-\tau)D(s,A_i)+\tau D(t,A_i)\big)\,d\tau
                             \ge c (s-t)^2/(1+|s|+|t|).
$$
它也控制 $\int_0^1(\sqrt{1+|A_i|}-\sqrt{1+|t|})^2\,d\tau$。为看后者，若 $|s-t|\ge (1+|s|+|t|)/4$，直接以 $C(1+|s|+|t|)$ 为上界，否则 $1+|A_i|+|t|$ 与 $1+|s|+|t|$ 一致可比。

由[连续解内部界](elliptic.md#截断问题)和 $n_R(a)$ 的上界，$\Psi(\nabla V)\le C M^C K$ 在 $\Omega/2$ 成立，$C_0$ 足够大使梯度未到截断端，即 $|\partial_i V|\le M$。此外 $A_i$ 取值总在 $\nabla\Psi$ 的未截断像内。故[插值的 (4)](flux.md#回到小立方体)的被积量在这里正是
$\sum_i D(A_i,J\sinh(\partial_i V))$。由 (3)、$\cosh v-|\sinh v|\le1$ 及平方三角界，再以各分量平方和控制最大值差平方，得到 (2)。

## 从内层占比到外层占比

取 $0<\tau<1/20$，$K\ge M$。存在只读固定参数的 $C_2$，使下述结论成立。设
$$
       \eta=(\tau/M)^{C_2},\qquad
        C_2 M^{C_2}\tau^{-2}(1/K+1/R)\le\eta^2 .
                                                                    \tag{4}
$$
取 $t\in[1/2,1]$。若内部至少 $\eta R^3$ 个点 $x\in Q_{\lfloor R/16\rfloor}$ 有
$\max_i N_{x,x+e_i}\ge t K$，则在 $Q_R$ 中至少 $10^6\eta R^3$ 个点有
$$
                        \max_i N_{x,x+e_i}\ge (t-\tau) K .           \tag{5}
$$
只计所读三条边都在内部的点。

按 (2)，将 $X$ 的高值 $\ge t K$ 转成 $Y\ge(t-\tau/3)K$ 时，例外体积至多 $C M^C\tau^{-2}(1/K+1/R)R^3$；反向同样成立。这是直接比较两个门槛的平方根。内部点的小立方体落在 $\Omega/4$，故此处连续解至少达到该内层高度。将[连续截层 (1)](level.md#结论)用于 $\Omega/2$，$H=C M^C K$，高度损失取 $\tau K/3$。则在体积至少 $c(\tau/M)^C R^3$ 处有 $Y\ge(t-2\tau/3)K$。最后传回 $X$，先把 $C_2$ 取得足够大即可。仅要求 $R$ 大于某个绝对常数。这里 $10^6$ 可换成任意预先指定的固定数，方便在下一次放大时支付体积比。
