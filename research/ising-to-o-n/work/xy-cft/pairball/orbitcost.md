# 整轨上的磁维数差与正余量

**研究推导，待复核。** 三维临界自由 XY，$\Phi$ 为任一磁聚点。沿 $S_t\Phi$ 取[连续质量读数](scale.md)在 $s=1$ 的值。记
$$
        u(t)=d,\qquad w(t)=d_2,\qquad v(t)=e/3,\qquad
             D(t)=v(t)^2+\mathcal L/S_3 .
$$
$D$ 在这里是正余量，与[预解式](resolvent.md)的 $3q/S_3$ 不同。写
$$
             \mathsf P f(t)=\int_{-\infty}^{t} e^{r-t}f(r)\,dr .
$$

## 一个无时间长度误差的恒等式

有
$$
 \boxed{\begin{aligned}
     v(t)-\tfrac12\big(u(t)-\mathsf P u(t)\big)
                     &=\mathsf P D(t)\ge0,\\
     D(t)&\ge c\big(v(t)^2+(u(t)-w(t))^2+w'(t)^2\big) .
 \end{aligned}}                                                     \tag{1}
$$
$c>0$ 可对所有聚点共用。第一行任一时刻取等即 $\Phi$ 为共形不动场。因此正余量的过去指数平均也是连续的单时刻判据。特别有
$$
       |w(t)-w(t-L)|^2\le c^{-1}(e^L-1)\,\mathsf P D(t)
                                     \qquad (L>0).                  \tag{2}
$$

事实上[平方公式 (4)](resolvent.md#两个无量纲数)及 $s=e^{-2t}$ 给
$$
       (u-2v)'=2v-2D,\qquad
         w'=2(2-w)(u-w).
$$
第二式由 $2-w=2s S_3/S_2$ 取对数微分。由紧性与正性，$S_2^2/(S_1 S_3)$ 有共同正下界，$0\le w<2$，故 $D\ge v^2+c_1(u-w-v)^2$ 给 (1) 第二行。将 $v'+v=u'/2+D$ 从过去无穷积分至当前时刻，得到第一行。若取等，则过去 $v=\mathcal L=0$，故 $u-2v$ 恒定于过去。所有量对时间实解析，遂在整轨如此。用[取等判据](scale.md#轨道方向和取等)得共形不动场。(2) 对 $w'$ 作加权 Cauchy 即得。

若 $\Phi$ 的两端收敛到共形不动场 $\Phi_\pm$，则
$$
  \boxed{\qquad
       \lim_{a\to-\infty,\,b\to+\infty}
                    \int_a^b v(t)\,dt
          =\frac{\Delta(\Phi_+)-\Delta(\Phi_-)}2
                       +\int_{\mathbb R} D(t)\,dt .
       \qquad}                                                      \tag{3}
$$
允许等于正无穷，无需预先有总变差界。对非静止整轨，右端严格大于所列的维数差的一半。确实有限段等式只须把维数差换成 $u-2v$ 的端值差，随后用[不动场读数](scale.md#结论)与非负积分的单调性。因此对[微小异宿 (6)](../secant/rise.md#任意小的严格上升)，若有
$$
       \limsup_{a\to-\infty,\,b\to+\infty}
             \int_a^b v(t)\,dt
                           \le(\Delta(\Phi_+)-\Delta(\Phi_-))/2 ,
$$
就能排除整条过渡。该反向界尚未取得。

## 微小异宿上的首阶

设 $R_j$ 是非静止整轨，$\sup_t d_{\rm law}(S_tR_j,P)\to0$，$P$ 为一共形不动场。记
$$
       c_j(t)=\sup_a e^{-\nu|a|}\sqrt{A(S_{t+a}R_j)}
$$
如[相对迹 P39](../pulse/response.md)，$\nu>0$ 对 $P$ 充分小。$c_j$ 处处正，且 $\sup_t c_j(t)\to0$。下述估计均对 $t\in\mathbb R$ 一致，
$$
 \begin{gathered}
       |u_j'(t)|+|w_j'(t)|+|v_j(t)|\le C c_j(t),\\
       u_j'(t)-w_j'(t)=o(c_j(t)),\qquad
                 2v_j(t)-w_j'(t)=o(c_j(t)),\\
       \int_t^{t+1} D_j(r)\,dr=o(c_j(t)),\qquad
                   0<\mathsf P D_j(t)=o(c_j(t)).                   \tag{4}
 \end{gathered}
$$
对任意 $t_j$ 以 $S_{t_j}R_j$ 为中心，[二点漂移 (1)–(2)](drift.md#结论)可沿子列使用，故首先有前两行与第三行的单位段积分。若最后的过去平均不成立，逐个过去单位段使用刚证的积分，并用 $c_j(t-k)\le e^{\nu k}c_j(t)$ 及 $\nu<1$ 求和即矛盾。

此外，沿同样的子列写 $\lambda=\lambda_z,\ \delta=\Delta(P)-1/2$，有
$$
  \liminf_j\frac{\mathsf P D_j(t_j)}{c_j(t_j)^2}
       \ \ge\,
          \left[1+2\left(\frac{1-\delta}{2-\delta}\right)^3\right]
                            (2\pi\lambda)^2 .                      \tag{5}
$$
确实对每个固定 $L$，在 $[-L,0]$ 上由同一子列的 (1)–(2) 给 $D_j(t_j+a)/c_j(t_j)^2$ 的这一致下界，用过去核积分后送 $L\to\infty$。

由 (4)，长度至少一的任意时间段 $I$ 上有
$$
          \int_I D_j \le \epsilon_j\int_I c_j,\qquad
                         \epsilon_j\to0 ,
$$
由单位段覆盖及 $c_j$ 的固定倍率比较即可。这个结论可用于无限段，但是没有给 $\int_{\mathbb R} c_j<\infty$。即使长度有限，(5) 和 (3) 也容许扣掉首阶维数差后留下正的二阶增量。单独利用局部线性近似仍不足以排除这种增量。
