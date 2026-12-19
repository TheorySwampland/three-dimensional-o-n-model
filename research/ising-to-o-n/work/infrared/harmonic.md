# 荷二二点函数的全尺度下界

取三维最近邻铁磁 XY 的零场无限体积自由态。写 $z_x=e^{i\theta_x}$，$G_\beta(x)=\langle z_0\bar z_x\rangle$，令

$$
 g_\beta(n)=G_\beta(ne_1),\qquad
 k_\beta(n)=\langle z_0^2\bar z_{ne_1}^2\rangle .
$$

两者都随 $\beta$ 不减，沿轴向距离不增且对数凸。这里温度单调性用 Ginibre，轴向结论用坐标面反射正性，见[二点估计](scale.md#自由态与两个方向的反射)。在整个 $\beta\le\beta_m$ 上有 $g_\beta(n)\le C/(1+n)$，用到[无磁化区的谱](sharpness/extension.md)及[端点连续性](../continuity/current.md)。

## 结果

固定 $a>0$。对 $a\le\beta<\gamma\le\beta_m$ 和任意整数 $r\ge1$ 有

$$
 \boxed{\qquad
 \sqrt{k_\gamma(r)}
   \ \ge\ c_a(\gamma-\beta)\sup_{n\ge128r} n\,g_\beta(n)^2 .
 \qquad}                                                                  \tag{1}
$$

若 $\beta_\chi<\gamma\le\beta_m$，则

$$
 \sum_{j\ge0}\frac1{2^{2j}\sqrt{k_\gamma(2^j)}}
  \le \frac{C}{(\gamma-\beta_\chi)^2},\qquad
 \lim_{r\to\infty}r^4 k_\gamma(r)=\infty .                                   \tag{2}
$$

这把[温度响应与电荷二](sharpness/charge.md)的部分尺度、空间求和下界改为沿全部轴向半径的点态下界。对一个假设的中间相，取
$g_\beta(n)=n^{-p+o(1)}$、$k_\gamma(n)=n^{-q+o(1)}$，则 $q\le4p-2$，这里 $q$ 无须用 $3$ 截断。若 $p$ 和 $q$ 在一段逆温度上存在，便可在 $p$ 左连续处取同一温度的两个指数。这些条件仍然允许中间相。

## 将重荷单独放在反射面另一侧

下文以 $s\in[a,\beta_m]$ 表示当前逆温度，省略下标。取 $R\ge16r$ 为整数，$y=4R e_1$。设 $z=(0,z_2,z_3)$，

$$
 \lceil R/4\rceil\le z_2\le\lfloor R/3\rfloor,\qquad
 |z_3|\le\lfloor R/16\rfloor,\qquad d=|z|_1 .
$$

取 $u=t e_1+z$，$v=u+e_1$，$0\le t<2R$。记 $A_t=G(u)$，$B_t=G(y-u)$，$H_{uv}=\operatorname{Cov}(s_0\cdot s_y,s_u\cdot s_v)$。这里 $s_x$ 表示单位自旋。行列式及[相邻点移荷](sharpness/charge.md#移动有限个单位荷)给

$$
 (A_t B_{t+1}-A_{t+1} B_t)^2
 \le C_a H_{uv}\langle z_0 z_y\bar z_u^2\rangle .
$$

把 $\bar z_u^2$ 与 $z_0 z_y$ 关于平面 $x_2=z_2-r/2$ 作反射 Cauchy–Schwarz。该面允许半整坐标。第一组的反射平方范数为 $k(r)$；第二组按[同号荷配对](../sector/matching.md#二洞与四洞)至多为 $2 g(2z_2-r)^2$。因 $2z_2-r\ge d$，得到

$$
 \langle z_0 z_y\bar z_u^2\rangle
 \le \sqrt{2 k(r)}\,g(d)
 \le \sqrt{2 k(r)}\, A_0 .                                                 \tag{3}
$$

这里下标 $0$ 指直线起点 $t=0$。用 $A_t$ 不增、$B_t$ 不减以及 Cauchy–Schwarz，

$$
 \sum_{0\le t<2R} H_{uv}
 \ge \frac{c_a B_0^2(A_0-A_{2R})^2}{R A_0 \sqrt{k(r)}} .                   \tag{4}
$$

假设此尺度满足

$$
 g(8R)\le 2^{-1/2}g(4R).                                                    \tag{5}
$$

则对数凸给 $g(2R)\le 2^{-3/16}g(R/2)$，半整数值按对数线性插值。由 $d\le R/2$ 和位置比较，$A_{2R}\le2^{-3/16}A_0$。直线起点离 $y$ 的一范数为 $4R+d$，不直接以 $g(4R)$ 作下界。对数凸给

$$
 B_0\ge g(4R+d)\ge g(4R)
 \left(\frac{g(4R)}{g(d)}\right)^{d/(4R-d)}
 \ge g(4R)\sqrt{g(4R)/g(d)} .
$$

因此 $B_0^2 A_0\ge g(4R)^3$。对至少 $cR^2$ 条直线相加得

$$
 \frac{d}{ds}g_s(4R)\ge
    \frac{c_a R g_s(4R)^3}{\sqrt{k_s(r)}}                                  \tag{6}
$$

在满足 (5) 的几乎每个 $s$ 上成立。事实上，可先在有限自由盒把两温度之间的增量用上述有限边组的协方差积分控制，从正项取自由极限和 Lebesgue 微分。这一过程不限制 (5)，只在得到导数下界后使用它。

## 取上包络并积分

定义

$$
 M_r(s)=\max_{R\ge16r}\sqrt R\,g_s(4R)
$$

其中 $R$ 遍历整数。在整个温区上红外上界使大 $R$ 一致趋零，且 $R=16r$ 的候选值在 $s=a$ 已严格为正，故每个固定 $r$ 只需取有限项的最大值。任一最大点都满足 (5)，由比较候选点 $2R$ 即得。在单调函数共同可微的满测度集上，$M_r$ 与任一达最大值的项导数相同，故

$$
 M_r'(s)\ge c_a M_r(s)^3/\sqrt{k_s(r)}
          \ge c_a M_r(s)^3/\sqrt{k_\gamma(r)}\qquad(\beta<s<\gamma).
$$

对递增函数 $-M_r^{-2}$ 积分其几乎处处的导数，得
$M_r(\beta)^{-2}\ge2 c_a(\gamma-\beta)/\sqrt{k_\gamma(r)}$。取 $R=\lfloor n/4\rfloor$ 得 (1)。再取 $\beta=(\beta_\chi+\gamma)/2$，在 (1) 中用 $n=128r$，代入[净流倒数和](inverse.md)得 (2) 第一式。最后用 $k_\gamma$ 沿距离不增，即可由二进半径恢复全部半径。
