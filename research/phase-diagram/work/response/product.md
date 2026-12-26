# 乘积扇区内独立改变许多场强

**研究推导，待复核。** 设 $F$ 在 $m$ 份扇区 $|\arg z|<\pi/12$ 的乘积上全纯且实部非负，在正实表上取实值。给定 $a_i>0$，独立正数 $H_i$ 满足
$$
             \max_i\mathbb E[(H_i/a_i)^6+(a_i/H_i)^6]\le K .
$$
则有与 $m$ 无关的 $C_K$，使
$$
       \boxed{\qquad
          C_K^{-1}F(a)\le\mathbb E F(H)\le C_K F(a).
          \qquad}                                                   \tag{1}
$$
因此对[两列场的转角代价](sector.md)，可以在所有非零位置各自独立地重抽场强，按 $D$ 的扇区性质对两组依次平均，再由 $I\asymp D$ 得
$$
             \mathbb E I(H,H')\asymp_K I(a,a').                    \tag{2}
$$
零位置保持为零。即使两组位置重叠，(2) 也要求两组所用随机数独立。

## 一条参数管

改用 $u_i=((z_i/a_i)^6-1)/((z_i/a_i)^6+1)$ 为圆盘坐标。设 $\Phi$ 为同一函数在多圆盘的表示，$r_i$ 是 $H_i$ 对应的实坐标，则
$$
           \mathbb E\frac{1+|r_i|}{1-|r_i|}\le K .
$$
先设 $|r_i|\le b<1$，取 $b<R<1$ 充分接近一，使上式对 $r_i/R$ 也以 $2K$ 成立。在单位圆上置
$$
        p_i(\theta)=
          \mathbb E\frac{1+(r_i/R)e^{-\mathrm i\theta}}
                         {1-(r_i/R)e^{-\mathrm i\theta}} .
$$
则 $|p_i|\le2K$，且 $\Re p_i\ge(2K)^{-1}$，由各样本的 Poisson 核下界及 Jensen 即得。在复平面中取 $[0,1]$ 的一个只依赖 $K$ 的固定开邻域，使
$$
                 1+\Re\{w(p_i(\theta)-1)\}\ge0
$$
对其中所有 $w$ 和每个坐标成立。它相对圆周均匀律的积分为一，对每个 $n\ge1$，$e^{\mathrm i n\theta}$ 在这份密度下的期望恰是 $w\mathbb E(r_i/R)^n$。

在各圆周独立取上述概率，考察 $\Phi((R e^{\mathrm i\theta_i})_i)$ 的期望 $G(w)$。尽管单张密度读 $\bar w$，由 $\Phi$ 的非负频率展开，$G$ 是 $w$ 的多项式，任一幂级数单项只付出 $w$ 的支撑大小次幂。在此半径上绝对收敛。$G$ 实部非负，且
$$
                       G(0)=\Phi(0),\qquad G(1)=\mathbb E\Phi(r).
$$
对 $\Re G$ 沿 $[0,1]$ 用 Harnack 比较即得 (1)。

最后将 $r_i$ 的绝对值截在 $b\uparrow1$。逐坐标的单圆盘 Harnack 给
$$
               0\le\Phi(r^{(b)})\le\Phi(0)
                          \prod_i (1+|r_i|)/(1-|r_i|).
$$
固定有限 $m$ 时右侧由独立性可积，足以用支配收敛。最终常数只取自上面的参数邻域。
