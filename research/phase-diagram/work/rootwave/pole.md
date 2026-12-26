# 横向平面谱的端点原子与有序区真实质量的等价式

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$。取 $0<h\le1$ 的实场 $hX$，令 $T_h(x)$ 为一根横轴的二点，$\chi=M(h)/h$。将[平面谱](ramp.md#平面谱)改记在 $b\in(0,\infty]$ 上，
$$
    f_h(l)=\sum_{x_2,x_3}T_h(l,x_2,x_3)
                   =\int e^{-b|l|}\,d\omega_h(b),\qquad
    \tau_h=\sup\{a\ge0:\sum_l e^{a|l|} f_h(l)<\infty\}.
$$
这里 $e^{-\infty\cdot0}=1$。固定 $h>0$ 时，$\tau_h$ 严格正，且为 $\omega_h$ 支撑的最小点。

## 结论

在任一正紧逆温区间，
$$
 \boxed{\qquad
     \lim_{l\to\infty} e^{\tau_h l} f_h(l)
                =\omega_h(\{\tau_h\})\ge c>0.
        \qquad}                                                     \tag{1}
$$
若进一步限制在有序集内任一紧区间，写 $R=h^{-1/2}$，$m=m_*(\beta)$、$\rho=\rho_*(\beta)$、$\lambda=m/\rho$，则对每个 $\epsilon>0$，
$$
 \boxed{\qquad
       \tau_h=\sqrt{\lambda h}\,
                    [1+O_\epsilon(R^{-1/8+\epsilon})].
        \qquad}                                                     \tag{2}
$$
因此[平方根质量估计 (1)、(2)](mass.md#结论)中下界常数 $1/5$ 可改为 $1$，带多项式权的指数矩可取任何固定 $c<1$。这一步需先保留真实质量本身，再将切面送到无穷远。(1) 未主张在支撑端点与其余谱之间存在开隙，也未确定原子重随场的精确阶。

## 在任一切口保留临界指数

先取 $l\ge2$，在半径 $l$ 的立方体上用[同场切面](mass.md#选面时保留衰减系数)。$N\ge3$ 用跨边两端，$N=2$ 用开路命中点割。两者在 $|x|_\infty>l$ 都给
$$
       T_h(x)\le\sum_{|z|_\infty\le l+1} a_z T_h(x-z),
       \qquad a_z\ge0,\qquad
       \sum_z a_z\le C[f_h(l)+f_h(l+1)] .
$$
末式用一层立方壳可由六个整平面覆盖。系数不依赖 $x$。记 $a=\sum a_z$。必有
$$
                        e^{\tau_h(l+1)} a\ge1 .
$$
否则若 $a<1$，在 $|x|_\infty>k(l+1)$ 求和并逐次应用切面，有
$\sum_{|x|_\infty>k(l+1)}T_h(x)\le a^k\chi$。
由此可取严格大于 $\tau_h$ 的指数使加权和有限，矛盾。

这里 $\tau_h$ 一致有上界。事实上，给定横轴绝对值及其余坐标，符号是无场铁磁 Ising，故最近邻二点至少为 $\tanh(\beta |Y_0Y_{e_1}|)$。乘回振幅，保留两端均大于 $1/2$ 的事件，用有界局部作用得 $T_h(e_1)\ge c$。轴向正转移谱即给 $T_h(l e_1)\ge c_1^l$，所以 $\tau_h\le \log(1/c_1)$。结合 $f_h(l+1)\le f_h(l)$ 得 $e^{\tau_h l} f_h(l)\ge c$。送 $l\to\infty$，在有限正测度上用控制收敛即得 (1)。

## 一次涨落修正看见最慢模

沿用[归一谱和四次矩 (3)](mass.md#归一谱在主要质量附近集中)，即
$$
 d\gamma=\frac1\chi\coth(b/2)d\omega_h,\qquad
 U(b)=\frac1{4R^2\sinh^2(b/2)},\qquad
 \int (U-1/\lambda)^2 d\gamma
                     \le C_\epsilon R^{-5/4+\epsilon}.
$$
这里 $U(\infty)=0$。最后一个式子用了 $U_0-1/\lambda=O(1/R)$。因为 $\gamma$ 是概率，$U(\tau_h)$ 至少为 $U$ 的均值，一致离零。由此 $\tau_h\le C/R$。式 (1) 于是给出
$$
               \gamma(\{\tau_h\})
                    \ge c/(\chi\tau_h)\ge c'/R.
$$
只保留此原子得到 $|U(\tau_h)-1/\lambda|\le C_\epsilon R^{-1/8+\epsilon}$，即 (2)。一般温区仍有 $\chi\tau_h\gtrsim1$ 和 $J(h)\gtrsim h^2/\tau_h^2$，后者由 $h^2\sum_{l\ge1}l f_h(l)$ 只计原子得出。

## 正交化学势

$N\ge3$ 时，设 $n$ 为实场轴，平面 $P$ 垂直于 $n$，$g_{hn}$ 为此实场下在 $P$ 内加化学势的体增压。由[正交场零压区 (1)](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)，对每个固定 $|v|<\sqrt\lambda$，充分小的 $h$ 上有 $g_{hn}(v\sqrt h)=0$。特别[磁化球面上的电荷代价 (2)](../../../ising-to-o-n/work/continuity/magnetization-cost.md#结论)的第二个条件成立。其第一个条件由[实场修正 (2)](../thermal/correction.md#结论)成立。因而在该文记号下，对任何有限组正交平面和固定电荷向量 $x$，若 $r(x)=\sum_{j:P_j n=0}|x_j|>0$，则
$$
         I(t x,m n)\sim\frac{4\sqrt\pi}{3\sqrt{N-1}}(t r(x))^{3/2}
                      \qquad(t\downarrow0).
$$
这里 $I$ 是联合压强的凸对偶。没有给不对易的电荷和磁化指定联合概率律。
